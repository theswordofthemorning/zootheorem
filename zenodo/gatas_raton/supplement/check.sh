#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
lean --version | grep 'version 4.32.2,'
export LEAN_PATH
LEAN_PATH="$(mktemp -d)"
trap 'rm -rf "$LEAN_PATH"' EXIT
cd lean
while read -r module; do
    printf 'Checking %s\n' "$module"
    lean -o "$LEAN_PATH/$module.olean" "$module.lean" > "$LEAN_PATH/$module.txt" 2>&1 || { cat "$LEAN_PATH/$module.txt"; exit 1; }
    cat "$LEAN_PATH/$module.txt"
    if grep -Eq 'sorryAx|uses .sorry.|native_decide|Lean.ofReduceBool|Lean.trustCompiler|declaration uses' "$LEAN_PATH/$module.txt"; then exit 2; fi
done < ../order.txt
