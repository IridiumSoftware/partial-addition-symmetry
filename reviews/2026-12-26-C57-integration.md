# Review: C57 in the note (Proposition, iterated conditions for pinned E)

Reviewer: claim-reviewer agent, 2026-12-26. Object: the working copy of `note/partial-addition-symmetry.md`, lines 112–162 and 638, and row C57 of `claims.md`. I had no shell. I ran no test, script or `git diff`, so "new text" means the line ranges named in the task.

## Verdict

**The note proves the statement in the Claim cell of row C57, for finite nonempty E and for all three of S6, S7 and S8.** I found no error and no gap in the mathematics. There are six minor findings: two about wording in the note, and four about other text that is now out of date. The row and the note must change together (finding 3).

| Item | Verdict |
| --- | --- |
| S6 | Correct and complete |
| S7 | Correct and complete |
| S8 | Correct and complete |
| Paragraph "S6 contains the conditions (1)–(5)" | Correct and proved; one trivial case is worded loosely (finding 1) |
| Question 3, item (b) | Correct, no overclaim; it understates the scope of C56 (finding 2) |
| Row C57, Claim cell | Matches what the note proves; one pointer is out of date (finding 3) |

On the mathematics, nothing I found stands against tier PROOF for C57. The human read is still pending, and the tier is the author's decision.

## Order of work

**Step A.** I read the note, lines 1–240 and 539–678, and all of `claims.md`. I worked the proof through from Lemmas 1, 3 and 4, the earlier Proposition and the new text, and reached the verdict on S6–S8 before opening anything in step B.

I was not blind to earlier outcomes. Row C57, which is under review, says that earlier reviews found the proof sound.

**Step B.** After the verdict I opened these files, all in one batch:

- the draft of 2026-12-25;
- `scripts/pinning.py`;
- the two named tests;
- both earlier reviews;
- search hits from `drafts/2026-12-14-pinning.md`.

After that I read `scripts/refine.py`, lines 1–42 of the old draft, and a few lines of the `.tex` file, `scripts/README.md` and `note/README.md`.

Step B did not change the verdict on the proof. It confirmed the definitions and the history sentence, and it supplied findings 4 and 5.

## The proof, step by step

- **Start.** Lemma 3 gives σ(2) = 2, and this is where E nonempty is used. So φ fixes 1 and every power of 2, hence F₀.
- **(a).** σ fixes M pointwise, so it permutes the unmarked primes. φ is a bijection of E that fixes F, so it permutes E ∖ F.
- **(b).** φ(D) = D, and p ∣ d exactly when σ(p) ∣ φ(d). So deg(σ(p)) = deg(p). Membership in E is preserved in both directions.
- **(c).** This is stated for every n ≥ 1. So it covers a, a + b and 2a, whether or not they are fixed or lie in E or D.
- **R1, S6.** φ(a) is unmarked, so it competes for the same key. For marked b, φ(a) + b = φ(a + b). All three entries agree.
- **R1, S7 and S8.** For any b ∈ E, φ(a) + φ(b) = φ(a + b), and b ↦ φ(b) is a bijection of E. So the multisets over E agree, although b need not be fixed. For S8 the second entry uses ε_M, which (c) covers.
- **R2.** φ(d) = d, so σ permutes the unmarked primes of d and keeps their exponents in d.
- **R3.** Additivity is used only for pairs inside E. In the second case a ∈ E is assumed, as it must be.
- **Several marks in one step.** Each argument uses only the state before the step.
- **From the invariant to the claim.** If some complete run ends with F = E, then φ fixes E pointwise. "Some run" is enough, so the proof does not need the final state to be independent of the run. The note does not claim that it is.

**Edge cases**

| Case | Result |
| --- | --- |
| E = {1}, or all powers of 2 | F₀ = E, so every element is marked at the start and E passes |
| E = {a}, a not a power of 2 | No other unmarked element, so R1 marks a |
| 2a ∈ E | The term b = a records it in S8; φ(2a) = 2φ(a) lies in E exactly when 2a does |
| Elements of E that are also sums | D is a set, so each is counted once in deg; the proof of (b) uses only φ(D) = D |
| Unmarked summands | Used only in the last entry of K₇ and K₈, where only the multiset is claimed to be preserved |

**Two checks on sets that are not pinned**

- *{3, 5}.* The keys of 3 and 5 agree in all three versions, so nothing is marked wrongly.
- *{5, 6, 7}.* R1 marks 6 and R2 marks 3. Then 5 and 7 keep equal keys, which agrees with the swap (5 7)(11 13).

## Answers to the questions

**1. Exactly the statement in the Claim cell?** Yes. The quantifiers match: finite nonempty E, and each of S6, S7, S8 separately. S8 records deg and membership in E for every sum, including sums with marked elements, as the cell says.

**2. Terms and letters.**
- Every term is defined before it is used.
- *Marked* is defined again, with another meaning, at line 275. Line 112 limits the meaning here to this Proposition, its proof and the remarks, so there is no conflict.
- S6–S8 could be read as symmetric groups. Line 112 rules that out.
- M, F and h also occur elsewhere with local meanings: M in Step 1 at line 194, h = π(1) at line 208, and the growth bound h near line 325. The subscript in h_M and the local definitions keep them apart.

**3. Agreement with the draft and the code.**
- *Draft.* The states, data, keys, rules, runs and passing agree with the draft, with h_M for δ_M.
- *Code.* `pinning.S6` differs only in ways that do not change which keys are equal:
  - it lists v_q only for marked q that divide n;
  - for S8 it uses ε_M(a) as the first entry, which K₈(a) already determines, since a ∈ E always holds.
- *Order of marking.* `key` and `cnt` are computed before `Fe` changes. Each later rule is applied to the current marked sets, and the loop stops after a round that marks nothing. So every execution with `chain=True` is a complete run in the note's sense.
- *Repeats.* `refine.structure` removes repeats from E and D, so `c.deg` is deg.

**4. The paragraph on (1)–(5).** Correct.
- At the start M = {2}, so the unmarked primes are the odd primes.
- h_M(a) gives v_2(a) and the odd exponents. The second entry gives v_2(a + b) for b ∈ F₀. g_M(a) gives the multiset in (5).
- Injectivity on E implies injectivity on E ∖ F₀.
- For (4): if R3 can mark nothing more, the marked set is closed under both rules and contains F₀, so it is E.
- The paragraph limits itself to finite nonempty E, which is needed because (1)–(4) also cover infinite E.

**5. Overclaims.**
- None in the new text. Necessity and infinite E are both disclaimed.
- In item (b), C57 is described as proved, which the note now supports. C56 is described as unproved, with an unreviewed sketch, which agrees with its row.
- The history sentence at line 162 agrees with the Addendum in the old draft: R3 as a separate rule was added after the first fitting pass, and S7 and S8 after fitting.

**6. Conflicts elsewhere in the note.** I found none in the parts I read. Line 110 ("No condition here is claimed to be necessary") remains consistent with the new text.

**The tests**
- `test_C57_marked_are_fixed` checks the invariant, which is stronger than the claim, for all three versions, on sets that pass and sets that do not. H_E comes from `brute.py`.
- `test_C48_note_pinning_steps_and_S6` checks only that S6 certifies the truncations of the note's examples.
- Both are sanity checks on finite sets. The row says so, and the tier does not rest on them.

## Findings

**1. Minor. Note, line 160.**
- At fault: "So under (1), (2), (3) or (5), the elements of E ∖ F₀ have pairwise different keys, and one step with R1 marks all of them."
- Reason: if E = F₀, there is nothing to mark, and a step must mark at least one thing. The conclusion still holds, because E is then marked at the start.
- Fix: "…, and one step with R1 marks all of them (if E = F₀, all of E is marked at the start)."

**2. Minor. Note, line 638, item (b).**
- At fault: "For S8, defined and proved sufficient for E to be pinned in First observations (Proposition, iterated conditions for pinned E; claim C57), this is claim C56."
- Reason: row C56 covers each of S1–S8, not only S8. The sentence is true of S8 but reads as if S8 were the whole of C56.
- Fix: "For the conditions (1)–(5) and S6–S8 of First observations, this is claim C56. S6–S8 are proved sufficient for E to be pinned there (Proposition, iterated conditions for pinned E; claim C57)."

**3. Minor, but needed in the same commit. `claims.md`, row C57.** The note now presents C57 as proved, while the ledger, which is the ground truth, says it is not in the note. These phrases would be out of date:

| Cell | Out of date | Fix |
| --- | --- | --- |
| Claim | "rules R1–R3 in the draft" | "rules R1–R3 in the note" |
| Tier | "CONJECTURE (proof in the draft, reviewed; not PROOF only because the proof is not in the note)" | "PROOF (uses Lemmas 1, 3)", if the author accepts this review |
| Where | "Open questions (… What is open (b): cited, not proved there)" | Put "First observations (Proposition, iterated conditions for pinned E)" first; keep (b) as a place that cites it |
| Check | "Proof in the draft of 2026-12-25" | "Proof in the note"; add this review |
| Status | "cited in the note since 2026-12-25, not proved there"; "one optional and left for integration" | Record the integration and this review; the optional point (S6 contains S1–S5) is now done at line 160; keep "human read pending" |

The phrase "S6 the iterated closure of S1–S5 with prime fixing" can stay, since line 160 now supports it.

**4. Minor. Generated files.**
- At fault: `note/partial-addition-symmetry.tex`, line 958: "That S8 is sufficient for E to be pinned is claim C57, proved only in a draft, not in this note."
- Reason: this contradicts the new Markdown. My search of the `.tex` also found no "iterated conditions", so the new Proposition is missing there. I did not open the PDF.
- Fix: regenerate both with `scripts/note_to_latex.py`. By `note/README.md`, the Markdown is an export of the Claude Doc, so the Doc needs the same change, or the next export will undo it.

**5. Minor. Status lines in the drafts.**
- At fault: `drafts/2026-12-14-pinning.md`, line 3: "C57 (S6–S8, split off from C48) is reviewed but proved only here, so it stays CONJECTURE", and "C56 and C57 are still only cited there". Also `drafts/2026-12-25-C57-local-closure.md`, line 3: "C57 stays CONJECTURE until an integration session puts the proof into the note."
- Reason: the first two are false once the proof is in the note, and the third is out of date once the tier changes.
- Fix: add a dated remark to each. Leave the pre-registration section unedited.

**6. Minor. `claims.md`, row C56.**
- At fault: the Where cell names the drafts and rows, but not where S6–S8 are now defined.
- Fix: add "conditions defined in First observations (the two Propositions on pinned E)". The statement that C56 itself is "cited, not proved there" stays true.

**Optional, not a finding.** Line 162 says the conditions are "not claimed to be necessary". The draft says more: {2, 37, 53} is pinned and fails all three (computation). The present wording is correct and cautious.

## Weakest step

R1 for S7 and S8, because b need not be fixed there. It holds only because the last entry is a multiset over all of E, and the note says so. I regard it as fully proved.

## Not checked

- Whether any test passes, and every count in the rows, the drafts and `results/`.
- The exact extent of the uncommitted change, since I had no `git diff`.
- Lines 241–538 of the note, and lines 679 to the end (References). I saw only search hits there.
- The PDF and the Claude Doc.
- The proof sketch of C56, and any statement about infinite E.
- `sympy.factorint` and the source of `brute.py`.
- The draft's side claims A and B (independence of the run, S6 ⇒ S7 ⇒ S8). The note does not use or state them.

## Files read

In full:
- `/Users/aarongreen/partial-addition-symmetry/claims.md`
- `/Users/aarongreen/partial-addition-symmetry/drafts/2026-12-25-C57-local-closure.md`
- `/Users/aarongreen/partial-addition-symmetry/scripts/pinning.py`
- `/Users/aarongreen/partial-addition-symmetry/scripts/refine.py`
- `/Users/aarongreen/partial-addition-symmetry/reviews/2026-12-25-proof-C57.md`
- `/Users/aarongreen/partial-addition-symmetry/reviews/2026-12-14-proof-C48.md`

In part:
- `/Users/aarongreen/partial-addition-symmetry/note/partial-addition-symmetry.md` (lines 1–240 and 539–678)
- `/Users/aarongreen/partial-addition-symmetry/note/partial-addition-symmetry.tex` (lines 950–961)
- `/Users/aarongreen/partial-addition-symmetry/note/README.md` (search hits)
- `/Users/aarongreen/partial-addition-symmetry/tests/test_claims.py` (the two named tests and nearby lines)
- `/Users/aarongreen/partial-addition-symmetry/drafts/2026-12-14-pinning.md` (lines 1–42 and search hits)
- `/Users/aarongreen/partial-addition-symmetry/scripts/README.md` (lines 30–36)

---

## Fixes made (added by the session, not the reviewer)

The report above is the reviewer's text, unedited. Its quotations and line numbers are from the text before these fixes. Each finding was checked against the note, the ledger and the drafts; all six were right.

| # | Fix | Where |
| --- | --- | --- |
| 1 | Added: "(if E = F₀, all of E is marked at the start)" | note, First observations, paragraph after the proof |
| 2 | "For the conditions (1)–(5) and S6–S8 of First observations, this is claim C56. S6–S8 are defined there and proved sufficient for E to be pinned (Proposition, iterated conditions for pinned E; claim C57)." | note, What is open (b) |
| 3 | Row C57: Claim (pointer to the note only), Tier, Where, Check and Status | claims.md |
| 4 | `.tex` and PDF regenerated with `scripts/note_to_latex.py` (both are untracked). The same changes were made in the Claude Doc after the author had seen the final text, and the two were compared: same text apart from export formatting | note/ |
| 5 | Status lines and a dated remark | drafts/2026-12-14-pinning.md, drafts/2026-12-25-C57-local-closure.md |
| 6 | Where cell: the place in the note that defines S1–S8 | claims.md, row C56 |

Fixes 1 and 2 were re-read by the same reviewer (below). Fixes 3–6 were made after that and were not re-read.

**Notation.** The draft's δ_M is written h_M in the note. The font of the PDF has no δ, and `scripts/note_to_latex.py` does not convert it, so the letter disappeared from the PDF. The definition is the same.

**Tier.** With no error or gap found, C57 was raised from CONJECTURE to PROOF. C56 stays CONJECTURE.

## Re-read of the fixes for findings 1 and 2 (follow-up to the C57 integration review)

Reviewer: claim-reviewer agent, 2026-12-26. I had no shell and ran nothing. I re-read `note/partial-addition-symmetry.md`, lines 94–163 and 633–641, and rows C54, C56 and C57 of `claims.md`. I had no `git diff`, so that nothing else in the note changed is the coordinator's statement. In the lines I re-read, I noticed no other change.

### Verdict

**Both findings are settled, and neither fix introduces an error, a gap or an ambiguity that affects correctness.** My verdict stands: the note proves the statement in the Claim cell of row C57, for finite nonempty E and for each of S6, S7 and S8.

| Finding | Settled? | New problem? |
| --- | --- | --- |
| 1. Line 160, the case E = F₀ | Yes | No |
| 2. Line 638, item (b), scope of C56 | Yes | No |

### Finding 1 (line 160)

The text now reads: "…, and one step with R1 marks all of them (if E = F₀, all of E is marked at the start)."

- This is correct. The start is ({2}, F₀), so if E = F₀, every element of E is marked before any step.
- It covers the only case in which there is no R1 step to make, since a step must mark at least one thing.
- The next sentence, on (4), needs no such remark. If E = F₀, R3 has nothing to mark and the conclusion holds at the start.
- The last sentence still applies: the run may go on to mark primes, and nothing is ever unmarked. So some complete run ends with all of E marked, and E passes S6.

### Finding 2 (line 638, item (b))

The text now reads: "For the conditions (1)–(5) and S6–S8 of First observations, this is claim C56. S6–S8 are defined there and proved sufficient for E to be pinned (Proposition, iterated conditions for pinned E; claim C57)."

- **Row C56.** The scope now matches. The row covers each of S1–S8, and by row C48 the conditions (1)–(5) are S1–S5. The note says that C56 has only an unreviewed proof sketch and is unproved, which agrees with the row's tier, CONJECTURE.
- **Row C54.** The note says that the Proposition (refinement isolates 2) proves the assumption about the prime 2 for every finite nonempty E. This agrees with the row, which is PROOF.
- **Row C57.** The note says that S6–S8 are proved sufficient, and lines 138–158 support this. The row still says CONJECTURE and "not proved there". That is finding 3 of the review, still to be handled, and not a fault in the new text.
- **"There"** refers to First observations, where both the definitions and the proof stand.
- **"Conditions (1)–(5)"** is clear. Another Proposition in First observations has a numbered list, but it has four parts and they are not conditions.
- **Finite E.** Conditions (1)–(4) also make sense for infinite E, while C56 is about finite nonempty E. Nothing is overclaimed, because this sub-item introduces refinement for finite E only.
- **The last sentence**, "Nothing else above needs the Proposition (refinement isolates 2)", is unambiguous. It already had this wording in the version I reviewed.

### Still open

Findings 3–6 of the review (row C57, generated files, draft status lines, row C56) are not settled by these fixes. Finding 3 should go into the same commit as the note, because until then the note and the ledger disagree on whether C57 is proved.

### Not checked

The rest of the note, the `.tex` and PDF files, the Claude Doc, the tests, and the proof sketch of C56.

### Files read

- `/Users/aarongreen/partial-addition-symmetry/note/partial-addition-symmetry.md` (lines 94–163 and 633–641)
- `/Users/aarongreen/partial-addition-symmetry/claims.md` (rows C54–C57)
