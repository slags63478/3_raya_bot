// Lo que comparten todos los juegos: leer archivos y arrancar Python.

const PYODIDE = "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/";

async function leer(ruta) {
  if (location.protocol === "file:") {
    throw new Error("Los juegos no funcionan con doble clic. En la carpeta del proyecto ejecuta «python -m http.server» y entra en http://localhost:8000/web/");
  }
  const respuesta = await fetch(ruta, { cache: "no-cache" });
  if (!respuesta.ok) throw new Error(`No se pudo leer ${ruta}`);
  return respuesta.text();
}

// Copia esos .py dentro del navegador y devuelve el último, ya importado.
async function cargarPython(rutas, avisar) {
  avisar("Cargando Python… La primera vez puede tardar un poco.");
  const { loadPyodide } = await import(PYODIDE + "pyodide.mjs");
  const pyodide = await loadPyodide({ indexURL: PYODIDE });

  avisar("Preparando los bots…");
  const nombres = rutas.map((ruta) => ruta.split("/").pop());
  await Promise.all(rutas.map(async (ruta, i) => {
    pyodide.FS.writeFile(nombres[i], await leer(ruta));
  }));
  return pyodide.pyimport(nombres.at(-1).replace(".py", ""));
}
