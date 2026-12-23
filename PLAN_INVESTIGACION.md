# Current plan — 2026-09-17

**Status 22-12-2026: research closed.** Omar declared Phase 5 the last
attempt: igualdad identitaria, the 45-step network and the map. His thesis
is documented with its evidence and its wall in
[IGUALDAD_IDENTITARIA_INFINITO_A_FINITO_20261222.md](drafts/IGUALDAD_IDENTITARIA_INFINITO_A_FINITO_20261222.md): igualdad identitaria turns the infinite into
the finite, and the answer appears inside that reduction. The two Phase 5
papers were published on 22-12 as 10.5281/zenodo.25530793 and
10.5281/zenodo.25530845 ([records](zenodo/fase5_20261222/LEEME.md)). The
target and work queue below are the plan of 17-09, kept for reference.

**Target:** `phi=lim a(n)/2^n=1`, where a(n) counts balanced merging
classes by step n for T=A014682. For their union F,
`lower natural density(F)>=phi`. Equality of those limits needs another
argument; finite equal heights additionally require convergence and
control of first arrival at 1. This is not a proof of Collatz.

## Work queue

| Step | Status and completion criterion |
|---|---|
| P0: coherence | Repository corrections and verifiers completed; OEIS corrections rewritten on 10-12; A398793–A398794 published 17-12, A398792 published 20-12 (#19), A398795 waits; new A403797 and A403798 rejected 20-12 (Collatz-like, no peer-reviewed reference) |
| **P1: full clock, next** | Add k=0,1 boundary segments to the interior excursion bound; specify entrance, exit and restart times and prove a global bound |
| P2: exit window | For `u_tau=Pi_tau*u0+W_tau`, u0=c/9, prove `P(abs(W_tau)<=M given tau>T(c))>=p>0` uniformly on a declared domain, with fixed M and declared logarithmic horizon; or exhibit a family refuting uniformity |
| P3: absorption | Control actual starts and prove divergence of conditional success probabilities; justify strong Markov and conditional Borel–Cantelli without circularity |
| P4: publish | Update both plans and the laboratory registry when a piece closes or fails |

The laboratory has a written bound
`P_(2,c)(tau>t)<=C sqrt(log(t+2)/(t+1))`, uniform in integer c;
tau is first arrival at k=1, not fusion. Boundary times remain open.
The product Pi is controlled; W at exit is not. Fixed-time moments
and a forward harmonic change of law do not settle this conditioning.
Erizas excludes uniform contraction over all scales and late times;
local review 12's suggested O(n) clock is not adopted as a theorem.

Detailed proofs and next action live in the separate laboratory's
`ESTADO_INVESTIGACION.md` and `depuracion/coherencia20260913/Matematica.md`,
§3–4. Do not load its historical summaries to start. P2 experiments must
separate survival, exit and censoring, and include signed and adversarial starts.

## Publication handoff

**OEIS on 09-12:** My Drafts (0), so all three edit slots are free.
A398792–A398795 are published; A398792 is still at revision #11 (23-08).
Published since, all with `%A _Omar Said_`:

- A400486 and A400487 (27-09).
- A400983 (11-10), the meeting time of A078417 pairs. Its 10 000-term
  b-file was added on 10-12 (#12).
- A400985 (11-10).

A399819–A399821 were **rejected on 24-09** (NOGI; arbitrary fixed count of
opposite-parity positions) and recycled: never cite them. Their strata data
remain valid without an A-number
([analysis](drafts/REVISION_20260917_TARDE.md)).
The corrections to A398792–A398795 were rewritten on 10-12 after
Corollary C of preprint I
([CORRECCIONES_OEIS_20261210.md](drafts/CORRECCIONES_OEIS_20261210.md)).
On 17-12 Irvine published A398793 and A398794, and on 20-12 A398792 (#19).
A403797 and A403798, two new entries submitted on 17-12, were rejected on
20-12 under OEIS's new rule: Collatz-like sequences need a peer-reviewed
reference. State in [ARSENAL](drafts/ARSENAL.md).

**Two machines (since 20-12):** Codex A works on this PC and Codex B on
the HP Victus. How they are linked, how to rebuild the link and the work
mode: [DOS_EQUIPOS.md](drafts/DOS_EQUIPOS.md).

**History of the 6800 padres (20-12):** from 589824 families to 6800
padres, and their coverage in phase 4 step by step:
[HISTORIA_6800_PADRES.md](drafts/HISTORIA_6800_PADRES.md).

**External citations of the 27-09 preprints:** 12 works by Leen,
Petojević–Tamura, Ladin, Cerdá Bennassar and Frinkle–Nikzad, plus Lean ports
in open-math-agents: [register](drafts/CITAS_EXTERNAS_20261209.md). These are
attributions, not audits. OEIS acceptance does not establish the asymptotic
argument.

Keep this plan short: replace outdated status and link detailed work.
The [previous full plan](archivo/contexto_20260913/PLAN_INVESTIGACION.md.txt)
is preserved for lookup. Both repos matched origin/main at session start.
The user requested commit and push to close this review. Future OEIS work
uses [the documented submission procedure](drafts/PROCEDIMIENTO_OEIS.md).
- Zenodo series from this repository: status, files, pending work and the
  split from Codex's laboratory are in [zenodo/LEEME.md](zenodo/LEEME.md).
  - Published on 09-12: Ocelotas (IV), 10.5281/zenodo.25028197, and the
    Lean archive 2.0.0, 10.5281/zenodo.25028395.
  - Published on 10-12: the Gao note crediting Leen, 25058809; the
    (qx+r)/2 maps, 25061681; and injective orbits, 25071970.
  - The Lean behind the injective-orbits paper, the Gao note and Ocelotas
    was recompiled on 10-12 with no `sorry` and standard axioms only
    ([records](zenodo/verificacion_lean/LEEME.md)).
    - 718 modules at `25eb691` were compiled from scratch.
    - Ocelotas at `ccedd6cfd3ff` reused 670 byte-identical modules from
      that build and compiled 27.
  - Ratón (Phase 2) published on 13-12, [10.5281/zenodo.25173189](https://doi.org/10.5281/zenodo.25173189).
    The two public downloads match the local copies. Its files were pushed
    to GitHub on 17-12, together with those of Gatas y Ratón.
  - Gatas y Ratón published on 15-12, [10.5281/zenodo.25220569](https://doi.org/10.5281/zenodo.25220569).
    [Reproduction notes](zenodo/gatas_raton/supplement/README.md) distinguish the
    Lean results from the written rotation argument. Both public downloads verified.
  - Phase 3 of the Zorro (Codex) published on 17-12, [10.5281/zenodo.25330581](https://doi.org/10.5281/zenodo.25330581).
    Files in [zenodo/zorro/](zenodo/zorro/), taken from the laboratory at
    `91f5fc7`; their checksums match the public record.
  - [Five preprints published on 21-12](zenodo/cosecha_20261221/LEEME.md) cover
    deadlines, first meetings, inverse gain, synchronized blocks and relative clocks.
    All five public PDFs and all five supplements match the local copies.
  - [Two Phase 5 papers published on 22-12](zenodo/fase5_20261222/LEEME.md):
    the walls (25530793) and the three floors (25530845), with one shared
    supplement. All four public downloads match the local copies.
