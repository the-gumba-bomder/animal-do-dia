// Prévia: roda o widget de verdade para cada animal e grava um SVG por animal, com o cenário real.
// uso: todos.mjs widget.js pastaDados pastaFundos saida largura altura escala lista(0,1,2|todos)
import fs from "node:fs";
import * as v from "/home/claude/animal-do-dia/ferramentas/proposta-b/previa/ver.mjs";
const [, , f, dados, fundos, out, w, h, s, lista] = process.argv;
let L = []; for (const n of fs.readdirSync(dados).filter(n => /^\d\d\.json$/.test(n)).sort()) L.push(...JSON.parse(fs.readFileSync(dados + "/" + n)));
const src = fs.readFileSync(f, "utf8");
const a = src.indexOf("const BICHOS = ["), b = src.indexOf("];\n// Silhuetas do PhyloPic");
const H = ["raw.githubusercontent.com", "upload.wikimedia.org", "thumb.wikimedia.org", "inaturalist-open-data.s3.amazonaws.com"];
const find = u => { const m = u.match(/animal-do-dia\/.*?fundos\/(.*)$/); return m ? "f/" + m[1] : null; };
fs.mkdirSync(out, { recursive: true });
const quais = lista === "todos" ? L.map((_, i) => i) : lista.split(",").map(Number);
const all = src.slice(0, a) + "const BICHOS = " + JSON.stringify(L) + src.slice(b + 1);
const rt = v.open(all, H), t0 = Date.parse("2027-01-01T15:00:00Z");
for (const i of quais) {
  const e = v.tree(rt, 0, [+w, +h], +s, t0 + i * 864e5);
  fs.writeFileSync(`${out}/${String(i).padStart(3, "0")}.svg`, v.draw(e[0].tree, [+w, +h], +(process.argv[10] ?? 2.5), find));
}
console.log("ok", quais.length);
