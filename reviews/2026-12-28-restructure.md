# Review: restructure of the note (d3200f2 to branch restructure-note)

Reviewer: claim-reviewer agent, 2026-12-28, in two passes. It had no shell and ran nothing. It compared the new note and ledger with copies of both at d3200f2 and with the diff. This file is a condensed record written by the main session. Line numbers are those of the note at 29b2cc9.

**Verdict: pass.** No theorem, proof or tier was changed in substance. First pass: no errors, 3 gaps, 11 minor findings. Second pass: all 14 resolved, one new wording slip, fixed afterwards.

| Check | First pass |
| --- | --- |
| 1. No claim lost, strengthened or weakened | pass once F1, F2 and F3 are fixed |
| 2. Every proof unchanged in substance | pass; one ambiguous reference (F4) |
| 3. Summary matches the tiers | pass; two wording points (F8, F9) |
| 4. Where column correct | pass; two pointers (F13, F14) |

## Findings and fixes

| # | Severity | Claim | Finding | Fix |
| --- | --- | --- | --- | --- |
| F1 | gap | C47 | L584: without "a criterion", the three conditions read as assertions about every H_E, which are false | stated as a criterion, for finite E that is not pinned |
| F2 | gap | C58, C64 | L53: "the literature search did not turn it up" now also covered colour refinement, which was not searched | limited to the first three subsections; says the search did not cover refinement |
| F3 | gap | C39 | L729: "for larger primes" is wrong; the 632 primes include 5 and 13 | reworded |
| F4 | minor | C32 | L379: "Step 1" now points to a proof in Appendix C | says so |
| F5 | minor | C49, C50, C53, C55 | L733: not all of Appendix B is a sanity check for a proof | separates sanity checks, the weak test of C50, and evidence |
| F6 | minor | C55 | L637: the test covers N ≤ 10⁴ only | says so; N = 10⁵ is in results/pinning.json |
| F7 | minor | C56 | L582: "finite nonempty" was only implied | restored |
| F8 | minor | C18, C32 | L7: "every finite symmetry" lacks "up to isomorphism" | "every finite group, up to isomorphism"; the slip this caused in the same sentence is fixed too |
| F9 | minor | C12, C13 | L7: some families rest on the literature | says so |
| F10 | minor | | L626: the ledger does not track every row of Open checks | "tracks those with a claim ID"; C21 added for Hasse |
| F11 | minor | C25 | L634: the Maurin row reopens a check that the ledger records as closed by the author | row dropped |
| F12 | minor | | L49: "distinguishing cost" is not used elsewhere, and sits badly with C59 | kept, since the author asked for the term; the entry now says that size alone does not decide the symmetry |
| F13 | minor | C33–C36 | "Q1" in the Where column means research question 1, not the note's Q1 | "Research question 1" in the four rows |
| F14 | minor | C43 | Where column omits Appendix B | added |

## Comparison by script (main session)

The reviewer compared the moved proofs by eye. A word-level comparison of all copied blocks with d3200f2 gives 339 identical non-blank lines. The other lines differ only in cross-references, headings, the search sentence of C44 (moved to Appendix B) and the contrast between the powers of 2 and the Fibonacci numbers (shortened, not part of a proof). In claims.md, a comparison by column shows changes in the Where column only, plus the Status of C52, C53 and C55 as the author approved.

## Noticed, not fixed

1. C49, Status: it says only the count for S8 is cited in the note. Appendix B now also cites the counts for S6, S7 and refinement. Fixed 2026-12-28, at the author's request.
2. C52, Claim: "4,588 pinned, 408 not" adds up to 4,996, not 4,999. By the reviewer, the test has 3 further pinned pairs, on which S2 fails, so 4,591 are pinned. Fixed 2026-12-28, at the author's request.
3. Implications, chemistry paragraph: "exactness is observed, not proved" for pinned E is too weak since C56. Fixed 2026-12-28, at the author's request.
4. "The bases theorem" is cited, but no statement in the note has that name. Fixed 2026-12-28, at the author's request: the statement of C19 now carries it.
