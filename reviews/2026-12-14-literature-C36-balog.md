# Literature check for C36: Balog 1992, Theorem, read from the published pages (2026-12-14)

Scope: the citation C36 rests on, Balog's Theorem (A. Balog, "Linear equations in primes", *Mathematika* 39 (1992), 367–378), against the note's statement and use of it (First observations, "A second proof, without Green and Tao"). The C36 review (reviews/2026-12-12-proof-C36.md) read Balog's Theorem from OCR of a scan, with bound (4) damaged; the user checked (4) by eye against the scan on 2026-12-12.

Source: the user's download "balog1992.pdf", a scan of the published pages 367–370 (footer "[MATHEMATIKA, 39 (1992), 367–378]"). This is the same file as before, not a born-digital PDF; this time the pages were read as images, not through OCR, and every symbol needed below is legible.

Read: §1 with Corollary 3 (p. 367); the circle-method remarks (p. 368); §2: the system (1), conditions (C1) and (C2), full rank and strong full rank, admissible matrices (2) and (3), equivalence by rational row operations and column interchanges (pp. 368–369); the Theorem with bound (4), Corollaries 1–3 and the Corollary 3 matrix (pp. 369–370).

**Verdict: the note's statement and use of Balog's Theorem match the published text.** No gaps. C36 stays PROOF; no note change.

## The statement, as published (pp. 369–370)

> **Theorem.** If A = (a_ij) ∈ ℤ^(k×n) is an admissible matrix satisfying the local solvability conditions (C1) and (C2) then the number of solutions of (1) in positive primes p_i ⩽ X, i = 1, …, n, is
>
> ≫ X^(n−k) / (log X)^n        (4)
>
> whenever X > X₀(A). The implied constant depends on A.

- (1) is the homogeneous system Ap = 0 in positive primes p_1, …, p_n.
- (C1) Ax = 0 has a solution in real numbers with x_1, …, x_n > 0.
- (C2) Ax ≡ 0 (mod p^α) has a solution in integers with p ∤ x_1, …, x_n, for all prime powers p^α.
- Admissible: A is equivalent, by rational row operations and column interchanges, to a matrix of the form (3): diagonal blocks D_i ∈ ℤ^(k_i×(k_i+1)) of strong full rank (every k_i×k_i minor nonzero), and to their left blocks A_i ∈ ℤ^((k_1+…+k_i)×(n−(k_s+1)−…−(k_i+1))) of full rank, zeros elsewhere.

## Match with the note

| Point | Balog | Note | Match |
| --- | --- | --- | --- |
| System | k equations, n prime unknowns | n(n − 1)/2 equations p_u + p_v = 2D_uv c_uv, N = n + n(n − 1)/2 unknowns (n = |Γ|) | Yes, with Balog's n = N and k = n(n − 1)/2 |
| Bound | X^(n−k)/(log X)^n | X^n/(log X)^N | Yes: N − n(n − 1)/2 = n |
| Primes ≤ X | all unknowns | "solutions in primes up to X" | Yes |
| (C1) | positive real solution | p_g = 1, c_uv = 1/D_uv | Yes: 1 + 1 = 2D_uv · (1/D_uv) |
| (C2) | every prime power, every unknown a unit | "modulo every prime power q^a, with every unknown prime to q" | Yes, the same condition; the note's case split (q not an ℓ: all p_g ≡ 1; q = ℓ_g₀: p_g₀ ≡ 1, p_v ≡ −1 + q^(i(g₀⁻¹v))) gives unit c_uv, including q = 2 and the case a ≤ i |
| Admissible | form (3) after row operations and column interchanges | Corollary 3's order; diagonal blocks [1 \| −2·diag(D_uv)] with all maximal minors nonzero; off-diagonal blocks square with determinant ± a product of the −2D_uv | Yes (below) |
| Corollary 3 | m primes with all pairwise means prime, ≫ X^m/(log X)^(m(m+1)/2) | "for every m there are m primes whose pairwise averages are all prime" | Yes |
| Method | Hardy–Littlewood method; the prime k-tuples conjecture on average (Balog's earlier paper [1]) | "circle method and an average form of the prime k-tuples conjecture" | Yes |

**Admissibility, checked against definition (3).** Order the columns p_1 | p_2, c_12 | p_3, c_13, c_23 | …, and the rows in blocks i = 1, …, n − 1, block i holding the equations for the pairs (j, i + 1), j ≤ i. Then:
- D_i = [1-column of p_(i+1) | −2·diag(D_(j,i+1))] is i × (i + 1). Deleting the 1-column leaves a diagonal matrix with nonzero entries. Deleting the j-th −2D column leaves, up to sign, the product of the other −2D's. So D_i has strong full rank.
- A_i (rows of blocks 1, …, i, columns left of D_i) is square of size i(i + 1)/2. Its rows from block i are the unit vectors at p_1, …, p_i, so it is block-triangular over the earlier blocks, and it is nonsingular.

This differs from Corollary 3's matrix only by scaling the c-columns by D_uv, which keeps every minor nonzero. A scratch computation (not committed) built the matrix in this order for n = 3, …, 7, with D_uv drawn from {1, 5, 77, 1625}, and confirmed that every D_i has strong full rank and every A_i has full rank.

## Not verified here

- The proof of Balog's Theorem, and the lemma from his earlier paper [1] it rests on: LITERATURE, as before.
- The note's own count of degenerate solutions (O(X^(n−1)) solutions with two unknowns equal, or one equal to 2 or an ℓ_g). That is the note's argument, not Balog's; the C36 review covered it.
