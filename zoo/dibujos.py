"""Los dibujos del zoo en SVG, en español y en inglés. Los usa generar.py."""

import json
from html import escape

from nucleo import AQUI, camino, exige

LETRA = "system-ui, -apple-system, 'Segoe UI', 'Noto Sans', 'DejaVu Sans', sans-serif"
EMOJI = "'Apple Color Emoji', 'Segoe UI Emoji', 'Noto Color Emoji', sans-serif"
TINTA, SUAVE, PAPEL, BORDE = "#191919", "#5c5c5c", "#ffffff", "#d9d4c7"
AZUL, NARANJA = "#257de0", "#f47230"

TEXTOS = {
    "es": {
        "mapa": "El zoológico de Collatz", "sub": "{n} animales en ocho salas. Sigue las flechas.",
        "abierta": "La conjetura de Collatz sigue abierta.", "patios": ["El corral de la fusión", "La cadena", "Los puentes"],
        "arbol": ["Dónde está cada cosa,", "y la idea que lo ordena."], "arbol_pie": ["589824 familias", "6800 padres abiertos"],
        "cerrada": "Se abre cuando haya paper.",
        "alt_mapa": "Mapa del zoo con sus ocho salas y un dibujo por cada animal",
        "t_arbol": "De infinitos números a 6800 familias pendientes",
        "s_arbol": "Los enteros positivos, repartidos en 589824 familias según su resto",
        "cerradas": "{a} familias cerradas por la tabla del Ratón ({p} %)", "resto": "{b} sin regla",
        "zoom": "Las {b}, vistas de cerca", "quince": "{c} cerradas en la fase 3", "padres": "{d} padres, todavía abiertos",
        "nota_arbol": "Cada padre tiene infinitos miembros. El ancho de cada tramo es proporcional al número de familias.",
        "t_enc": "El 14 y el 15 se encuentran en el 20", "pasos": "pasos dados", "sale": "sale el {n}", "juntos": "los dos, en el paso 6",
        "nota_enc": "Par: se divide por 2. Impar: se multiplica por 3, se suma 1 y se divide por 2.",
        "pabellones": "Los pabellones",
        "t_muros": "Los ocho muros", "s_muros": "Cada ladrillo es un método y el sitio donde se detuvo.",
        "n_muros": "Arriba a la izquierda, los dos muros que ya se conocían. Abajo, los dos que hablan de un segundo grupo hipotético.",
        "t_pisos": "La casa de la igualdad identitaria", "techo": "Todos los números son iguales a 1", "techo_nota": "es la conjetura, y sigue abierta",
        "pisos": ["Dos números son iguales si sus caminos se tocan.", "Con enlaces de 45 pasos por lado aparece toda la relación.", "Cada encuentro tiene dos coordenadas: pasos e impares."],
        "t_fases": "El camino de las cinco fases", "s_fases": "De la primera pregunta de Omar a The Same Integer. De julio a diciembre de 2026.", "paradas": "paradas",
        "n_fases": "Cada fase heredó preguntas de las anteriores. La conjetura sigue abierta al final del camino.",
        "miles": ",",
    },
    "en": {
        "mapa": "The Collatz zoo", "sub": "{n} animals in eight rooms. Follow the arrows.",
        "abierta": "The Collatz conjecture remains open.", "patios": ["The merging yard", "The chain", "The bridges"],
        "arbol": ["Where everything is,", "and the idea behind it."], "arbol_pie": ["589824 families", "6800 open parents"],
        "cerrada": "Opens when there is a paper.",
        "alt_mapa": "Map of the zoo with its eight rooms and one picture per animal",
        "t_arbol": "From infinitely many numbers to 6800 pending families",
        "s_arbol": "The positive integers, split into 589824 families by their remainder",
        "cerradas": "{a} families closed by the Mouse’s table ({p}%)", "resto": "{b} without a rule",
        "zoom": "Those {b}, up close", "quince": "{c} closed in phase 3", "padres": "{d} parents, still open",
        "nota_arbol": "Each parent has infinitely many members. Widths are proportional to the number of families.",
        "t_enc": "14 and 15 meet at 20", "pasos": "steps taken", "sale": "{n} sets off", "juntos": "both, at step 6",
        "nota_enc": "Even: divide by 2. Odd: multiply by 3, add 1 and divide by 2.",
        "pabellones": "The pavilions",
        "t_muros": "The eight walls", "s_muros": "Each brick is a method and the place where it stopped.",
        "n_muros": "Top left, the two walls known before. Bottom row, the two about a hypothetical second class.",
        "t_pisos": "The house of identity equality", "techo": "Every number is equal to 1", "techo_nota": "this is the conjecture, still open",
        "pisos": ["Two numbers are equal if their paths ever touch.", "Links of 45 steps per side recover the whole relation.", "Each meeting has two coordinates: steps and odd steps."],
        "t_fases": "The road of the five phases", "s_fases": "From Omar’s first question to The Same Integer. July to December 2026.", "paradas": "stops",
        "n_fases": "Each phase inherited questions from the ones before. The conjecture is still open at the end of the road.",
        "miles": ".",
    },
}


def texto(x, y, s, tam=15, color=TINTA, peso=400, ancla="start", estilo="normal"):
    return (f'<text x="{x:g}" y="{y:g}" font-size="{tam:g}" fill="{color}" font-weight="{peso}" '
            f'text-anchor="{ancla}" font-style="{estilo}">{escape(s)}</text>')


def lamina(ancho, alto, titulo, cuerpo):
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {ancho} {alto}" width="{ancho}" height="{alto}" '
        f'role="img" font-family="{LETRA}">',
        f"<title>{escape(titulo)}</title>",
        f'<rect x="1" y="1" width="{ancho - 2}" height="{alto - 2}" rx="18" fill="{PAPEL}" stroke="{BORDE}" stroke-width="2"/>',
        *cuerpo, "</svg>", ""])


def ir(ruta):
    """A dónde lleva un trozo del mapa en la visita interactiva. En GitHub no hace nada."""
    return f' data-ir="{ruta}"'


def fila_de_emojis(animales, x, y, por_fila, paso, tam):
    r = []
    for i, a in enumerate(animales):
        cx, cy = x + paso * (i % por_fila), y + paso * (i // por_fila)
        r.append(f'<text x="{cx:g}" y="{cy:g}" font-size="{tam}" font-family="{EMOJI}"{ir("fichas/" + a["id"] + ".md")}>'
                 f'<title>{escape(a["nombre"])}</title>{a["emoji"]}</text>')
    return r


def mapa(salas, animales, datos, idioma):
    t = TEXTOS[idioma]
    sufijo = "_en" if idioma == "en" else ""
    sitio = {"arbol": (30, 96, 230, 236, "#e3f1dc"), "granja": (300, 96, 670, 236, "#fdf0cf"),
             "vecinos": (680, 372, 290, 152, "#fbe3dc"), "casa": (355, 372, 290, 152, "#e4e9f7"),
             "raton": (30, 372, 290, 152, "#f3e6f5"), "mapa": (30, 564, 290, 128, "#dff1ee"),
             "foso": (355, 564, 290, 128, "#dce9f3"), "cerrada": (680, 564, 290, 128, "#ececec")}
    r = [texto(32, 48, t["mapa"], 30, peso=700), texto(32, 74, t["sub"].format(n=len(animales)), 16, SUAVE),
         texto(968, 48, t["abierta"], 16, SUAVE, ancla="end", estilo="italic")]
    for s in salas:
        x, y, w, h, color = sitio[s["id"]]
        r.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{color}" stroke="{BORDE}" stroke-width="1.5"{ir("salas/" + s["archivo"] + ".md")}/>')
        r.append(texto(x + 16, y + 30, f"{s['num']} · {s['nombre' + sufijo]}", 20, peso=700))
        suyos = [a for a in animales if a["sala"] == s["id"]]
        if s["id"] == "arbol":
            r += [texto(x + 16, y + 52 + 18 * i, l, 14, SUAVE) for i, l in enumerate(t["arbol"])]
            r.append(f'<text x="{x + w / 2:g}" y="{y + 168}" font-size="82" text-anchor="middle" font-family="{EMOJI}">🌳</text>')
            r += [texto(x + w / 2, y + 198 + 20 * i, l, 15, peso=600 if i else 400, ancla="middle") for i, l in enumerate(t["arbol_pie"])]
            continue
        r.append(texto(x + 16, y + 52, t["cerrada"] if s["id"] == "cerrada" else s["mapa" + sufijo], 14, SUAVE))
        if s["id"] == "granja":
            for i, p in enumerate(s["patios"]):
                px = x + 14 + 216 * i
                r.append(f'<rect x="{px}" y="{y + 66}" width="210" height="158" rx="12" fill="{PAPEL}" fill-opacity=".72"/>')
                r.append(texto(px + 12, y + 88, t["patios"][i], 15, peso=600))
                r += fila_de_emojis([a for a in suyos if a["patio"] == p["id"]], px + 9, y + 118, 6, 32.5, 24)
        elif s["id"] == "cerrada":
            r.append(f'<text x="{x + w / 2:g}" y="{y + 104}" font-size="36" text-anchor="middle" font-family="{EMOJI}">🚧</text>')
        else:
            por_fila = 7 if len(suyos) == 7 else 6
            r += fila_de_emojis(suyos, x + 14, y + 94, por_fila, 264 / por_fila, 32 if por_fila == 6 else 28)
    for x, y, f in ((280, 220, "→"), (825, 360, "↓"), (662, 454, "←"), (337, 454, "←"), (175, 552, "↓"), (337, 634, "→"), (662, 634, "→")):
        r.append(texto(x, y, f, 24, "#8a7f66", 700, "middle"))
    r.append(texto(32, 738, t["pabellones"], 20, peso=700))
    exige(len(datos["pabellones"]) == 15, "Dibujo del mapa: tres filas de cinco pabellones")
    for i, p in enumerate(datos["pabellones"]):
        w = (940 - 12 * 4) / 5
        x, y = 30 + (w + 12) * (i % 5), 754 + 96 * (i // 5)
        r.append(f'<rect x="{x:g}" y="{y}" width="{w:g}" height="84" rx="14" fill="#f6f1e6" stroke="{BORDE}" stroke-width="1.5"{ir("pabellones/" + p["id"] + ".md")}/>')
        r.append(f'<text x="{x + w / 2:g}" y="{y + 40}" font-size="30" text-anchor="middle" font-family="{EMOJI}"{ir("pabellones/" + p["id"] + ".md")}>{p["emoji"]}</text>')
        r.append(texto(x + w / 2, y + 68, p["mapa" + sufijo], 14, peso=600, ancla="middle"))
    return lamina(1000, 1054, t["alt_mapa"], r)


def arbol(idioma):
    t = TEXTOS[idioma]
    total, cerradas, quince, padres = 9 * 2 ** 16, 583009, 15, 6800
    resto = total - cerradas
    exige(total == 589824 and resto == quince + padres, "Dibujo del árbol")
    x0, ancho = 40, 820
    corte = x0 + ancho * cerradas / total
    corte2 = x0 + ancho * quince / resto
    p = f"{100 * cerradas / total:.5f}".replace(".", t["miles"])
    d = dict(a=cerradas, b=resto, c=quince, d=padres, p=p)
    r = [texto(40, 44, t["t_arbol"], 22, peso=700), texto(40, 70, t["s_arbol"], 15, SUAVE)]
    r.append(f'<rect x="{x0}" y="92" width="{corte - x0 - 1:.2f}" height="28" rx="4" fill="{AZUL}"/>')
    r.append(f'<rect x="{corte + 1:.2f}" y="92" width="{x0 + ancho - corte - 1:.2f}" height="28" rx="3" fill="{NARANJA}"/>')
    r += [texto(40, 142, t["cerradas"].format(**d), 15), texto(x0 + ancho, 142, t["resto"].format(**d), 15, ancla="end")]
    r.append(f'<path d="M{corte + 1:.2f} 150 L{x0} 200 H{x0 + ancho} V150 Z" fill="{NARANJA}" fill-opacity=".10"/>')
    r.append(texto(x0 + ancho - 12, 188, t["zoom"].format(**d), 14, SUAVE, ancla="end"))
    r.append(f'<rect x="{x0}" y="204" width="{corte2 - x0:.2f}" height="28" fill="{AZUL}"/>')
    r.append(f'<rect x="{corte2 + 2:.2f}" y="204" width="{x0 + ancho - corte2 - 2:.2f}" height="28" rx="4" fill="{NARANJA}"/>')
    r += [texto(40, 254, t["quince"].format(**d), 15), texto(x0 + ancho, 254, t["padres"].format(**d), 15, peso=600, ancla="end")]
    r.append(texto(40, 286, t["nota_arbol"], 13, SUAVE))
    return lamina(900, 306, t["t_arbol"], r)


def encuentro(idioma):
    t = TEXTOS[idioma]
    a, b = camino(14, 6), camino(15, 6)
    exige(a[-1] == b[-1] == 20 and all(x != y for x, y in zip(a[:-1], b[:-1])), "Dibujo del encuentro")
    X = lambda i: 130 + 112 * i
    Y = lambda v: 300 - 2.55 * v
    r = [texto(40, 44, t["t_enc"], 22, peso=700)]
    for i in range(7):
        r.append(f'<line x1="{X(i)}" y1="78" x2="{X(i)}" y2="304" stroke="#ececec"/>')
        r.append(texto(X(i), 326, str(i), 14, SUAVE, ancla="middle"))
    r.append(texto(X(6) + 28, 326, t["pasos"], 13, SUAVE))
    for v, color, arriba in ((a, AZUL, False), (b, NARANJA, True)):
        r.append(f'<polyline points="{" ".join(f"{X(i)},{Y(y):.1f}" for i, y in enumerate(v))}" fill="none" stroke="{color}" '
                 f'stroke-width="2.5" stroke-linejoin="round"/>')
        for i, y in enumerate(v[:-1]):
            r.append(f'<circle cx="{X(i)}" cy="{Y(y):.1f}" r="5.5" fill="{color}" stroke="{PAPEL}" stroke-width="2"/>')
            if i:
                r.append(texto(X(i), Y(y) + (-12 if arriba else 21), str(y), 15, ancla="middle"))
        r.append(texto(X(0) - 12, Y(v[0]) + (-6 if arriba else 16), t["sale"].format(n=v[0]), 15, peso=600, ancla="end"))
    r.append(f'<circle cx="{X(6)}" cy="{Y(20):.1f}" r="9" fill="{PAPEL}" stroke="{TINTA}" stroke-width="3"/>')
    r += [texto(X(6) + 17, Y(20) - 4, "20", 19, peso=700), texto(X(6) + 17, Y(20) + 14, t["juntos"], 13, SUAVE)]
    r.append(texto(40, 356, t["nota_enc"], 13, SUAVE))
    return lamina(980, 376, t["t_enc"], r)


def muros(datos, idioma):
    """Una pared de ocho ladrillos, en tres hiladas."""
    t, campo = TEXTOS[idioma], "corto_en" if idioma == "en" else "corto"
    r = [texto(40, 44, t["t_muros"], 22, peso=700), texto(40, 70, t["s_muros"], 15, SUAVE)]
    hiladas = [([1, 2, 3], [266, 266, 268]), ([4, 5, 6], [200, 400, 200]), ([7, 8], [330, 480])]
    colores = {1: "#fbe3dc", 2: "#fbe3dc", 7: "#f3e6f5", 8: "#f3e6f5"}
    nombres = {m["num"]: m[campo] for m in datos["muros"]}
    exige(sorted(nombres) == sorted(n for h, _ in hiladas for n in h), "Dibujo de los muros")
    for j, (numeros, anchos) in enumerate(hiladas):
        x = 40
        for n, w in zip(numeros, anchos):
            y = 92 + 74 * j
            r.append(f'<rect x="{x}" y="{y}" width="{w}" height="64" rx="8" fill="{colores.get(n, "#dff1ee")}" stroke="{BORDE}" stroke-width="1.5"/>')
            r += [texto(x + 14, y + 27, str(n), 18, peso=700), texto(x + 14, y + 50, nombres[n], 15)]
            x += w + 10
    r.append(texto(40, 336, t["n_muros"], 13, SUAVE))
    return lamina(900, 356, t["t_muros"], r)


def pisos(datos, idioma):
    """La casa: tres pisos y un tejado."""
    t, campo = TEXTOS[idioma], "corto_en" if idioma == "en" else "corto"
    r = [texto(40, 44, t["t_pisos"], 22, peso=700)]
    r.append(f'<path d="M110 176 L450 70 L790 176 Z" fill="#f3e6f5" stroke="{BORDE}" stroke-width="1.5" stroke-linejoin="round"/>')
    r += [texto(450, 132, t["techo"], 17, peso=600, ancla="middle"), texto(450, 156, t["techo_nota"], 14, SUAVE, ancla="middle")]
    for i, (p, color) in enumerate(zip(reversed(datos["pisos"]), ("#e4e9f7", "#dff1ee", "#fdf0cf"))):
        y = 182 + 74 * i
        r.append(f'<rect x="140" y="{y}" width="620" height="68" rx="8" fill="{color}" stroke="{BORDE}" stroke-width="1.5"/>')
        r += [texto(160, y + 42, str(p["num"]), 24, peso=700), texto(200, y + 30, p[campo], 17, peso=600), texto(200, y + 52, t["pisos"][p["num"] - 1], 14, SUAVE)]
    return lamina(900, 426, t["t_pisos"], r)


def fases(datos, idioma):
    """Un camino con cinco señales, una por fase."""
    t = TEXTOS[idioma]
    en = json.loads((AQUI / "textos/en/alas.json").read_text(encoding="utf-8"))["fases"] if idioma == "en" else {}
    r = [texto(40, 44, t["t_fases"], 22, peso=700), texto(40, 70, t["s_fases"], 15, SUAVE)]
    exige(len(datos["fases"]) == 5, "Dibujo de las fases")
    r.append('<path d="M30 252 C150 228 250 228 340 240 S560 256 670 240 S850 228 970 244" fill="none" stroke="#c9bfa6" stroke-width="26" stroke-linecap="round"/>')
    r.append(f'<path d="M30 252 C150 228 250 228 340 240 S560 256 670 240 S850 228 970 244" fill="none" stroke="{PAPEL}" stroke-width="2.5" stroke-dasharray="12 12"/>')
    for i, f in enumerate(datos["fases"]):
        x, d = 30 + 190 * i, {**f, **en.get(f["id"], {})}
        fase, nombre = d["titulo"].split(" · ")
        cuantas = sum(q["fase"] == f["num"] for q in datos["rutas"])
        color = ("#fdf0cf", "#f3e6f5", "#fbe3dc", "#dff1ee", "#e4e9f7")[i]
        r.append(f'<line x1="{x + 90}" y1="180" x2="{x + 90}" y2="238" stroke="#8a7f66" stroke-width="5" stroke-linecap="round"/>')
        r.append(f'<rect x="{x}" y="92" width="180" height="92" rx="12" fill="{color}" stroke="{BORDE}" stroke-width="1.5"/>')
        r.append(f'<text x="{x + 14}" y="124" font-size="24" font-family="{EMOJI}">{f["emoji"]}</text>')
        r += [texto(x + 50, 121, fase, 15, SUAVE), texto(x + 90, 150, nombre, 14 if len(nombre) > 22 else 15, peso=600, ancla="middle"),
              texto(x + 90, 172, f"{cuantas} {t['paradas']}", 13, SUAVE, ancla="middle")]
    return lamina(1000, 312, t["t_fases"], r + [texto(40, 298, t["n_fases"], 13, SUAVE)])


def todos(salas, animales, datos):
    return {"dibujos/mapa.svg": mapa(salas, animales, datos, "es"), "dibujos/map.svg": mapa(salas, animales, datos, "en"),
            "dibujos/muros.svg": muros(datos, "es"), "dibujos/walls.svg": muros(datos, "en"),
            "dibujos/pisos.svg": pisos(datos, "es"), "dibujos/floors.svg": pisos(datos, "en"),
            "dibujos/arbol.svg": arbol("es"), "dibujos/tree.svg": arbol("en"),
            "dibujos/fases.svg": fases(datos, "es"), "dibujos/phases.svg": fases(datos, "en"),
            "dibujos/encuentro.svg": encuentro("es"), "dibujos/meeting.svg": encuentro("en")}
