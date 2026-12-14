# Literature check for C32: Green–Tao 2010, Corollary 1.9, against the published PDF (2026-12-14)

Scope: the session-summary action item "Read Maynard 2016, Theorem 3.4 and Green–Tao 2010, Corollary 1.9 in the actual PDFs". This file covers Green–Tao only. Maynard 2016 is still to do: its PDF was not among the downloads.

Source: B. Green, T. Tao, "Linear equations in primes", *Ann. of Math.* 171(3) (2010), 1753–1850, the published Annals PDF (the user's download, filename "green-tao 2019.pdf"). This is the citation in the note's reference list (doi 10.4007/annals.2010.171.1753). Earlier reviews (reviews/2026-12-06-proof-C32.md, reviews/2026-12-07-proof-C32-note.md) read arXiv:math/0606088 on ar5iv.

Read: Definition 1.1 (p. 1755), Lemma 1.3 (p. 1757), Definition 1.5 and Lemma 1.6 (pp. 1759–1761), Main Theorem and Corollary 1.7 with footnote 4 (p. 1763), Corollary 1.9 and its proof (p. 1766).

**Verdict: the note's statement and its use in Step 2 of C32 match the published Corollary 1.9.** The numbering is the same as in the arXiv version the reviews used. Nothing in the note needs to change.

## The statement, as published

> **Corollary 1.9** (Qualitative generalised H-L conjecture for finite complexity systems). Suppose that GI(s) and MN(s) are true for some s ⩾ 1. Let Ψ = (ψ_1, …, ψ_t) : ℤ^d → ℤ^t be a system of complexity at most s, and let K ⊂ ℝ^d be an open convex cone, that is to say an open convex set which is closed under dilations. Suppose that we have the following two local solvability conditions:
> - (Solvability at p) For each prime p, there exists n ∈ ℤ^d such that the forms ψ_1(n), …, ψ_t(n) are all coprime to p.
> - (Solvability at ∞) There exists n ∈ K ∩ ℤ^d such that ψ̇_1(n), …, ψ̇_t(n) > 0.
>
> Then there exist infinitely many n ∈ K ∩ ℤ^d such that ψ_1(n), …, ψ_t(n) are all prime.

Definition 1.1 requires the forms to be nonconstant, with no two rational multiples of each other. Lemma 1.6 says a system has finite complexity if and only if no two forms are affinely dependent. Lemma 1.3 glosses "affinely related" as "no two of the forms ψ̇_1, …, ψ̇_t are parallel". "Prime" means an element of P = {2, 3, 5, …} (p. 1754), so the values are positive primes.

## The note's paraphrase (First observations, second Theorem)

"Integer affine-linear forms, no two affinely dependent, with no local obstruction, are simultaneously prime at infinitely many integer points of an open convex cone on which their linear parts can all be positive. It is stated there conditionally on two conjectures, GI(s) and MN(s), since proved by Green, Tao and Ziegler (2012) and by Green and Tao (2012)."

| Hypothesis in the PDF | Note's wording | Match |
| --- | --- | --- |
| Complexity at most s, some s ≥ 1, with GI(s), MN(s) | "no two affinely dependent", plus GI(s), MN(s) since proved | Yes. By Lemma 1.6, no two affinely dependent gives finite complexity s ≤ t − dim(Ψ̇), and GI(s), MN(s) hold for every s by the two 2012 papers |
| K an open convex cone, closed under dilations | "an open convex cone" | Yes |
| Solvability at every prime p | "no local obstruction" | Yes |
| Some n ∈ K ∩ ℤ^d with every ψ̇_i(n) > 0 | "on which their linear parts can all be positive" | Yes. The PDF asks for an integer point; for an open cone a real point gives one, after scaling and a small move |
| Conclusion: infinitely many n ∈ K ∩ ℤ^d with all ψ_i(n) prime | "simultaneously prime at infinitely many integer points" of the cone | Yes |

## The use in Step 2

Forms in the variables (a, z): z, and a + Bxz for x ∈ X₀ = {(t_i + t_j)/2 : i ≤ j}. Cone K = {0 < a < z}.

- *Forms.* Integer coefficients, all nonconstant. Linear parts (0, 1) and (1, Bx). No two are parallel: (0, 1) is not parallel to any (1, Bx), and (1, Bx), (1, Bx′) are parallel only if x = x′. So the complexity is finite (Lemma 1.6), and no two forms are rational multiples (Definition 1.1).
- *Cone.* {0 < a < z} is open, convex, and closed under positive dilations.
- *Solvability at ∞.* (a, z) = (1, 2) ∈ K ∩ ℤ²: z = 2 > 0 and 1 + 2Bx > 0, since every x ∈ X₀ is a positive integer.
- *Solvability at p.* For p ∣ B, take a = z = 1: the values are 1 and 1 + Bx ≡ 1 mod p. For p ∤ B, take z = 1 and choose a outside the residues −Bx mod p (x ∈ X₀). That excludes at most |X₀| = m(m + 1)/2 ≤ m² residues, and m² < p, because every prime ≤ 4k² + max T divides B and k ≥ m.
- *Conclusion as used.* There are infinitely many points of K ∩ ℤ² with all forms prime. Each z bounds a (0 < a < z), so z is unbounded, and "there are solutions with z > B" follows.

## Not verified here

- Green–Tao 2012 (MN(s)) and Green–Tao–Ziegler 2012 (GI(s)) were not opened. The Annals PDF's footnote 4 (p. 1763, "Note added in April 2008") reports MN(s) resolved for every s; GI(s) for every s rests on the cited 2012 paper, as before.
- Maynard 2016, Theorem 3.4, including the bound on the a_i that was illegible on ar5iv: still to read in the PDF.
