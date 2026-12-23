"""Verifica los cinco depósitos del 21-12-2026 desde el registro local o Zenodo."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import md5, sha256
from io import BytesIO
import json
from pathlib import Path
from time import sleep
from urllib.request import Request, urlopen
from zipfile import ZipFile

BASE = Path(__file__).resolve().parent
NOMBRES = ("plazos", "encuentros", "ganancia", "bloques", "relojes")


def exigir(condicion, detalle):
    if not condicion:
        raise ValueError(detalle)


def descargar(url, ficha=False):
    cabeceras = {"Accept": "application/vnd.inveniordm.v1+json"} if ficha else {}
    for intento in range(3):
        try:
            with urlopen(Request(url, headers=cabeceras), timeout=120) as r:
                return r.read(), r.geturl()
        except OSError:
            if intento == 2:
                raise
            sleep(3 * (intento + 1))


def comprobar(nombre, publico):
    carpeta = BASE / nombre
    ficha = json.loads((carpeta / "deposito.json").read_text(encoding="utf-8"))
    meta = json.loads((carpeta / "metadatos.json").read_text(encoding="utf-8"))["metadata"]
    doi, registro = ficha["doi"], ficha["registro"]
    exigir(registro.isdecimal() and doi == "10.5281/zenodo." + registro, doi)
    exigir(ficha["estado"] == "published" and ficha["acceso"] == "open", doi)
    exigir(meta["title"] == ficha["titulo"] and meta["publication_date"] == ficha["fecha"] == "2026-12-21", doi)
    exigir(meta["version"] == "1" and [i["id"] for i in meta["languages"]] == ["eng"], doi)
    exigir(meta["resource_type"]["id"] == "publication-preprint", doi)
    exigir({r["id"] for r in meta["rights"]} == {"cc-by-4.0", "apache-2.0"}, doi)
    exigir(len(meta["creators"]) == 1, doi)
    autor = meta["creators"][0]["person_or_org"]
    exigir(autor["name"] == "Said Duran, Omar Javier", doi)
    exigir({"scheme": "orcid", "identifier": "0009-0009-1418-2558"} in autor["identifiers"], doi)
    archivos = ficha["archivos"]
    exigir(len(archivos) == 2 and {Path(f).suffix for f in archivos} == {".pdf", ".zip"}, doi)
    api = "https://zenodo.org/api/records/" + registro
    if publico:
        r = json.loads(descargar(api, True)[0])
        exigir(r["is_published"] and r["status"] == "published", doi)
        exigir(all(r["access"][k] == "public" for k in ("files", "record")), doi)
        exigir(r["pids"]["doi"]["identifier"] == doi, doi)
        exigir(r["parent"]["pids"]["doi"]["identifier"] == ficha["concepto"], doi)
        for campo in ("creators", "title", "publication_date", "description", "version",
                      "languages", "subjects", "resource_type"):
            exigir(r["metadata"][campo] == meta[campo], (doi, campo))
        exigir({v["id"] for v in r["metadata"]["rights"]} == {"cc-by-4.0", "apache-2.0"}, doi)
        exigir(set(archivos) == set(r["files"]["entries"]), doi)
        destino = descargar("https://doi.org/" + doi)[1]
        exigir(destino.rstrip("/") == "https://zenodo.org/records/" + registro, destino)
    for f, datos in archivos.items():
        exigir(f == Path(f).name and datos["cotejado"], f)
        local = carpeta / f
        if publico:
            b = descargar(api + "/files/" + f + "/content")[0]
            vista = r["files"]["entries"][f]
            exigir(vista["checksum"] == "md5:" + datos["md5"] and vista["size"] == len(b), f)
            if local.exists():
                exigir(local.read_bytes() == b, f)
        elif local.is_file():
            b = local.read_bytes()
        else:
            exigir(f.endswith(".zip"), f)
            b = None  # Git conserva el suplemento extraído.
        if b is not None:
            exigir(len(b) == datos["bytes"] and md5(b).hexdigest() == datos["md5"], f)
            exigir(sha256(b).hexdigest() == datos["sha256"], f)
        if f.endswith(".pdf"):
            exigir(b.startswith(b"%PDF-"), f)
            continue
        fuentes = carpeta / "supplement"
        indice = fuentes / "SHA256SUMS.txt"
        lineas = indice.read_text(encoding="utf-8").splitlines()
        lista = dict(linea.split("  ", 1)[::-1] for linea in lineas)
        exigir(lista and len(lista) == len(lineas), indice)
        exigir(doi in (fuentes / "README.md").read_text(encoding="utf-8"), doi)
        for ruta, huella in lista.items():
            origen = (fuentes / ruta).resolve()
            exigir(origen.is_relative_to(fuentes.resolve()), ruta)
            exigir(sha256(origen.read_bytes()).hexdigest() == huella, ruta)
        if b is not None:
            with ZipFile(BytesIO(b)) as z:
                prefijo = Path(f).stem + "/"
                nombres = [x for x in z.namelist() if not x.endswith("/")]
                exigir(len(nombres) == len(lista) + 1, f)
                for ruta in [*lista, indice.name]:
                    exigir(z.read(prefijo + ruta) == (fuentes / ruta).read_bytes(), ruta)
    return f"{doi}  {nombre}  {len(lista)} huellas internas"


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--publico", action="store_true", help="Verifica también las descargas anónimas y los DOI de versión")
    args = parser.parse_args()
    with ThreadPoolExecutor(max_workers=2) as pool:
        for linea in pool.map(lambda nombre: comprobar(nombre, args.publico), NOMBRES):
            print(linea, flush=True)
