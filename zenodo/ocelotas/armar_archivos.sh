#!/usr/bin/env bash
# Rebuilds the code archives of the Ocelotas paper from the laboratory's
# commit ccedd6cfd3ff, the one cited in the paper's Data availability
# statement. It only reads the laboratory (git archive). It writes three
# .tar.xz files of under 10 MB each, the limit of the browser upload tool;
# the three are extracted into the same folder. Usage: bash armar_archivos.sh
set -euo pipefail
LAB=/home/omar/Escritorio/conjeturadecollazpython
COMMIT=ccedd6cfd3ff
AQUI=$(cd "$(dirname "$0")" && pwd)
N=said-duran-ocelotas-lean-ccedd6cfd3ff
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/$N"
git -C "$LAB" --no-optional-locks archive "$COMMIT" \
  depuracion/cst20260930 \
  depuracion/gao20260920/formal/lakefile.lean \
  depuracion/gao20260920/formal/lean-toolchain \
  depuracion/gao20260920/formal/lake-manifest.json \
  | tar -x -C "$TMP/$N"
cp "$AQUI/README_codigo.md" "$TMP/$N/README.md"
unzip -p "$LAB/papers/zenodo/said-duran-collatz-lean-1.0.0.zip" \
  said-duran-collatz-lean-1.0.0/LICENSE > "$TMP/$N/LICENSE"
cd "$TMP"
find "$N" -type f | LC_ALL=C sort > todos.txt
grep    'PrefijosAlto[^/]*\.lean$' todos.txt > alto.txt
grep -v 'PrefijosAlto[^/]*\.lean$' todos.txt > parte1.txt
mitad=$(( ($(wc -l < alto.txt) + 1) / 2 ))
head -n "$mitad" alto.txt > parte2.txt
tail -n +"$((mitad + 1))" alto.txt > parte3.txt
# README and LICENSE go in every part.
for p in 2 3; do printf '%s\n%s\n' "$N/LICENSE" "$N/README.md" >> parte$p.txt; done
for p in 1 2 3; do
  out="$AQUI/$N-part$p-of-3.tar.xz"
  tar --no-recursion --owner=0 --group=0 --numeric-owner \
      --mtime='2026-10-12 00:00:00' -cf - -T parte$p.txt \
    | xz -9e -T1 > "$out"
  echo "parte $p: $(wc -l < parte$p.txt) ficheros, $(stat -c %s "$out") bytes"
done
echo "ficheros distintos: $(cat parte1.txt parte2.txt parte3.txt | sort -u | wc -l) de $(wc -l < todos.txt)"
cd "$AQUI" && md5sum "$N"-part*-of-3.tar.xz && sha256sum "$N"-part*-of-3.tar.xz
