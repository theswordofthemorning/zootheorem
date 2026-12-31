# OEIS: working checklist — 09-12-2026

Use this file only for OEIS work. Research continues from
[PLAN_INVESTIGACION.md](../PLAN_INVESTIGACION.md).

## Last recorded state

State on 17-12 (checked live: `My Drafts (3)`): Irvine **published
A398793 (#19) and A398794 (#16)**. The two freed slots went the same day to
two new entries, **A403797** and **A403798**. With A398792 #18, all three
drafts are `proposed`, so **no slot is free**. Details:
[oeis_20261217/LEEME.md](oeis_20261217/LEEME.md).

**20-12, public histories:** Jason Yuen cut the DATA lines of A403797 and
A403798 (from 324 and 311 to 263 and 260 characters), changed nothing
else, left no comment and returned both to `proposed`. A398792 is still at
#18 and A398795 at #6. No other entry of ours changed after 17-12.

**20-12, 17:25 Chile: warning on A403798.** Michael S. Branicky wrote in
the discussion that new rules apply to Collatz-type sequences. The rule
is on the wiki page
[What if I have an idea for new sequences](https://oeis.org/wiki/What_if_I_have_an_idea_for_new_sequences),
last edited 15-12-2026:

* Collatz-type sequences, and sequences derived from them, need a
  peer-reviewed document that contains the sequence or its formula.
* This applies to accounts with 5 or fewer edit slots. We have 3.
* Repeated submissions without such a reference can cost edit slots or
  block the account.

A403797 cites only Zenodo 25220569, and A403798 cites no peer-reviewed
work either. Both remain `proposed` at #6. There is no comment on A403797
yet. **Do not submit new Collatz sequences without asking Omar.**

At 18:14 Chile, with Omar's approval, a single note was added to the
A403798 discussion. Nothing was saved to the entry, and the status stayed
`proposed`. The note:

> Thanks, and sorry: I wasn't aware of the new rule and didn't mean to
> cause any trouble. A403797 and A403798 rest only on Zenodo preprints,
> with no peer-reviewed reference yet, so please feel free to recycle
> them. I won't submit further Collatz-related sequences until there is a
> peer-reviewed source.

**20-12, 19:03–19:06 Chile: outcome.** Both new drafts were rejected with
the comment "Collatz-like without peer-reviewed document": A403797 by
Sean A. Irvine (the number is now `recycled`) and A403798 by Michael S.
Branicky. In the same minutes Irvine published our A398792 changes as #19.
The published entry keeps the comment that a(n)/2^n -> 1 is Corollary C of
the Lean-verified preprint 23003524. The emails mention no cut in edit
slots and no block.

| Entry | Last observed state | Data indices | Full offset |
|---|---|---|---|
| A398792–A398795 | A398793 #19 and A398794 #16 published 17-12 with our corrections; A398792 #19 published 20-12; A398795 #6, correction waits | See entries | — |
| A400486 | Published 27-09, #12; a(29)–a(32) added by Irvine and Yunjae Lee | 1..32 | 1,5 |
| A400487 | Published 27-09, #13; a(27)–a(32) added by Irvine and Yunjae Lee | 1..32 | 1,4 |
| A400983 | Published 11-10; #12 (10-12) adds the b-file n = 1..10000 | 1..87 shown | 1,1 |
| A400985 | Published 11-10, #9; a(32) added by Yunjae Lee | 1..32 | 1,4 |
| A403797 | **Rejected 20-12** (needs a peer-reviewed reference), number recycled. Submitted 17-12; 20-12 Jason Yuen trimmed DATA to 911 and the PROG call to `A(911)`; b-file n = 1..6240 | 1..54 shown | 1,1 |
| A403798 | **Rejected 20-12** (needs a peer-reviewed reference). Submitted 17-12; 20-12 Jason Yuen trimmed DATA to a(51) = 9949; b-file n = 3..435 | 3..51 shown | 3,1 |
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
**12-12:** Jason Yuen removed from A398792 the four REFERENCES lines that
repeated LINKS (Barina, Gao, Garner, Terras), added "2006-2012" to the
Lagarias link and a final period to the GitHub link, noted "No need to
mention the same article twice" and returned it to `proposed` (#18).
Nothing is asked; do not edit the draft. Server text:
[A398792_REVISION_18.md](oeis_20261212/A398792_REVISION_18.md).
**13-12, checked live:** no slot is free. A398792 #18, A398793 #17 and
A398794 #14 are `proposed`; the published revisions are still #11, #10
and #10 (A398795 #6), so no editor has approved them yet. Queue for freed
slots:
1. the A398795 correction with its `%E` line and its b-file in one edit
   (one slot, not two);
2. the first-meeting entry prepared on 10-12 (submitted 17-12 as A403798);
3. the A398794 b-file;

**17-12:** Sean A. Irvine published A398793 and A398794. Our comment texts
went in verbatim, with one exception: in A398793 he turned "Since
A398792(n)/2^n -> 1" into "If A398792(n)/2^n -> 1 (not established;
A398792(30)/2^30 is only about 0.43)". He also removed the `%E Comments
edited` line from both. On A398794 he wrote: "New enough I'll let you get
away with the comment changes." A398792 #18 was not edited. For queue item
1, Irvine's removals suggest leaving out the `%E` line. Of Codex's two
candidates of 15-12 (`depuracion/oeis20261215/` in the laboratory), the
visit from a smaller number before the descent was submitted as A403797. The
first visit date was not: for 2 <= n <= 10^5 it equals the dropping time
A126241(n) except at the 6240 terms of A403797 there. Submitted the same
evening with the user's go-ahead: A403797 (text
[PROPUESTA_VISITA_ANTES_DEL_DESCENSO.md](oeis_20261217/PROPUESTA_VISITA_ANTES_DEL_DESCENSO.md))
and A403798 (queue item 2). The saved server text of both matches the
prepared text; OEIS added only the b-file `%H` line and the keyword
`changed`. Both b-files are byte-identical to the local ones.

**Prepared 10-12** (in [oeis_20261210/](oeis_20261210/)):
- a new entry, the least term of A078417 for each value of A400983, with a
  b-file for n = 3..435 from an exhaustive search over m <= 10^9:
  [PROPUESTA_PRIMER_ENCUENTRO.md](oeis_20261210/PROPUESTA_PRIMER_ENCUENTRO.md);
  **submitted 17-12 as A403798**;
- not submitted: b-files to n = 40 for A398794 and A398795, citing doi:10.5281/zenodo.25061681:
  [BFILES_A398794_A398795.md](oeis_20261210/BFILES_A398794_A398795.md).
G,H remain reserve placeholders in A398XXX1.txt and A398XXX2.txt.
The 24-09 [meeting-time proposal](PROPUESTA_ENCUENTRO_20260924.md) became
A400983. Its b-file, published with #12 on 10-12, is identical to
`seqs/bfile_meeting_equal_height_3x1.txt` (10 000 terms; checked 17-12).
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
5. Use real cross-references; check what each link supports. A work given
   in LINKS with its URL is not repeated in REFERENCES. Search for
   duplicates on submission day; do not add historical “no results” comments.
6. Answer the specific editor questions. If the draft returned to editing,
   re-propose after the response and verify the resulting state.
   Use [the save/reply/propose procedure](PROCEDIMIENTO_OEIS.md), including
   Chrome UIA checks and the distinction between saving and resubmitting.

Historical rounds, correspondence and earlier procedures are preserved
in [the complete arsenal](../archivo/contexto_20260913/drafts__ARSENAL.md.txt).
Search `archivo/contexto_20260913/indice.tsv` from the repo root and read
only the relevant lines. Historical approval rules are not new authorization.
