Merging with smaller numbers in the Collatz problem: a Lean-verified residue-class certificate and an obstruction from the negative cycles
Omar Javier Said Duran, ORCID 0009-0009-1418-2558. December 2026.

The PDF contains the mathematics. This archive contains the TeX source, the Lean files, the laboratory programs, and the independent checks written for the paper, with their outputs. SHA256SUMS.txt covers every other file in this archive. Run sha256sum -c SHA256SUMS.txt from the extracted directory.

CONTENTS

merging_smaller.tex
    Source of the PDF.
laboratorio/depuracion/raton20261212/
    Files from commit 50f9c00 (12 December 2026) of the laboratory repository
    https://github.com/theswordofthemorning/conjeturadecollazpython
    IgualdadIdentitaria.lean   merging relation, Theorem 3.3, Theorem A
    Contraofensiva.lean        certificate of depth 16, Theorem B
    certificado.py             writes Contraofensiva.lean
    contraofensiva.py          search for rules (used by the two programs below)
    rebeldes_eternos.py        search behind Theorem C and Proposition 7.1
    verificar_gemelos.py       small examples
laboratorio_13dic/depuracion/raton20261212/
    Laboratory files of 13 December 2026, not yet in a public commit
    (Theorem D and Corollary 7.4). The modules in cadenas/ and ciclos/ are
    compiled. The six files at the top are sources: they import other
    laboratory modules, so cadenas/extraer_base.py copies the declarations
    the proof needs into one module before compiling.
laboratorio_sha256_50f9c00.txt, laboratorio_13dic_sha256.txt
    SHA-256 of these copies, taken when they were copied.
verificacion/
    Programs written for this paper (standard library only) and their outputs:
    recuento_independiente.py  independent recount of the certificate
    cotejos.py                 finite checks of the examples, cycles, Theorem C
                               (a <= 60), Proposition 7.1, the 17 pieces of 27
                               the arithmetic of Corollary 7.4,
                               the distinct residues and the exponent table
    compilar_cadenas.sh        compiles the modules of Theorem D
    lista_abiertas_lean_eval.txt  the 6815 open residues, as printed by Lean
    abiertas16_independiente.txt  the same list from recuento_independiente.py
    salida_*.txt               outputs of the runs below

Identifiers are in Spanish: Identicos = merging relation; LeyDeOmar = merging
law (1.1); regla = rule; abierta = open class; bajada = descent; visita =
visit; antepasado = ancestor; Tramo = piece; Sigue = copies; fases = the
fifteen points of the negative cycles, with signs reversed; Camaleonas =
chains of copies; fantasma = a point of a negative cycle.

1. PYTHON CHECKS (Python 3.10 or later). From the extracted directory:

   python3 -I -B verificacion/cotejos.py                       # under 1 s
   python3 -I -B verificacion/recuento_independiente.py 16     # 0.6 s: 2296 rules, 6815 open
   python3 -I -B verificacion/recuento_independiente.py 22     # about 20 s on 12 cores: 261750 open
   python3 -I -B verificacion/recuento_independiente.py 22 late
   python3 -I -B verificacion/recuento_independiente.py 22 descent
   cd laboratorio/depuracion/raton20261212 && python3 -B rebeldes_eternos.py

   rebeldes_eternos.py imports contraofensiva.py from its own folder, so it
   is run from there and without -I.

   To recover the open list, append open=abiertas22.txt to the independent
   depth-22 command. Its SHA-256 (one integer per line, ascending, LF) is
   cdff78ea61d2c140644930951d700210755f68ddee5e9668e0d2e4b27b20b605.
   The original laboratory computation gives the identical sorted list.
   From laboratorio/depuracion/raton20261212 run

   python3 -B -c 'import contraofensiva as c; a,M=c.campana(22,2); print(*sorted(a),sep="\n",file=open("laboratorio22.txt","w"))'

   The comparison uses the default of three doublings. There are no
   exceptional initial members to check at these depths.

2. REGENERATING THE CERTIFICATE. certificado.py rewrites Contraofensiva.lean
   in its own folder. In a copy of laboratorio/depuracion/raton20261212:

   python3 -B certificado.py          # about 2 s
   sha256sum Contraofensiva.lean

   The result is identical to the deposited file:
   6142e52563e5752c988a0701b4271a47daaa736afb69c959b4ff75aa9b73c03a

3. LEAN, THEOREMS A AND B. Lean 4.32.2, no Mathlib, no imports:

   lean laboratorio/depuracion/raton20261212/IgualdadIdentitaria.lean   # about 1 s
   lean laboratorio/depuracion/raton20261212/Contraofensiva.lean        # about 34 s, 2 GB

   #print axioms shows at most propext and Quot.sound. The certificate is
   checked with decide +kernel. To print the residue list, append the line
   #eval IgualdadIdentitaria.listaAbiertas
   to a temporary copy of Contraofensiva.lean and run lean on it. The
   kernel checks list length and the reduction. Section F of cotejos.py
   checks distinctness, range and equality of the sorted lists.

4. LEAN, THEOREM D AND COROLLARY 7.4. Lean 4.32.2 and a built Mathlib at
   commit 905b95818eb32af7874a58b427f50c1711a5e96c. Give the .lake/packages
   folder of that build:

   LEAN=/path/to/lean sh verificacion/compilar_cadenas.sh /path/to/project/.lake/packages

   The script writes only to a temporary folder (about 40 s, 2.7 GB). It
   prints the axioms of Camaleonas.longitud_cadenas, duracion_por_familia and
   millon_copia (propext, Classical.choice, Quot.sound) and checks that the
   sources contain no sorry.

LICENSES. Manuscript, TeX source, notes and tables: CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/). Python, shell and Lean
sources: Apache License 2.0, included in LICENSE-code.txt.
