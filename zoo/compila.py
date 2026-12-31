"""Compila con Lean los archivos del laboratorio que no necesitan ninguna biblioteca.

    python3 zoo/compila.py --laboratorio RUTA          los 17
    python3 zoo/compila.py --laboratorio RUTA conejas  sólo los que lleven ese nombre
    python3 zoo/compila.py --laboratorio RUTA --en     en inglés

RUTA es un clon del laboratorio público. Hace falta el programa `lean` (https://lean-lang.org).
Sólo lee el clon: copia los archivos a una carpeta temporal y los compila allí, de cuatro en cuatro.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True

ARCHIVOS = [
    "aterrizajen2.lean", "cabras.lean", "cadenakc.lean", "conejas.lean", "contracciondegatas.lean", "espejoak.lean",
    "lecturaracha.lean", "lemasdeperras.lean", "recursionvertical.lean", "teoremadekomodo3.lean", "tortolas.lean",
    "unionpalabras.lean", "urracas.lean", "zoologico.lean", "depuracion/frente20260910/invariantes.lean",
    "depuracion/raton20261212/IgualdadIdentitaria.lean", "depuracion/raton20261212/Contraofensiva.lean",
]
FRASES = {
    "es": ("No encuentro el programa lean. Se instala desde https://lean-lang.org", "Ningún archivo se llama así.", "no puedo leer {f} en ese clon", "bien", "FALLA",
           "{n} de {t} archivos compilan sin errores ni huecos, en {s} s."),
    "en": ("I cannot find the lean program. Install it from https://lean-lang.org", "No file has that name.", "I cannot read {f} in that clone", "ok", "FAILS",
           "{n} of {t} files compile without errors or gaps, in {s} s."),
}


def compila(ruta):
    antes = time.time()
    r = subprocess.run(["lean", ruta.name], cwd=ruta.parent, capture_output=True, text=True)
    salida = r.stdout + r.stderr
    return r.returncode == 0 and not re.search(r"\berror\b|sorry", salida), time.time() - antes, salida


def main():
    p = argparse.ArgumentParser(description="Compila los archivos Lean que no necesitan bibliotecas.")
    p.add_argument("--laboratorio", type=Path, required=True, help="clon local del laboratorio público")
    p.add_argument("--en", action="store_true", help="in English")
    p.add_argument("nombres", nargs="*", help="parte del nombre de un archivo")
    o = p.parse_args()
    sin_lean, sin_nombre, sin_archivo, bien, falla, final = FRASES["en" if o.en else "es"]
    if not shutil.which("lean"):
        raise SystemExit(sin_lean)
    pedidos = [f for f in ARCHIVOS if not o.nombres or any(n.lower() in f.lower() for n in o.nombres)]
    if not pedidos:
        raise SystemExit(sin_nombre)
    version = json.loads((Path(__file__).resolve().parent / "censo.json").read_text(encoding="utf-8"))["commit"]
    inicio, buenos = time.time(), 0
    with tempfile.TemporaryDirectory() as carpeta:
        copias = []
        for i, f in enumerate(pedidos):
            r = subprocess.run(["git", "--no-optional-locks", "-C", str(o.laboratorio), "show", f"{version}:{f}"], capture_output=True)
            if r.returncode:
                raise SystemExit(sin_archivo.format(f=f))
            copia = Path(carpeta) / str(i) / Path(f).name
            copia.parent.mkdir()
            copia.write_bytes(r.stdout)
            copias.append(copia)
        with ThreadPoolExecutor(max_workers=4) as varios:
            grandes = sorted(copias, key=lambda c: -c.stat().st_size)
            encargos = {c: varios.submit(compila, c) for c in grandes}
            for f, copia in zip(pedidos, copias):
                vale, tarda, salida = encargos[copia].result()
                buenos += vale
                print(f"{'✓' if vale else '✗'} {f}  {bien if vale else falla}, {tarda:.1f} s")
                if not vale:
                    print(salida[:2000])
    print(final.format(n=buenos, t=len(pedidos), s=round(time.time() - inicio)))
    raise SystemExit(0 if buenos == len(pedidos) else 1)


if __name__ == "__main__":
    main()
