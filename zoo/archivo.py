"""El archivo: las 3342 afirmaciones del registro del laboratorio, una por línea, y cómo buscar en ellas.

    python3 zoo/archivo.py fantasma negativo           las que tienen todas esas palabras
    python3 zoo/archivo.py --estado refutado           las que resultaron falsas
    python3 zoo/archivo.py --animal raton plazo        las de un animal
    python3 zoo/archivo.py --id 115                    una por su número
    python3 zoo/archivo.py --json --rama gao densidad  una línea JSON por resultado, para programas

Los datos están en archivo.jsonl. Son una copia de la base pública del laboratorio, sin sus notas
técnicas. Los textos van tal como se escribieron: sin acentos muchas veces, y «el usuario» es Omar.

    python3 zoo/archivo.py --reconstruir RUTA/afirmaciones.db     vuelve a sacar la copia de la base
"""

import argparse
import json
import sqlite3
import sys
from collections import Counter
from functools import cache
from pathlib import Path

sys.dont_write_bytecode = True

from busca import plano
from nucleo import AQUI, exige

DATOS = AQUI / "archivo.jsonl"
ESTADOS = {"demostrado": ("✅", "demostrada", "proved"), "medido": ("📏", "medida", "measured"),
           "conjeturado": ("🚪", "conjeturada", "conjectured"), "refutado": ("❌", "refutada", "refuted")}
ALCANCES = {"todo_n": ("para todo número", "for every number"), "clase_residual": ("para una clase de restos", "for one class of remainders"),
            "casi_todo_n": ("para casi todos", "for almost all"), "promedio": ("en promedio", "on average"),
            "ciclos": ("sobre ciclos", "about cycles"), "verificado_hasta": ("en un rango finito", "in a finite range")}
RAMAS = ("fundamentos", "fusion", "cadena", "transferencia", "gao", "descenso", "fuga", "perdices", "otras")


def de_la_base(ruta, animales):
    """Las filas de archivo.jsonl, leídas de afirmaciones.db. El animal es el más cercano subiendo por el mapa."""
    db = sqlite3.connect(f"file:{Path(ruta).resolve()}?mode=ro&immutable=1", uri=True)
    piezas = {i: (titulo, rama, padre) for i, titulo, rama, padre in db.execute("SELECT id, titulo, rama, padre FROM mapa_piezas")}
    suya = dict(db.execute("SELECT afirmacion_id, pieza FROM mapa_afirmaciones"))

    def animal(p):
        while p and p not in animales:
            p = piezas[p][2]
        return p

    filas = []
    for i, clave, texto, alcance, estado, archivo in db.execute("SELECT id, clave, enunciado, cuantificador, estado, fichero FROM ataque_catalogo ORDER BY id"):
        p = suya.get(i)
        titulo, rama = piezas[p][:2] if p else (None, None)
        filas.append({c: v for c, v in (("id", i), ("clave", clave), ("estado", estado), ("alcance", alcance), ("rama", rama), ("animal", animal(p)),
                                        ("pieza", titulo), ("texto", " ".join(texto.split())), ("archivo", archivo)) if v is not None})
    db.close()
    return filas


@cache
def lee():
    return tuple(json.loads(x) for x in DATOS.read_text(encoding="utf-8").splitlines())


def cuentas():
    """{rama: Counter de estados}. La rama None reúne las que entraron cuando el mapa ya estaba hecho."""
    r = {k: Counter() for k in (*RAMAS, None)}
    for f in lee():
        r[f.get("rama")][f["estado"]] += 1
    return r


def filtra(palabras=(), **pedido):
    """Las filas que cumplen todo lo pedido. Las palabras se buscan sin mayúsculas ni acentos."""
    claves = [plano(p) for p in palabras]
    r = []
    for f in lee():
        if any(v is not None and f.get(c) != v for c, v in pedido.items()):
            continue
        todo = plano(" ".join(str(f.get(c, "")) for c in ("texto", "pieza", "clave", "archivo")))
        if all(k in todo for k in claves):
            r.append(f)
    return r


def escrita(f, base, en=False):
    """Una afirmación en unas pocas líneas."""
    dibujo, es, ing = ESTADOS[f["estado"]]
    r = [f"{dibujo} {f['id']} · {ing if en else es} {ALCANCES[f['alcance']][en]}" + (f" · {f['pieza']}" if "pieza" in f else ""), f"  {f['texto']}"]
    if "archivo" in f and not f["archivo"].startswith(".."):
        r.append(f"  {base}{f['archivo']}")
    return r


def main():
    censo = json.loads((AQUI / "censo.json").read_text(encoding="utf-8"))
    ids = [a["id"] for a in json.loads((AQUI / "animales.json").read_text(encoding="utf-8"))["animales"]]
    p = argparse.ArgumentParser(description="Busca en las 3342 afirmaciones del laboratorio.")
    p.add_argument("palabras", nargs="*")
    p.add_argument("--estado", choices=ESTADOS)
    p.add_argument("--alcance", choices=ALCANCES)
    p.add_argument("--rama", choices=RAMAS)
    p.add_argument("--animal", choices=ids, metavar="ID")
    p.add_argument("--id", type=int)
    p.add_argument("--cuantos", type=int, default=10)
    p.add_argument("--json", action="store_true", help="un resultado por línea, en JSON")
    p.add_argument("--en", action="store_true", help="labels in English (the records themselves are in Spanish)")
    p.add_argument("--reconstruir", metavar="BASE", help="ruta de afirmaciones.db en un clon del laboratorio")
    o = p.parse_args()
    if o.reconstruir:
        filas = de_la_base(o.reconstruir, set(ids))
        exige(len(filas) > 0, "la base no tiene afirmaciones")
        DATOS.write_text("".join(json.dumps(f, ensure_ascii=False) + "\n" for f in filas), encoding="utf-8")
        print(f"{len(filas)} afirmaciones escritas.")
        return
    hallados = filtra(" ".join(o.palabras).split(), estado=o.estado, alcance=o.alcance, rama=o.rama, animal=o.animal, id=o.id)
    if o.json:
        print("\n".join(json.dumps(f, ensure_ascii=False) for f in hallados[:o.cuantos]))
    else:
        base = f"{censo['repositorio']}/blob/{censo['commit'][:7]}/"
        for f in hallados[:o.cuantos]:
            print("\n".join(escrita(f, base, o.en)) + "\n")
        vistas = min(o.cuantos, len(hallados))
        if not hallados:
            print("Nothing found. The records are in Spanish: try a Spanish word." if o.en else "No hay ninguna. Prueba con menos palabras.")
        else:
            print(f"{vistas} of {len(hallados)} claims." if o.en else f"{vistas} de {len(hallados)} afirmaciones.")
    raise SystemExit(0 if hallados else 1)


if __name__ == "__main__":
    main()
