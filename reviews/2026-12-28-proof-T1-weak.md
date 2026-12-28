# Review: C67 (T1, weak form), drafts/2026-12-28-T1-weak.md

Reviewer: claim-reviewer agent (read-only), 2026-12-28. It reviewed commit 1b8b8a4. It ran nothing and fetched no sources.

**Verdict: sound.** There is no error or gap affecting correctness in Steps 1–5, the Poisson lemma, the constants or the consequences. There are three minor findings, none affecting correctness. CONJECTURE is an honest tier for now.

Files read: claims.md (rows C48, C56, C64, C67), drafts/2026-12-28-T1-weak.md, note/partial-addition-symmetry.md (Proposition, sufficient conditions for pinned E), scripts/pinning.py (`Ctx`, `S5`), scripts/t1_weak.py, tests/test_claims.py (`test_C67_T1_weak_sanity`), results/t1_weak.json.

## 1. Step 1 (reduction to ω_odd): sound

- The size of the multiset in condition (5) is ω_odd(a). This holds both in the note's definition and in `pinning.S5`: the expression `tuple(sorted((e, c.deg[p]) for p, e in fac(a).items() if p != 2))` has one entry per distinct odd prime, and `fac(1) = {}`.
- `c.deg` counts over D = E ∪ (E + E), the doubles included, as in the note.
- Equal keys give equal multisets, hence equal sizes. The step never uses deg, v₂ or the exponents.
- The prime 2 is excluded on both sides, and the multiset of 1 and of the powers of 2 is empty.
- S5 needs E finite, and the Proposition needs E nonempty; both hold because k ≥ 2.

## 2. Steps 2 and 3: sound

- P({x, y} ⊆ E) = C(N−2, k−2)/C(N, k) = k(k−1)/(N(N−1)).
- The expected number of colliding pairs is C(k, 2)·q.
- c_m(c_m − 1) ≤ c_m(M − 1) gives q ≤ (M−1)/(N−1), and (M−1)/(N−1) ≤ M/N ⟺ M ≤ N.
- Dropping the O(k²/N) term is legitimate: the count is exact, and the new bound implies the pre-registered one. The change is recorded under *Changes from the plan*, not edited into the pre-registration.
- Step 3, c_m ≤ A_m + A_{m+1}, is correct, including m = 0.

## 3. Step 4 and the source: sound

- The draft applies Durkan's Theorem 1.2 as quoted (real x ≥ 2, integer k ≥ 1) at x = N and m ≥ 1, and treats A_0 = 1 separately.
- The quoted arithmetic is consistent: A_1(32) = 11 + 7 = 18, and 18 log 32/32 = 1.9495.
- The draft is honest about what was and was not read.
- Poisson lemma, checked line by line: the Robbins bound for j ≥ 1; the maximum of j log L − L at L = j; that j ≥ L/2 implies j ≥ 1 when L ≥ 1; j₀ = ⌈L/2⌉ ≤ ⌊L⌋; the monotonicity for j + 1 ≤ L; and the case j < L/2. All correct.
- L > 3.7 for N ≥ 2, and e^L = e^4.096 · log N.
- C₀ ≈ 66.12 is correct.
- For k = 2, the bound is below 1 only if log log N > 17,483.1, so the phrase "below 1 only for N > exp(exp(17,483))" is a correct necessary condition.
- The fallback with C = 2·C₁e^{C₂}/√π for N ≥ N₀ is sound. The factor 2 is slack and covers C₂ < 0.

## 4. Step 5 and the constant: sound

The union bound gives k(k−1)C₀/√L. For N ≥ 3, log log N > 0, so the bound is < 66.2k²/√(log log N).

## 5. Statement versus proof, tier and test

- *Consequences.* Every hypothesis of C48 (condition (5): finite, nonempty), of C56 (finite, nonempty) and of C64 (2) (finite, C46d) holds for k ≥ 2.
- *Corollary.* k = o((log log N)^(1/4)) ⟺ k² = o((log log N)^(1/2)), and the bound is uniform in 2 ≤ k ≤ N. Sound.
- *Tier.* CONJECTURE is honest. A raise to PROOF should not rest on this review alone, since the reviewer verified only the use of the quoted statement, not the statement itself. The explicit 66.2 rests on an unrefereed preprint seen second-hand; the qualitative claim rests on the classical inequality.
- *Test.* It is adequate for what the row says:
  - the counts 513, 398, 106 and 292, and the zero failure counters;
  - Durkan's inequality for m ≥ 1;
  - the stored max_m P(ω = m) values (0.508, 0.4097, 0.38844, 0.37972), with commit 7d0cd4c and dirty false;
  - the exact formula for q and `lgamma(m)` for (m−1)!, both correct.

## 6. Edge-case table: correct

- k = 2.
- 1 ∈ E: 1 collides only with the powers of 2 ≥ 2, and is always separated from them by v₂.
- All elements even, and powers of 2.
- N small: the √(log log N + 4.096) form needs only N ≥ 2.
- k > N, k = 1 and E = ∅ do not arise.
- k growing: the bound is uniform in k.

## Minor findings

- **M1 (C67 row, fallback wording).** The row said the classical inequality, "as stated by Ford, arXiv:2101.03440v3, eq. (1), gives the same claim with a non-explicit absolute constant". But Ford states no range, and Step 4 needs uniformity in k. The row should carry the draft's qualifier.
- **M2 (draft, line 3).** "Status: pre-registered 2026-12-28; proof and checks to follow." This is stale. The line sits above the frozen section, so it can be updated.
- **M3 (test strength, part (a)).** `t1_weak.s5_key` copies the expression in `pinning.S5`. So two checks only test that the script agrees with itself: "`pinning.S5` agrees with the written-out key", and the size check. That `pinning.S5` implements condition (5) is established by reading, not by the test.

## Handling (2026-12-28)

- **M1.** Fixed. The row now reads: "(no range of x or k stated there) … assuming, as is standard but not checked here, that it holds uniformly in k ≥ 1 for x ≥ x₀".
- **M2.** Fixed. The status line names the pre-registration commit, this review and the reason the tier stays.
- **M3.** Fixed in the draft's *Sanity checks (a)*. It now says these two checks test only that the script agrees with itself, and that the match with the note's condition (5) comes from reading the code. The test is unchanged.
- **Tier.** Not raised: this is a discovery session. Two things remain before any raise: a check against the primary sources (the 1917 paper, or Durkan's PDF), and a human read.
