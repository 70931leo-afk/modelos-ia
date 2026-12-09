"""
Interfaz web para el RAG (versión rosa).

Va en la carpeta del proyecto, junto a la carpeta RAG (donde está el archivo
que usa MenuRag). No modifica nada de RAG: solo importa ModeloRAG y usa su
recuperar() y su cadena, igual que hace generar_respuesta().

Uso:
    python -m pip install flask
    python app.py
    abrir http://127.0.0.1:5000  (Ollama debe estar corriendo)
"""
import json

from flask import Flask, jsonify, request

from RAG.config import RUTA_PDF
from RAG.rag_completo import ModeloRAG

TITULO = "Asistente sobre ciberseguridad en el teletrabajo"
EJEMPLOS = [
    "¿Qué es el phishing?",
    "¿Qué tipo de cifrado Wi-Fi se recomienda?",
    "¿Por qué no se recomienda tener dos antivirus?",
    "¿Qué se recomienda para crear contraseñas seguras?",
]

app = Flask(__name__)
rag = ModeloRAG()  # carga el índice una sola vez al arrancar


@app.get("/")
def inicio():
    return (
        PAGINA.replace("__TITULO__", TITULO)
        .replace("__PDF__", RUTA_PDF.name)
        .replace("__EJEMPLOS__", json.dumps(EJEMPLOS, ensure_ascii=False))
    )


@app.post("/preguntar")
def preguntar():
    datos = request.get_json(silent=True) or {}
    pregunta = str(datos.get("pregunta", "")).strip()
    if not pregunta:
        return jsonify(error="Escribe una pregunta."), 400

    try:
        fragmentos = rag.recuperar(pregunta)
        contexto = "\n\n".join(f.page_content for f in fragmentos)
        respuesta = rag.cadena.invoke({"contexto": contexto, "pregunta": pregunta})
    except Exception as error:
        return jsonify(error=f"No se pudo consultar el modelo. ¿Ollama está abierto? ({error})"), 500

    # PyPDFLoader numera las páginas desde 0
    return jsonify(
        respuesta=respuesta.content,
        paginas=sorted({f.metadata.get("page", 0) + 1 for f in fragmentos}),
        fragmentos=[
            {"pagina": f.metadata.get("page", 0) + 1, "texto": f.page_content}
            for f in fragmentos
        ],
    )


PAGINA = """<!doctype html>
<html lang="es" data-tema="chicle">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITULO__</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  :root {
    color-scheme: light;
    --fondo: #fff1f7; --superficie: #ffffff; --tinta: #4a1238; --tenue: #9a6a87;
    --linea: #ffc9df; --acento: #ff4f9a; --acento2: #ff8fc3; --suave: #ffe0ee; --sobre: #ffffff;
  }
  [data-tema="lila"] {
    --fondo: #f6f1ff; --tinta: #2f1a52; --tenue: #7d6a9e; --linea: #d9c9ff;
    --acento: #9b6bff; --acento2: #c4a8ff; --suave: #ece4ff;
  }
  [data-tema="durazno"] {
    --fondo: #fff4ef; --tinta: #5a2616; --tenue: #a8705f; --linea: #ffd0c0;
    --acento: #ff7a59; --acento2: #ffb199; --suave: #ffe6dc;
  }
  * { box-sizing: border-box; }
  html, body { height: 100%; margin: 0; }
  body {
    font: 17px/1.5 "Fredoka", "Segoe UI", system-ui, sans-serif; color: var(--tinta);
    background:
      radial-gradient(circle at 12% 8%, var(--suave) 0, transparent 38%),
      radial-gradient(circle at 92% 92%, var(--suave) 0, transparent 40%),
      var(--fondo);
    display: flex; flex-direction: column; align-items: center; transition: background 0.4s;
  }
  header, main, form { width: 100%; max-width: 740px; padding-left: 16px; padding-right: 16px; }
  header { display: flex; align-items: center; gap: 12px; padding-top: 18px; padding-bottom: 14px; }
  .logo {
    width: 48px; height: 48px; border-radius: 50%; flex: none; display: grid; place-items: center;
    font-size: 26px; background: linear-gradient(135deg, var(--acento), var(--acento2));
    box-shadow: 0 4px 14px color-mix(in srgb, var(--acento) 45%, transparent);
  }
  .titulos { flex: 1; min-width: 0; }
  h1 { font-size: 1.2rem; font-weight: 600; margin: 0; line-height: 1.2; }
  header p { margin: 2px 0 0; color: var(--tenue); font-size: 0.85rem; }
  .temas { display: flex; gap: 8px; }
  .temas button {
    width: 26px; height: 26px; border-radius: 50%; border: 3px solid var(--superficie);
    cursor: pointer; box-shadow: 0 0 0 1.5px var(--linea); transition: transform 0.15s;
  }
  .temas button:hover { transform: scale(1.2); }
  .temas button[aria-pressed="true"] { box-shadow: 0 0 0 2.5px var(--acento); }

  main { flex: 1; overflow-y: auto; padding-top: 8px; padding-bottom: 16px; }
  .vacio { text-align: center; padding-top: 28px; }
  .vacio .grande { font-size: 56px; line-height: 1; }
  .vacio h2 { font-size: 1.4rem; font-weight: 600; margin: 10px 0 4px; }
  .vacio p { color: var(--tenue); margin: 0 0 18px; }
  .ejemplos { display: flex; flex-wrap: wrap; justify-content: center; gap: 10px; }
  .ejemplos button {
    font: inherit; font-size: 0.95rem; color: var(--tinta); cursor: pointer;
    background: var(--superficie); border: 2px solid var(--linea); border-radius: 18px;
    padding: 9px 15px; transition: transform 0.15s, border-color 0.15s, background 0.15s;
  }
  .ejemplos button:hover { transform: translateY(-3px) rotate(-1.5deg); border-color: var(--acento); background: var(--suave); }

  .msg { display: flex; align-items: flex-end; gap: 8px; margin: 0 0 14px; animation: aparece 0.28s ease-out; }
  .msg.yo { justify-content: flex-end; }
  .avatar {
    width: 32px; height: 32px; border-radius: 50%; flex: none; display: grid; place-items: center;
    font-size: 17px; background: var(--suave); border: 2px solid var(--linea);
  }
  .burbuja {
    max-width: 82%; padding: 11px 16px; white-space: pre-wrap; overflow-wrap: anywhere;
    background: var(--superficie); border: 2px solid var(--linea); border-radius: 20px 20px 20px 6px;
  }
  .yo .burbuja {
    color: var(--sobre); border: 0; border-radius: 20px 20px 6px 20px;
    background: linear-gradient(135deg, var(--acento), var(--acento2));
  }
  .error .burbuja { border-color: #d6336c; background: #fff0f5; }
  .escribiendo { display: flex; gap: 5px; align-items: center; padding: 14px 18px; }
  .punto { width: 8px; height: 8px; border-radius: 50%; background: var(--acento); animation: salta 1s infinite; }
  .punto:nth-child(2) { animation-delay: 0.15s; }
  .punto:nth-child(3) { animation-delay: 0.3s; }

  .fuentes { margin-top: 10px; font-size: 0.85rem; color: var(--tenue); white-space: normal; }
  .fuentes summary { cursor: pointer; font-weight: 500; }
  .fuentes blockquote {
    margin: 8px 0 0; padding: 8px 12px; background: var(--suave); color: var(--tinta);
    border-radius: 12px; white-space: pre-wrap;
  }

  form { display: flex; gap: 8px; padding-top: 10px; padding-bottom: 20px; }
  input {
    flex: 1; min-width: 0; padding: 13px 18px; font: inherit; color: var(--tinta);
    background: var(--superficie); border: 2px solid var(--linea); border-radius: 999px;
  }
  input::placeholder { color: var(--tenue); }
  form button {
    padding: 0 22px; font: inherit; font-weight: 600; cursor: pointer; color: var(--sobre); border: 0;
    border-radius: 999px; background: linear-gradient(135deg, var(--acento), var(--acento2));
    box-shadow: 0 4px 14px color-mix(in srgb, var(--acento) 40%, transparent); transition: transform 0.15s;
  }
  form button:hover:not(:disabled) { transform: scale(1.06); }
  form button:disabled { opacity: 0.55; cursor: wait; }
  button:focus-visible, input:focus-visible, summary:focus-visible { outline: 3px solid var(--acento); outline-offset: 2px; }

  .corazon { position: fixed; pointer-events: none; font-size: 20px; animation: sube 1.2s ease-out forwards; z-index: 10; }
  @keyframes aparece { from { opacity: 0; transform: translateY(10px) scale(0.97); } to { opacity: 1; transform: none; } }
  @keyframes salta { 0%, 60%, 100% { transform: translateY(0); } 30% { transform: translateY(-7px); } }
  @keyframes sube { to { transform: translate(var(--dx), -90px) rotate(var(--giro)); opacity: 0; } }
  @media (prefers-reduced-motion: reduce) {
    *, *::before, *::after { animation: none !important; transition: none !important; }
    .corazon { display: none; }
  }
</style>
</head>
<body>
<header>
  <div class="logo" aria-hidden="true">🌸</div>
  <div class="titulos">
    <h1>__TITULO__</h1>
    <p>Respondo solo con el documento __PDF__</p>
  </div>
  <div class="temas" role="group" aria-label="Color de la página">
    <button type="button" data-tema="chicle" aria-label="Rosa chicle" aria-pressed="true" style="background:#ff4f9a"></button>
    <button type="button" data-tema="lila" aria-label="Lila" aria-pressed="false" style="background:#9b6bff"></button>
    <button type="button" data-tema="durazno" aria-label="Durazno" aria-pressed="false" style="background:#ff7a59"></button>
  </div>
</header>

<main id="chat" aria-live="polite">
  <section class="vacio" id="vacio">
    <div class="grande" aria-hidden="true">💕</div>
    <h2>Hola, ¿qué quieres saber?</h2>
    <p>Pregúntame algo de la guía y te respondo con lo que dice el documento.</p>
    <div class="ejemplos" id="ejemplos"></div>
  </section>
</main>

<form id="formulario" autocomplete="off">
  <input id="pregunta" type="text" placeholder="Escribe tu pregunta aquí…" aria-label="Pregunta" required>
  <button id="enviar" type="submit">Enviar 💌</button>
</form>

<script>
const EJEMPLOS = __EJEMPLOS__;
const chat = document.getElementById("chat");
const vacio = document.getElementById("vacio");
const formulario = document.getElementById("formulario");
const entrada = document.getElementById("pregunta");
const enviar = document.getElementById("enviar");

for (const texto of EJEMPLOS) {
  const b = document.createElement("button");
  b.type = "button";
  b.textContent = texto;
  b.addEventListener("click", () => preguntar(texto));
  document.getElementById("ejemplos").appendChild(b);
}

document.querySelectorAll(".temas button").forEach((boton) => {
  boton.addEventListener("click", () => {
    document.documentElement.dataset.tema = boton.dataset.tema;
    document.querySelectorAll(".temas button").forEach((b) => b.setAttribute("aria-pressed", String(b === boton)));
  });
});

function agregar(clase, texto) {
  const fila = document.createElement("div");
  fila.className = "msg " + clase;
  if (clase.includes("ia")) {
    const avatar = document.createElement("div");
    avatar.className = "avatar";
    avatar.textContent = "🌸";
    avatar.setAttribute("aria-hidden", "true");
    fila.appendChild(avatar);
  }
  const burbuja = document.createElement("div");
  burbuja.className = "burbuja";
  burbuja.textContent = texto;
  fila.appendChild(burbuja);
  chat.appendChild(fila);
  chat.scrollTop = chat.scrollHeight;
  return burbuja;
}

function agregarFuentes(burbuja, datos) {
  const detalle = document.createElement("details");
  detalle.className = "fuentes";
  const resumen = document.createElement("summary");
  resumen.textContent = "Fuentes: páginas " + datos.paginas.join(", ");
  detalle.appendChild(resumen);
  for (const f of datos.fragmentos) {
    const cita = document.createElement("blockquote");
    cita.textContent = "Página " + f.pagina + "\\n" + f.texto;
    detalle.appendChild(cita);
  }
  burbuja.appendChild(detalle);
}

function corazones(elemento) {
  const caja = elemento.getBoundingClientRect();
  for (let i = 0; i < 6; i++) {
    const c = document.createElement("span");
    c.className = "corazon";
    c.textContent = ["💖", "✨", "🌸", "💕"][i % 4];
    c.style.left = caja.left + 20 + Math.random() * Math.min(caja.width, 160) + "px";
    c.style.top = caja.top + "px";
    c.style.setProperty("--dx", Math.round(Math.random() * 60 - 30) + "px");
    c.style.setProperty("--giro", Math.round(Math.random() * 60 - 30) + "deg");
    document.body.appendChild(c);
    setTimeout(() => c.remove(), 1300);
  }
}

async function preguntar(texto) {
  texto = texto.trim();
  if (!texto) return;
  if (vacio.isConnected) vacio.remove();
  agregar("yo", texto);
  entrada.value = "";
  enviar.disabled = true;
  const espera = agregar("ia", "");
  espera.classList.add("escribiendo");
  espera.innerHTML = '<span class="punto"></span><span class="punto"></span><span class="punto"></span>';
  try {
    const r = await fetch("/preguntar", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ pregunta: texto }),
    });
    const datos = await r.json();
    if (!r.ok) throw new Error(datos.error || "Error desconocido");
    espera.classList.remove("escribiendo");
    espera.textContent = datos.respuesta;
    // Si el modelo dice que no lo encontró, las páginas no aportan: no se muestran
    if (!/no (la |lo )?encuentr/i.test(datos.respuesta)) agregarFuentes(espera, datos);
    corazones(espera);
  } catch (e) {
    espera.classList.remove("escribiendo");
    espera.parentElement.classList.add("error");
    espera.textContent = e.message;
  } finally {
    enviar.disabled = false;
    entrada.focus();
    chat.scrollTop = chat.scrollHeight;
  }
}

formulario.addEventListener("submit", (e) => {
  e.preventDefault();
  preguntar(entrada.value);
});
</script>
</body>
</html>
"""


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
