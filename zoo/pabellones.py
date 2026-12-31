"""Las páginas de los pabellones: biblioteca, secuencias, muros, pisos, calendario e ideas.

Las otras nueve están en alas.py y anexos.py. Los textos están en pabellones.json y alas.json, y los números los
calcula vitrinas.py. Las usa generar.py.
"""

import json
import textwrap

from alas import Alas
from anexos import Anexos
from nucleo import AQUI, ancla

MESES = {"Julio": "07", "Agosto": "08", "Septiembre": "09", "Octubre": "10", "Noviembre": "11", "Diciembre": "12"}
BLOQUES = [("O01", "Julio y agosto: aprender a contar"), ("O11", "Septiembre: los vecinos famosos"), ("O13", "Octubre y noviembre: la Casa"),
           ("O20", "Del 11 al 18 de diciembre: la igualdad identitaria y el Zorro"), ("O34", "Del 18 al 22 de diciembre: niveles, nueves y muros"),
           ("O44", "22 y 23 de diciembre: la red y el mapa"), ("O53", "Del 23 al 25 de diciembre: ¿es el infinito el mismo muro?")]
TITULOS = {"articulos": lambda _, e: e["corto"], "secuencias": lambda _, e: f"{e['id']} · {e['corto']}", "muros": lambda _, e: f"{_('Muro')} {e['num']} · {e['corto']}",
           "pisos": lambda _, e: f"{_('Piso')} {e['num']} · {e['corto']}", "ideas": lambda _, e: f"{e['id']} · {e['titulo']}", "visitantes": lambda _, e: e["quien"]}
PAGINA = {"articulos": "biblioteca", "secuencias": "secuencias", "muros": "muros", "pisos": "pisos", "ideas": "ideas",
          "rutas": "fases", "teoremas": "lean", "visitantes": "visitantes", "constantes": "constantes", "correcciones": "metodo", "abiertas": "abiertas", "herramientas": "herramientas", "senderos": "senderos"}
MENCIONES = (("articulos", "En la biblioteca"), ("secuencias", "Secuencias"), ("muros", "Muros"), ("pisos", "Pisos"), ("rutas", "En las fases"), ("teoremas", "Su texto en Lean"),
             ("constantes", "Constantes"), ("correcciones", "Errores que enseñaron algo"), ("herramientas", "En la caja de herramientas"), ("senderos", "Senderos"), ("abiertas", "Puertas abiertas"), ("visitantes", "Con quién se cruzó"), ("ideas", "Ideas de Omar"))


def cargar_pabellones():
    """Las dos listas de textos, juntas. Un visitante guarda además la sección donde está."""
    d, mas = (json.loads((AQUI / f"{n}.json").read_text(encoding="utf-8")) for n in ("pabellones", "alas"))
    return con_seccion({**d, **mas, "pabellones": d["pabellones"] + mas["pabellones"]})


def con_seccion(d):
    temas = {t["id"]: t["titulo"] for t in d["temas"]}
    return {**d, "visitantes": [{**v, "seccion": temas[v["tema"]]} for v in d["visitantes"]]}


def enlace(_, grupo, e, texto=None):
    """Enlace a una entrada, visto desde pabellones/."""
    titulo = TITULOS[grupo](_, e) if grupo in TITULOS else e["titulo"]
    return f"[{texto or titulo}]({PAGINA[grupo]}.md#{ancla(e.get('seccion', titulo))})"


def bloque(lineas):
    r = ["```text"]
    for linea in lineas:
        r += textwrap.wrap(linea, 96, subsequent_indent="  ") or [""]
    return r + ["```", ""]


def menciones(_, d, animal):
    """Dónde sale un animal en los pabellones, visto desde fichas/."""
    r = []
    for grupo, rotulo in MENCIONES:
        suyos = [enlace(_, grupo, e, e["id"] if grupo in ("secuencias", "ideas") else None) for e in d[grupo] if animal in e["animales"]]
        if suyos:
            r.append(f"- {_(rotulo)}: " + ", ".join(suyos).replace("](", "](../pabellones/"))
    return r


class Pabellones(Alas, Anexos):
    def __init__(self, zoo, ejemplos):
        self.z, self.t, self.d, self.ejemplos = zoo, zoo.t, zoo.pabellones, ejemplos
        self.lista = self.d["pabellones"]
        self.por_id = {p["id"]: p for p in self.lista}

    def bloque(self, vitrina):
        return bloque(self.ejemplos[vitrina])

    def enlace(self, grupo, e):
        return enlace(self.t, grupo, e)

    def animales(self, e):
        return " · ".join(f"[{self.z.por_id[a]['emoji']} {self.z.por_id[a]['nombre']}](../fichas/{a}.md)" for a in e["animales"])

    def pabellon(self, i):
        return f"[{self.por_id[i]['emoji']} {self.por_id[i]['nombre']}]({i}.md)"

    def cierre(self, e):
        partes = [p for p in (self.animales(e), self.pabellon(e["pabellon"]) if e.get("pabellon") else "") if p]
        return [f"**{self.t('Para seguir')}:** " + " · ".join(partes), ""] if partes else []

    def cabecera(self, p, orden=None):
        l = [f"# {p['emoji']} {p['nombre']}", "", f"*{p['nombre_en']}. {p['lema_en']}*", "", f"**{p['lema']}**", ""]
        for x in p["intro"]:
            l += [x.replace("](LAB:", f"]({self.z.base}"), ""]
        if orden:
            l += [self.t("Para repetir los ejemplos de esta página:"), "", "```text", self.z.orden("vitrinas", orden), "```", ""]
        return l

    def pie(self, p):
        i = self.lista.index(p)
        r = [f"← [{q['emoji']} {q['nombre']}]({q['id']}.md)" for q in self.lista[max(i - 1, 0):i]]
        r.append(self.z.al_indice("Los pabellones"))
        r += [f"[{q['emoji']} {q['nombre']}]({q['id']}.md) →" for q in self.lista[i + 1:i + 2]]
        return ["---", "", " · ".join(r), ""]

    def sellos(self, e):
        return [f"**{self.t('Cómo se sabe')}**", ""] + [f"- {self.z.marca(t)}. {x}" for t, x in e["sellos"]] + [""]

    def limite(self, e):
        return [f"> **{self.t('Qué no dice')}.** {e['limite']}", ""]

    def doi(self, e):
        return f"[10.5281/zenodo.{e['id']}](https://doi.org/10.5281/zenodo.{e['id']})"

    def biblioteca(self):
        _ = self.t
        l = self.cabecera(self.por_id["biblioteca"], "biblioteca")
        l += [f"| {_('Fecha')} | {_('Trabajo')} | {_('Estado')} |", "|---|---|---|"]
        l += [f"| {a['fecha']} | {enlace(_, 'articulos', a)} | {' '.join(self.z.icono(t) for t, x in a['sellos'])} |" for a in self.d["articulos"]]
        l += ["", f"{_('Los signos de estado se explican en el')} {self.z.al_indice('Los sellos', 'índice')}.", ""]
        for a in self.d["articulos"]:
            l += [f"## {TITULOS['articulos'](_, a)}", "", f"*{a['en']}*", "", a["idea"], ""]
            if a.get("vitrina"):
                l += bloque(self.ejemplos[a["vitrina"]])
            l += self.sellos(a) + self.limite(a)
            local = f" · [{_('copia en este repositorio')}](../../{a['archivo']})" if a.get("archivo") else ""
            l += [f"**{_('Original')}:** *{a['titulo']}*, {a['fecha']}, {self.doi(a)}{local}", ""] + self.cierre(a)
        return l

    def secuencias(self):
        _ = self.t
        l = self.cabecera(self.por_id["secuencias"], "secuencias")
        for s in self.d["secuencias"]:
            l += [f"## {TITULOS['secuencias'](_, s)}", "", f"*{s['en']}*", "", s["cuenta"], ""]
            l += bloque(self.ejemplos[s["id"].lower()])
            if s.get("nota"):
                l += [s["nota"], ""]
            l += self.limite(s)
            datos = f" · [{_('tabla de datos')}](../../{s['archivo']})" if s.get("archivo") else ""
            l += [f"**{_('En la OEIS')}:** [{s['id']}](https://oeis.org/{s['id']}){datos}", ""] + self.cierre(s)
        return l + [f"## {_('Dos que no entraron')}", "", _("A403797 y A403798 se propusieron el 17 de diciembre y la OEIS las rechazó el 20. Para sucesiones de tipo Collatz pide ahora "
                                                              "una referencia revisada por pares, y los trabajos del laboratorio son preprints."), "",
                    _("En la carpeta `seqs/` hay más tablas de trabajo. Sólo las ocho de esta página están publicadas en la OEIS."), ""]

    def muros(self):
        _ = self.t
        l = self.cabecera(self.por_id["muros"], "muros") + [f"![{_('Los ocho muros, uno por ladrillo')}](../dibujos/muros.svg)", ""]
        for m in self.d["muros"]:
            l += [f"## {TITULOS['muros'](_, m)}", "", f"*{m['en']}*", "", f"**{_('El método')}.** {m['metodo']}", "", f"**{_('Dónde se detiene')}.** {m['para']}", ""]
            l += bloque(self.ejemplos[m["id"]]) + self.sellos(m) + self.limite(m) + self.cierre(m)
        return l + [f"## {_('Lo que tienen en común')}", "", _("Los cinco padres más duros son los que copian al −1 durante 16 pasos, y en ellos se juntan los muros 1, 2 y 4. "
                                                                  "En los muros 3 y 6 el testigo cambia cuando crece el plazo. Los muros 7 y 8 dicen que un segundo grupo, si existiera, se parecería de cerca al grupo del 1."), "",
                    _("De ahí la pista que deja el paper: un paso útil tendría que usar a la vez que el número es un entero positivo y algo propio del 3."), ""]

    def pisos(self):
        _ = self.t
        l = self.cabecera(self.por_id["pisos"], "pisos") + [f"![{_('La casa: números abajo, uves en medio, un mapa arriba y la conjetura en el tejado')}](../dibujos/pisos.svg)", ""]
        for p in self.d["pisos"]:
            l += [f"## {TITULOS['pisos'](_, p)}", "", f"*{p['en']}*", "", p["idea"], ""] + bloque(self.ejemplos[p["id"]])
            l += [f"**{_('Qué se sabe')}**", ""] + [f"- {self.z.marca(t)}. {x}" for t, x in p["resultados"]] + [""] + self.limite(p) + self.cierre(p)
        return l

    def historia(self):
        _ = self.t
        l = self.cabecera(self.por_id["historia"])
        for m in self.d["historia"]:
            l += [f"## {_(m['mes'])}", "", f"*{m['lema']}*", ""]
            for e in m["entradas"]:
                l.append(f"- **{_.fecha(e['fecha'])} · {e['titulo']}.** {self.z.enlaza(e['texto'])}" + (f" *{_('Queda')}: {e['queda'][0].lower() + e['queda'][1:]}*" if e["queda"] else ""))
                pistas = [self.animales(e)] if e["animales"] else []
                if e.get("enlace"):
                    pistas.append(f"[{e['enlace'][0]}]({e['enlace'][1]})")
                if e.get("fuentes"):
                    pistas.append(f"{e['clave'] or _('Fuente')}: " + ", ".join(self.z.fuente(f) for f in e["fuentes"]))
                if pistas:
                    l.append("  <br>" + " · ".join(pistas))
            suyos = [a for a in self.d["articulos"] if a["fecha"][5:7] == MESES[m["mes"]]]
            if suyos:
                l += ["", f"**{_('Publicado este mes')}:** " + ", ".join(enlace(_, "articulos", a) for a in suyos) + "."]
            l.append("")
        return l

    def ideas(self):
        _ = self.t
        l = self.cabecera(self.por_id["ideas"])
        l += [f"{_('El registro original, con fechas y procedencia, está en')} {self.z.fuente('papers/navidad_20261225/ideas.tsv')}.", ""]
        titulos = dict(BLOQUES)
        for i in self.d["ideas"]:
            if i["id"] in titulos:
                l += [f"## {_(titulos[i['id']])}", ""]
            l += [f"### {TITULOS['ideas'](_, i)}", "", f"*{_(i['tipo'])} · {_.fecha(i['fecha'])}*", "", f"**{_('La idea')}.** {i['idea']}", "",
                  f"**{_('Qué salió')}.** {i['salio']}", "", f"**{_('Hasta dónde llega')}.** {i['limite']}", ""]
            pistas = [self.animales(i)] if i["animales"] else []
            pistas += [self.pabellon(i["pabellon"])] if i.get("pabellon") else []
            pistas += [f"{_('Fuente')}: " + ", ".join(self.z.fuente(f) for f in i["fuentes"])] if i["fuentes"] else []
            l += [" · ".join(pistas), ""] if pistas else []
        return l

    def paginas(self, aviso):
        return {f"pabellones/{p['id']}.md": "\n".join([aviso] + getattr(self, p["id"])() + self.pie(p)) for p in self.lista}

    def tabla(self):
        return [f"| {self.t('Pabellón')} | {self.t('Qué hay')} |", "|---|---|"] + [f"| [{p['emoji']} {p['nombre']}](pabellones/{p['id']}.md) | {p['lema']} |" for p in self.lista]
