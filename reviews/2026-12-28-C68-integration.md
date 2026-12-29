# Review: C68 in the note (Proposition (random finite sets, dense end))

Scope: the working copy of `note/partial-addition-symmetry.md` and row C68 of `claims.md`, on top of the commit "C68: source check (integration)". The reviewer (claim-reviewer agent, read-only) ran nothing and was asked to work through the proof from the note alone before opening the row, the draft or the earlier review. The session that commissioned the review gave no opinion. The report is given in full; its quotations and line numbers are from the text before the fixes. The last section is the session's.

## Report (claim-reviewer, 2026-12-28)

### Verdict

**There is no gap in the proof.** I re-derived every inequality in the Proposition (random finite sets, dense end), its Corollary, the Lemma (least common multiples) and Steps 1–4 of Appendix C by hand, and all of them hold. Step 2 matches `scripts/refine.py` and the note's refinement rule exactly. The Proposition and Corollary state what the proof proves. The quoted numbers are correct: about 204 at N = 10⁵ and about 0.42 at N = 10¹⁰, for k = N/2.

C68 can honestly be raised from CONJECTURE to PROOF. Before or with the raise, two things should change:
- **F1:** the text around C68 calls k = N an open case. That is false: E = [1, N] satisfies condition (4), so C56 already gives separation and pinning there.
- **F8:** the row's tier and status text must be updated.

The other findings are minor (F2–F7).

**Reading order.**
1. Note, Colour refinement (lines 104–123): the rule, stability and both proved parts.
2. Note, Part A from line 125 to line 292. This includes the Proposition (refinement isolates 2) with its Step 1, the C67 Proposition, the C68 Proposition, its Corollary, the outline and "What is not covered".
3. Note, Appendix B and Appendix C (lines 783–973), including the full C68 proof.
4. I did the hand derivation at this point, before opening anything else.
5. `scripts/refine.py`.
6. A search of the whole note for random, typical, generic, certified, dense, C67, C68 and C24. I also read lines 516–691: Where refinement fails, C50 under H, Related work, Q3, Q8, Implications and Open checks.
7. Only after all of that: claims.md rows C24 and C43–C68, then drafts/2026-12-28-T1-strong.md, then reviews/2026-12-28-proof-T1-strong.md, then `test_C68_*` in tests/test_claims.py.

### The proof, step by step

| Step | What I checked by hand | Result |
| --- | --- | --- |
| Lemma (lcm), divisibility | I = Σ(−1)^i C(n−m, i)/(m+i) with every m+i in [m, n], so lcm(1..n)·I is an integer. I = B(m, n−m+1) = 1/(m·C(n, m)). | correct |
| lcm(1..2m) ≥ 4^m/3, y ≤ log₂(3N)+2 | C(2m, m) is the largest of 2m+1 coefficients. m/(2m+1) ≥ 1/3. Minimality of m gives 2m < log₂(3N)+2. | correct |
| N ≥ 112 ⇒ N ≥ 2y(y+1) | lcm(1..n) for n = 6..13 is 60, 420, 840, 2520, 2520, 27720, 27720, 360360. So y = 7, 8, 9, 11, 13 on the stated intervals, with 2y(y+1) = 112, 144, 180, 264, 364. For N > 360360 (u > 20): 1012 against 349,525 at u = 20, and the ratio decreases because 1/(u+2) + 1/(u+3) < ln 2. | correct |
| Counts in a random subset | Covariances: k(k−1)/(N(N−1)) − (k/N)² ≤ 0, so Var ≤ kM/N. Markov on the number of s-subsets gives C(M, s)(k/N)^s ≤ (ekM/(sN))^s. | correct |
| Step 1, (∗) ⇒ r alone | A_r > A_p ≥ 0 gives r ∈ P(E). For p < r, p ≤ y, so (∗) applies with the roles exchanged. A_p is read from a prime's colour via Step 1 of C54 (A_p(1)). | correct; one clause missing (F7) |
| Step 1, gaps | 1/r − 1/p ≥ 1/(r(r+1)) ≥ 1/(y(y+1)). μ_r − μ_p ≥ 4γ − 2γ, using k/N ≤ 2γ. μ_r − γ ≥ k/y − k/(4y) − k/(8y) = 5k/(8y) ≥ k/(2y). | correct |
| (i) | Chebyshev with Var ≤ k/r. Σ_{r≤y} 1/r ≤ H_y − 1 ≤ ln y. (k ln y)/γ² = 16 ln y · y²(y+1)²/k. | correct (needs log = ln, F2) |
| (ii) | At most 2e²y primes, each with Var/γ² ≤ (k/y)/γ². Total 32e²y²(y+1)²/k. Primes p > N in this range have A_p = 0 anyway. | correct |
| (iii) | s = ⌈k/(2y)⌉ ≥ 1, so A_p < k/(2y) ⇔ A_p < s. ek/(ps) ≤ 2ey/p < 1/e. Empty if 2e²y > N. | correct |
| Combination | p ≤ 2e²y uses (i) or (ii). 2e²y < p ≤ N uses (iii). p > N has A_p = 0 < μ_r − γ < A_r. This covers primes dividing only sums. | correct |
| Step 2 | r alone ⇒ the colour of d gives v_r(d). For a ∈ E the summand list has one entry per b ≠ a and two entries (a, 2a). So S_q(a) = X_q(−a) + [q ∣ 2a]. The correction for r odd is v_r(a) ≥ j; for r = 2 it is v₂(a) ≥ j−1. | correct; matches refine.py (`triples` over a ≤ b, `as_summand` appended twice when a = b) and the rule's third bullet |
| Step 3, pairing | n ≥ ⌊N/q⌋ ≥ N/(2q), since N ≥ q. The pairs are disjoint, so n ≤ N/2. | correct |
| Step 3, random signs | Swaps preserve the conditioning information. The conditional law is uniform on 2^h sets. The difference is a constant plus h fair signs. h = 0 gives the trivial bound 1. | correct |
| Step 3, central binomial | c_{m+1}²(2m+3) ≤ c_m²(2m+1). For odd h, C(2m+1, m)/2^{2m+1} = c_{m+1}. | correct |
| Step 3, h rarely small | ϱ ≥ 2κ/N. The two-pair probability ratio is ≤ N(N−1)/((N−2)(N−3)) ≤ 1+8/N ⇔ 2N²−17N+24 ≥ 0 (root ≈ 6.71). 8nϱ/N ≤ 2N/(N−1) ≤ 3. Var ≤ 4nϱ. P(h ≤ nϱ/2) ≤ 16/(nϱ) ≤ 16q/κ. Otherwise the bound is √(2q/κ). | correct |
| Union | (q²/2)(√(2q/κ) + 16q/κ) = q^{5/2}/√(2κ) + 8q³/κ, increasing in q, over π(y) moduli, gives ε₃. | correct |
| Step 4 | The product of the q_r is lcm(1..y) ≥ N, and |a − a′| < N. A same-coloured a′ lies in E (starting colours). | correct |
| Corollary | ε₃ ≤ y^{7/2}/√(2κ) + 8y⁴/κ → 0. The first term of ε₁ is ≤ O(y⁴ log y)/κ because k ≥ κ. k/(2y) ≫ (log N)⁶. For the range, κ ≥ min(k, N−k)/2. | correct; uniformity only implicit (F4) |

### Verdict per item

1. **Statement versus proof: matches.**
   - N ≥ 112 supplies N ≥ 2y(y+1), N ≥ 2y ≥ q and N ≥ 7.
   - k ≥ 1 makes E nonempty and s ≥ 1. k < N gives κ > 0, used only in Step 3, as the remark says.
   - κ enters only ε₃; ε₁ depends on k; the constants are right.
   - The consequences (pinned, exact) come from the second proved part.
   - Edge cases are all handled:
     - k = 1 and k = N − 1 give κ < 1, so the bound is vacuous but true.
     - r = 2 is handled by the correction.
     - The double a + a contributes two entries.
     - 1 ∈ E is in no prime's list and counts in X_q(1).
     - Primes p > N, and primes dividing only sums, have A_p = 0.
     - 2e²y > N leaves (iii) empty.
     - h = 0 gives the trivial bound.
   - Uncovered ranges: the description of the lower gap is correct. The top window N − k ≲ (log N)^7 is correct except that k = N is not open (F1).
2. **Step 2 against refine.py and the rule: matches.** Every "the colour determines" step is justified. Step 1 of the C54 proof is worded generally ("the stable colour of a prime p determines…"), so citing it for every prime is legitimate. The note also uses it only as "A_p = A_p(1)".
3. **Cross-references: all resolve.** Step 1 of the C54 proof, the rule for summands, the second proved part, Lemma (least common multiples), Appendix C, Nair and Durkan in References, and `drafts/2026-12-28-T1-strong.md` (exists). Minor symbol clashes are listed in F5.
4. **Elsewhere in the note:**
   - No sentence links C68 to C24 or to infinite E. Lines 276, 292 and Q8 explicitly disclaim it.
   - The Summary and the openings of Part A and of Refinement on certified sets carry the k-range.
   - Related work (Random structures) states the range.
   - The Appendix B framing is unaffected, and the C68 sanity checks are called not evidence (line 972).
   - Problems: "k = N included" as open (F1), and the missing lower bound at line 219 (F3).
5. **Row, draft and review:**
   - The note matches the draft. The only change is the simplification n ≤ N/2, which the row records.
   - The numbers are correct by hand. N = 10⁵: y = 13, ε₁ ≈ 183.8, ε₃ ≈ 20.6, total ≈ 204.4. N = 10¹⁰: y = 25, π(y) = 9, ε₁ ≈ 0.024, ε₃ ≈ 0.398, total ≈ 0.42. With κ in place of k, ≈ 0.447, so the row's explanation of the draft's 0.45 is right.
   - Rows C54, C64 and C67 are consistent with C68.
   - The sanity checks are called sanity checks in the row, the draft and the note.
   - The Nair status is honest in the References, Open checks and the row.
   - The notation mapping in the row has small inaccuracies (F6).
6. **Tier: PROOF is honest.** The statement is about finite sets with an explicit bound, the proof is complete, and its dependencies (C54 Step 1, C64 (2)) are PROOF. The status must still name what is unchecked (F8).

### Findings

**F1 (minor, correctness: understates what is proved; touches the k-range sentences).** k = N is not open. E = [1, N] satisfies condition (4) of the Proposition (sufficient conditions for pinned E): 1 ∈ F₀, and n, 1 ∈ F gives n + 1 ∈ F. So C56 gives separation and pinning (C64 (2) gives exactness). The sentences at fault:
- Line 292: "The other is at the top: N − k at most of order (log N)^7, with k = N included." Also: "This is no evidence that the statement fails there."
- Q3 (b), line 633: "…and N − k at most of order (log N)^7, with k = N included."
- Q8, line 639: "Between these ranges, and for N − k at most of order (log N)^7, nothing is proved."
- Row C68: "Not claimed: k = N (the argument fails there)".
- Draft, *Gap*: "k = N included". Only the "C67 nor C68" wording there is literally true.

Fix: say the top window is 1 ≤ N − k ≲ (log N)^7. Add that for k = N, E = [1, N] satisfies condition (4), so refinement separates it by the Proposition (the conditions make refinement separate E); only the C68 argument fails there. In the row, put "k = N (covered by C56 via S4; the C68 argument fails there)".

**F2 (minor, correctness of constants).** The note never says that log is the natural logarithm. Both Step 1 (i) ("The sum of 1/r is at most 1/2 + … + 1/y ≤ log y") and the quoted numbers 204 and 0.42 need ln. The draft and row write ln. Fix: add "log is the natural logarithm" to the Proposition, or once in Setup.

**F3 (minor, overclaim by omission).** Line 219: "And for much larger k, up to N − (log N)^C with C > 7, refinement separates such a subset with probability tending to 1". This has no lower limit, so it can be read as covering every k from fixed up to N − (log N)^C. Fix: "for (log N)^C ≤ k ≤ N − (log N)^C, with fixed C > 7".

**F4 (minor, completeness of the Corollary's proof).** "For the range, …, so κ is at least half the smaller one, that is, κ ≥ (log N)^C/2. ∎" The uniformity step is left implicit. Fix: add that ε₁ decreases in k, ε₃ decreases in κ, and k ≥ κ ≥ (log N)^C/2. So over the range, ε₁ + ε₃ is at most the bound evaluated at k = κ = (log N)^C/2, which tends to 0.

**F5 (minor, symbol clashes in scope).**
- Appendix C uses j both as an exponent ("let q = r^j with j ≥ 1", "v_r(a) ≥ j") and as a residue ("a residue j mod q", "two residues i ≢ j"). Step 2 uses both readings.
- C is the absolute constant of the C67 Proposition (line 245) and also the "fixed C > 7" of lines 219 and 286, in the same section. C(n, m) is the binomial coefficient.
- n is reused, for the Lemma's index and for the Step 3 pair count.

Fix: rename the exponent (for example q = r^e) and the C68 constant (for example c > 7). This is optional for n.

**F6 (minor, row accuracy).** The row's "Where" column says: "it writes … M for M_q(j) and |C|". The note uses M only for |V| in "Counts in a random subset", where V is the draft's class C. It describes M_q(j) in words ("the numbers of integers in [1, N] that are ≡ i and ≡ j mod q"). The mapping also omits V for C, and "alone in its class" for the draft's "isolated". Fix: "V and M for the draft's C and |C|; M_q(j) described in words; 'alone in its class' for 'isolated'".

**F7 (minor, one clause).** Step 1: "The colour of a prime p ∈ P(E) determines A\_p, … So r is alone in its class." "Alone" (line 243) excludes every vertex, but the argument excludes only other primes. Fix: add "elements of D start with a different colour", as in the C54 Proposition.

**F8 (tier and status).** The row's tier still reads "CONJECTURE (proof in draft; …)". Fix: PROOF (uses C54 Step 1, C64 (2)), with the proof in the note, Appendix C. The status must name as unchecked:
- human read pending; reviews are by claim-reviewer only (draft and this integration);
- Nair (1982) not read: the attribution of m·C(n, m) ∣ lcm(1..n) to Nair is from memory, and the argument is confirmed in Jambriško–Vuković and proved in full in the note;
- no literature or prior-art search for the result;
- the Babai–Erdős–Selkow analogy in Related work was not checked against the source here;
- the uncovered ranges (corrected as in F1).

### Not checked

- Babai–Erdős–Selkow (1980), Theorem 1.2, and the accuracy of the Related work paraphrase.
- `scripts/t1_strong.py` and `results/t1_strong.json`: I did not run them. The test asserts the row's counts but uses `bound_table`, which has κ in place of k. The note's 204 and 0.42 are not under test; I verified them by hand only.
- The row's statement that E = [1, N], N ≤ 100, is separated. The test asserts only that L3 fails there. By F1, separation is proved anyway.
- Git history. Whether the working-copy note matches the last commit outside the lines read.
- The draft's assertion that the threshold condition fails at exactly 109 values with N ≤ 111. It is not used by the note.

### Files

- /Users/aarongreen/partial-addition-symmetry/note/partial-addition-symmetry.md (lines 104–123, 217–292, 593, 633, 639, 686, 913–973, 1010)
- /Users/aarongreen/partial-addition-symmetry/claims.md (rows C54, C64, C67, C68)
- /Users/aarongreen/partial-addition-symmetry/drafts/2026-12-28-T1-strong.md
- /Users/aarongreen/partial-addition-symmetry/reviews/2026-12-28-proof-T1-strong.md
- /Users/aarongreen/partial-addition-symmetry/scripts/refine.py
- /Users/aarongreen/partial-addition-symmetry/tests/test_claims.py (`_C68_check_rows`, `test_C68_T1_strong_sanity`, `test_C68_T1_strong_sanity_full`)

## Fixes made (integration session, 2026-12-28)

- **F1.** Fixed. The session checked the reason against the wording of condition (4): 1 ∈ F₀, and n, 1 ∈ F with n + 1 ∈ E gives n + 1 ∈ F, so F = \[1, N\]. The top window now reads 1 ≤ N − k, at most of order (log N)^7, in *What is not covered*, Q3 (b), Q8, Open checks and the row. The note and the row say that k = N is settled by S4 and C56. The draft's proof is not edited; its new status line carries the correction.
- **F2.** Fixed: the Proposition says that log is the natural logarithm.
- **F3.** Fixed: the opening of Refinement on certified sets gives both ends of the range.
- **F4.** Fixed: the Corollary's proof gives the uniform bound, with κ₀ = (log N)^c/2 in place of both k and κ.
- **F5.** Fixed for the exponent (now ℓ) and the constant (now c). The letter n is kept, the part marked optional: it is local to the Lemma in one place and to Step 3 in the other.
- **F6.** Fixed in the row, with ℓ and c added to the mapping.
- **F7.** Fixed: the clause is added in Step 1.
- **F8.** Fixed: tier and status rewritten. The Babai–Erdős–Selkow paraphrase rests on the reading recorded in reviews/2026-12-28-literature-C67.md (pp. 628–631); it was not reopened here.
- The fixes were not sent back for a re-read. F4 adds an argument, the monotonicity of ε₁ in k and of ε₃ in κ, which the reviewer proposed; F7 adds a clause to Step 1. The other fixes change wording, scope statements or letters.
- **Tier.** Raised from CONJECTURE to PROOF: this review re-derived the integrated proof from the note alone and found no gap, and the status names what is unchecked (human read; Nair 1982; prior art).
