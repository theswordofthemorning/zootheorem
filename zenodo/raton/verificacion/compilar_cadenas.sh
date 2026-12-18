#!/bin/sh
# Compile the chain-length bounds (Camaleonas.longitud_cadenas, duracion_por_familia,
# millon_copia) from the copy in ../laboratorio_13dic, outside the laboratory.
# Adapted from the laboratory's comprobar_cadenas.sh. Everything is written to a
# temporary folder; the Mathlib build is only read.
# Usage: sh compilar_cadenas.sh /path/to/.lake/packages
set -eu
aqui=$(cd "$(dirname "$0")" && pwd)
copia="$aqui/../laboratorio_13dic/depuracion/raton20261212"
paquetes=$(cd "${1:?folder .lake/packages of a Mathlib build for Lean 4.32.2}" && pwd)
lean=${LEAN:-lean}
temporal=$(mktemp -d)
trap 'rm -rf "$temporal"' EXIT
export LEAN_PATH="$temporal"
"$lean" --version | tee "$temporal/axiomas.txt"
python3 -I -B "$copia/cadenas/extraer_base.py" --salida "$temporal/CuentaCamaleonas.lean"
(cd "$temporal" && "$lean" -o CuentaCamaleonas.olean CuentaCamaleonas.lean)
for paquete in "$paquetes"/*; do
    if test -d "$paquete/.lake/build/lib/lean"; then
        LEAN_PATH="$LEAN_PATH:$paquete/.lake/build/lib/lean"
    fi
done
revisar() {
    carpeta="$1"
    nombre="$2"
    (cd "$copia/$carpeta" && "$lean" -o "$temporal/$nombre.olean" "$nombre.lean") \
        > "$temporal/$nombre.log" 2>&1 || { cat "$temporal/$nombre.log"; exit 1; }
    if grep -E 'sorryAx|error:|warning:' "$temporal/$nombre.log"; then exit 1; fi
    tee -a "$temporal/axiomas.txt" < "$temporal/$nombre.log"
}
revisar ciclos BandasLog
for modulo in BloqueCopia AlturaCopia ParejaCopia DuracionCopia TasasCopia ProductoCopia MillonCopia; do
    revisar cadenas "$modulo"
done
grep -E "^'Camaleonas\.(longitud_cadenas|duracion_por_familia|millon_copia)' depends" "$temporal/axiomas.txt"
grep -c 'sorry' "$copia"/cadenas/*.lean "$copia"/ciclos/BandasLog.lean | grep -v ':0$' || echo "no sorry in sources"
