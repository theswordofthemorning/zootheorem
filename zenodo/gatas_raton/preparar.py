"""Preparar el suplemento de Gatas y Ratón. Ejecutar desde esta carpeta."""
from pathlib import Path
from hashlib import sha256, md5
from zipfile import ZipFile, ZIP_DEFLATED
import re

base = Path('supplement')
lista = (base/'order.txt').read_text().splitlines()
assert len(lista) == len(set(lista)) == 49 and lista[-1] == 'Paper'
ficheros = ['README.md', 'LICENSE-code.txt', 'four_steps.tex', 'lean-toolchain',
            'check.sh', 'check.py', 'order.txt', 'lean-output.txt', 'python-output.txt']
ficheros += [f'lean/{nombre}.lean' for nombre in lista]
salida = (base/'lean-output.txt').read_text()
assert lista == re.findall(r'^Checking (\w+)$', salida, re.M)
assert not re.search('sorry|warning|error|native_decide', salida, re.I)
for axiomas in re.findall(r'depends on axioms: \[(.+?)\]', salida):
    assert set(axiomas.split(', ')) <= {'propext', 'Classical.choice', 'Quot.sound'}
for nombre in lista:
    datos = (base/f'lean/{nombre}.lean').read_text()
    assert not re.search(r'\b(sorry|axiom|native_decide|unsafe|admit|extern)\b|/home/|/tmp/|\w+@\w+\.', datos)
for nombre in ('peak','obstruction','deadlines','physical','size'):
    assert f"'Paper.{nombre}' depends on axioms" in salida
suma = ''.join(f'{sha256((base/f).read_bytes()).hexdigest()}  {f}\n' for f in sorted(ficheros))
(base/'SHA256SUMS.txt').write_text(suma, encoding='utf8')
prefijo = 'said-duran-2026-four-steps'
archivo = Path(prefijo+'-supplement.zip')
with ZipFile(archivo,'w',compression=ZIP_DEFLATED,compresslevel=9) as z:
    for f in sorted(ficheros+['SHA256SUMS.txt']):
        z.write(base/f, 'four-steps/'+f)
for f in (Path(prefijo+'.pdf'),archivo):
    datos = f.read_bytes()
    print(f.name, len(datos), md5(datos).hexdigest(), sha256(datos).hexdigest())
