// Dibuja el tablero y le pasa las jugadas a Python (puente.py).
// Aquí no hay reglas del juego: qué es legal y quién gana lo dice Python.

const JUEGO = "../../3_en_raya/";

const $ = (id) => document.getElementById(id);
const esperar = (ms) => new Promise((listo) => setTimeout(listo, ms));

const DIBUJOS = {
  X: '<path class="trazo x se-dibuja" pathLength="100" d="M26 25 C42 42 60 58 75 76"/><path class="trazo x se-dibuja" pathLength="100" d="M75 24 C60 41 41 60 25 75"/>',
  O: '<path class="trazo o se-dibuja" pathLength="100" d="M52 23 C33 22 22 36 23 52 C24 68 36 78 51 77 C67 76 78 65 77 49 C76 34 66 24 50 23"/>',
};

let python;         // las funciones de puente.py
let niveles = [];   // lo que hay en niveles.json
let numPartida = 0; // sube en cada partida, para descartar turnos de la anterior

// El marcador se guarda en este navegador, con una cuenta por nivel.
const GUARDADO = "3_raya_bot/3_en_raya/marcador";
const marcador = leerMarcador();

function leerMarcador() {
  try {
    return JSON.parse(localStorage.getItem(GUARDADO)) ?? {};
  } catch {
    return {}; // sin permiso para guardar: cuenta solo hasta cerrar la página
  }
}

function cuentaDelNivel() {
  return marcador[opciones().nivel.nombre] ??= { ganadas: 0, empates: 0, perdidas: 0 };
}

function apuntar({ ganador }) {
  const resultado = ganador === null ? "empates" : ganador === opciones().simbolo ? "ganadas" : "perdidas";
  cuentaDelNivel()[resultado] += 1;
  try {
    localStorage.setItem(GUARDADO, JSON.stringify(marcador));
  } catch { /* se queda en memoria */ }
  pintarMarcador();
}

function pintarMarcador() {
  for (const [resultado, veces] of Object.entries(cuentaDelNivel())) $(resultado).textContent = veces;
}

async function cargar() {
  niveles = JSON.parse(await leer("niveles.json"));
  ponerNiveles();
  mostrarNivel();
  const archivos = ["tres_en_raya", ...new Set(niveles.map((n) => n.bot))];
  python = await cargarPython([...archivos.map((a) => `${JUEGO}${a}.py`), "puente.py"], avisar);
}

function ponerNiveles() {
  $("niveles").replaceChildren(...niveles.map(({ nombre }, i) => {
    const opcion = document.createElement("input");
    Object.assign(opcion, { type: "radio", name: "nivel", value: i, defaultChecked: i === 0 });
    const texto = document.createElement("span");
    texto.textContent = nombre;
    const etiqueta = document.createElement("label");
    etiqueta.append(opcion, texto);
    return etiqueta;
  }));
}

function mostrarNivel() {
  $("detalle").textContent = opciones().nivel.detalle;
  pintarMarcador();
}

function avisar(texto) {
  $("aviso-texto").textContent = texto;
}

function mostrarError(error) {
  console.error(error);
  // De un error de Python interesa la última línea, que dice qué ha pasado.
  avisar(error.message.trim().split("\n").pop());
  $("mensaje").textContent = "Algo ha fallado";
  $("tablero").classList.add("error");
  $("tablero").setAttribute("aria-busy", "false");
  $("aviso").hidden = false;
}

function opciones() {
  const datos = new FormData($("opciones"));
  return { simbolo: datos.get("simbolo"), nivel: niveles[datos.get("nivel")] };
}

function dibujar(estado, { turnoPersona }) {
  const ganadoras = new Set(estado.lineas.flat());
  estado.tablero.forEach((valor, i) => {
    const boton = $("casillas").children[i];
    const libre = estado.libres.includes(valor);
    if (boton.dataset.valor !== valor) {
      boton.dataset.valor = valor;
      boton.innerHTML = libre ? "" : `<svg viewBox="0 0 100 100" aria-hidden="true">${DIBUJOS[valor]}</svg>`;
    }
    boton.disabled = !(libre && turnoPersona);
    boton.classList.toggle("gana", ganadoras.has(i));
    boton.setAttribute("aria-label", `Casilla ${i + 1}: ${libre ? "libre" : valor}`);
  });

  $("lineas").innerHTML = estado.lineas.map((linea) => {
    const [a, b] = [linea[0], linea[2]].map((i) => [(i % 3) * 100 + 50, Math.floor(i / 3) * 100 + 50]);
    const [dx, dy] = [Math.sign(b[0] - a[0]) * 34, Math.sign(b[1] - a[1]) * 34];
    return `<line class="trazo se-dibuja" pathLength="100" x1="${a[0] - dx}" y1="${a[1] - dy}" x2="${b[0] + dx}" y2="${b[1] + dy}"/>`;
  }).join("");
}

function anunciar(estado, turnoPersona) {
  const { simbolo } = opciones();
  let texto = turnoPersona ? `Te toca. Juegas con ${simbolo}` : "El bot está pensando…";
  if (estado.terminado) {
    texto = estado.ganador === null ? "Empate" : estado.ganador === simbolo ? "¡Has ganado!" : "Ha ganado el bot";
  }
  $("mensaje").textContent = texto;
}

function mostrar(json, turnoPersona) {
  const estado = JSON.parse(json);
  dibujar(estado, { turnoPersona: turnoPersona && !estado.terminado });
  anunciar(estado, turnoPersona);
  if (estado.terminado) apuntar(estado);
  return estado;
}

function nuevaPartida() {
  numPartida += 1;
  $("tablero").classList.remove("error");
  $("aviso").hidden = true;
  const { simbolo, nivel } = opciones();
  const limite = "limite" in nivel ? [nivel.limite] : [];
  try {
    mostrar(python.nueva_partida(simbolo, nivel.bot, ...limite), true);
  } catch (error) {
    mostrarError(error);
  }
}

async function jugar(casilla) {
  const estaPartida = numPartida;
  try {
    const estado = mostrar(python.juega_persona(casilla), false);
    if (estado.terminado) return;
    await esperar(450); // para que se vea tu jugada antes que la del bot
    if (estaPartida !== numPartida) return;
    mostrar(python.juega_bot(), true);
  } catch (error) {
    mostrarError(error);
  }
}

for (let i = 1; i <= 9; i++) {
  const boton = document.createElement("button");
  Object.assign(boton, { type: "button", className: "casilla", disabled: true });
  boton.setAttribute("aria-label", `Casilla ${i}`);
  boton.addEventListener("click", () => jugar(String(i)));
  $("casillas").append(boton);
}

$("opciones").addEventListener("change", mostrarNivel);

cargar().then(() => {
  $("nueva").disabled = false;
  $("nueva").addEventListener("click", nuevaPartida);
  $("opciones").addEventListener("change", nuevaPartida);
  $("tablero").setAttribute("aria-busy", "false");
  nuevaPartida();
}).catch(mostrarError);
