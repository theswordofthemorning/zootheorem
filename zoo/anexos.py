"""Tres pabellones más: la caja de herramientas, los senderos y el archivo.

Los textos están en alas.json y las 3342 afirmaciones en archivo.jsonl. Las usa pabellones.py.
"""

from archivo import ESTADOS, cuentas


class Anexos:
    def entrada(self, e, cuerpo):
        """El final común de una herramienta o de un sendero: ejemplo, límite, sellos y pistas."""
        _ = self.t
        l = cuerpo + (self.bloque(e["vitrina"]) if e.get("vitrina") else [])
        if e.get("final"):
            l += [f"**{_('Cómo acabó')}.** {e['final']}", ""]
        l += [f"> **{_('Hasta dónde llega')}.** {e['limite']}", "", self.marcas(e["sellos"]), ""]
        return l + self.pistas(self.animales(e), f"{_('Fuente')}: {self.lista_de_fuentes(e['fuentes'], 4)}")

    def herramientas(self):
        _ = self.t
        l = self.cabecera(self.por_id["herramientas"], "herramientas")
        for h in self.d["herramientas"]:
            l += [f"## {h['titulo']}", ""] + self.entrada({**h, "vitrina": h["id"]}, [f"**{_('Para qué')}.** {h['sirve']}", "", h["modo"], ""])
        l += [f"## {_('Los programas del laboratorio')}", "", _("Estos son los que más se dejan usar por separado. Casi todos paran con un error si algo no cuadra, y explican lo que hacen en sus primeras líneas."), ""]
        l += [f"| {_('Programa')} | {_('Qué hace')} |", "|---|---|"] + [f"| {self.z.fuente(p['archivo'])} | {p['hace']} |" for p in self.d["programas"]]
        return l + ["", _("El que comprueba este zoo, [`comprobar.py`](../comprobar.py), también sirve de modelo: vuelve a calcular los ejemplos, compara los dos idiomas y sigue los enlaces."), ""]

    def senderos(self):
        l = self.cabecera(self.por_id["senderos"], "senderos")
        for s in self.d["senderos"]:
            l += [f"## {s['titulo']}", ""] + self.entrada(s, [f"*{s['cuando']}*", "", f"**{s['pregunta']}**", "", s["cuenta"], ""])
        return l

    def archivo(self):
        _ = self.t
        l = self.cabecera(self.por_id["archivo"])
        l += [f"## {_('Cómo buscar')}", "", "```text"] + [self.z.orden("archivo", x) for x in (
            "fantasma negativo", "--estado refutado", "--animal raton plazo", "--rama gao --estado medido", "--id 115", "--json --alcance ciclos")] + ["```", ""]
        l += [_("Las palabras se buscan sin mayúsculas ni acentos, y tienen que estar todas. En la [visita interactiva](../visita.html) hay el mismo buscador sin instalar nada."), ""]
        l += [f"## {_('Las nueve ramas')}", "", _("El laboratorio repartió sus afirmaciones en nueve ramas. Las últimas {n} entraron cuando el mapa ya estaba hecho, y no tienen rama.", n=sum(cuentas()[None].values())), ""]
        l += ["| " + " | ".join([_("Rama")] + [f"{ESTADOS[e][0]} {_(r)}" for e, r in zip(ESTADOS, ("Demostradas", "Medidas", "Conjeturadas", "Refutadas"))] + [_("En total")]) + " |", "|---|---:|---:|---:|---:|---:|"]
        nombres = {r["id"]: r["titulo"] for r in self.d["ramas"]}
        for rama, c in cuentas().items():
            l.append(f"| {nombres.get(rama, _('Sin rama'))} | " + " | ".join(str(c[e] or "—") for e in ESTADOS) + f" | {sum(c.values())} |")
        suma = {e: sum(c[e] for c in cuentas().values()) for e in ESTADOS}
        l += [f"| **{_('En total')}** | " + " | ".join(str(suma[e]) for e in ESTADOS) + f" | **{sum(suma.values())}** |", ""]
        l += [f"- **{r['titulo']}.** {r['resumen']} *{r['limite']}*" for r in self.d["ramas"]] + [""]
        l += [f"## {_('Las 87 correcciones')}", "", _("El laboratorio guardó también lo que creyó y era falso. Doce de esas correcciones están contadas con su ejemplo en [el taller del método](metodo.md#doce-errores-que-enseñaron-algo). "
                "Aquí van las otras 75, agrupadas por el tipo de tropiezo. El reparto en grupos es del zoo."), ""]
        for t in self.d["tipos"]:
            l += [f"### {t['titulo']}", ""] + [f"- **{x['num']}.** {x['texto']}" for x in self.d["tropiezos"] if x["tipo"] == t["id"]] + [""]
        return l
