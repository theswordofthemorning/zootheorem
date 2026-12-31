"""El zoo en inglés. Los textos están en textos/en/ y los números salen de los mismos cálculos.

Un ejemplo se calcula una sola vez. ejemplos.json dice cómo se traduce cada trozo de frase, y
todo lo que no es frase pasa tal cual. Si queda una palabra sin traducir, el programa se detiene.
"""

import json
import re
from collections import Counter
from functools import cache
from posixpath import dirname, normpath, relpath

from nucleo import AQUI, exige

TEXTOS = AQUI / "textos" / "en"
ESPANOL = re.compile(r"[¿¡«»]|\b(el|los|las|un|una|que|con|para|por|del|al|pero|cuando|desde|hasta|es|son|se|su|sus|en|ya|muy|todos|todas|cada|este|esta|está|hay|sin|más|como|lo|número|números|pasos)\b")
NEUTRAS = {"mod", "log", "log₂", "no", "bit", "bits", "seqs", "sigmas", "final", "Collatz", "Res"}
MESES = {"ene.": "Jan", "jul.": "Jul", "ago.": "Aug", "sep.": "Sep", "oct.": "Oct", "nov.": "Nov", "dic.": "Dec",
         "Julio": "July", "agosto": "August", "Fase": "Phase", "y": "and"}
CARPETAS = {"fichas": "en/cards", "salas": "en/rooms", "pabellones": "en/pavilions", "recorridos": "en/tours"}
SUELTAS = {"README.md": "en/README.md", "GLOSARIO.md": "en/GLOSSARY.md", "PARA_IA.md": "en/AI_GUIDE.md", "recorridos/completo.md": "en/tours/complete.md",
           "dibujos/mapa.svg": "dibujos/map.svg", "dibujos/muros.svg": "dibujos/walls.svg", "dibujos/pisos.svg": "dibujos/floors.svg",
           "dibujos/arbol.svg": "dibujos/tree.svg", "dibujos/encuentro.svg": "dibujos/meeting.svg", "dibujos/fases.svg": "dibujos/phases.svg"}
GRUPOS = ("articulos", "secuencias", "muros", "pisos", "ideas", "fases", "rutas", "teoremas", "temas", "visitantes", "constantes", "metodo", "correcciones", "abiertas", "herramientas", "programas", "senderos", "ramas", "tipos", "tropiezos")


@cache
def lee(nombre):
    return json.loads((TEXTOS / f"{nombre}.json").read_text(encoding="utf-8"))


class Idioma:
    """_("texto en español") da el rótulo en el idioma de la página."""

    def __init__(self, codigo):
        self.en = codigo == "en"
        self.textos = TEXTOS if self.en else AQUI / "textos"

    def __call__(self, texto, **datos):
        if self.en:
            exige(texto in lee("rotulos"), f"falta el rótulo inglés de «{texto}»")
            texto = lee("rotulos")[texto]
        return texto.format(**datos) if datos else texto

    def fecha(self, texto):
        return re.sub(r"[^\W\d]+\.?", lambda m: MESES[m.group()], texto) if self.en else texto

    def pagina(self, nombre):
        return (self.textos / nombre).read_text(encoding="utf-8").rstrip().split("\n")


# ── los ejemplos ──────────────────────────────────────────────────────────────


def cifras(texto):
    """Los números de un texto, en cualquiera de los dos idiomas."""
    return Counter(re.findall(r"\d+(?:\.\d+)?", decimales(texto)))


def decimales(texto):
    return re.sub(r"(\d) %", r"\1%", re.sub(r"(?<![\d(])(\d+),(?=\d)", r"\1.", texto))


@cache
def _patron(nombre):
    trozos = lee("ejemplos")[nombre]
    for es, en in trozos.items():
        exige(cifras(es) == cifras(en), f"{nombre}: los números de «{es}» no son los de «{en}»")
    def borde(t):
        return (r"(?<!\w)" if t[0].isalpha() else "") + re.escape(t) + (r"(?!\w)" if t[-1].isalpha() else "")
    return re.compile("|".join(borde(t) for t in sorted(trozos, key=len, reverse=True)) or r"(?!)")


def _linea(nombre, linea):
    trozos, tabla = lee("ejemplos")[nombre], ":" not in linea
    r, desde, corrido = "", 0, 0

    def resto(texto):
        """Lo que no se traduce. En una tabla, los huecos entre columnas absorben el cambio de largo."""
        nonlocal corrido
        sobran = [p for p in re.findall(r"(?<![\w^])[^\W\d_]{2,}(?!\w)|(?<= )[yoae](?= )", texto) if p not in NEUTRAS]
        exige(not sobran, f"{nombre}: falta traducir {sobran} en «{linea}»")
        if not tabla:
            return texto
        def hueco(m):
            nonlocal corrido
            if not r and m.start() == 0:
                return m.group()
            ancho = max(2, len(m.group()) - corrido)
            corrido -= len(m.group()) - ancho
            return " " * ancho
        return re.sub(r" {2,}", hueco, texto)

    for m in _patron(nombre).finditer(linea):
        r += resto(linea[desde:m.start()])
        r += trozos[m.group()]
        corrido += len(trozos[m.group()]) - len(m.group())
        desde = m.end()
    return decimales(r + resto(linea[desde:])).rstrip()


def ejemplo(nombre, lineas):
    return [_linea(nombre, x) for x in lineas]


# ── los datos ─────────────────────────────────────────────────────────────────


def _vuelve(e, *parejas):
    """Cambia cada campo por su gemelo inglés: el español pasa a ser el resumen de la otra lengua."""
    return {**e, **{a: e[b] for a, b in parejas if b in e}, **{b: e[a] for a, b in parejas if a in e}}


def _sellos(viejos, nuevos):
    exige(len(viejos) == len(nuevos), f"sellos sin traducir: {viejos}")
    return [[t, x] for (t, _), x in zip(viejos, nuevos)]


def zoologico(salas, animales):
    en, rs, ra = lee("animales"), [], []
    for s in salas:
        n = _vuelve(s, ("nombre", "nombre_en"), ("lema", "lema_en"), ("mapa", "mapa_en"))
        t = en["salas"][s["id"]]
        n["archivo_en"] = t["archivo"]
        if "intro" in s:
            n["intro"] = t["intro"]
        if "patios" in s:
            n["patios"] = [{**p, **t["patios"][p["id"]]} for p in s["patios"]]
        rs.append(n)
    for a in animales:
        exige(a["id"] in en["animales"], f"falta en inglés la ficha de {a['id']}")
        t = en["animales"][a["id"]]
        faltan = [x for x in ("dice", "exacto", "arbol", "sellos", "limite", "historia") if x in a and not t.get(x)]
        exige(not faltan, f"{a['id']}: falta en inglés {faltan}")
        n = {**_vuelve(a, ("nombre", "nombre_en"), ("lema", "en")), **{c: t[c] for c in ("dice", "exacto", "arbol", "limite")}}
        n["sellos"] = _sellos(a["sellos"], t["sellos"])
        if "historia" in a:
            n["historia"] = t["historia"]
        ra.append(n)
    return rs, ra


def _pabellones():
    uno, otro = lee("pabellones"), lee("alas")
    return {**uno, **otro, "pabellones": {**uno["pabellones"], **otro["pabellones"]}}


def pabellones(d):
    en, r = _pabellones(), {}
    r["pabellones"] = [{**_vuelve(p, ("nombre", "nombre_en"), ("lema", "lema_en")), "intro": en["pabellones"][p["id"]]["intro"]} for p in d["pabellones"]]
    for grupo in GRUPOS:
        exige(set(en[grupo]) == {e["id"] for e in d[grupo]}, f"{grupo}: no hay las mismas entradas en los dos idiomas")
        r[grupo] = []
        for e in d[grupo]:
            t = dict(en[grupo][e["id"]])
            for campo in ("sellos", "resultados", "respaldo"):
                if campo in e:
                    t[campo] = _sellos(e[campo], t[campo])
            if "corto_en" in e:
                t["corto"] = e["corto_en"]
            r[grupo].append({**e, **t})
    r["historia"] = []
    for m in d["historia"]:
        t = en["historia"][m["mes"]]
        exige(len(m["entradas"]) == len(t["entradas"]), f"calendario: entradas de {m['mes']}")
        r["historia"].append({**m, "lema": t["lema"], "entradas": [{**e, **x} for e, x in zip(m["entradas"], t["entradas"])]})
    return {**d, **r}


def recorridos(lista):
    r = []
    for x in lista:
        t = lee("recorridos")[x["id"]]
        exige([len(e["paradas"]) for e in x["etapas"]] == [len(e["paradas"]) for e in t["etapas"]], f"recorrido {x['id']}: las paradas inglesas no son las del español")
        etapas = [{"nombre": f["nombre"], "paradas": [{**p, **q} for p, q in zip(e["paradas"], f["paradas"])]} for e, f in zip(x["etapas"], t["etapas"])]
        r.append({**x, "nombre": t["nombre"], "para": t["para"], "intro": t["intro"], "cierre": t["cierre"], "etapas": etapas})
    return r


# ── las rutas ─────────────────────────────────────────────────────────────────


def rutas(paginas):
    """{ruta española: ruta inglesa} de todas las páginas."""
    nombres = {("salas", i): t["archivo"] for i, t in lee("animales")["salas"].items()}
    por_archivo = {s["archivo"]: nombres["salas", s["id"]] for s in json.loads((AQUI / "animales.json").read_text(encoding="utf-8"))["salas"]}
    por_archivo |= {i: t["archivo"] for i, t in _pabellones()["pabellones"].items()} | {i: t["archivo"] for i, t in lee("recorridos").items()}
    r = dict(SUELTAS)
    for ruta in paginas:
        carpeta, _, nombre = ruta.partition("/")
        if ruta not in r and carpeta in CARPETAS:
            tronco = nombre.removesuffix(".md")
            r[ruta] = f"{CARPETAS[carpeta]}/{tronco if carpeta == 'fichas' else por_archivo[tronco]}.md"
    return r


def muda(texto, ruta, mapa):
    """Lleva a su sitio inglés una página escrita con los enlaces de la española."""
    def cambia(m):
        vuelta, destino = m.groups()
        if destino.startswith(("http", "#")):
            return m.group()
        camino, almohadilla, seccion = destino.partition("#")
        real = normpath(f"{dirname(ruta)}/{camino}" if dirname(ruta) else camino)
        if not vuelta:
            real = mapa.get(real, real)
        return f"{vuelta or ''}]({relpath(real, dirname(mapa[ruta]))}{almohadilla}{seccion})"
    return re.sub(r"(En español)?\]\(([^)\s]+)\)", cambia, texto)


# ── la revisión ───────────────────────────────────────────────────────────────


def _pares(es, en, sitio=""):
    """Recorre a la vez un original y su traducción, y da las parejas de textos."""
    if isinstance(en, dict):
        for k, v in en.items():
            yield from _pares(es[k], v, f"{sitio}.{k}") if k in es else ()
    elif isinstance(en, list):
        for i, (a, b) in enumerate(zip(es, en)):
            yield from _pares(a, b, f"{sitio}[{i}]")
    elif isinstance(en, str):
        yield sitio, es, en


def compara(sitio, es, en):
    """Números, código y enlaces deben ser los mismos en los dos idiomas."""
    males = []
    if cifras(es) != cifras(en):
        a, b = cifras(es), cifras(en)
        males.append(f"{sitio}: números distintos, sobran {list((b - a).elements())} y faltan {list((a - b).elements())}")
    for nombre, patron in (("código", r"`[^`]+`"), ("enlaces", r"\]\(([^)#\s]*)"), ("negritas", r"\*\*")):
        if Counter(re.findall(patron, es)) != Counter(re.findall(patron, en)):
            males.append(f"{sitio}: {nombre} distintos")
    if ESPANOL.search(re.sub(r"`[^`]*`|\]\([^)]*\)", "", en)):
        males.append(f"{sitio}: queda español en «{en[:60]}»")
    return males


def revisar(salas, animales, d, lista):
    """Compara todos los textos de textos/en/ con su original."""
    males, cuantos = [], 0
    en = lee("animales")
    rs, ra = zoologico(salas, animales)
    parejas = [(s["id"], s, n) for s, n in zip(salas, rs)] + [(a["id"], a, n) for a, n in zip(animales, ra)]
    dp = pabellones(d)
    for grupo in ("pabellones", *GRUPOS, "historia"):
        parejas += [(e.get("id") or e.get("mes"), e, n) for e, n in zip(d[grupo], dp[grupo])]
    parejas += [(x["id"], x, n) for x, n in zip(lista, recorridos(lista))]
    fuera = {"nombre", "nombre_en", "lema", "lema_en", "en", "corto", "corto_en", "mapa", "mapa_en", "archivo_en", "titulo", "alias", "enunciado", "obra", "quien"}
    for nombre, es, n in parejas:
        for sitio, a, b in _pares(es, n, nombre):
            if a != b and sitio.rsplit(".", 1)[-1] not in fuera:
                cuantos += 1
                males += compara(sitio, a, b)
            elif a == b and len(a) > 40 and " " in a and sitio.rsplit(".", 1)[-1] not in fuera:
                males.append(f"{sitio}: está sin traducir")
    males += [f"{i}: la traducción sobra" for i in set(en["animales"]) - {a["id"] for a in animales}]
    males += [f"{i}: falta la historia en un idioma" for a in animales for i in [a["id"]] if ("historia" in a) != ("historia" in en["animales"][i])]
    for nombre in ("arbol.md", "cerrada.md"):
        males += [f"textos/en/{m}" for m in compara(nombre, (AQUI / "textos" / nombre).read_text(encoding="utf-8"), (TEXTOS / nombre).read_text(encoding="utf-8")) if "números" in m or "español" in m]
    males += compara("glosario.md", (AQUI / "GLOSARIO.md").read_text(encoding="utf-8"), (TEXTOS / "glosario.md").read_text(encoding="utf-8").replace(" · [En español](GLOSARIO.md)", " · [English](en/GLOSSARY.md)"))
    return males, cuantos
