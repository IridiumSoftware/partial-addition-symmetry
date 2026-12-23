# Review: integration of C60–C63 and the refutation of C46 (claim-reviewer, 2026-12-22)

Scope: the uncommitted integration edits. claims.md: the "Refuted conjectures" convention and rows C27, C44, C46, C50, C54, C58, C60–C64. Note: Question 3, first sub-item, and the chemistry paragraph in Implications. The report below is condensed from the reviewer's; the findings keep its numbering and marks. The reviewer had no shell, so it ran no tests and saw no git diff.

## Verdicts

- **C62: complete proof, yes.** The Proposition (uniform graph sets) proves the row's claim. The row's extra hypothesis, that no two vertices have two common neighbours, already follows from the distinctness of the q's.
- **C61, impossibility half: complete proof, yes**, for every graph with a 4-cycle. The three computed sets are kept apart from it.
- **C60:** COMPUTED is honest.
- **C64:** PROOF is honest: it is what the 2026-12-14 review proved, with the extension to G_E from 2026-12-19, and nothing new.
- **C50:** still CONJECTURE; its statement matches the 2026-12-19 review.
- No error that breaks a proof or a tier.

## Findings

1. **gap** (C50; note, "A second route"). "The constructions of the two theorems on finite groups, applied to a rigid regular graph" / "the C18/C36 encodings": only C18, Steps 1 and 2, takes a graph and gives a finite E. The second theorem (C32) gives an infinite E, and C36 takes a group, not a graph (for the trivial group it gives {3}). The slip is older than this session (draft of 2026-12-14, review of 2026-12-19).
2. **gap** (C46). `note/partial-addition-symmetry.tex` is stale and still presents C46 as open.
3. **minor** (C62, "At most eight classes"). "As a summand it has itself once": the code lists the pair (a, 2a) twice. The count is the same for every element of E, so the proof is unaffected.
4. **minor** (C61). "The edges meeting at v₂": for d ≥ 3 more edges meet there, and only the label sum is shared, not the sum in E + E.
5. **minor** (C63, C50). 12 vertices, 18 edges and 153 pairs are lower bounds, and the 12 is recalled, not cited. C50's "out of computational reach" is stronger than C63's "out of reach of `controlled.py`".
6. **minor** (C46, Check). "The sums of the C43 and C44 sets are generic" is too broad for C43, which contains designed sets.
7. **minor** (C46). Stale lines in drafts/2026-12-14-non-pinned.md ("C46 and C47 are open") and drafts/2026-12-14-pinning.md ("C46 implies it").

## Checked and found right

- C62: only the triangle is excluded; the sums are distinct and even; every signature component of `refine.py` was checked for equitability, for any e, f ≥ 1; the induction; the separation from stability; no empty class; H_E → Aut(X) well defined, injective and surjective; connectivity of X is never used.
- C61: needs neither regularity nor a particular e. The Frucht graph has a 4-cycle (from its LCF code).
- C60: the products, the eight adjacent q's, |P(E)| = 37, the order 60 and the orbits; `fastH` and `brute` read no colours.
- No row needs C46 to be true. C43, C47, C49, C53 and C55–C57, not edited, are not wrong; C56 lists C46 but means its proved case, which the C46 row redirects to C64 (2).
- The note nowhere says that refinement finds the orbits in general, keeps the 4-cycle obstruction apart from the finite-group constructions, and makes no novelty claim for the new material. 153 = C(18, 2) and 28 = C(8, 2).

## Not checked by the reviewer

- Whether C50's statement and tier are unchanged against HEAD, and whether the tests pass. Both were checked in the session (git diff; fast suite).
- Whether asymmetric cubic graphs without 4-cycles exist. The note and the C63 row say this was not checked.

## Fixes made

| # | Fix | Where |
| --- | --- | --- |
| 1 | Second route restricted to Steps 1 and 2 of the first theorem (C18), which give a finite E; confirmed against the theorem's text | note; C50 row |
| 2 | .tex and .pdf regenerated from the .md with `scripts/note_to_latex.py` (both are excluded from git) | note/ |
| 3 | "As a summand it is paired with itself, with …, and it is not itself a sum" (no multiplicity stated) | note |
| 4 | The two pairs of edges named; q is the odd part of p_(v₁) + p_(v₃) for both | note |
| 5 | "at least", and "a standard fact, not checked here"; C50 now says out of reach of `controlled.py` | note; C50 row |
| 6 | "the C44 sums are generic, and no C43 set was designed to defeat refinement" | C46 row |
| 7 | Dated remarks added | both drafts |

The fixes were not re-read by the reviewer. After the verdicts, the proof of C62 changed only in fix 3 and that of C61 only in fix 4.
