"""Busca palabras en todas las páginas del zoo y dice en qué sección están.

    python3 zoo/busca.py vecinos misma altura
    python3 zoo/busca.py --en "equal height"
    python3 zoo/busca.py --json Terras           una línea JSON por resultado, para programas

No distingue mayúsculas ni acentos. Primero salen las secciones que tienen todas las palabras, y
antes las que las llevan en el título.
"""

import argparse
import json
import re
import sys
import unicodedata

sys.dont_write_bytecode = True

from nucleo import AQUI, ancla

CARPETAS = {False: ("fichas", "salas", "pabellones", "recorridos"), True: ("en",)}
SUELTAS = {False: ("README.md", "GLOSARIO.md", "PARA_IA.md"), True: ()}


def plano(texto):
    return "".join(ch for ch in unicodedata.normalize("NFD", texto.lower()) if not unicodedata.combining(ch))


def limpio(texto):
    """Quita las marcas de Markdown y deja lo que se lee."""
    texto = re.sub(r"<!--.*?-->|```\w*", " ", texto, flags=re.S)
    texto = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", texto)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>|\*\*|(?<!\w)\*|\*(?!\w)|(?m:^[>#-]+ )", " ", texto)).strip()


def secciones(en):
    """(página, título de la página, título de la sección, texto) de cada sección."""
    rutas = [AQUI / f for f in SUELTAS[en]] + [f for c in CARPETAS[en] for f in sorted((AQUI / c).rglob("*.md"))]
    for f in rutas:
        trozos = re.split(r"(?m)^(#+ .+)$", re.sub(r"(?s)```(?:mermaid).*?```", "", f.read_text(encoding="utf-8")))
        titulo = trozos[1].lstrip("# ") if len(trozos) > 1 else f.stem
        for cabeza, cuerpo in zip(trozos[1::2], trozos[2::2]):
            if not cuerpo.strip():
                continue
            yield f.relative_to(AQUI.parent), titulo, cabeza.lstrip("# "), limpio(cuerpo)


def busca(palabras, en=False, cuantos=10):
    claves = [plano(p) for p in palabras]
    # una palabra corta debe estar entera: «T» no vale por cualquier t
    patrones = [re.compile(rf"(?<!\w){re.escape(c)}" + (r"(?!\w)" if len(c) < 4 else "")) for c in claves]
    r = []
    for ruta, pagina, seccion, cuerpo in secciones(en):
        en_pagina, en_seccion, en_cuerpo = plano(limpio(pagina)), plano(limpio(seccion)), plano(cuerpo)
        puntos = tiene = 0
        for p in patrones:
            veces = len(p.findall(en_cuerpo))
            suyo = 8 * bool(p.search(en_seccion)) + 4 * bool(p.search(en_pagina)) + min(veces, 3)
            tiene += suyo > 0
            puntos += suyo
        if tiene:
            donde = next((m.start() for p in patrones if (m := p.search(en_cuerpo))), 0)
            desde = max(0, donde - 60)
            trozo = cuerpo[desde:desde + 170] if len(en_cuerpo) == len(cuerpo) else cuerpo[:170]
            r.append((tiene, puntos, dict(ruta=f"{ruta}#{ancla(seccion)}", pagina=limpio(pagina), seccion=limpio(seccion), texto=("…" if desde else "") + trozo.strip() + "…")))
    r.sort(key=lambda x: (-x[0], -x[1], x[2]["ruta"]))
    completas = [x for x in r if x[0] == len(patrones)]
    return [x[2] for x in (completas or r)[:cuantos]], len(completas), len(r)


def main():
    p = argparse.ArgumentParser(description="Busca palabras en las páginas del zoo.")
    p.add_argument("palabras", nargs="+")
    p.add_argument("--en", action="store_true", help="search the English pages")
    p.add_argument("--json", action="store_true", help="un resultado por línea, en JSON")
    p.add_argument("--cuantos", type=int, default=10)
    o = p.parse_args()
    palabras = " ".join(o.palabras).split()
    hallados, completas, todas = busca(palabras, o.en, o.cuantos)
    if o.json:
        print("\n".join(json.dumps(h, ensure_ascii=False) for h in hallados))
    elif not hallados:
        print("Nothing found. Try the glossary: zoo/en/GLOSSARY.md" if o.en else "No hay nada. Prueba con el glosario: zoo/GLOSARIO.md")
    else:
        for h in hallados:
            print(f"{h['pagina']} › {h['seccion']}" if h["seccion"] != h["pagina"] else h["pagina"])
            print(f"  {h['ruta']}\n  {h['texto']}\n")
        if completas:
            print(f"{len(hallados)} of {completas} sections with every word." if o.en else f"{len(hallados)} de {completas} secciones con todas las palabras.")
        else:
            print(f"No section has every word. These have some ({todas} in all)." if o.en else f"Ninguna sección tiene todas las palabras. Estas tienen alguna ({todas} en total).")
    raise SystemExit(0 if hallados else 1)


if __name__ == "__main__":
    main()
