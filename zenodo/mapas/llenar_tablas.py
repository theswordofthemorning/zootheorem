# llenar_tablas.py
#
# Fills the three tables of mapas_qxr.tex from conteo_mapas_salida.txt,
# between the markers %BEGIN TABLE_X and %END TABLE_X, so that no number
# in the tables is copied by hand. Rerun after rerunning conteo_mapas.py.
# Standard library only.

import re
import sys

SAL = sys.argv[1] if len(sys.argv) > 1 else "conteo_mapas_salida.txt"
TEX = sys.argv[2] if len(sys.argv) > 2 else "mapas_qxr.tex"

out = open(SAL).read()
seq = {int(q): list(map(int, a.split(", ")))
       for q, a in re.findall(r"^q=(\d+) r=1  n=1\.\.40\n  a: ([^\n]*)", out, re.M)}
assert sorted(seq) == [3, 5, 7] and all(len(v) == 40 for v in seq.values())
qrows = re.findall(r"^  q=\s*(\d+)  a=(\d+)  dens=([\d.]+)  first=(\w+)$", out, re.M)
rrows = re.findall(r"^  q=(\d+) r=\s*(-?\d+)  d=(\d+)  a=(\d+)  dens=([\d.]+)$", out, re.M)
assert len(qrows) == 17 and len(rrows) == 19


def num(n):
    s = str(n)
    if len(s) <= 4:
        return s
    g = []
    while s:
        g.append(s[-3:])
        s = s[:-3]
    return "\\,".join(reversed(g))


def fill(tex, key, body):
    pat = re.compile(r"(%%BEGIN TABLE_%s\n).*?(%%END TABLE_%s)" % (key, key), re.S)
    assert len(pat.findall(tex)) == 1
    return pat.sub(lambda m: m.group(1) + body + m.group(2), tex)


rows = []
for n in range(23, 41):
    a5, a7 = seq[5][n - 1], seq[7][n - 1]
    rows.append("%d & %s & %.6f & %s & %.6f\\\\" % (n, num(a5), a5 / 2.0 ** n, num(a7), a7 / 2.0 ** n))
t_new = r"""\begin{table}[ht]
\centering
\small
\begin{tabular}{@{}rrrrr@{}}
\toprule
$n$ & $a_{5,1}(n)$ & $a_{5,1}(n)/2^n$ & $a_{7,1}(n)$ & $a_{7,1}(n)/2^n$\\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\medskip
\caption{Terms of $a_{5,1}$ (A398794) and $a_{7,1}$ (A398795) for $23\le n\le40$. The terms with $n\le29$ are published (those with $23\le n\le29$ by S.~A.~Irvine) and agree with ours; the terms with $30\le n\le40$ are new. Densities are rounded.}\label{tab:new}
\end{table}
"""

rows = []
for q, a, d, first in qrows:
    q = int(q)
    if q == 1:
        continue
    mers = (q + 1) & q == 0
    bound = q.bit_length() + 1
    rows.append("%d%s & %d & %s & %s & %.9f\\\\" % (q, "$^*$" if mers else "", bound,
                first if first != "None" else "--", num(int(a)), float(d)))
t_q = r"""\begin{table}[ht]
\centering
\small
\begin{tabular}{@{}rrrrr@{}}
\toprule
$q$ & bound & first $n$ & $a_{q,1}(36)$ & $a_{q,1}(36)/2^{36}$\\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\medskip
\caption{The maps $(qx+1)/2$ for odd $3\le q\le33$ at $n=36$. ``Bound'' is $1+\lceil\log_2(q+1)\rceil$ from Theorem~\ref{thm:A}(b); ``first $n$'' is the least $n$ with $a_{q,1}(n)>0$, and -- means none up to $36$. The asterisk marks $q=2^j-1$. Densities are rounded.}\label{tab:q}
\end{table}
"""

rows = []
for q, r, d, a, dens in rrows:
    rows.append("%s & %s & %s & %s & %.6f\\\\" % (q, r, d, num(int(a)), float(dens)))
t_r = r"""\begin{table}[ht]
\centering
\small
\begin{tabular}{@{}rrrrr@{}}
\toprule
$q$ & $r$ & $d$ & $a_{q,r}(30)$ & $a_{q,r}(30)/2^{30}$\\
\midrule
""" + "\n".join(rows) + r"""
\bottomrule
\end{tabular}
\medskip
\caption{Other offsets at $n=30$. Here $d$ is the largest divisor of $r$ coprime to $q$; Theorem~\ref{thm:A}(a) gives $a_{q,r}\equiv0$ when $d>1$. Densities are rounded.}\label{tab:r}
\end{table}
"""

tex = open(TEX).read()
tex = fill(tex, "NEW", t_new)
tex = fill(tex, "Q", t_q)
tex = fill(tex, "R", t_r)
open(TEX, "w").write(tex)
print("tables filled from", SAL)
