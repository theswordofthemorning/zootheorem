// Renders TeX formulas with the KaTeX bundled in VS Code (0.16.21, MIT
// licence), without network access. Input on stdin: a JSON array of
// {tex, display}. Output on stdout: a JSON array of HTML strings.
// The bundle is an ES module that only exports a notebook renderer; the
// KaTeX factory inside it is the top-level variable `rn`.
import fs from "node:fs";
import vm from "node:vm";

const RUTA = process.env.KATEX_JS ||
  "/usr/share/code/resources/app/extensions/markdown-math/notebook-out/katex.js";
let codigo = fs.readFileSync(RUTA, "utf8")
  .replace(/export\s*\{[^}]*\};?\s*$/, "")
  .replace(/import\.meta\.url/g, JSON.stringify("file://" + RUTA));
codigo += "\n;globalThis.__katex = rn();";
const contexto = { console };
vm.createContext(contexto);
vm.runInContext(codigo, contexto);
let katex = contexto.__katex;
if (katex && katex.default) katex = katex.default;
if (!katex || typeof katex.renderToString !== "function") {
  console.error("no se encontró katex.renderToString en el paquete");
  process.exit(1);
}
const entrada = JSON.parse(fs.readFileSync(0, "utf8"));
const macros = {};
const salida = entrada.map(({ tex, display }) =>
  katex.renderToString(tex, { displayMode: !!display, throwOnError: true, macros, output: "htmlAndMathml" }));
process.stdout.write(JSON.stringify(salida));
