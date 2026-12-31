"""Revisa el zoo entero. Termina con error si algo falta o no cuadra.

    python3 zoo/comprobar.py
    python3 zoo/comprobar.py --laboratorio RUTA    además, contra un clon del laboratorio

Mira que estén todos los animales del censo, que los pabellones y el archivo estén completos, que los ejemplos
se cumplan, que el inglés diga los mismos números que el español, que las páginas correspondan a los
datos y que los enlaces lleven a algún sitio. Con el clon mira además que existan los archivos citados,
que los enunciados de Lean sean literales, que las fases sigan el mapa del laboratorio y que el archivo
salga igual de su base de datos.
"""

import argparse
import hashlib
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True

import archivo
import busca
import ingles
import numero
from compila import ARCHIVOS
from ejemplos import EJEMPLOS
from generar import AQUI, SELLOS, cargar, construir
from nucleo import ancla
from alas import OTRAS_MARCAS, VERBOS
from pabellones import BLOQUES, MESES, cargar_pabellones
from vitrinas import VITRINAS

OBLIGA = {"refutado": {"refutado"}, "conjeturado": {"condicional", "abierto"}}


def revisar_censo(animales, censo, salas):
    males, ids = [], [a["id"] for a in animales]
    esperados = set(censo["animales"]) | set(censo["fuera_del_inventario"])
    if len(ids) != len(set(ids)):
        males.append("hay animales repetidos")
    males += [f"falta la ficha de {i}" for i in sorted(esperados - set(ids))]
    males += [f"{i} no está en el censo" for i in sorted(set(ids) - esperados)]
    males += [f"falta el ejemplo de {i}" for i in sorted(set(ids) ^ set(EJEMPLOS))]
    por_id = {a["id"]: a for a in animales}
    for a in animales:
        c = censo["animales"].get(a["id"])
        if c and c["nombre"] != a["nombre"]:
            males.append(f"{a['id']}: el censo lo llama {c['nombre']}")
        if a["sala"] not in {s["id"] for s in salas}:
            males.append(f"{a['id']}: sala desconocida")
        tipos = {t for t, _ in a["sellos"]}
        if not tipos or tipos - set(SELLOS):
            males.append(f"{a['id']}: sellos vacíos o desconocidos")
        for estado, valen in OBLIGA.items():
            if c and estado in c["afirmaciones"] and not tipos & valen:
                males.append(f"{a['id']}: el registro tiene algo {estado} y la ficha no lo dice")
        males += [f"{a['id']}: vecina desconocida {v}" for v in a["vecinas"] if v not in por_id or v == a["id"]]
        males += [f"{a['id']}: falta {campo}" for campo in ("lema", "en", "dice", "exacto", "arbol", "limite") if not a.get(campo)]
    for nombre, destinos in censo["otros_nombres"].items():
        for d in destinos:
            if nombre not in str(por_id.get(d)):
                males.append(f"{d}: no menciona el nombre {nombre}")
    return males


def revisar_recorridos(animales):
    ids, males = {a["id"] for a in animales}, []
    for r in json.loads((AQUI / "recorridos.json").read_text(encoding="utf-8"))["recorridos"]:
        paradas = [p["animal"] for e in r["etapas"] for p in e["paradas"]]
        males += [f"recorrido {r['id']}: no conozco a {i}" for i in paradas if i not in ids]
        if len(paradas) != len(set(paradas)):
            males.append(f"recorrido {r['id']}: hay una parada repetida")
        if f"recorridos/{r['id']}.md) | " not in (AQUI / "README.md").read_text(encoding="utf-8"):
            males.append(f"recorrido {r['id']}: no está en el índice")
        elif not re.search(rf"recorridos/{r['id']}\.md\) \|[^|]*\| {len(paradas)} \|", (AQUI / "README.md").read_text(encoding="utf-8")):
            males.append(f"recorrido {r['id']}: tiene {len(paradas)} paradas y el índice dice otra cosa")
    return males


def revisar_pabellones(d, animales):
    """Que no falte ningún trabajo de la portada, ninguna secuencia ni ningún ejemplo."""
    ids, males = {a["id"] for a in animales}, []
    portada = (AQUI.parent / "README.md").read_text(encoding="utf-8")
    publicados = set(re.findall(r"\| \[10\.5281/zenodo\.(\d+)\]", portada))
    males += [f"biblioteca: falta o sobra el DOI {x}" for x in sorted(publicados ^ {a["id"] for a in d["articulos"]})]
    males += [f"biblioteca: el título o la fecha de {a['id']} no es el de la portada" for a in d["articulos"] if f"| {a['fecha']} | {a['titulo']} | [10.5281/zenodo.{a['id']}]" not in portada]
    enlazadas = set(re.findall(r"https://oeis\.org/(A\d+)", portada))
    males += [f"secuencias: falta o sobra {x}" for x in sorted(enlazadas ^ {s["id"] for s in d["secuencias"]})]
    for grupo, cuantos in (("muros", 8), ("pisos", 3), ("ideas", 60)):
        if len({e["id"] for e in d[grupo]}) != cuantos or len(d[grupo]) != cuantos:
            males.append(f"{grupo}: debían ser {cuantos}")
    pedidas = {a["vitrina"] for g in ("articulos", "correcciones", "abiertas") for a in d[g] if a.get("vitrina")} | {c["id"] for c in d["constantes"]} | {s["id"].lower() for s in d["secuencias"]} | {e["id"] for g in ("muros", "pisos", "herramientas") for e in d[g]} | {e["vitrina"] for e in d["senderos"] if e["vitrina"]}
    males += [f"vitrinas: falta o sobra el ejemplo {x}" for x in sorted(pedidas ^ set(VITRINAS))]
    if [m["mes"] for m in d["historia"]] != list(MESES):
        males.append("calendario: los meses no están completos o en orden")
    claves = sorted(e["clave"] for m in d["historia"] for e in m["entradas"] if e["clave"])
    if claves != [f"M{i:02}" for i in range(1, 29)]:
        males.append("calendario: no están los 28 episodios del registro, una vez cada uno")
    if [i["id"] for i in d["ideas"]] != [f"O{i:02}" for i in range(1, 61)] or not {b for b, _ in BLOQUES} <= {i["id"] for i in d["ideas"]}:
        males.append("ideas: el orden no es O01 a O60")
    entradas = [e for g in ("articulos", "secuencias", "muros", "pisos", "ideas") for e in d[g]] + [e for m in d["historia"] for e in m["entradas"]]
    for e in entradas:
        nombre = e.get("id") or e["titulo"]
        males += [f"{nombre}: no conozco a {a}" for a in e["animales"] if a not in ids]
        males += [f"{nombre}: sello desconocido {t}" for t, _ in e.get("sellos", []) + e.get("resultados", []) if t not in SELLOS]
        if "fecha" not in e and not (e.get("limite") and e.get("en")):
            males.append(f"{nombre}: falta el límite o la frase en inglés")
        if e.get("archivo") and not (AQUI.parent / e["archivo"]).exists():
            males.append(f"{nombre}: no existe {e['archivo']}")
    males += [f"{e['id']}: falta el límite" for g in ("articulos", "ideas") for e in d[g] if not e.get("limite")]
    males += [f"{a['id']}: ni ejemplo, ni animal, ni pabellón" for a in d["articulos"] if not (a.get("vitrina") or a["animales"] or a.get("pabellon"))]
    return males


CUANTAS = {"fases": 5, "rutas": 51, "teoremas": 24, "temas": 9, "visitantes": 46, "constantes": 12, "metodo": 7, "correcciones": 12, "abiertas": 14,
           "herramientas": 7, "programas": 17, "senderos": 10, "ramas": 9, "tipos": 7, "tropiezos": 75}
NECESARIOS = {"rutas": ("aporta", "limite", "respaldo", "fuentes"), "teoremas": ("dice", "limite", "enunciado", "archivo"), "visitantes": ("quien", "obra", "aporta", "aqui"),
              "constantes": ("valor", "mide", "aviso", "sellos"), "correcciones": ("creia", "falso", "leccion"), "abiertas": ("pregunta", "precisa", "sabe", "doi"),
              "herramientas": ("sirve", "modo", "limite", "sellos", "fuentes"), "programas": ("archivo", "hace"), "ramas": ("resumen", "limite"), "tropiezos": ("texto",),
              "senderos": ("cuando", "pregunta", "cuenta", "final", "limite", "sellos", "fuentes")}


def revisar_alas(d, animales):
    """Fases, Lean, visitantes, constantes, método, herramientas, senderos y puertas abiertas."""
    males, ids, articulos = [], {a["id"] for a in animales}, {a["id"] for a in d["articulos"]}
    for grupo, n in CUANTAS.items():
        if len(d[grupo]) != n or len({e["id"] for e in d[grupo]}) != n:
            males.append(f"{grupo}: debían ser {n}")
        if grupo not in ("visitantes", "programas", "tropiezos") and len({ancla(e["titulo"]) for e in d[grupo]}) != len(d[grupo]):
            males.append(f"{grupo}: hay dos títulos iguales")
        for e in d[grupo]:
            males += [f"{grupo} {e['id']}: falta {c}" for c in NECESARIOS.get(grupo, ()) if not e.get(c)]
            males += [f"{grupo} {e['id']}: no conozco a {a}" for a in e.get("animales", []) if a not in ids]
            males += [f"{grupo} {e['id']}: no conozco el trabajo {x}" for x in e.get("papers", []) + ([e["doi"]] if "doi" in e else []) if x not in articulos]
            males += [f"{grupo} {e['id']}: sello desconocido {t}" for t, _ in e.get("sellos", []) + e.get("respaldo", []) if t not in SELLOS and t not in OTRAS_MARCAS]
    fase = {r["id"]: r["fase"] for r in d["rutas"]}
    for r in d["rutas"]:
        males += [f"rutas {r['id']}: enlace raro desde {x}" for x, tipo in r["de"] if x not in fase or fase[x] > r["fase"] or x == r["id"] or tipo not in VERBOS]
    males += [f"visitantes {v['id']}: tema desconocido" for v in d["visitantes"] if v["tema"] not in {t["id"] for t in d["temas"]}]
    return males


PRIVADO = re.compile(r"[\w.+-]+@[\w-]+\.\w+|/home/|/tmp/|\b192\.168\.")


def revisar_archivo(d):
    """Las 3342 afirmaciones, enteras y sin datos privados, y las 87 correcciones contadas una vez."""
    filas, males = archivo.lee(), []
    ids = [f["id"] for f in filas]
    if len(filas) != 3342 or ids != sorted(set(ids)):
        males.append("archivo: debían ser 3342 afirmaciones, sin repetir y en orden")
    if {f.get("rama") for f in filas} - {None} != {r["id"] for r in d["ramas"]}:
        males.append("archivo: las ramas no son las de alas.json")
    males += [f"archivo {f['id']}: estado, alcance o texto raro" for f in filas if f["estado"] not in archivo.ESTADOS or f["alcance"] not in archivo.ALCANCES or not f["texto"].strip()]
    males += [f"archivo {f['id']}: lleva un dato privado" for f in filas if PRIVADO.search(json.dumps(f, ensure_ascii=False))]
    contadas = Counter([t["num"] for t in d["tropiezos"]] + [c["num"] for c in d["correcciones"]])
    males += [f"correcciones: la {n} debe salir una vez" for n in range(1, 88) if contadas[n] != 1]
    if set(contadas) - set(range(1, 88)) or {t["tipo"] for t in d["tropiezos"]} != {t["id"] for t in d["tipos"]}:
        males.append("correcciones: hay un número o un grupo que no existe")
    for orden in re.findall(r"(?m)^python3 zoo/archivo\.py (.+)$", (AQUI / "pabellones" / "archivo.md").read_text(encoding="utf-8")):
        r = subprocess.run([sys.executable, "-B", str(AQUI / "archivo.py"), *orden.split()], capture_output=True, text=True)
        if r.returncode or not r.stdout.strip() or r.stdout.startswith("0 "):
            males.append(f"archivo.py {orden}: no encuentra nada")
    return males


def revisar_base(censo, animales, ruta):
    """Si el clon tiene la base de datos de esa versión, el archivo debe salir igual de ella."""
    puntero = lee_del_laboratorio(ruta, censo["commit"], "afirmaciones.db")
    base, suma = ruta / "afirmaciones.db", re.search(r"sha256:(\w+)", puntero).group(1)
    if not base.exists() or base.stat().st_size < 10 ** 6:
        return [], "no está en el clon, así que el archivo no se ha comparado"
    with base.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != suma:
            return [], "es de otra versión, así que el archivo no se ha comparado"
    return ([] if tuple(archivo.de_la_base(base, {a["id"] for a in animales})) == archivo.lee() else ["archivo.jsonl no es el registro de esa versión"]), "da el mismo archivo"


def revisar_herramientas():
    """numero.py dice lo mismo en los dos idiomas y busca.py encuentra algo en ambos."""
    males = []
    for n in (1, 2, 3, 14, 27, 993, 39423, 136696700, 2 ** 61 - 1):
        es, en = "\n".join(numero.ficha(n)), "\n".join(numero.ficha(n, True))
        limpios = [re.sub(r"zoo/\S+", "", t) for t in (es, en)]
        if ingles.cifras(limpios[0]) != ingles.cifras(limpios[1]) or ingles.ESPANOL.search(limpios[1]):
            males.append(f"numero.py {n}: el inglés no dice lo mismo que el español")
        males += [f"numero.py {n}: no existe {ruta}" for ruta in re.findall(r"zoo/\S+", es + en) if not (AQUI.parent / ruta).exists()]
    if "No concluyente" not in numero.ficha(27, tope=50)[0]:
        males.append("numero.py: agotar el tope debe ser no concluyente")
    for palabras, en in ((["terras"], False), (["terras"], True), (["igualdad", "identitaria"], False), (["identity", "equality"], True)):
        if not busca.busca(palabras, en)[0]:
            males.append(f"busca.py: no encuentra {palabras}")
    return males


def revisar_ingles(salas, animales, d):
    """Que la traducción esté completa y no cambie números, código ni enlaces."""
    lista = json.loads((AQUI / "recorridos.json").read_text(encoding="utf-8"))["recorridos"]
    males, cuantos = ingles.revisar(salas, animales, d, lista)
    males += [f"ejemplos en inglés: falta o sobra {x}" for x in sorted(set(ingles.lee("ejemplos")) ^ (set(EJEMPLOS) | set(VITRINAS)))]
    claves = lambda t: re.findall(r"(?m)^\| `([^|]+)` \|", t)
    guias = [(AQUI / "PARA_IA.md").read_text(encoding="utf-8"), (ingles.TEXTOS / "para_ia.md").read_text(encoding="utf-8")]
    if claves(guias[0]) != claves(guias[1]) or len(re.findall(r"(?m)^\|", guias[0])) != len(re.findall(r"(?m)^\|", guias[1])):
        males.append("PARA_IA.md y textos/en/para_ia.md no tienen las mismas filas")
    paradas = [re.findall(r"recorridos/[\w-]+\.md\) \|[^|]*\| \d+ \|", (c / "entrada.md").read_text(encoding="utf-8")) for c in (AQUI / "textos", ingles.TEXTOS)]
    if [re.sub(r"\|[^|]*\|", "|", x) for x in paradas[0]] != [re.sub(r"\|[^|]*\|", "|", x) for x in paradas[1]]:
        males.append("los recorridos del índice inglés no son los del español")
    return males, cuantos


def revisar_portada(animales):
    """Todo DOI de una ficha debe estar en la lista de trabajos de la portada."""
    portada = (AQUI.parent / "README.md").read_text(encoding="utf-8")
    return [f"{a['id']}: el DOI {d} no está en la portada" for a in animales for d in a.get("doi", []) if d not in portada]


def revisar_paginas(paginas):
    males = []
    for ruta, texto in paginas.items():
        f = AQUI / ruta
        if not f.exists():
            males.append(f"falta la página {ruta}")
        elif f.read_text(encoding="utf-8") != texto:
            males.append(f"{ruta} no corresponde a los datos: ejecuta generar.py")
    for carpeta in ("fichas", "salas", "pabellones", "recorridos", "dibujos", "en"):
        males += [f"sobra {f.relative_to(AQUI)}" for f in sorted((AQUI / carpeta).rglob("*")) if f.is_file() and str(f.relative_to(AQUI)) not in paginas]
    return males


def revisar_enlaces():
    males, cuantos = [], 0
    for f in [AQUI.parent / "README.md", *sorted(AQUI.rglob("*.md"))]:
        if AQUI / "textos" in f.parents:
            continue
        for destino in re.findall(r"\]\(([^)\s]+)\)", f.read_text(encoding="utf-8")):
            if destino.startswith("http"):
                continue
            cuantos += 1
            ruta, _, seccion = destino.partition("#")
            otro = (f.parent / ruta).resolve() if ruta else f
            if not otro.exists():
                males.append(f"{f.relative_to(AQUI.parent)}: enlace roto a {destino}")
            elif seccion and seccion not in [ancla(t) for t in re.findall(r"(?m)^#+ (.+)$", otro.read_text(encoding="utf-8"))]:
                males.append(f"{f.relative_to(AQUI.parent)}: no existe la sección {destino}")
    return males, cuantos


def lee_del_laboratorio(ruta, commit, archivo):
    return subprocess.run(["git", "--no-optional-locks", "-C", str(ruta), "show", f"{commit}:{archivo}"], capture_output=True, text=True, check=True).stdout


def revisar_enunciados(censo, d, ruta):
    """El texto de Lean es literal y las fases 1 a 4 siguen el mapa de aportaciones."""
    males, junto = [], lambda t: " ".join(t.split())
    for t in d["teoremas"]:
        archivo = junto(lee_del_laboratorio(ruta, censo["commit"], t["archivo"]))
        for trozo, nombre in zip(t["enunciado"].split("\n\n"), t["nombres"], strict=True):
            if junto(trozo) + " :=" not in archivo or not re.match(rf"(theorem|lemma) {re.escape(nombre)}\b", trozo):
                males.append(f"teoremas {t['id']}: el enunciado de {nombre} no es el del archivo")
    mapa = lee_del_laboratorio(ruta, censo["commit"], "MapaDeAportacionesEInvestigaciones.md").split("## Enlaces")[1]
    suyas = {(x, y, tipo.lower()) for x, y, tipo in re.findall(r"(?m)^\| (\w+) \| (\w+) \| (Abre|Retoma|Usa|Lectura) \|", mapa)}
    nuestras = {(x, r["id"], tipo) for r in d["rutas"] if r["fase"] < 5 for x, tipo in r["de"]}
    return males + [f"fases: la flecha {e} no coincide con el mapa del laboratorio" for e in sorted(suyas ^ nuestras)]


def revisar_laboratorio(censo, animales, d, ruta):
    orden = ["git", "--no-optional-locks", "-C", str(ruta), "ls-tree", "-r", "--name-only", censo["commit"]]
    salida = subprocess.run(orden, capture_output=True, text=True)
    if salida.returncode:
        return [f"no puedo leer el commit del laboratorio: {salida.stderr.strip()}"], 0
    hay = set(salida.stdout.splitlines())
    citadas = {f for c in censo["animales"].values() for f in c["fuentes"]} | set(censo["archivos"].values())
    citadas |= {f for a in animales for f in a.get("fuentes", [])} | {"papers/navidad_20261225/ideas.tsv"}
    citadas |= {f for e in d["ideas"] + [e for m in d["historia"] for e in m["entradas"]] for f in e.get("fuentes", [])}
    citadas |= {f for g in ("rutas", "metodo", "herramientas", "senderos") for e in d[g] for f in e["fuentes"]} | {t["archivo"] for t in d["teoremas"]} | set(ARCHIVOS) | {p["archivo"] for p in d["programas"]}
    citadas |= {f["archivo"] for f in archivo.lee() if f.get("archivo") and not f["archivo"].startswith("..")}
    males = [f"el laboratorio no tiene {f}" for f in sorted(citadas - hay)]
    if sum(f.endswith(".lean") for f in hay) != d["archivos_lean"]:
        males.append("lean: el número de archivos del laboratorio no es el que dice la página")
    return males or revisar_enunciados(censo, d, ruta), len(citadas)


def main():
    p = argparse.ArgumentParser(description="Revisa el zoo entero.")
    p.add_argument("--laboratorio", type=Path, help="clon local del laboratorio público")
    o = p.parse_args()
    salas, animales, censo = cargar()
    d = cargar_pabellones()
    males = revisar_censo(animales, censo, salas) + revisar_recorridos(animales) + revisar_portada(animales) + revisar_pabellones(d, animales) + revisar_alas(d, animales)
    distintos, traducidos = revisar_ingles(salas, animales, d)
    males += distintos
    if males:
        print("\n".join("✗ " + m for m in males))
        raise SystemExit(1)
    paginas = construir()
    males += revisar_paginas(paginas)
    rotos, enlaces = revisar_enlaces()
    males += rotos + revisar_herramientas() + revisar_archivo(d)
    citadas, base = 0, ""
    if o.laboratorio:
        faltan, citadas = revisar_laboratorio(censo, animales, d, o.laboratorio)
        distinta, base = revisar_base(censo, animales, o.laboratorio)
        males += faltan + distinta
    if males:
        print("\n".join("✗ " + m for m in males))
        raise SystemExit(1)
    print(f"✓ {len(animales)} animales: {len(censo['animales'])} del inventario y {len(censo['fuera_del_inventario'])} más")
    print(f"✓ {len(d['articulos'])} publicaciones, {len(d['secuencias'])} secuencias, {len(d['muros'])} muros, {len(d['pisos'])} pisos y {len(d['ideas'])} ideas en los pabellones")
    print(f"✓ {len(d['rutas'])} paradas en 5 fases, {len(d['teoremas'])} resultados en Lean, {len(d['visitantes'])} visitantes, {len(d['constantes'])} constantes, {len(d['correcciones'])} errores y {len(d['abiertas'])} preguntas abiertas")
    print(f"✓ {len(d['herramientas'])} herramientas, {len(d['senderos'])} senderos, {len(archivo.lee())} afirmaciones en el archivo y {len(d['tropiezos']) + len(d['correcciones'])} correcciones")
    print(f"✓ {len(EJEMPLOS) + len(VITRINAS)} ejemplos calculados: {len(EJEMPLOS)} de animales y {len(VITRINAS)} de los pabellones")
    print(f"✓ {traducidos} textos en inglés con los mismos números, código y enlaces que en español")
    print(f"✓ {len(paginas)} páginas al día, {enlaces} enlaces internos")
    if o.laboratorio:
        print(f"✓ {citadas} archivos citados existen en el laboratorio, versión {censo['commit'][:7]}")
        print(f"✓ {sum(len(t['nombres']) for t in d['teoremas'])} enunciados de Lean, iguales a los de sus archivos, y las flechas de las fases, iguales a las del mapa")
        print(f"· La base de afirmaciones del laboratorio {base}")


if __name__ == "__main__":
    main()
