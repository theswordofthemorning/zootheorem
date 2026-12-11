# OEIS: working checklist — 09-12-2026

Use this file only for OEIS work. Research continues from
[PLAN_INVESTIGACION.md](../PLAN_INVESTIGACION.md).

## Last recorded state

State on 09-12: **My Drafts (0), three edit slots free.**

| Entry | Last observed state | Data indices | Full offset |
|---|---|---|---|
| A398792–A398795 | Published; A398792 still #11 (23-08), corrections unposted | See entries | — |
| A400486 | Published 27-09, #12; a(29)–a(32) added by Irvine and Yunjae Lee | 1..32 | 1,5 |
| A400487 | Published 27-09, #13; a(27)–a(32) added by Irvine and Yunjae Lee | 1..32 | 1,4 |
| A400983 | Published 11-10, #7; adds a comment absent from the draft (a(n) is never 4); **no b-file yet** | 1..87 shown | 1,1 |
| A400985 | Published 11-10, #9; a(32) added by Yunjae Lee | 1..32 | 1,4 |
| e8 (was A399819) | **Rejected 24-09, number recycled** | 9..29 | 9,2 |
| e10 (was A399820) | **Rejected 24-09, number recycled** | 11..29 | 11,2 |
| e12 (was A399821) | **Rejected 24-09, number recycled** | 13..29 | 13,2 |

Sean A. Irvine rejected the three on 24-09: NOGI, and in A399821 "the
presence of arbitrary constraints like 'exactly 12 positions' detract
from its general value". The numbers went back to the OEIS pool and will
be reassigned, so they must not be cited anywhere, including the names of
`seqs/b39981*.txt` and `seqs/b39982*.txt`, which still hold valid data
under a dead name. Full record: the laboratory's
`depuracion/oeis20260924/LEEME.md`. The data, offsets, examples and
programs were never disputed.

Irvine was answered earlier; Howroyd and Marcus were answered at 20:10
and 20:11 EDT on 17-09. All three resubmitted, revisions #12/#13/#11.
Reply and verification: [REVISION_20260917_TARDE.md](REVISION_20260917_TARDE.md).
Offsets and historical verification: [REVISION_20260913.md](REVISION_20260913.md).
[Corrections for A398792–A398795](CORRECCIONES_PUBLICADAS_20260917.md)
are still unposted on 09-12. The three-active-edit limit that blocked them
on 17-09 is free now. **10-12:** that text predates Corollary C of preprint I
(φ = 1). It was rewritten and re-verified as
[CORRECCIONES_OEIS_20261210.md](CORRECCIONES_OEIS_20261210.md), with the A400983 b-file. **Submitted 10-12:** A398792 #12, A398793 #11
and the A400983 b-file are `proposed` (My Drafts 3, no free slot). A398794
and A398795 wait for a slot. Same day: A400983 was published (#12) with its b-file. Michel Marcus asked to write
A398792(n) instead of A(n) in A398793; this was done in #14 and the entry is `proposed` again. A398794 #11 was
submitted in the freed slot; only A398795 still waits. Michel Marcus then asked for an edit line;
`%E Comments (extensively) edited by _Omar Said_, Dec 10 2026` was added to
A398792, A398793 and A398794, and all three are `proposed` again. A398795 must carry the
same line when it is submitted.
**Prepared 10-12, not submitted** (in [oeis_20261210/](oeis_20261210/)):
- a new entry, the least term of A078417 for each value of A400983, with a
  b-file for n = 3..435 from an exhaustive search over m <= 10^9:
  [PROPUESTA_PRIMER_ENCUENTRO.md](oeis_20261210/PROPUESTA_PRIMER_ENCUENTRO.md);
- b-files to n = 40 for A398794 and A398795, citing doi:10.5281/zenodo.25061681:
  [BFILES_A398794_A398795.md](oeis_20261210/BFILES_A398794_A398795.md).
G,H remain reserve placeholders in A398XXX1.txt and A398XXX2.txt.
The 24-09 [meeting-time proposal](PROPUESTA_ENCUENTRO_20260924.md) became
A400983. Its b-file is pending: `seqs/bfile_meeting_equal_height_3x1.txt`
(10 000 terms) matches the 87 terms shown; upload it as b400983.txt.
External citations and the Lean ports: [CITAS_EXTERNAS_20261209.md](CITAS_EXTERNAS_20261209.md).

## Before an authorized submission

1. Read the actual current draft and editor discussion; account limits and
   state may change. Do not allocate another number for a published entry.
2. Check data and examples with the relevant verifier. Direct validation
   of the high strata covers n<=20; later terms retain symbolic provenance.
3. Say “Collatz map (A014682)”; explain the mechanism plainly and what the
   sequence contributes, including its limit. Avoid “proved” as a badge;
   retain genuine qualifications such as a bounded verification range.
4. In COMMENTS, each line is one comment; avoid empty lines. The complete
   offset is `first index, position of first term with abs(a)>=2`.
   Examples must exhibit residues/trajectories, not restate the name.
5. Use real cross-references; check what each link supports. Search for
   duplicates on submission day; do not add historical “no results” comments.
6. Answer the specific editor questions. If the draft returned to editing,
   re-propose after the response and verify the resulting state.
   Use [the save/reply/propose procedure](PROCEDIMIENTO_OEIS.md), including
   Chrome UIA checks and the distinction between saving and resubmitting.

Historical rounds, correspondence and earlier procedures are preserved
in [the complete arsenal](../archivo/contexto_20260913/drafts__ARSENAL.md.txt).
Search `archivo/contexto_20260913/indice.tsv` from the repo root and read
only the relevant lines. Historical approval rules are not new authorization.
