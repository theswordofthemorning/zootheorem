"""Seis páginas más para los pabellones: fases, Lean, visitantes, constantes, método y puertas abiertas.

Los textos están en alas.json. Las usa pabellones.py.
"""

from compila import ARCHIVOS
from nucleo import ancla, exige

OTRAS_MARCAS = {"pregunta": ("❓", "Pregunta"), "metodo": ("🧭", "Método")}
VERBOS = {"abre": "nace de", "retoma": "retoma", "usa": "usa", "lectura": "se leyó junto a"}
VUELTAS = {"abre": "abre", "retoma": "vuelve en", "usa": "sirve en", "lectura": "se leyó junto a"}


def seguidas(lineas):
    """Párrafos separados por una línea en blanco, salvo las filas de una tabla o de una lista."""
    r = []
    for i, x in enumerate(lineas):
        r.append(x)
        if i + 1 == len(lineas) or not (x[:2] == lineas[i + 1][:2] == "- " or x[0] == lineas[i + 1][0] == "|"):
            r.append("")
    return r


class Alas:
    def marcas(self, respaldo):
        """Los sellos en una línea, con su matiz si lo tienen."""
        r = []
        for tipo, matiz in respaldo:
            dibujo, nombre = OTRAS_MARCAS.get(tipo, (None, None))
            marca = f"{dibujo} **{self.t(nombre)}**" if dibujo else self.z.marca(tipo)
            r.append(f"{marca}. {matiz}" if matiz else f"{marca}.")
        return " ".join(r)

    def lista_de_fuentes(self, rutas, tope=3):
        texto = ", ".join(self.z.fuente(f) for f in rutas[:tope])
        return texto + (self.t(" y {n} más en el mapa", n=len(rutas) - tope) if len(rutas) > tope else "")

    def pistas(self, *partes):
        partes = [p for p in partes if p]
        return [" · ".join(partes), ""] if partes else []

    def al_articulo(self, i):
        a = next(a for a in self.d["articulos"] if a["id"] == i)
        return f"[{a['corto']}](biblioteca.md#{ancla(a['corto'])})"

    # ── las fases ──

    def grafo(self, f):
        """El dibujo de una fase en Mermaid: sus paradas y las que llegan de fases anteriores."""
        suyas = [r for r in self.d["rutas"] if r["fase"] == f["num"]]
        propias = {r["id"] for r in suyas}
        fuera = [x for r in suyas for x, _ in r["de"] if x not in propias]
        l = ["```mermaid", "flowchart LR"]
        l += [f'  {i}(["{self.ruta[i]["titulo"]} · {self.ruta[i]["fase"]}"]):::antes' for i in dict.fromkeys(fuera)]
        l += [f'  {r["id"]}["{r["titulo"]}"]' for r in suyas]
        l += [f"  {x} {'-.->' if tipo == 'lectura' else '-->'} {r['id']}" for r in suyas for x, tipo in r["de"]]
        return l + ["  classDef antes fill:#f6f1e6,stroke:#b8ad92,color:#191919", "```", ""]

    def caminos(self, r):
        """De qué paradas viene una y a cuáles lleva."""
        _ = self.t
        va = lambda i: f"[{self.ruta[i]['titulo']}](#{ancla(self.ruta[i]['titulo'])})"
        def junta(pares, verbos):
            grupos = {}
            for i, tipo in pares:
                grupos.setdefault(tipo, []).append(va(i))
            return "; ".join(f"{_(verbos[t])} {self.z.en_lista(grupos[t])}" for t in verbos if t in grupos)
        sale = [(x["id"], tipo) for x in self.d["rutas"] for i, tipo in x["de"] if i == r["id"]]
        l = []
        if r["de"]:
            l.append(f"- **{_('De dónde viene')}:** {junta(r['de'], VERBOS)}.")
        if sale:
            l.append(f"- **{_('A dónde lleva')}:** {junta(sale, VUELTAS)}.")
        return l

    def fases(self):
        _ = self.t
        self.ruta = {r["id"]: r for r in self.d["rutas"]}
        titulos = [ancla(x["titulo"]) for x in self.d["rutas"] + self.d["fases"]]
        exige(len(titulos) == len(set(titulos)), "fases: hay dos paradas con el mismo título")
        l = self.cabecera(self.por_id["fases"]) + [f"![{_('El camino de las cinco fases')}](../dibujos/fases.svg)", ""]
        for f in self.d["fases"]:
            l += [f"## {f['titulo']}", "", f"*{f['cuando']}*", "", f"**{f['pregunta']}**", "", f["cuenta"], ""] + self.grafo(f)
            for r in (r for r in self.d["rutas"] if r["fase"] == f["num"]):
                l += [f"### {r['titulo']}", "", r["aporta"], "", f"> **{_('Hasta dónde llega')}.** {r['limite']}", ""]
                l += [f"- {self.marcas(r['respaldo'])}"] + self.caminos(r)
                sitio = " · ".join(p for p in (self.animales(r), self.pabellon(r["pabellon"]) if r.get("pabellon") else "") if p)
                l += ([f"- **{_('En el zoo')}:** {sitio}"] if sitio else []) + [f"- **{_('En el laboratorio')}:** {self.lista_de_fuentes(r['fuentes'])}", ""]
        return l

    # ── Lean ──

    def lean(self):
        _ = self.t
        l = self.cabecera(self.por_id["lean"])
        for t in self.d["teoremas"]:
            l += [f"## {t['titulo']}", "", t["dice"], "", "```lean", *t["enunciado"].split("\n"), "```", ""] + self.limite(t)
            solo = _("compila solo") if t["archivo"] in ARCHIVOS else ""
            l += self.pistas(f"{_('Archivo')}: {self.z.fuente(t['archivo'])}", solo, self.animales(t))
        l += [f"## {_('Compílalos tú')}", ""]
        l += [_("Hay {n} archivos que no necesitan ninguna biblioteca. Con Lean instalado y un clon del laboratorio se compilan en menos de un minuto:", n=len(ARCHIVOS)), "",
              "```text", f"git clone {self.z.censo['repositorio']}", self.z.orden("compila", "--laboratorio conjeturadecollazpython"), "```", ""]
        l += [_("El 31 de diciembre de 2026 se compilaron los {n} con Lean 4.32.2, sin errores y sin ningún `sorry`, que es como Lean llama a un hueco. "
                "Los demás teoremas de esta página necesitan Mathlib u otros archivos del laboratorio. Esos no se han vuelto a compilar para el zoo.", n=len(ARCHIVOS)), ""]
        l += ["- " + self.z.fuente(f) for f in ARCHIVOS] + [""]
        l += [f"## {_('La biblioteca entera')}", "", _("En la versión que enlaza el zoo, el laboratorio guarda {n} archivos Lean. Ahí hay de todo: resultados, copias, ensayos y borradores. "
                "Lo que cuenta como resultado es lo que enumeran los papers y sus guías.", n=self.d["archivos_lean"]), ""]
        return l

    # ── los visitantes ──

    def visitantes(self):
        _ = self.t
        l = self.cabecera(self.por_id["visitantes"])
        for t in self.d["temas"]:
            l += [f"## {t['titulo']}", ""]
            for v in (v for v in self.d["visitantes"] if v["tema"] == t["id"]):
                url = v["url"].replace("(", "%28").replace(")", "%29")
                obra = f"[*{v['obra']}*]({url})" if url else f"*{v['obra']}*"
                l.append(f"- **{v['quien']}, {v['fecha']}.** {obra}. {v['aporta']}")
                pistas = [self.animales(v)] if v["animales"] else []
                pistas += [f"{_('Lo citan')}: " + ", ".join(self.al_articulo(i) for i in v["papers"])] if v["papers"] else []
                l.append(f"  <br>**{_('Aquí')}.** {v['aqui']}" + "".join(f"<br>{p}" for p in pistas))
            l.append("")
        return l + [f"## {_('Lo que falta en esta lista')}", "",
                    _("No es una historia del problema. Son los trabajos que citan los papers del laboratorio, y cada paper tiene los suyos al final. "
                      "Si un trabajo tuyo o que conoces debería estar aquí, dilo en el [repositorio](https://github.com/theswordofthemorning/zootheorem/issues)."), ""]

    # ── las constantes ──

    def constantes(self):
        l = self.cabecera(self.por_id["constantes"], "constantes")
        for c in self.d["constantes"]:
            l += [f"## {c['titulo']}", "", f"**{c['valor']}**", "", c["mide"], ""] + self.bloque(c["id"])
            l += [f"> **{self.t('La trampa')}.** {c['aviso']}", "", self.marcas(c["sellos"]), ""] + self.pistas(self.animales(c))
        return l

    # ── el método ──

    def metodo(self):
        _ = self.t
        ideas = {i["id"]: i for i in self.d["ideas"]}
        l = self.cabecera(self.por_id["metodo"], "metodo")
        for s in self.d["metodo"]:
            l += [f"## {s['titulo']}", ""] + seguidas(s["texto"])
            suyas = ", ".join(self.enlace("ideas", ideas[i]) for i in s["ideas"])
            l += self.pistas(f"{_('La idea')}: {suyas}" if suyas else "", f"{_('Fuente')}: {self.lista_de_fuentes(s['fuentes'])}")
        l += [f"## {_('Doce errores que enseñaron algo')}", "", _("El número es el que llevan en el registro de correcciones del laboratorio, que tiene 87. Las otras 75 están en [el archivo](archivo.md#las-87-correcciones)."), ""]
        for c in self.d["correcciones"]:
            l += [f"### {c['titulo']}", "", f"*{_('Corrección {n}', n=c['num'])}*", "", f"**{_('Se creía')}.** {c['creia']}", "", f"**{_('Era falso')}.** {c['falso']}", ""]
            l += (self.bloque(c["vitrina"]) if c["vitrina"] else []) + [f"> **{_('Qué se aprendió')}.** {c['leccion']}", ""] + self.pistas(self.animales(c))
        return l

    # ── las puertas ──

    def abiertas(self):
        _ = self.t
        l = self.cabecera(self.por_id["abiertas"], "abiertas")
        for p in self.d["abiertas"]:
            l += [f"## {p['titulo']}", "", p["pregunta"], "", f"**{_('Con precisión')}.** {p['precisa']}", ""]
            l += (self.bloque(p["vitrina"]) if p["vitrina"] else []) + [f"**{_('Qué se sabe')}.** {p['sabe']}", ""]
            l += self.pistas(f"{_('Está planteada en')} {self.al_articulo(p['doi'])}", self.animales(p))
        return l
