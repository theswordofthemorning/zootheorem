"""Reconstruye el suplemento del Ratón desde su lista de archivos y huellas."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


def preparar():
    base = Path(__file__).resolve().parent
    manifiesto = base / "SHA256SUMS.txt"
    nombres = [fila.split("  ", 1)[1] for fila in manifiesto.read_text().splitlines()]
    assert len(set(nombres)) == len(nombres) == 40
    salida = base / "said-duran-2026-merging-smaller-supplement.zip"
    with ZipFile(salida.with_suffix(".tmp"), "w") as paquete:
        for nombre in sorted(nombres + [manifiesto.name]):
            contenido = (base / nombre).read_bytes()
            if nombre != manifiesto.name:
                assert f"{sha256(contenido).hexdigest()}  {nombre}\n" in manifiesto.read_text(), nombre
            ficha = ZipInfo(nombre, (2026, 12, 13, 0, 0, 0))
            ficha.external_attr = 0o100644 << 16
            paquete.writestr(ficha, contenido, compress_type=ZIP_DEFLATED, compresslevel=9)
    salida.with_suffix(".tmp").replace(salida)


if __name__ == "__main__":
    preparar()
