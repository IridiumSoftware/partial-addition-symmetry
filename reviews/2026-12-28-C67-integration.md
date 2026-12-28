# Review: C67 in the note (Proposition (random finite sets))

Scope: the working copy of `note/partial-addition-symmetry.md` and row C67 of `claims.md`, on top of the commit "C67: literature review (integration)". The reviewer (claim-reviewer agent, read-only) ran nothing and was asked to work through the proof from the note alone before opening the row, the draft or the earlier reviews. The session that commissioned the review gave no opinion. The report is given in full; its quotations are from the text before the fixes. The last section is the session's.

## Report (claim-reviewer, 2026-12-28)

### Verdict

**C67 can be PROOF.** The proof in the note proves the stated Proposition: the explicit bound, and the bound with an absolute constant, both for all N ≥ 3 and 2 ≤ k ≤ N. I found no gap in Steps 1–5. There are eight findings. One (F1) is a sentence in Q8 that is false as written and should be fixed before commit. One (F2) overstates how a source was read. The other six are wording or bookkeeping.

I read the note's Proposition and proof and worked through them before opening the row, the draft or the two earlier reviews.

### The proof, step by step

| Step | Result |
| --- | --- |
| Statement | Sound. For N ≥ 3, log log N ≥ 0.094 > 0, so the bound is defined. The deterministic consequences need E finite and nonempty, which k ≥ 2 gives. |
| Step 1 | Sound. Equal keys force equal multiset sizes, and the size is ω′(a). For 1 and the powers of 2 the multiset is empty and ω′ = 0. If they collide in ω′ but v₂ separates them, that only makes the bound lossy. |
| Step 2 | Sound. The pair probability k(k − 1)/(N(N − 1)) is exact, including k = 2 and k = N (where it is 1). Σ B_m(B_m − 1)/2 ≤ N(M − 1)/2, and (M − 1)/(N − 1) ≤ M/N because M ≤ N. |
| Step 3 | Sound. B_m counts odd n with ω = m and even n with ω = m + 1. So M ≤ 2·max A_m, including m = 0. |
| Step 4, C₂ ≥ 1 | Sound. Lemma B's proof allows every large D. It also follows directly, since the right side does not decrease as C₂ grows, once log log N + C₂ ≥ 0. |
| Step 4, j ≥ L/2 | Sound. L ≥ 1 gives j ≥ 1/2, so j ≥ 1. The exponent j·log(L/j) + j − L equals the one in the note and is ≤ 0. 2πj ≥ πL gives the bound. |
| Step 4, j < L/2 | Sound. i = ⌊L⌋ works: it is 1 for 1 ≤ L < 2, and exceeds L − 1 ≥ L/2 for L ≥ 2. Then j < i, and the w_j do not decrease up to i. |
| Step 4, A₀ | Sound. A₀ = 1 ≤ A₁ for N ≥ 2, since n = 2 is counted. |
| Step 5 | Sound. (k(k − 1)/2)·2·C₁e^(C₂)/√(πL) is the stated bound. L ≥ log log N and k(k − 1) ≤ k² give the second form, with no "N large enough". |
| Constants | By hand: 1.95·e^4.096/√π ≈ 66.120. For k = 2 the bound is below 1 only if log log N > (2C₀)² − 4.096 ≈ 17,483.08, so "> 17,483" is a correct necessary condition. |
| Growth of k | Correct. k = o((log log N)^(1/4)) is equivalent to k²/√(log log N) → 0. |

### Verdict per item

1. **Note against row C67: match.** Same quantifiers, constants, consequences and corollary. The note does not exceed the proof. The row's "C = 66.2 is allowed" is correct.
2. **C24 and rigidity: nothing suggests that C67 bears on them.** I checked the Summary, the opening of Part A, both ends of "Refinement on certified sets", Related work, Q3 (b), Q8, Open checks, Implications and Appendix B. The disclaimers are explicit, but one sentence in Q8 is misworded (F1). The old sentence in Q3 (b), "No density or probability statement of this kind is proved here", has been removed. I found no other sentence in the note that C67 makes false. Rows C48, C56 and C64 have slightly stale pointers (F7).
3. **Tier: PROOF is honest.** The ledger allows PROOF with named LITERATURE inputs. The tier cell separates Hardy–Ramanujan (absolute constant) from Durkan's preprint (explicit constant only). The status names what is unchecked: Durkan unrefereed, Rosser–Schoenfeld not read, retyped copies, limited novelty search, human read pending. The test is labelled a sanity check.
4. **Citations: numbers and ranges match the literature review.**
   - Lemma B covers x ≥ 2 and ν ≥ 0, which is m ≥ 1 in the note, and it counts all integers, so B and not A is the right lemma.
   - Durkan's Theorem 1.2 covers x ≥ 2 and k ≥ 1, with 1.95 and 4.096.
   - Robbins covers n ≥ 1.
   - Babai–Erdős–Selkow is Theorem 1.2. Rosser–Schoenfeld is correctly marked not read.
   - Exceptions: F2, F3, F4.
5. **Sanity checks and C53: not presented as support.** The note never cites results/t1_weak.json, and does not connect C53 with C67. The row says "not evidence for the asymptotic statement" and no longer mentions C53. The row's figures match the stored JSON.
6. **Q3 (b): correct.** **Q8: the reasons are right.** {3} is pinned and {3, 5} is not, so pinning does not pass to supersets. The wording needs F1.

### Findings

**F1. Q8 drops the probability.** Affects correctness of one sentence, not the claim or its tier.
At fault: "It concerns a uniformly random set of k elements, with k fixed or growing very slowly, and shows that it is pinned; a finite set is never rigid, and a set can fail to be pinned although a subset of it is pinned (Non-monotonicity)."
As written, it says every such set is pinned. {3, 5} is not.
Fix: "It concerns a uniformly random k-element subset of \[1, N\], with k fixed or growing very slowly, and shows that it is pinned with probability tending to 1 as N → ∞; a finite set is never rigid, …"

**F2. The reference entry overstates how Hardy–Ramanujan was read.** Affects honesty about the source, not the tier.
At fault, in References: "(Read in the reprint in Ramanujan's *Collected Papers*, no. 35.)"
The review says it was a retyped copy of that volume, not compared with a scan. In row C67, "Lemma B read (a reprint)" has the same problem, though the status cell corrects it.
Fix: "(Read in a retyped copy of Ramanujan's *Collected Papers*, no. 35; not compared with a scan.)", and "(a retyped copy)" in the row.

**F3. Open checks omits the retyped copies.** Affects completeness of the open checks.
At fault: "The bound with an unspecified constant needs only Hardy and Ramanujan (1917)."
It also uses Robbins (1955). The row's status names the retyped copies, but the note does not.
Fix: "The bound with an unspecified constant needs only Hardy and Ramanujan (1917) and Stirling's lower bound (Robbins 1955); both were read in retyped copies, not scans."

**F4. The graph sentence goes slightly beyond what was read.** Wording.
At fault, in Related work: "That refinement separates the points of a typical finite structure is classical for graphs."
The review records that Babai–Erdős–Selkow do not mention colour refinement in the pages read, and that this reading of their result comes from later papers, through a search summary.
Fix: "For graphs, it is classical that a simple invariant separates the points of a typical finite structure." The next sentence can stay.

**F5. The preprint status is missing where the constant is used.** Wording.
At fault, in Step 4: "Durkan (2026, Theorem 1.2) gives C₁ = 1.95 and C₂ = 4.096."
The explicit bound is part of the Proposition, and a reader learns that it rests on a preprint only in Open checks and References.
Fix: "Durkan (2026, Theorem 1.2, a preprint) gives …; only the explicit bound uses this."

**F6. The section opening leaves out the model.** Wording.
At fault: "And a random finite set of fixed size is certified with probability tending to 1."
Fix: "And a random k-element subset of \[1, N\] is certified with probability tending to 1 as N → ∞, for fixed k."

**F7. Stale bookkeeping.** Wording.
- Rows C48, C56 and C64 do not list the Proposition (random finite sets) among the places that use them. C56 lists its citations explicitly, so it should be added there at least.
- drafts/2026-12-28-T1-weak.md, line 3, still says "Claim: C67 (CONJECTURE: the primary sources are not checked, and the explicit constant rests on a preprint read second-hand)". Its *Source check* says the PDFs were not read. Add a dated pointer to the literature review and the new tier, outside the frozen pre-registration section.
- Row C67 still says "review of the integrated text pending". Replace this with a reference to this review once F1 is fixed.

**F8. Older text, not caused by C67.** Optional.
At fault, in Implications: "Question 8 is the compressed-sensing lesson in arithmetic form: random designs identify generically, while structured ones can alias. That is why density does not decide the outcome."
The pre-edit note has the same text. For infinite random sets the first sentence is Conjecture C24, but it reads as a fact, and a reader may now take C67 as its support.
Fix: "…: if Conjecture C24 holds, random designs identify generically, …". The last sentence can rest on the examples instead: the powers of 2 and the Fibonacci numbers have similar density and opposite outcomes.

### Not checked

- I ran nothing. I read `test_C67_T1_weak_sanity` and looked up its headline values in results/t1_weak.json, but did not run it or read scripts/t1_weak.py. The arithmetic above is by hand.
- I opened none of the cited sources. For their content, and for the check of Durkan's proof, I rely on reviews/2026-12-28-literature-C67.md.
- I did not re-review C48 (beyond reading its proof), C56 or C64; Appendix C was not re-read for C56.
- I had no diff tool. I compared the old and new note by reading and searching the relevant passages, not line by line. I did not read all of the note: most of "Natural families" to the start of Part B, and most of Appendix C, were only searched for mentions of random, typical or generic sets.
- I made no novelty search.

### Files

- /Users/aarongreen/partial-addition-symmetry/note/partial-addition-symmetry.md
- /Users/aarongreen/partial-addition-symmetry/claims.md
- /Users/aarongreen/partial-addition-symmetry/reviews/2026-12-28-literature-C67.md
- /Users/aarongreen/partial-addition-symmetry/reviews/2026-12-28-proof-T1-weak.md
- /Users/aarongreen/partial-addition-symmetry/drafts/2026-12-28-T1-weak.md
- /Users/aarongreen/partial-addition-symmetry/tests/test_claims.py
- /Users/aarongreen/partial-addition-symmetry/results/t1_weak.json

## Fixes made (integration session, 2026-12-28)

- **F1–F6.** Fixed in the note, and in row C67 for F2, with the wording proposed.
- **F7.** Fixed: rows C48, C56 and C64 point to the Proposition; the draft has a dated update above its frozen section; the status of C67 cites this review.
- **F8.** "if Conjecture C24 holds" added. The last sentence of that paragraph is unchanged.
- The fixes were not sent back for a re-read. None touches a step of the proof; F5 adds a remark in Step 4.
- **Tier.** Raised from CONJECTURE to PROOF: Lemma B of Hardy and Ramanujan (1917) and Theorem 1.2 of Durkan (2026) were read and match their use, this review found no gap, and the status names what is unchecked.
- **Checks.** Full test suite before the fixes: 152 passed. The fixes change prose only; no test reads the note, the ledger or the draft.
