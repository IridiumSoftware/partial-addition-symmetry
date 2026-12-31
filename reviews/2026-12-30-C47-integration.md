# Review: C47 refuted by C78 (integration, 2026-12-30)

Scope: rows C47, C78 and C44 of `claims.md`, and the note's paragraph on the product criterion (Open questions, Q3), in the working tree on top of 2078425. The reviewer (claim-reviewer agent, read-only) ran nothing. It was asked to re-derive H_E for {45, 75} from the note alone, before it opened the rows, the tests or the drafts, and not to open `reviews/` until it had formed its findings. The session that commissioned the review gave it the questions, the state of the tiers and the diff, and no opinion. When it read row C78, the tier there was EVIDENCE, "claim-reviewer review pending". The report is given in full, with its heading levels shifted down by one; its quotations are from the text before the fixes. The last section is the session's.

## Review of C47, C78, C44 and the note's paragraph "Q3, product criterion" (2026-12-30)

Read-only review of the working tree of /Users/aarongreen/partial-addition-symmetry (uncommitted edits on top of 2078425). I ran nothing. Everything below is by reading and by hand.

### Verdicts

- **C78: sound. COMPUTED is honest, and I found no gap that should keep it at EVIDENCE.** One sentence about the results file is wrong (finding 2).
- **C47: the tier "CONJECTURE, REFUTED by C78" is right once C78 is at COMPUTED.** The direction refuted is the one the row says. But the row's sentence that the other direction "is not refuted" does not survive this review. A hand-checked four-element set refutes that direction too (finding 1).
- **C44: the finite statement is still true as worded, and the tier is right.** The rewording about C47 is accurate.
- **Note, line 601: correct as mathematics, every sentence.** It claims nothing about the other direction, so finding 1 does not make it wrong. Its label "claim C78, computation" matches the ledger only once C78 is raised.

### Step 1. Derivation for E = {45, 75}, from the note alone

- **D.** 45 = 3²·5 and 75 = 3·5². The sums are 90 = 2·3²·5, 120 = 2³·3·5 and 150 = 2·3·5². So D = {45, 75, 90, 120, 150} and P(E) = {2, 3, 5}.
- **Upper bound.** By Lemma 4, H_E permutes P(E) and fixes every prime outside it. By Lemma 3, it fixes 2, since E is nonempty. So H_E ≤ Sym({3, 5}).
- **The swap σ = (3 5).** φ(45) = 5²·3 = 75, φ(75) = 45, φ(90) = 2·5²·3 = 150, φ(150) = 90, φ(120) = 120. So φ(E) = E.
- **Additivity on all three pairs.**
  - φ(45 + 45) = 150 = 75 + 75
  - φ(45 + 75) = 120 = 75 + 45
  - φ(75 + 75) = 90 = 45 + 45
- **Conclusion.** By Lemma 1, φ ∈ G_E, and φ fixes every prime outside P(E), so φ ∈ H_E. Hence H_E = Sym({3, 5}), of order 2.

The questions asked:

- **Finite:** yes.
- **Pinned:** no, because φ moves 45. The Proposition (when a pair is pinned) agrees: v_2 = 0 for both, T(2,1) = {3}, T(1,2) = {5}.
- **Product over its orbits:** yes. The orbits on P(E) are {2} and {3, 5}, and 1!·2! = 2 = |H_E|.
- **Exact test:** over (45, 75, 90, 120, 150) the profiles are 2: (0,0,1,3,1), 3: (2,1,2,1,1), 5: (1,2,1,1,2). All classes are singletons, so |ρ(H_E)|·∏|C|! = 2·1 = 2 = ∏|O|!.
- **"Exactly one prime factor that H_E moves":** fails under both readings. Both elements are moved. Each has two distinct moved primes (3 and 5), or three moved prime factors counted with multiplicity.
- The intended reading must be distinct primes. With multiplicity, {9, 15, 25} would already break the agreement in C44.

The paragraph at line 601, sentence by sentence:

- **Exact test.** H_E preserves its orbits on P(E) and is the identity elsewhere, so H_E ≤ ∏ Sym(O). For finite E that product is finite, so equality holds exactly when the orders agree. Part (2) of the Proposition gives |H_E| = |ρ(H_E)|·∏|C|!. The hypothesis "finite E" is stated and is needed. Pinned E and E = ∅ cause no trouble. The reason given is the right one.
- **"By that criterion, H_E can be such a product only if ...".** This is the direction product ⇒ criterion, through Yb. {45, 75} refutes it.
- **"fitted to the sets with two or three elements in the search over small sets".** Agrees with C44 and with the draft.

### Findings

**1. Gap. C47.** Sentence at fault: "The direction "Ya ∧ Yb ∧ Yc ⇒ product" is not refuted, and nothing is claimed about it beyond the sets of C44 and C78."

That direction is false as well. **Take E = {143, 1867, 2555, 2671}.**

Factorisations, with 1867, 2671 and 2269 checked prime by trial division:

| Element of D | Factorisation |
| --- | --- |
| 143 | 11·13 |
| 1867 | prime |
| 2555 | 5·7·73 |
| 2671 | prime |
| 143 + 1867 = 2010 | 2·3·5·67 |
| 143 + 2671 = 2814 | 2·3·7·67 |
| 1867 + 2555 = 4422 | 2·3·11·67 |
| 2555 + 2671 = 5226 | 2·3·13·67 |
| 143 + 2555 = 2698 | 2·19·71 |
| 1867 + 2671 = 4538 | 2·2269 |
| 286, 3734, 5110, 5342 | the doubles |

- **A symmetry.** σ = (1867 2671)(5 7)(11 13) fixes 143 and 2555 and swaps 1867 and 2671. It swaps 2010 with 2814 and 4422 with 5226, fixes 2698 and 4538, and respects the doubles. So φ_σ ∈ H_E, and E is not pinned.
- **Image on E.** The numbers of odd prime factors of 143, 2555, 1867 and 2671 are 2, 3, 1 and 1. So every element of H_E fixes 143 and 2555, and ρ(H_E) = Sym({1867, 2671}), of order 2.
- **Kernel.** The profile classes with more than one prime are {3, 67} (both divide exactly 2010, 2814, 4422 and 5226, once each) and {19, 71} (both divide only 2698, once). So the kernel has order 4 and |H_E| = 8.
- **Not a product.** The orbits with more than one prime are {5, 7}, {11, 13}, {1867, 2671}, {3, 67} and {19, 71}, so ∏|O|! = 32 ≠ 8. Directly: (5 7) alone fixes E pointwise but sends 2010 to 2814.
- **The criterion holds.**
  - Ya: ρ(H_E) is Young.
  - Yb: each moved element is itself a moved prime.
  - Yc: the moved primes dividing no element of E are 3, 67, 19 and 71, and their classes are orbits.

Why it happens: Yc covers only moved primes that divide no element of E. Here 5, 7, 11 and 13 divide only fixed elements of E, and no condition looks at them.

Proposed fix, in two parts:

- **Now, in row C47,** replace the sentence by: "C78 does not refute the direction "Ya ∧ Yb ∧ Yc ⇒ product", and its pairs cannot test it. The review of C78 found, by hand, a set where it fails: {143, 1867, 2555, 2671} (reviews/2026-12-30-C47-integration.md; not yet a row or a test)."
- **In a discovery session,** add a row and a test. `young_pairs.criterion` accepts any finite E that is not pinned. Expected values: order 8; orbits [[3, 67], [5, 7], [11, 13], [19, 71], [1867, 2671]]; profile classes [(3, 67), (19, 71)]; young False; Ya, Yb and Yc all True. I have not run this.

The note does not have to change. One sentence could be added once the new row exists.

**2. Minor. C78, Check column.** Sentence at fault: "results/young_pairs.json (written at e076bd0, clean tree) has the same values, except that it does not record the 358, and nothing in this row rests on it."

The file also lacks the 1,332 and 219. It does not record that Ya and Yc hold on the pairs that are not exceptions, or that the pairs are all different. `young_pairs.run` does not compute these; only the test does. Fix: "has the counts of the table and the exceptions; the 358, the 1,332 and 219, and that Ya and Yc hold on every pair, are only in the test".

**3. Minor. C78's draft (drafts/2026-12-30-C47-counterexample.md, Results).** Sentence at fault: "Yc holds on every pair of both samples, also on the 1,332 and 219 pairs with a moved prime that divides no element of E, where it could fail."

It could not fail. If E = {a, b}, every φ ∈ H_E fixes a + b. A moved prime r dividing neither a nor b is odd, so its valuation is 0 on a, b, 2a and 2b. The same holds for σ(r), and v(a + b) is preserved. So the orbit of r is a profile class. Yc is automatic for every pair that is not pinned, just as Ya is. The row's own wording ("these samples say nothing about Ya or Yc") is right, and could give this reason. Fix: delete "where it could fail" and give the reason.

**4. Minor. Same draft, "What this shows".** Sentence at fault: "Pairs outside [1, 60] were never run through the criterion before."

False: C44 ran all pairs of odd primes below 100, for example {61, 67}. The correction in the status line covers the 358 but not this sentence. Fix: "No pair outside [1, 60] other than pairs of odd primes below 100 had been run."

**5. Minor (optional). C47.** Sentence at fault: "Nothing is split off, because no part of C47 was proved".

True of the repository today, and I found no proof in the draft or in the 2026-12-14 review. But two parts have short proofs from C45, and the convention would give them a row if they are adopted:

- **Product ⇒ Yc.** Let r be a moved prime dividing no element of E, and r′ another prime in its orbit. Then r′ divides no element of E either, since φ(E) = E. If H_E = ∏ Sym(O), then (r r′) ∈ H_E, and it fixes E pointwise. So by part (1) of the Proposition, r and r′ have the same profile.
- **Ya ∧ Yb ∧ Yc ⇒ product when |E| ≤ 3.**
  - By Yb, a moved element is a = m·p^e with p its only moved prime and m fixed. So the E-orbit of a corresponds to the prime orbit of p.
  - By Ya, different E-orbits have different prime orbits, since otherwise their actions would be coupled. So |ρ(H_E)| is the product of |O|! over these prime orbits, and the primes in them are alone in their profile classes.
  - Every other moved prime divides no moved element. If it divides no element of E, Yc makes its class an orbit. Otherwise it divides a fixed element c, so E = {a, b, c} with a and b swapped. It then divides neither a + c nor b + c, and φ fixes a + b, so its orbit is again a class.
  - Multiplying up gives the equality of orders.

So the agreement in this direction on the exhaustive part of C44 and on all 4,922 pairs of C78 was forced. The 330 larger sets never satisfy the criterion. None of this data tested the direction, which is why finding 1 needs four elements. These proofs are mine and have had no second read.

**6. Minor. C47, numbers without a test.** Sentences at fault: "weaker criteria had 20, then 10, false positives there" and "Yc failing in all 330, Ya also in 50 and Yb in 4".

No test asserts them. The row cites the results file for the second, and that is accurate: results/nonpinned.json has 277 + 3 + 49 + 1 = 330, 49 + 1 = 50 and 3 + 1 = 4. The first is recorded only in the 2026-12-14 draft. This is acceptable as history in a refuted row. The 330/50/4 split could be asserted in `test_C44_seeded_sample_and_graph_probe` with one line on `big`.

**7. Minor. Note, Appendix B, Small sets (unchanged text; C44).** Sentence at fault: "found a product of symmetric groups only for 354 sets, all with |E| ≤ 3".

It does not read as a claim about sets outside the search: the subject is the search, and the appendix opens by saying the results prove nothing about other sets. But read literally it is false inside the search, because the 65,659 pinned sets all give products (Lemma 5). Fix: "and, among the sets that are not pinned, found a product of symmetric groups only for 354, all with |E| ≤ 3".

**8. Minor. C78 and C47, tiers must move together.** The convention requires Cn in "REFUTED by Cn" to be at COMPUTED or PROOF. While C78 reads "EVIDENCE (claim-reviewer review pending)", C47's tier and the note's word "computation" are ahead of the ledger. EVIDENCE is also the wrong tier by definition, since C78 says nothing about infinite sets. Fix: raise C78 to COMPUTED in the same commit.

### Step 2. Direction, statement, and {4830, 9870}

- Row C47, row C78, the note and the draft all name the same direction, product ⇒ Ya ∧ Yb ∧ Yc, failing through Yb. That is the direction {45, 75} refutes.
- By the diff, C47's statement is unchanged up to and including the equality of orders. The changes come after it: "False", the scope words "C44 has", "there" and "in C44", and the check and status cells.
- Apart from finding 1, nothing in the rows, the note, the test comments or the drafts claims more about the other direction than C44 and C78 support.

**{4830, 9870} by hand.** 4830 = 2·3·5·7·23, 9870 = 2·3·5·7·47, and the sum is 14700 = 2²·3·5²·7².

- Every φ ∈ H_E fixes 14700 and 2. In 14700, 3 has exponent 1, 5 and 7 have exponent 2, and 23 and 47 have exponent 0. So 3 is fixed, and {5, 7} and {23, 47} are preserved.
- (5 7) fixes D pointwise. (23 47) swaps the two elements and their doubles and fixes the sum. Both lie in H_E.
- So H_E = Sym({5, 7}) × Sym({23, 47}), of order 4 and a product. {5, 7} is a profile class.
- The moved primes are 5, 7, 23 of 4830 and 5, 7, 47 of 9870, so Yb fails. Ya holds, and Yc is vacuous. The row is right.

### Step 3. Numbers and the assertions that carry them

**C78, all in `test_C78_young_criterion_on_pairs`:**

| Value | Assertion |
| --- | --- |
| 4,514 and 408 | `(r['not pinned'], r['table']) == (n, table)` |
| 3,434 = 3,422 + 12; 153 = 152 + 1 | same, from the table |
| 12 and 1 exceptions | same table |
| no exception in the other direction | same: the dict equality leaves no key "young False, criterion True" |
| the 12 listed pairs, and {4830, 9870} | `[x['E'] for x in r['exceptions']] == exceptions` |
| each fails Yb alone | `(young, Ya, Yb, Yc) == (True, True, False, True)` |
| all different | size of the union equals 4514 + 408 |
| 358 in the fitting range, none of the 408 | `len(fitting & set(first)) == 358 and not fitting & ...` |
| Ya and Yc on every pair | `assert x['Ya'] and x['Yc']` |
| 1,332 and 219 | `seen[True] == ...` |
| agreement on 4,922 pairs | `r['nonpinned.features disagrees'] == []` |
| group, order and orbits of {45, 75} | brute.py's group equals [(2,3,5), (2,5,3)] on P = [2, 3, 5]; `x['orbits'] == [[3, 5]]` |
| moved primes of 45 and 75 | the same assertion on x |
| order 4, orbits and class {5, 7} of {4830, 9870} | the assertion on y |
| three moved primes each | the new assertion on y |
| seed 2026121403 | `test_C52_samples` |

No mathematical value in C78 lacks an assertion. The prime factorisations printed in the row are not asserted; I checked them by hand.

**Note, line 601.** Its only values are H_E = Sym({3, 5}) and the two moved primes, both asserted above and derived in step 1.

**C44, the numbers that concern C47:**

- `test_C44_exhaustive_small_sets`: 37,610; 2,590; 35,020; 354; the 260/90/4 split; and `exceptions == {}`, which carries "exactly when" set by set.
- `test_C44_seeded_sample_and_graph_probe` (slow): 68,579; 2,920; 354; 2,566; 330; none of the 330 Young.
- Not about C47: "30 have trivial H_E and 2 have order 2" (graph probe) is not asserted in that test.

**C47, numbers kept:** 2,920, 354, 2,566, 330, "none Young and none satisfying the criterion", and "|E| ≤ 3 and |H_E| ≤ 4" are carried by the two C44 tests. The rest is in finding 6.

**The code.**

- `brute.H` enumerates injective maps of the finite set P(E) to itself with φ(E) ⊆ E and additivity on all pairs, a = b included. By Lemma 1 this is H_E as the note defines it.
- `young_pairs.criterion` computes the four conditions as C47 states them, with distinct primes for Yb. Comparing orders is valid because H_E ≤ ∏ Sym(O).
- "No refinement" is true of brute.py, of `criterion` and of K2. "Written from C47's statement" is fair: the code is separate from `nonpinned.features`, though the logic is the same.
- Two shared dependencies: both routes use sympy's `factorint`, which other rows say and this one does not. For [1, 300], that the discarded pairs are pinned rests on K2 (C51, PROOF); brute.py confirms only the kept ones.

### Step 4. Tiers and support

- **C78 at COMPUTED:** honest. It is a finite statement, exact, with every value asserted by the named test. The counterexample itself is also proved by hand.
- **C47:** in line with the convention, given finding 8. On splitting off, see finding 5.
- **Other rows:** only C27, C44 and C78 mention C47. C27 does so only in its history ("C43–C47 integration"), and C44 says it is no support for C47. No row cites C47 as support.
- **The note:** C47 is named only at line 601. I searched the whole note for the criterion under other wording, and read the Summary, Glossary, Colour refinement, Diagonal symmetry, Implications, Open checks and Appendix B. None leans on it. Statements there about products rest on Lemma 5, C45 or C43.
- **C44:** still true as worded, as a statement about its finite range.

### Checked and found right

- The two false positives named in C47. {21, 30, 55} has H_E of order 2 with orbits {3, 5} and {7, 11}, and fails Yb. {17, 29, 48} has order 8 with orbits {17, 29} and {5, 7, 11, 13}, and fails Yc.
- All 12 listed pairs in [1, 300]: each has a product H_E and fails Yb. I looked for further ones by hand and found none, but that was not exhaustive.
- 358 agrees with `test_C52_exact_answer_without_refinement` (1,568 pinned and 358 not, of 1,926), and 4,514 and 408 agree with the C76 and C52 tests.
- The table counts and exceptions in results/young_pairs.json agree with the row.
- The changed comments in the tests and in `young_pairs.py` are accurate.

### Not checked

- No test or script was run, so the counts, the running times and the clean-tree statement rest on the code and the results files.
- I used the diff supplied; I did not regenerate it.
- "Research question 2" points to a document outside the repository.
- drafts/2026-12-30-C47-counterexample.md cites reviews/2026-12-30-C47-integration.md, which does not exist yet; I assume this report will be filed there.

### Files in `reviews/`

After all findings were formed, I searched reviews/2026-12-14-proof-C45.md for its passages on C47. It contains no proof of any part of C47, and it changed nothing above. I opened no other review. Before that, a repository-wide search for "C47" had shown me match counts for files in `reviews/`, not their text.

## Fixes (the session, not the reviewer)

| # | What was done | Where |
| --- | --- | --- |
| 1 | The sentence "is not refuted" is gone. The row now says that C78 refutes one direction only, that its pairs do not test the other, and that this review gives a set where the other fails too, without a row or a test. No row, test or sentence in the note was added: the session was to make no new claim | row C47 |
| 2 | The row says what the results file has, and what only the test has. It also says that both routes share sympy's `factorint` (a remark in Step 3) | row C78, Check |
| 3, 4 | Corrected in a dated section at the end of the draft, with the 358 pairs that lie in the fitting range; the text above it is unchanged | drafts/2026-12-30-C47-counterexample.md |
| 5 | Not adopted: the two proofs would be new claims, and they have had no second read. The row says that they are sketched here and not claimed | row C47 |
| 6 | Not done: the numbers are history in a refuted row, and the row names the results file for the 330, 50 and 4 | none |
| 7 | Not done: the session was to change this sentence only if it reads as a statement about sets outside the search, and it does not. The proposed wording is right and is left to the author | none |
| 8 | C78 raised to COMPUTED in the same commit as the tier of C47 | row C78 |

*Tier of C78.* COMPUTED: a finite statement about named finite sets, with H_E from brute.py, every value asserted by the test, and no gap found.

*The note.* Its text did not change after the report, so nothing in it had to be re-read. The changes to rows C47 and C78 after the report were not re-read by the reviewer.

*Finding 1, checked by computer.* From a scratch script, not in the repository: for {143, 1867, 2555, 2671}, `young_pairs.criterion` (brute.py) gives order 8, the orbits [[3, 67], [5, 7], [11, 13], [19, 71], [1867, 2671]], the profile classes [(3, 67), (19, 71)], not a product, and Ya, Yb and Yc all true. These are the values the reviewer predicted by hand. `nonpinned.features` (refine.solve) gives the same order and the same four conditions. So C47 is false in both directions; the ledger claims this for one of them.

*Before the review.* The session changed three things that the reviewer then read. The sentence "Every Young case found has |E| ≤ 3 and |H_E| ≤ 4" in row C47 was true of C44 only (for {11, 199}, H_E is a product of order 12), and is now restricted to it. The row and the test of C78 now say that 358 of the 4,514 pairs lie in the fitting range, and that no pair is counted twice. The test also asserts the moved primes of 4830 and 9870.

*Do the new assertions work?* Faults were injected from a scratch script, each in a fresh process; without a fault the test passes.

| Fault | Caught by |
| --- | --- |
| one of the 408 random pairs exchanged for a pair of the same kind from the first sample | the new assertion that no pair is counted twice |
| {3, 5} exchanged for a pair of the same kind outside [1, 300], so that the count stays 4,514 | the new assertion of 358 |
| 7 missing from the moved primes of 4830 | the new assertion of the moved primes |
| K2 calls {3, 5} pinned | the new assertion that no pair is counted twice (its total) |
| brute.py misses the swap for {45, 75} | the assertion in `young_pairs.criterion` that H_E moves E |
| Yb true on {45, 75} | the table of counts |

The second half of the assertion of 358, that none of the 408 lies in the fitting range, was not made to fail on its own: it follows from the first half and the assertion before it, since the first sample contains the whole fitting range for pairs.

*Tests.* `test_C78_young_criterion_on_pairs`, `test_C44_exhaustive_small_sets` and the slow `test_C44_seeded_sample_and_graph_probe` pass, and so does the fast suite (170 passed, 10 deselected). The full suite was not run: in `scripts/` only the docstring of `young_pairs.py` changed. `results/` was not changed.

*What remains open.* The direction "Ya ∧ Yb ∧ Yc ⇒ product" needs a row and a test for the set of finding 1, in a discovery session. The two proofs of finding 5 need a decision and a second read.
