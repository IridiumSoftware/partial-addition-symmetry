# Every finite group is H_E for a finite set of primes, without Green–Tao (draft, 2026-12-12)

Status: draft for review (CONJECTURE row C36). Replaces Green–Tao (2008) in C18 by Balog (1992).
Literature check: drafts/2026-12-12-Q1-classical-route-literature.md.

## Statement

**Theorem.** For every finite group Γ there is a finite set E of primes with H_E ≅ Γ. The proof uses
Balog, *Linear equations in primes*, Mathematika 39 (1992), Theorem, and no Green–Tao input.

Small cases. |Γ| = 1: E = {3}; D = {3, 6}, P(E) = {2, 3}, and every φ ∈ G_E fixes 3 (Lemma 1) and 2 (Lemma 3),
so H_E = 1. |Γ| = 2: E = {3, 5}; D = {3, 5, 6, 8, 10}, P(E) = {2, 3, 5}; φ fixes 2, permutes {3, 5}, and the
swap is additive on E (it fixes 8 = 3 + 5 and swaps 6 ↔ 10), so H_E ≅ Z/2.

From now on n = |Γ| ≥ 3.

## Construction

Let S = Γ ∖ {1} and fix a bijection i : S → {1, …, n − 1}. For g ∈ Γ choose an odd prime ℓ_g, the ℓ_g
distinct. For u ≠ v in Γ put

    D_uv = ℓ_u^{i(u⁻¹v)} · ℓ_v^{i(v⁻¹u)}     (so D_uv = D_vu, and D_uv ≥ 9).

Suppose there are primes p_g (g ∈ Γ) and c_uv (unordered pairs u ≠ v) such that

    (★)  p_u + p_v = 2 · D_uv · c_uv   for all u ≠ v,

and all the primes 2, ℓ_g, p_g, c_uv are pairwise distinct. Let E = {p_g : g ∈ Γ}.

In words: ℓ_g divides exactly the sums containing p_g (a star centred at p_g, which is bipartite, as any
one prime's divisibility pattern on E must be), and its exponent in p_g + p_h names g⁻¹h. This is the
A5 certificate's idea (C35) with stars in place of coloured 4-cycles.

## Combinatorial lemma: H_E ≅ Γ

D = E ∪ (E + E) consists of the p_g, the 2p_g, and the sums s_uv = p_u + p_v = 2 ℓ_u^a ℓ_v^b c_uv
(a = i(u⁻¹v), b = i(v⁻¹u)). These are distinct: 2p_g = s_uv would give p_g = D_uv c_uv, not prime.
So P(E) = {2} ∪ {p_g} ∪ {ℓ_g} ∪ {c_uv}, and the elements of D each prime divides are:

- 2: every 2p_g and every s_uv;
- p_g: p_g and 2p_g only (p_g is none of the ℓ, c);
- ℓ_g: exactly the n − 1 sums s_gv, v ≠ g, with exponents i(g⁻¹v), which run through 1, …, n − 1;
- c_uv: exactly one element, s_uv.

Let φ ∈ H_E with prime permutation σ.

1. φ permutes E (Lemma 1): φ(p_g) = p_π(g) for a permutation π of Γ. φ fixes 2 (Lemma 3).
2. φ maps D onto D (φ(E) = E, φ(2a) = 2φ(a), φ(a + b) = φ(a) + φ(b)), and q ∣ d ⟺ σ(q) ∣ φ(d). So σ
   preserves the number of elements of D a prime divides. Among the primes outside {2} ∪ E, the ℓ_g divide
   n − 1 ≥ 2 elements and the c_uv divide one, so σ(ℓ_g) = ℓ_τ(g) for a permutation τ of Γ, and σ permutes
   the c_uv.
3. τ = π. For v ≠ u, ℓ_τ(u) = σ(ℓ_u) divides φ(s_uv) = p_π(u) + p_π(v) = s_π(u)π(v), so τ(u) ∈ {π(u), π(v)}.
   Since n ≥ 3 there are two different v ≠ u, and the intersection of the two sets is {π(u)}.
4. π is a left translation. Comparing exponents of ℓ_π(u) = σ(ℓ_u) in φ(s_uv) = s_π(u)π(v): the exponent of ℓ_u
   in s_uv is i(u⁻¹v), and that of ℓ_π(u) in s_π(u)π(v) is i(π(u)⁻¹π(v)); σ preserves exponents. Since i is
   injective, u⁻¹v = π(u)⁻¹π(v) for all u ≠ v. Taking u = 1: π(v) = h v with h = π(1).
5. π determines σ on P(E): σ(p_g) = p_hg, σ(ℓ_g) = ℓ_hg, and σ(c_uv) = c_hu,hv (the only prime other than 2
   and the ℓ dividing φ(s_uv) = s_hu,hv). σ fixes 2 and everything outside P(E). So φ ↦ h is an injective map
   H_E → Γ, and it is a homomorphism: if φ, ψ give h, k then φψ sends p_g to p_hkg.
6. Every h occurs. Let σ_h be the permutation above and φ = φ_{σ_h}. Then φ(E) = E, φ(2p_g) = 2p_hg, and
   φ(s_uv) = 2 ℓ_hu^{i(u⁻¹v)} ℓ_hv^{i(v⁻¹u)} c_hu,hv = 2 D_hu,hv c_hu,hv = s_hu,hv = φ(p_u) + φ(p_v),
   because (hu)⁻¹(hv) = u⁻¹v. By Lemma 1, φ ∈ G_E, and it fixes the primes outside P(E), so φ ∈ H_E.

Hence H_E ≅ Γ. ∎

## Existence of the primes (Balog 1992)

Unknowns: the n primes p_g and the k = n(n − 1)/2 primes c_uv; N = n + k unknowns, k equations (★), each
p_u + p_v − 2 D_uv c_uv = 0. This is a homogeneous system Ap = 0, A ∈ Z^{k×N}.

**Balog's Theorem** (§2): if A is admissible and satisfies (C1) and (C2), the number of solutions in positive
primes ⩽ X is ≫ X^{N−k}/(log X)^N for X > X₀(A). Here N − k = n.

- *Admissible.* A is itself of Balog's form (3), with no row operations or column interchanges. Order Γ as
  g_1, …, g_n (write a for g_a) and the columns as p_1, p_2, c_12 | p_3, c_13, c_23 | … | p_n, c_1n, …, c_{n−1,n}
  (Balog's own layout, p. 370); put the rows in groups i = 1, …, n − 1, group i being the rows (a, i + 1),
  a ⩽ i. So k_i = i and s = n − 1.
  - D_i (group i rows; columns p_{i+1}, c_{1,i+1}, …, c_{i,i+1}) is [1 | −2 diag(D_{a,i+1})]. Dropping the
    first column leaves a nonsingular diagonal matrix; dropping c_{a,i+1} leaves a matrix of determinant
    ±∏_{b≠a}(−2 D_{b,i+1}) ≠ 0. So D_i has strong full rank.
  - Zero blocks: row (a, i + 1) involves only p_a, p_{i+1}, c_{a,i+1}, all at or to the left of D_i.
  - A_i (rows (a, b) with b ⩽ i + 1; columns p_1, …, p_i and c_ab with b ⩽ i) is square, i(i+1)/2 by
    i(i+1)/2 (Balog's inequality n ⩾ k + k_i + s − i + 1 holds with equality). Ordering its rows old pairs
    then new, A_i = [[*, −2Δ], [I_i, 0]] with Δ diagonal and nonsingular, so det A_i = ±det(−2Δ) ≠ 0: full rank.
  So A has form (3) and is admissible. (Checked with exact arithmetic for n = 2, …, 6 with random odd D_uv:
  reviews/2026-12-12-proof-C36.md, appendix.) Equivalently: Balog's Corollary 3 matrix A₀ (all D_uv = 1) is
  of form (3) by the same check, and right multiplication by a nonsingular diagonal matrix keeps every zero
  block zero and every minor nonzero.
- *(C1)* p_g = 1, c_uv = 1/D_uv is a positive real solution.
- *(C2)* For every prime power q^a we need an integer solution with all coordinates prime to q.
  - q = 2: x_g = 1, and y_uv odd with D_uv y_uv ≡ 1 mod 2^{a−1} (D_uv is odd).
  - q odd, q ∉ {ℓ_g}: x_g = 1, y_uv ≡ D_uv⁻¹ mod q^a.
  - q = ℓ_{g₀}: x_{g₀} = 1 and x_v = −1 + q^{i(g₀⁻¹v)} for v ≠ g₀. Then v_q(x_{g₀} + x_v) = i(g₀⁻¹v) = v_q(D_{g₀v}),
    while for u, v ≠ g₀, x_u + x_v ≡ −2 ≢ 0 mod q and v_q(D_uv) = 0. In each case x_u + x_v = q^e w and
    2 D_uv = q^e w′ with w, w′ prime to q (e = v_q(D_uv)), so y_uv ≡ w w′⁻¹ mod q^a is a unit solving the
    equation. All x_g are units (x_v ≡ −1).
- *Distinctness.* Solutions in which two unknowns coincide, or an unknown equals 2 or some ℓ_g, satisfy an
  extra linear equation in the p_g that is not implied by (★): p_u = p_v; c_uv = c_u′v′ for different pairs
  (a nonzero form in the p's); c_uv = p_w (coefficient −2D_uv ≠ 0 on p_w if w ∉ {u, v}, and p_v = (2D_uv − 1)p_u
  if w = u); p_w = const; c_uv = const. Since the c_uv are determined by the p_g, each type has O(X^{n−1})
  integer solutions with all unknowns ⩽ X, and there are finitely many types. As X^{n−1} = o(X^n/(log X)^N),
  for large X some solution in primes has all unknowns distinct and different from 2 and the ℓ_g.

So primes satisfying (★) with all the distinctness conditions exist, and the combinatorial lemma gives
H_E ≅ Γ. ∎

## What to check in review

1. Balog's Theorem as read from the scan: the statement, the lower bound (4) (≫ X^{n−k}/(log X)^n; the user
   checked this by eye against the scan on 2026-12-12),
   that (C2) is for all prime powers, and that "positive primes p_i ⩽ X" bounds every unknown.
2. That Corollary 3's matrix is admissible in Balog's sense (he says "obviously"); our scaling argument rests
   on it.
3. The scaling argument against Balog's exact definition (inductive form (2) and its unrolled form (3), with
   rational row operations and column interchanges).
4. The combinatorial lemma, especially steps 2–4 (uses n ≥ 3) and the exponent bookkeeping.
5. Whether the remark "any one prime's divisibility pattern on E is bipartite" is needed (it is not used in the
   proof; it only motivates the stars).

## Relation to the note

C18 (the note's Theorem) uses Green–Tao (2008) for a long progression of primes. This construction needs only
Balog's complexity-1 theorem (circle method + the prime k-tuples conjecture on average, Balog 1990). If it
survives review, the note's Theorem could cite Balog instead, or give both proofs.

## Computer checks (not part of the proof)

- `test_C36_star_design_symbolic`: for all 12 groups of order 3–8 (Z/3 … Z/8, V4, S3, Z/4×Z/2, (Z/2)³, D4, Q8),
  brute force over all n! permutations of Γ finds that the labelled star design's symmetry group is exactly
  the left-regular representation (the lemma, without using its proof).
- `test_C36_star_prime_certificates`: real primes from `drafts/q1-scratch/star_construct.py` (aux 5, 7, 11, 13;
  residues as in the (C2) argument, with the others at −2), H_E computed by `scripts/images.py`:
  - Z/3: {32164377478001, 136252719920129, 202848083553149};
  - Z/4: {353652843141022927501, 1500724777794483943129, 2233329190849877543149, 2112711409706069075749};
  - V4: {353754687914948822501, 1499025497632712250629, 2232358880882490783149, 2116584362866502933249}.
  Each has H_E exactly the left-regular group, as the lemma predicts. Z/4 and V4 use the same aux primes and
  differ only in the exponent labels.
