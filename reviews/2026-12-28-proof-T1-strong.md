# Review: C68 (T1, strong form), proof in draft (claim-reviewer, 2026-12-28)

Reviewed: drafts/2026-12-28-T1-strong.md (commit 9ed1480), the C68 row, `scripts/refine.py`, C54 Step 1 (drafts/2026-12-25-C54-two-isolated.md), C64, `test_C68_T1_strong_sanity`, `scripts/t1_strong.py`, `results/t1_strong.json`. Read-only agent; it re-derived every inequality by hand and could not run code or check git history.

**Verdict: the proof is sound. No mathematical errors. Two gaps in how the row and draft describe what is covered, nine minor findings. CONJECTURE is the right tier.**

## Checked, no error

- Lemma 0: the integral identity, B(m, n − m + 1) = 1/(m C(n, m)), L_(2m) ≥ 4^m/3, y ≤ log₂(3N) + 2, and N ≥ 112 ⇒ N ≥ 2y(y + 1) (verified by hand, interval by interval).
- Lemma 1 (a)–(d) against `refine.py`: initial colours stay apart; the stopping rule gives equal partitions (C54 Step 1 covers all objects); `by_prime` lists each d once; an isolated r occurs at most once in inc[d]; [q | 2a] is read correctly for r odd and r = 2. C54 Step 1 does not use `as_summand`, but the draft reads that part of the code itself, correctly.
- Hypergeometric facts; L1 (gaps, events (i)–(iii), constants, primes p > N and primes dividing only sums); L3 (swap coupling including H = 0, the binomial bound, E H ≥ κ/q, ρ ≤ 1 + 8/N for N ≥ 7 with roots ≈ 1.79, 6.71, Var H ≤ 4 E H, Chebyshev); the union over Q and residue pairs; L4 / CRT.
- Union bounds are over the right index sets and are simultaneous; ε₁ + ε₃ matches the Theorem and the row.
- L2 matches `refine.py` exactly (a ≠ b once, a = b twice); every "determines" step is a function of the stable signature.
- κ-dependence, the extension to k ≤ N − (log N)^C, and the exclusion of k = N.
- The sanity numbers quoted (680 sets, 673 separated, failures only at k ≤ 3, 138,630 readouts, L3 never, isolation from k = 10 / 20) agree with results/t1_strong.json.

## Findings and fixes

| # | Severity | Finding | Fix |
| --- | --- | --- | --- |
| 1 | gap | Row and draft *Gap* omit the top window N − (log N)^7 ≲ k < N, which neither C67 nor C68 covers. | Added to the row's "Not claimed" and to the draft's *Gap*. |
| 2 | gap/minor | Tier parenthetical "not reviewed beyond claim-reviewer" read as if a review existed. | Now "reviewed by claim-reviewer only, no human read", with this file cited in Status. |
| 3 | minor | "With the complementary probability" should be "at least". | Fixed in the row. |
| 4 | minor | Corollary: "≫ y⁶ ≫ ln N" needs an unproved lower bound on y. | Replaced by κ/(2y) ≥ κ/(2c log N) ≫ (log N)⁶, using only y = O(log N). |
| 5 | minor | "The ε₃ term dominates" is false at small N. | Now: asymptotically and from about N = 10¹⁰; ε₁ is larger at 10⁴, 10⁵. |
| 6 | minor | k = (ln N)⁸ at N = 10¹⁰ exceeds N, so that point cannot occur. | Draft quotes N = 10²⁰ (0.051) and 10¹⁰⁰ (0.015), and flags the infeasible row. |
| 7 | minor | "109 values of N ≤ 111" holds for 2 ≤ N ≤ 111. | Restated with the model's N ≥ 2, the intervals, and the hand derivation. |
| 8 | minor | The test did not assert the counts the row quotes; L3 assertion weaker than "none". | The test now asserts 680 / 673, separation for k > 3, L3 = 0, readout attempted = 0, 138,630 readouts, isolation for k ≥ 20. |
| 9 | minor | The fast test recomputes a separate RNG stream, not the 680. | Stated in the row (the slow test recomputes all 680). |
| 10 | minor | The L4 assertions are vacuous (the CRT readout never runs); the test comment overstated it. | Comment corrected; the draft already says L4 is checked only through its ingredients. |
| 11 | minor | The inequality-check label "N = 2..10^5" covered only N < 2000 and two powers of 10. | The check now runs over all of 2 ≤ N ≤ 10⁵ (still True). The stored value is unchanged. |

(Findings 3–11 are the nine minor ones; 2 is counted as a gap.)

Tier: unchanged, CONJECTURE.

## Source check (integration session, 2026-12-28)

Added by the integration session, not by the reviewer. The proof does not depend on any source: Lemma 0 is proved in the draft.

| Source | Status |
| --- | --- |
| Nair, *On Chebyshev-type inequalities for primes*, Amer. Math. Monthly 89 (1982), 126–129 | **Not read.** No open copy found (two web searches; JSTOR returned a client challenge, and the publisher's page refused the download). The bibliographic data agree with the bibliographies of Farhi and of Jambriško–Vuković below |
| P. Jambriško, M. Vuković, *Jedan neobičan dokaz* (in Croatian; the file name dates it to 2020; [PDF](https://www.pmf.unizg.hr/_download/repository/2020-MFL-Jedan-neobican-dokaz.pdf)) | Read (text extraction): the proof. It proves L_n · ∫₀¹ x^(m−1)(1 − x)^(n−m) dx ∈ ℤ and that the integral is 1/(m C(n, m)), so m·C(n, m) divides L_n, for all 1 ≤ m ≤ n: the identity and the argument of Lemma 0. It lists Nair in its bibliography; no sentence in the extracted text attributes the argument to Nair |
| B. Farhi, [arXiv:0906.2295](https://arxiv.org/abs/0906.2295) | Read (text extraction): the introduction's sentence on Nair and the bibliography. It credits Nair with a proof of lcm(1, …, n) ≥ 2^(n−1) that uses ∫₀¹ x^n(1 − x)^n dx |
| Rosser, Schoenfeld 1962 | **Not read.** Only in the draft's *Possible improvements*, from memory, unused; the remark stays in the draft and does not go into the note |

So the identity and its proof are confirmed in a second written source. That Nair's paper contains the identity in this form remains from memory.
