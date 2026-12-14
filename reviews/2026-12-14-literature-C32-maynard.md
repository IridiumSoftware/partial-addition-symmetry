# Literature check for C32: Maynard 2016, Theorem 3.4, against the published PDF (2026-12-14)

Scope: the second half of the session-summary action item "Read Maynard 2016, Theorem 3.4 and Green–Tao 2010, Corollary 1.9 in the actual PDFs". The Green–Tao half is in reviews/2026-12-14-literature-C32-green-tao.md.

Source: J. Maynard, "Dense clusters of primes in subsets", *Compositio Math.* 152 (2016), 1517–1554, the published PDF (the user's download "maynard 2016.pdf"; doi 10.1112/S0010437X16007296, as in the note's reference list). Earlier reviews read arXiv:1405.2593 on ar5iv, where the bound on the a_i was illegible beyond "a power of log x".

Read: §1, including the definition of admissible sets (p. 1517); §2, Hypothesis 1; §3, Theorems 3.1–3.5 and the remarks after them (pp. 1518–1521); §4, Notation; §5, Outline; the statement of Proposition 6.1 (p. 1523).

**Verdict: Theorem 3.4 covers the use in Step 1 of C32.** The note's statement has one small mismatch with the paper's definition, b_i ≥ 0 where the paper has positive integers (gap 1). It does not affect the proof, because the forms used have b_i ≥ 1. The bound that was illegible on ar5iv is a_i ≪ (log x)^(1/ε).

## The statement, as published (p. 1520)

> **Theorem 3.4.** Fix m ∈ ℕ and ε > 0. There exists a k = k_m ⩽ exp(Cm) such that for x > x₀(ε, m) and x^(7/12+ε) ⩽ y ⩽ x and for any admissible set ℒ = {L_1, …, L_k} where L_i(n) = a_i n + b_i with a_i ≪ (log x)^(1/ε) and b_i ≪ x, we have
>
> #{n ∈ [x, x + y] : at least m of L_i(n) are prime} ≫ y / (log x)^k.
>
> Here C > 0 is a fixed constant.

The definition of admissible (§1, p. 1517): "Let ℒ = {L_1, …, L_k} be a set of distinct linear functions L_i(n) = a_i n + b_i (1 ⩽ i ⩽ k) with coefficients in the positive integers. We say such a set is admissible if ∏ L_i(n) has no fixed prime divisor (that is, for every prime p there is an integer n_p such that ∏ L_i(n_p) is coprime to p)." "Prime" means an element of ℙ = {2, 3, …} (§4).

The paper is not uniform about the coefficients. Theorem 3.1 allows 0 ⩽ a_i, b_i ⩽ x^α, Proposition 6.1 asks for 1 ⩽ a_i, b_i ⩽ x^α, and §4 works with a_i, b_i ∈ ℤ, a_i ≠ 0. Theorem 3.4 itself only refers to "admissible", which §1 defines with positive integer coefficients. The safe reading is a_i, b_i ≥ 1.

## The note's statement (First observations, second Theorem)

"*Maynard (2016), Theorem 3.4.* For each m there is a k such that, for any admissible set of k linear forms a_i n + b_i (a_i ≥ 1, b_i ≥ 0), infinitely many n make at least m of the forms prime. (The theorem counts n in [x, x + y]; fix the forms, take y = x and let x → ∞.)"

| Point | PDF | Note | Match |
| --- | --- | --- | --- |
| k depends only on m | k = k_m ⩽ exp(Cm) | "for each m there is a k" | Yes |
| Coefficients | admissible: distinct forms, coefficients positive integers | a_i ≥ 1, b_i ≥ 0 | Not exactly: b_i ≥ 0 is wider than the definition (gap 1) |
| Size of coefficients | a_i ≪ (log x)^(1/ε), b_i ≪ x | not stated | Yes for fixed forms: both bounds hold for all large x |
| Range of y | x^(7/12+ε) ⩽ y ⩽ x, x > x₀(ε, m) | "take y = x" | Yes, for any fixed ε ∈ (0, 5/12], so that the range is nonempty (gap 2) |
| Conclusion | count ≫ y/(log x)^k | "infinitely many n" | Yes: with y = x the count is ≫ x/(log x)^k ≥ 1 for large x, giving such an n in [x, 2x]; letting x → ∞ gives infinitely many |

## The use in Step 1

The forms are Wn + u + t, t ∈ T = {2·k!·4^j : 1 ≤ j ≤ k}, from a state (u, W) with W ≥ 1, u ≥ 0 and gcd(u + t, W) = 1.

- *Distinct, positive integer coefficients.* a_i = W ≥ 1 and b_i = u + t ≥ t ≥ 8·k! ≥ 1. The t are distinct, so the forms are distinct. They are admissible in the paper's sense.
- *Admissibility.* As in the note: at p ∣ W, no form vanishes mod p, since gcd(u + t, W) = 1. At p ∤ W, at most k residues are roots. If p ≤ k, then p ∣ t for every t ∈ T, so all forms agree mod p and there is one root. If p > k, at most k < p residues are excluded. Either way a residue n_p survives.
- *Size.* The forms are fixed, so a_i = W ≪ (log x)^(1/ε) and b_i ≪ x hold for all large x.
- *k ≥ m.* Step 1 says "let k be as in Maynard's theorem, with k ≥ m". This is automatic: for k < m the count is 0, contradicting the lower bound. It is not an extra choice (gap 3).

## Gaps (wording only, none affects the proof)

1. **b_i ≥ 0.** Location: the note's black-box list, Maynard bullet, and drafts/2026-12-06-C32-whole-group.md (same sentence). The paper's admissible sets have positive integer coefficients. Fix: "(a_i, b_i ≥ 1)". The proof uses only b_i = u + t ≥ 1.
2. **ε is implicit.** Location: the same parenthetical. Fix, optional: "fix ε ≤ 5/12, take y = x and let x → ∞".
3. **"with k ≥ m".** Location: Step 1. It reads as a choice, but it holds automatically. Fix, optional: "Let k be as in Maynard's theorem (necessarily k ≥ m)".

These are changes to the note's wording. No tier changes. All three were fixed on 2026-12-14, in the note (the .md and the source Claude Doc) and, for gaps 1 and 2, in drafts/2026-12-06-C32-whole-group.md.

## Not verified here

- The proof of Theorem 3.4 (it rests on Theorem 3.1 and a Bombieri–Vinogradov-type theorem for short intervals, Timofeev 1987). Taken as LITERATURE, as before.
