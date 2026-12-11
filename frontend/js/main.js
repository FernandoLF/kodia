/* =========================================================
   KódIA — Interacción del sitio
   1) Menú móvil   2) Animaciones al hacer scroll
   3) Formulario de contacto   4) Asistente "Cuéntame tu proyecto"
   ========================================================= */

// ---------- CONFIGURACIÓN (edita estos valores) ----------
const KODIA_CONFIG = {
  // URL de tu backend en Python (FastAPI). Ej: "https://api.kodia.com"
  // Vacío = sin backend: el asistente usa el modo guiado y el formulario abre WhatsApp.
  // Para probar el backend en tu PC: "http://localhost:8000"
  apiUrl: "",
  // Tu número de WhatsApp con código de país, sin + ni espacios. Ej: 502XXXXXXXX
  whatsapp: "50200000000",
};

const waLink = (text) =>
  `https://wa.me/${KODIA_CONFIG.whatsapp}?text=${encodeURIComponent(text)}`;

document.addEventListener("DOMContentLoaded", () => {
  initHeroArt();
  initMenu();
  initReveal();
  initYear();
  initWhatsAppLinks();
  initContactForm();
  initAssistant();
});

// ---------- 1) Menú móvil ----------
function initMenu() {
  const toggle = document.querySelector(".menu-toggle");
  const links = document.querySelector(".nav-links");
  if (!toggle || !links) return;
  toggle.addEventListener("click", () => {
    const open = links.classList.toggle("open");
    toggle.setAttribute("aria-expanded", String(open));
    toggle.textContent = open ? "✕" : "☰";
  });
  // Al tocar un enlace (por ejemplo servicios.html#tienda estando en esa página), el menú se cierra
  links.querySelectorAll("a").forEach((a) =>
    a.addEventListener("click", () => {
      links.classList.remove("open");
      toggle.setAttribute("aria-expanded", "false");
      toggle.textContent = "☰";
    })
  );
  // Submenú (Software ▾): en escritorio se abre con el mouse; en teléfono, con la flecha
  document.querySelectorAll(".sub-toggle").forEach((btn) => {
    const sub = btn.nextElementSibling;
    btn.addEventListener("click", () => {
      const open = sub.classList.toggle("open");
      btn.setAttribute("aria-expanded", String(open));
    });
  });
}

// ---------- 2) Animaciones ----------
function initReveal() {
  const items = document.querySelectorAll(".reveal");
  if (!("IntersectionObserver" in window)) {
    items.forEach((el) => el.classList.add("visible"));
    return;
  }
  const io = new IntersectionObserver(
    (entries) =>
      entries.forEach((e) => {
        if (e.isIntersecting) {
          e.target.classList.add("visible");
          io.unobserve(e.target);
        }
      }),
    { threshold: 0.12 }
  );
  items.forEach((el) => io.observe(el));
}

function initYear() {
  document.querySelectorAll("[data-year]").forEach((el) => {
    el.textContent = new Date().getFullYear();
  });
}

function initWhatsAppLinks() {
  document.querySelectorAll("[data-wa]").forEach((el) => {
    el.href = waLink(el.dataset.wa || "¡Hola KódIA! Me interesa conocer sus servicios.");
    el.target = "_blank";
    el.rel = "noopener";
  });
}

// ---------- 3) Formulario de contacto ----------
function initContactForm() {
  const form = document.getElementById("contact-form");
  if (!form) return;
  const status = form.querySelector(".form-status");

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const data = Object.fromEntries(new FormData(form).entries());
    status.className = "form-status";

    // Sin backend: enviamos el mensaje directo por WhatsApp
    if (!KODIA_CONFIG.apiUrl) {
      const text =
        `¡Hola KódIA! Soy ${data.nombre || ""}${data.pais ? ` (${data.pais})` : ""}.\n` +
        `Correo: ${data.email || ""}\n` +
        `Servicio: ${data.servicio || ""}\n` +
        `${data.mensaje || ""}`;
      window.open(waLink(text), "_blank", "noopener");
      status.classList.add("ok");
      status.innerHTML = `¡Listo! Abrimos WhatsApp con tu mensaje. Si no se abrió, <a href="${waLink(text)}" target="_blank" rel="noopener">toca aquí</a>.`;
      return;
    }

    status.textContent = "Enviando…";

    try {
      const res = await fetch(`${KODIA_CONFIG.apiUrl}/api/contact`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(data),
      });
      if (!res.ok) throw new Error("Error del servidor");
      form.reset();
      status.classList.add("ok");
      status.textContent = "¡Gracias! Te responderemos en menos de 24 horas.";
    } catch {
      // Respaldo: si el backend no está disponible, abrimos WhatsApp con los datos
      const text =
        `¡Hola KódIA! Soy ${data.nombre || ""}.\n` +
        `Servicio: ${data.servicio || ""}\n` +
        `${data.mensaje || ""}`;
      status.classList.add("err");
      status.innerHTML = `No pudimos enviar el formulario. <a href="${waLink(text)}" target="_blank" rel="noopener">Escríbenos por WhatsApp</a>.`;
    }
  });
}

// ---------- 4) Asistente "Cuéntame tu proyecto" ----------
function initAssistant() {
  // Construimos el widget una sola vez para todas las páginas
  const launcher = document.createElement("button");
  launcher.className = "ai-launcher";
  launcher.setAttribute("aria-label", "Abrir asistente: Cuéntame tu proyecto");
  launcher.innerHTML = `<span class="ai-launcher__dot">✦</span><span class="ai-launcher__text">Cuéntame tu proyecto</span>`;

  const panel = document.createElement("section");
  panel.className = "ai-panel";
  panel.setAttribute("aria-label", "Asistente de KódIA");
  panel.innerHTML = `
    <div class="ai-panel__head">
      <div class="ai-panel__title">
        <div class="ai-panel__avatar">K</div>
        <div><strong>Asistente KódIA</strong><small>● En línea</small></div>
      </div>
      <button class="ai-panel__close" aria-label="Cerrar asistente">×</button>
    </div>
    <div class="ai-panel__messages" aria-live="polite"></div>
    <div class="ai-quick"></div>
    <form class="ai-panel__form">
      <input type="text" placeholder="Escribe tu mensaje…" aria-label="Tu mensaje" maxlength="600" required />
      <button type="submit" aria-label="Enviar">➤</button>
    </form>`;

  document.body.append(panel, launcher);

  const messagesEl = panel.querySelector(".ai-panel__messages");
  const quickEl = panel.querySelector(".ai-quick");
  const form = panel.querySelector(".ai-panel__form");
  const input = form.querySelector("input");

  const history = []; // {role, content}
  let started = false;
  let offlineMode = false;
  let offlineStep = 0;
  const offlineAnswers = {};

  // Preguntas del modo sin conexión (si el backend no responde)
  const offlineFlow = [
    { key: "negocio", q: "Para empezar, ¿a qué se dedica tu negocio o proyecto?" },
    {
      key: "servicio",
      q: "¿Qué necesitas?",
      options: ["Landing page", "Sitio web", "Tienda en línea", "Software para salones", "Software para clínicas", "Capacitación en IA", "Aún no lo sé"],
    },
    { key: "sitio", q: "¿Ya tienes un sitio web? Si es así, compárteme el enlace (o escribe «no»)." },
    { key: "objetivo", q: "¿Qué te gustaría lograr? (más clientes, vender en línea, verse más profesional…)" },
    { key: "nombre", q: "¡Excelente! ¿Cuál es tu nombre?" },
  ];

  function addMessage(text, who = "bot") {
    const div = document.createElement("div");
    div.className = `msg msg--${who}`;
    div.textContent = text;
    messagesEl.append(div);
    messagesEl.scrollTop = messagesEl.scrollHeight;
    return div;
  }

  function setQuick(options = []) {
    quickEl.innerHTML = "";
    options.forEach((opt) => {
      const b = document.createElement("button");
      b.type = "button";
      b.textContent = opt;
      b.addEventListener("click", () => handleUser(opt));
      quickEl.append(b);
    });
  }

  function showWhatsAppHandoff(summary) {
    const old = panel.querySelector(".ai-wa-link");
    if (old) old.remove();
    const a = document.createElement("a");
    a.className = "btn btn--primary ai-wa-link";
    a.href = waLink(summary);
    a.target = "_blank";
    a.rel = "noopener";
    a.textContent = "Continuar por WhatsApp →";
    quickEl.after(a);
  }

  function open() {
    panel.classList.add("open");
    launcher.setAttribute("aria-expanded", "true");
    if (!started) {
      started = true;
      addMessage(
        "¡Hola! 👋 Soy el asistente de KódIA. Cuéntame sobre tu proyecto y te doy una orientación inicial en un par de minutos."
      );
      setQuick(["Quiero una página web", "Software para mi negocio", "Me interesa aprender IA"]);
    }
    setTimeout(() => input.focus(), 250);
  }
  function close() {
    panel.classList.remove("open");
    launcher.setAttribute("aria-expanded", "false");
  }

  launcher.addEventListener("click", () => (panel.classList.contains("open") ? close() : open()));
  panel.querySelector(".ai-panel__close").addEventListener("click", close);
  document.querySelectorAll("[data-open-assistant]").forEach((el) =>
    el.addEventListener("click", (e) => {
      e.preventDefault();
      open();
    })
  );

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const text = input.value.trim();
    if (text) handleUser(text);
  });

  async function handleUser(text) {
    input.value = "";
    setQuick();
    addMessage(text, "user");

    if (offlineMode) return runOffline(text);

    // Sin backend configurado: pasamos directo al flujo guiado
    if (!KODIA_CONFIG.apiUrl) {
      offlineMode = true;
      offlineStep = 0;
      offlineAnswers.inicio = text;
      return runOffline(null);
    }

    history.push({ role: "user", content: text });
    const typing = addMessage("Escribiendo…", "bot");
    typing.classList.add("msg--typing");

    try {
      const res = await fetch(`${KODIA_CONFIG.apiUrl}/api/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ messages: history.slice(-16) }),
      });
      if (!res.ok) throw new Error(String(res.status));
      const data = await res.json();
      typing.remove();
      addMessage(data.reply);
      history.push({ role: "assistant", content: data.reply });
      if (data.handoff) showWhatsAppHandoff(data.summary || "¡Hola KódIA! Vengo del asistente de su sitio web.");
    } catch {
      // Sin backend: cambiamos a un flujo guiado que también funciona
      typing.remove();
      history.pop();
      offlineMode = true;
      offlineStep = 0;
      offlineAnswers.inicio = text;
      runOffline(null);
    }
  }

  function runOffline(answer) {
    if (answer !== null && offlineStep > 0) {
      offlineAnswers[offlineFlow[offlineStep - 1].key] = answer;
    }
    if (offlineStep < offlineFlow.length) {
      const step = offlineFlow[offlineStep++];
      setTimeout(() => {
        addMessage(step.q);
        setQuick(step.options || []);
      }, 450);
      return;
    }
    const a = offlineAnswers;
    const summary =
      `¡Hola KódIA! Soy ${a.nombre}.\n` +
      `• Mi negocio: ${a.negocio}\n` +
      `• Necesito: ${a.servicio}\n` +
      `• Sitio actual: ${a.sitio}\n` +
      `• Objetivo: ${a.objetivo}`;
    setTimeout(() => {
      addMessage(
        `¡Gracias, ${a.nombre}! 🙌 Con esto ya tenemos una idea clara de tu proyecto. ` +
          "Te paso con nuestro equipo por WhatsApp para darte una propuesta a tu medida. Tu resumen ya va listo:"
      );
      addMessage(summary);
      showWhatsAppHandoff(summary);
    }, 450);
  }
}

// ---------- Ilustración del inicio: se inclina siguiendo el mouse ----------
function initHeroArt() {
  const art = document.querySelector(".hero-art");
  if (!art) return;
  const tilt = art.querySelector(".hero-art__tilt");
  const quieto = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const conMouse = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  if (quieto || !conMouse) return;

  const hero = art.closest(".hero") || document.body;
  hero.addEventListener("pointermove", (e) => {
    const r = art.getBoundingClientRect();
    const x = (e.clientX - (r.left + r.width / 2)) / r.width;
    const y = (e.clientY - (r.top + r.height / 2)) / r.height;
    tilt.style.setProperty("--ry", `${Math.max(-1, Math.min(1, x)) * 10}deg`);
    tilt.style.setProperty("--rx", `${Math.max(-1, Math.min(1, -y)) * 8}deg`);
  });
  hero.addEventListener("pointerleave", () => {
    tilt.style.setProperty("--ry", "0deg");
    tilt.style.setProperty("--rx", "0deg");
  });
}
