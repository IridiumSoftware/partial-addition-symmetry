# Review: integration of C54 (note, uncommitted, 2026-12-25)

## Verdict

**The proof is sound and complete, and it proves row C54.** I found no errors, no gaps and three minor points. Nothing in the text stands in the way of raising C54 to PROOF. C56 must stay CONJECTURE.

## Scope

**Read**
- `/Users/aarongreen/partial-addition-symmetry/note/partial-addition-symmetry.md`: Summary, Setup, First observations up to Non-monotonicity, all of Open questions, Implications, Open checks. Elsewhere I only searched for cross-references.
- `/Users/aarongreen/partial-addition-symmetry/scripts/refine.py`
- `/Users/aarongreen/partial-addition-symmetry/claims.md`
- `/Users/aarongreen/partial-addition-symmetry/tests/test_claims.py`, the C54 and C60–C62 tests.

**Independence.** I worked through the rule, the proof and the older proofs from the note and the code first. I then read the test. Only after that did I open `drafts/2026-12-25-C54-two-isolated.md` and `reviews/2026-12-25-proof-C54.md`, and searched `drafts/2026-12-14-pinning.md` for the C56/C57 wording. They changed nothing in the verdict. Row C54 of `claims.md`, which I read early, does say that an earlier review found the proof sound, so I was not blind to that outcome.

**Not run.** I had no shell: no tests, no scripts, no git diff. I identified the new text from your brief.

## Findings

### Errors
None.

### Gaps
None.

### Minor

**1. A prime that is also an element of D is two vertices, and the rule does not say so.**
- Sentence: "The vertices are the primes in P(E) and the elements of D."
- Why: the same integer can be both. For E = {3, 5}, 3 is a prime in P(E) and an element of E. For E = {1}, 2 is a prime in P(E) and an element of D. Read as a set of integers, such a vertex would get two starting colours. The code keeps them apart with the keys `('p', p)` and `('n', d)`.
- Fix: add "A prime that is also an element of D gives two different vertices, one of each kind."

**2. "Its own colour" is slightly more than the Proposition states.**
- Sentence, in (b): "It assumes that refinement gives the prime 2 its own colour, and the Proposition (refinement isolates 2) proves this for every finite nonempty E."
- Why: the Proposition says only that no other *prime* shares the colour of 2. Row C54 also says "its own colour". The missing step is immediate: primes and elements of D start with different colours, and rounds only refine. The draft says this; the note does not.
- Fix: after the Proposition's statement add "No element of D has it either, since primes and elements of D start with different colours. So 2 is alone in its class."

**3. The "So" at the end of (b) no longer follows from the sentence before it.**
- Sentences: "Nothing else above needs that Proposition. So (b) is a direction, not a near-theorem."
- Why: the reason for the conclusion is that C56 is unproved, which is now one sentence further back.
- Fix: put "Nothing else above needs that Proposition" last, or write "Since C56 is unproved, (b) is a direction, not a near-theorem."

## Point 1: the refinement rule against the code

| Item | Note | `refine.py` | Match |
| --- | --- | --- | --- |
| Vertices | primes in P(E), elements of D | `P`, `D`, with separate keys | yes; see finding 1 |
| Triples | one per unordered pair, a = b allowed | `for b in E[i:]` | yes |
| Starting colours | primes, E, D ∖ E | `('prime',)`, `(d in Es,)` | yes. All three occur for nonempty finite E, since 2·max E ∉ E |
| Prime p | multiset of (colour of d, v_p(d)) | `by_prime[p]` | yes |
| d, its primes | multiset of (colour of p, v_p(d)) | `inc[d]` | yes |
| d as summand | (other summand, sum), with (d, d, 2d) listed twice | two appends to `as_summand` | yes |
| d as sum | unordered colour pairs, one per triple | inner `sorted`, one append to `as_sum` | yes |
| Old colour kept, all data in old colours | yes | first entry of `sig`; `col` replaced after the round | yes |
| Stopping | number of classes unchanged | `if k == ncls: break` | yes |

The "by stability" explanation is correct. A round that refines a finite partition without changing the number of classes leaves the partition unchanged. The returned colours come from data in the previous round's colours, and those give the same classes.

## Point 2: Proposition (refinement isolates 2)

**Statement and the remark on Lemma 3.** Both are correct. Lemma 3 makes {2} an orbit, and the C60 set shows that a class can contain several orbits.

**Step 1.** Correct. U(d) is the size of the multiset of pairs summing to d. An element of E that is also a sum counts once in A, by membership, and U(d) times in U. Only k ≥ 1 is used, which is all that a prime's data provides.

**Step 2.** Correct. The minimum m is the same for 2 and q, s < n by maximality, and t ≥ 1.

**Step 3.** Correct. T_2 = t². For odd q, 2xy ≤ (x + y)²/2 on each pair {r, −r}, and the squares sum to at most t², so T_q ≤ t²/2.

**Step 4.** Correct. 2U is the ordered count plus the diagonal count, which is n for 2 and s for q. The difference is t² − T_q + t ≥ t²/2 + t > 0.

**Closing paragraph.** Correct. Without the doubles the difference is t² − T_q − t. The bound then gives only t²/2 − t, which is positive exactly when t > 2. The remark that two odd primes are not separated is also right.

**Edge cases**

| Case | Result |
| --- | --- |
| E = {1} | P(E) = {2}, so there is no odd q |
| E = {a} | s = 0, t = 1, T_q = 0; 2U_2 = 2 and 2U_q = 0 |
| 1 ∈ E | m = 0; 1 is one of the t elements |
| All of E even | either the minima differ, contradicting Step 1, or the argument runs at k = m + 1 |
| q = 3 | one residue pair {1, 2}; the bound holds |
| E infinite | excluded by the hypothesis; nothing is claimed |

**Match with row C54.** The quantifiers agree: every finite nonempty E, and the colouring of `refine.refine`. With the one-line remark in finding 2, the wording agrees too.

**Test.** `test_C54_two_isolated` is not weaker than the claim on the sets it covers. It asserts that 2 is alone among *all* vertices, computes A and U from E without colours, and requires all four (m, s) regimes to occur. It is a finite sanity check; the PROOF tier would rest on the written proof.

## Point 3: older proofs against the stated rule

All still read correctly and are correct.

- **Orbits refine the classes.** φ permutes E, so it permutes the unordered triples, and it keeps the starting colours and exponents.
- **Refinement separates E.** Two elements of D ∖ E have nonempty, disjoint sets of representing pairs, so their data differ once E is discrete.
- **Lemma (refinement on pinned sets).** Correct. Its sentence "The last round compares the colours of the round before…" now repeats the rule, which is harmless.
- **Proposition (uniform graph sets).** The counts are right: 1 + 2(d − 1) + (|E| − 2d + 1) = |E|. The doubled entry for (a, a, 2a) is the same for every a ∈ E, so it does not affect the eight classes. The proof separates 2 directly and does not use the new Proposition.
- **Chemistry paragraph.** Its short description of the graph agrees with the rule.

## Point 4: "What is open", item (b)

Accurate against `claims.md`:
- C56 is a CONJECTURE with an unreviewed proof sketch, conditional on 2 having its own colour. It covers S1–S8, so citing it for S8 is right.
- C57 is proved in a draft only.
- "So C56 rests on no open conjecture about the prime 2, but it is still unproved" is right.

"Nothing else above needs that Proposition" is true. I checked the two "Proved" paragraphs, the Lemma, the uniform graph Proposition, the route to a pinned counterexample and the Hypothesis H argument.

## New claims and names

- **New claims:** none beyond C54. "2 ∈ P(E)" is immediate, and the remark on doubles is about the proof only.
- **Names:** unambiguous. "The Lemma" is the only Lemma in the sub-item. Each use of "the Proposition" there carries its name, and "that Proposition" in (b) refers to the one just named. "The counterexample" still means the triangle and pentagon set.

## Not checked

- No code was run, so the counts in the ledger and the test's result are unconfirmed.
- C56's sketch and C57's draft proof were not reviewed; I checked only how the note describes them.
- The computations behind C60, C65 and C66, and the Hypothesis H argument, beyond whether they use the new Proposition.
- Whether other formats of the note (.tex, PDF) match. The earlier review says the .tex called C54 a conjecture at line 912. My search of `note/` for "C54" matched only the .md, and I did not follow this up.
- No literature search, and nothing in Lean.


---

## Fixes made (added by the session, not the reviewer)

The report above is the reviewer's text, unedited except for its title. Its quotations are from the text before these fixes. Each finding was checked against the note and `scripts/refine.py`; all three were right.

| # | Fix | Where |
| --- | --- | --- |
| 1 | Added: "A prime that is also an element of D gives two different vertices, one of each kind." | note, The refinement rule |
| 2 | Added after the statement: "No element of D has it either, since primes and elements of D start with different colours. So 2 is alone in its class." | note, Proposition (refinement isolates 2) |
| 3 | "… but it is still unproved, and so (b) is a direction, not a near-theorem. Nothing else above needs that Proposition." | note, What is open (b) |

**Re-read.** The same reviewer re-read the three fixes and the text around them on 2026-12-25: all three findings settled, no new error, gap or ambiguity, verdict unchanged. It did not read the edits to `claims.md` and the drafts, which were made after the review.

**The entry listed twice.** For a = b, `refine` lists the summand entry of d twice. The session compared the final partitions with that entry listed once and twice, on the sets of `test_C54_two_isolated` and the 37,610 sets of `nonpinned.exhaustive_small()` (40,774 in all): no difference. That is not a proof that there is never one, so the note states the rule as the code has it. The proof of C54 does not use these entries. The script was not kept in the repository.

**Tier.** With no error or gap found, C54 was raised from CONJECTURE to PROOF. C56 and C57 stay CONJECTURE.
