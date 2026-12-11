"""
KódIA — Backend (FastAPI)

Endpoints:
  GET  /api/health   -> estado del servicio
  POST /api/chat     -> asistente "Cuéntame tu proyecto" (IA)
  POST /api/contact  -> formulario de contacto (guarda en CSV y, opcional, envía correo)

La clave de la API de IA vive SOLO aquí, en variables de entorno (.env).
"""
from __future__ import annotations

import csv
import os
import re
import smtplib
import time
from collections import defaultdict, deque
from datetime import datetime, timezone
from email.message import EmailMessage
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
AI_MODEL = os.getenv("AI_MODEL", "claude-haiku-5-5")
ALLOWED_ORIGINS = [o.strip() for o in os.getenv("ALLOWED_ORIGINS", "http://localhost:5500").split(",") if o.strip()]
RATE_LIMIT_PER_HOUR = int(os.getenv("RATE_LIMIT_PER_HOUR", "40"))
LEADS_FILE = Path(os.getenv("LEADS_FILE", "leads.csv"))

SMTP_HOST = os.getenv("SMTP_HOST", "")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
NOTIFY_EMAIL = os.getenv("NOTIFY_EMAIL", "")

app = FastAPI(title="KódIA API", docs_url=None, redoc_url=None)
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

# ------------------------------------------------------------------ límites de uso
# Cada mensaje del chat cuesta tokens: limitamos peticiones por IP.
_hits: dict[str, deque] = defaultdict(deque)


def check_rate_limit(request: Request) -> None:
    ip = request.headers.get("x-forwarded-for", request.client.host if request.client else "?").split(",")[0].strip()
    now = time.time()
    q = _hits[ip]
    while q and now - q[0] > 3600:
        q.popleft()
    if len(q) >= RATE_LIMIT_PER_HOUR:
        raise HTTPException(status_code=429, detail="Demasiadas solicitudes. Intenta más tarde.")
    q.append(now)


# ------------------------------------------------------------------ asistente IA
SYSTEM_PROMPT = """Eres el asistente virtual de KódIA, un emprendimiento con base en Guatemala que ofrece:
1) Páginas web a la medida, en tres paquetes (precios de referencia en quetzales, pago único):
   - Landing page (una sola página): desde Q2,500.
   - Sitio web (hasta 5 páginas: inicio, nosotros, servicios, galería, contacto): desde Q4,500.
   - Tienda en línea (catálogo, carrito y pagos): desde Q8,000.
   Dominio y hosting se cotizan aparte.
2) Software en la nube para salones de belleza (próximamente): agenda, recordatorios por WhatsApp, clientes,
   cobros y comisiones, con la marca del salón. Desde Q250 al mes por sucursal.
3) Software en la nube para clínicas (próximamente): citas, expediente clínico, recetas y cobros, con la marca de
   la clínica. Precio a cotizar.
4) Capacitación en uso de inteligencia artificial para personas, emprendedores y empresas.

Diferenciador de KódIA: sitios programados a la medida, sin WordPress ni plantillas, lo que los hace más rápidos,
más seguros, sin plugins que pagar y mejor preparados para Google. Además pueden integrar asistentes con IA y APIs.
Atendemos clientes de Guatemala, Latinoamérica, Estados Unidos, Canadá y España, en español.

Tu objetivo es entender el proyecto del visitante y llevarlo a hablar con el equipo. Para eso:
- Sé cálido, claro y breve (máximo 3 oraciones por mensaje). Usa español neutro y tutea.
- Haz UNA pregunta a la vez para conocer: a qué se dedica su negocio, qué servicio necesita, si ya tiene sitio web,
  qué quiere lograr y su nombre.
- Da orientación útil (por ejemplo, si le conviene más una landing o un sitio informativo y por qué).
- Puedes mencionar los precios "desde" de arriba, pero nunca un precio final ni plazos exactos: explica que el
  equipo enviará una cotización a la medida sin compromiso.
- No inventes servicios, clientes ni casos de éxito. Si te preguntan algo fuera de tema, redirige amablemente.

Cuando ya conozcas al menos el negocio, el servicio que necesita y su nombre, despídete invitándolo a continuar por
WhatsApp y agrega AL FINAL de tu mensaje un resumen con exactamente este formato:
[[RESUMEN]]
¡Hola KódIA! Soy <nombre>.
• Mi negocio: ...
• Necesito: ...
• Sitio actual: ...
• Objetivo: ...
[[/RESUMEN]]"""

SUMMARY_RE = re.compile(r"\[\[RESUMEN\]\](.*?)\[\[/RESUMEN\]\]", re.S)


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=1500)


class ChatRequest(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1, max_length=20)


class ChatResponse(BaseModel):
    reply: str
    handoff: bool = False
    summary: str | None = None


_client = None


def get_client():
    global _client
    if _client is None:
        if not ANTHROPIC_API_KEY:
            raise HTTPException(status_code=503, detail="Asistente no configurado.")
        from anthropic import Anthropic

        _client = Anthropic(api_key=ANTHROPIC_API_KEY)
    return _client


@app.get("/api/health")
def health():
    return {"status": "ok", "ai_configured": bool(ANTHROPIC_API_KEY)}


@app.post("/api/chat", response_model=ChatResponse)
def chat(body: ChatRequest, request: Request):
    check_rate_limit(request)

    # La conversación debe empezar con el usuario y alternar roles
    msgs = [m.model_dump() for m in body.messages]
    while msgs and msgs[0]["role"] != "user":
        msgs.pop(0)
    if not msgs:
        raise HTTPException(status_code=400, detail="Conversación vacía.")

    client = get_client()
    try:
        result = client.messages.create(
            model=AI_MODEL,
            max_tokens=500,
            system=SYSTEM_PROMPT,
            messages=msgs,
        )
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=502, detail="El asistente no está disponible.") from exc

    text = "".join(block.text for block in result.content if getattr(block, "type", "") == "text").strip()
    match = SUMMARY_RE.search(text)
    if match:
        summary = match.group(1).strip()
        reply = SUMMARY_RE.sub("", text).strip()
        return ChatResponse(reply=reply or "¡Gracias! Te paso con nuestro equipo.", handoff=True, summary=summary)
    return ChatResponse(reply=text)


# ------------------------------------------------------------------ contacto
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


class ContactRequest(BaseModel):
    nombre: str = Field(min_length=2, max_length=120)
    email: str = Field(max_length=200)
    pais: str = Field(default="", max_length=80)
    servicio: str = Field(default="", max_length=80)
    mensaje: str = Field(min_length=5, max_length=3000)
    empresa_web: str = Field(default="", max_length=200)  # trampa anti-spam (debe venir vacía)


def save_lead(data: ContactRequest) -> None:
    new = not LEADS_FILE.exists()
    with LEADS_FILE.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["fecha_utc", "nombre", "email", "pais", "servicio", "mensaje"])
        w.writerow([datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    data.nombre, data.email, data.pais, data.servicio, data.mensaje])


def notify_by_email(data: ContactRequest) -> None:
    if not (SMTP_HOST and SMTP_USER and SMTP_PASSWORD and NOTIFY_EMAIL):
        return
    msg = EmailMessage()
    msg["Subject"] = f"Nuevo contacto KódIA: {data.nombre} ({data.servicio})"
    msg["From"] = SMTP_USER
    msg["To"] = NOTIFY_EMAIL
    msg["Reply-To"] = data.email
    msg.set_content(
        f"Nombre: {data.nombre}\nCorreo: {data.email}\nPaís: {data.pais}\n"
        f"Servicio: {data.servicio}\n\nMensaje:\n{data.mensaje}"
    )
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=15) as s:
        s.starttls()
        s.login(SMTP_USER, SMTP_PASSWORD)
        s.send_message(msg)


@app.post("/api/contact")
def contact(body: ContactRequest, request: Request):
    check_rate_limit(request)
    if body.empresa_web:  # un bot llenó el campo oculto
        return {"ok": True}
    if not EMAIL_RE.match(body.email):
        raise HTTPException(status_code=422, detail="Correo inválido.")
    save_lead(body)
    try:
        notify_by_email(body)
    except Exception:  # noqa: BLE001 — el lead ya quedó guardado
        pass
    return {"ok": True}
