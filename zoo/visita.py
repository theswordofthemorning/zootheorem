"""La visita interactiva: todo el zoo en un solo archivo HTML que se abre sin instalar nada y sin internet.

El molde está en textos/visita.html. Aquí se le meten las páginas ya generadas, los dibujos, la lista de
los 6800 padres y el archivo de afirmaciones. La usa generar.py.
"""

import json
import re

from archivo import ALCANCES, ESTADOS, lee
from nucleo import AQUI, M, REPO, exige, padres

HUECO = "/*DATOS*/"


def quince():
    """Las familias que se cerraron en la fase 3."""
    lista = (REPO / "zenodo/raton/verificacion/lista_abiertas_lean_eval.txt").read_text()
    antes = {int(x) for x in re.findall(r"\d+", lista[lista.index("["):lista.index("]")])}
    exige(len(antes - padres()) == 15 and len(padres()) == 6800, "visita: las listas de familias")
    return sorted(antes - padres())


def afirmaciones():
    """El archivo en columnas, con las piezas numeradas para no repetir sus títulos."""
    piezas, filas = {}, []
    for f in lee():
        p = piezas.setdefault(f.get("pieza", ""), len(piezas))
        filas.append([f["id"], list(ESTADOS).index(f["estado"]), list(ALCANCES).index(f["alcance"]), p, f["texto"], f.get("archivo", "")])
    return {"estados": list(ESTADOS.values()), "alcances": list(ALCANCES.values()), "piezas": list(piezas), "filas": filas}


def pagina(paginas, gemelas, censo):
    """El HTML completo. `gemelas` lleva de cada página española a la inglesa."""
    orden = sorted(padres())
    datos = {
        "paginas": {r: re.sub(r"\A<!--.*?-->\n+", "", t) for r, t in paginas.items() if r.endswith(".md")},
        "dibujos": {r: t for r, t in paginas.items() if r.endswith(".svg")},
        "gemelas": gemelas,
        "modulo": M, "quince": quince(),
        "padres": [b - a for a, b in zip([0, *orden], orden)],
        "archivo": afirmaciones(),
        "repo": "https://github.com/theswordofthemorning/zootheorem/blob/main/",
        "lab": f"{censo['repositorio']}/blob/{censo['commit'][:7]}/",
    }
    molde = (AQUI / "textos" / "visita.html").read_text(encoding="utf-8")
    exige(molde.count(HUECO) == 1, "visita: el molde necesita un hueco para los datos")
    return molde.replace(HUECO, json.dumps(datos, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace("<!--", "<\\!--"))
