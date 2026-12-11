#!/usr/bin/env bash
# Rebuilds the parts of the Lean archive 2.0.0 from the laboratory's commit
# 25eb691 (23-11-2026, the last push): every Lean file and the folders that
# contain them, minus one folder of private correspondence, plus the README,
# the licence and the checks of version 1.0.0. It only reads the laboratory
# (git archive). Every part stays under 9.5 MB, below the 10 MB limit of the
# browser upload tool.
# Usage: bash armar_archivos.sh [parts for the Ocelotas modules, default 3]
set -euo pipefail
LAB=/home/omar/Escritorio/conjeturadecollazpython
COMMIT=25eb691dae7656cbe6a4b02f99a95d189d6af314
AQUI=$(cd "$(dirname "$0")" && pwd)
N=said-duran-collatz-lean-2.0.0
PARTES_CST=${1:-3}
LIMITE=9500000
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
mkdir -p "$TMP/$N"
RAIZ=$(git -C "$LAB" --no-optional-locks ls-tree --name-only "$COMMIT" | grep '\.lean$')
git -C "$LAB" --no-optional-locks archive "$COMMIT" \
  depuracion/gao20260920 depuracion/frente20260910 depuracion/cst20260930 \
  depuracion/perdices20261007 depuracion/perdices20261025 depuracion/perdices20261026 \
  depuracion/casa20261004 depuracion/casa20261005_recuperada \
  depuracion/pandas20260930 depuracion/nashida20260928 depuracion/jinetas20261010 \
  depuracion/judas20261016 depuracion/lean depuracion/exploracionriemann20261122 \
  revision10_adv1 $RAIZ | tar -x -C "$TMP/$N"
# Private correspondence stays out.
rm -rf "$TMP/$N/depuracion/cst20260930/revision_rozier_20261016"
cp "$AQUI/README_archivo.md" "$TMP/$N/README.md"
V1="$LAB/papers/zenodo/said-duran-collatz-lean-1.0.0.zip"
unzip -p "$V1" said-duran-collatz-lean-1.0.0/LICENSE > "$TMP/$N/LICENSE"
unzip -q "$V1" 'said-duran-collatz-lean-1.0.0/checks/*' -d "$TMP/v1"
mv "$TMP/v1/said-duran-collatz-lean-1.0.0/checks" "$TMP/$N/checks"
cd "$TMP"
find "$N" -type f | LC_ALL=C sort > todos.txt
grep -E "^$N/depuracion/cst20260930/[^/]+\.lean\$" todos.txt > cst.txt
grep -vE "^$N/depuracion/cst20260930/[^/]+\.lean\$" todos.txt > parte1.txt
# The Ocelotas modules, in name order, in PARTES_CST groups of similar raw size.
python3 -I - "$PARTES_CST" <<'EOF'
import os, sys
k = int(sys.argv[1])
fs = open("cst.txt").read().split()
tot = sum(os.path.getsize(f) for f in fs)
grupo, acum, grupos = 0, 0, [[] for _ in range(k)]
for f in fs:
    s = os.path.getsize(f)
    if grupo < k - 1 and acum + s / 2 > tot * (grupo + 1) / k:
        grupo += 1
    grupos[grupo].append(f)
    acum += s
for i, g in enumerate(grupos):
    open(f"parte{i + 2}.txt", "w").write("\n".join(g) + "\n")
EOF
TOTAL=$((PARTES_CST + 1))
for p in $(seq 2 "$TOTAL"); do printf '%s\n%s\n' "$N/LICENSE" "$N/README.md" >> "parte$p.txt"; done
rm -f "$AQUI/$N"-part*.tar.xz
pids=()
for p in $(seq 1 "$TOTAL"); do
  ( tar --no-recursion --owner=0 --group=0 --numeric-owner \
        --mtime='2026-11-23 00:02:44' -cf - -T "parte$p.txt" \
      | xz -9e -T1 > "$AQUI/$N-part$p-of-$TOTAL.tar.xz" ) &
  pids+=($!)
done
for pid in "${pids[@]}"; do wait "$pid"; done
for p in $(seq 1 "$TOTAL"); do
  tam=$(stat -c %s "$AQUI/$N-part$p-of-$TOTAL.tar.xz")
  echo "parte $p: $(wc -l < "parte$p.txt") ficheros, $tam bytes"
  [ "$tam" -lt "$LIMITE" ] || { echo "la parte $p supera el límite: repetir con más partes"; exit 1; }
done
echo "ficheros distintos: $(cat parte*.txt | sort -u | wc -l) de $(wc -l < todos.txt)"
cd "$AQUI" && md5sum "$N"-part*-of-"$TOTAL".tar.xz && sha256sum "$N"-part*-of-"$TOTAL".tar.xz
