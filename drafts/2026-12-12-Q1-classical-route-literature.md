# Q1: can C18 avoid Green–Tao? Literature check (2026-12-12)

Question: the proposed route (Cayley-star design, every sum = 2 · fixed aux-prime product · one new prime)
needs, for E = {p_g : g ∈ Γ}, all forms p_g = M x_g + R_g and c_gh = (M(x_g + x_h) + R_g + R_h)/(2 D_gh)
to be prime at once. Which theorem gives that, and does it need Green–Tao?

## Findings (Green–Tao, Linear equations in primes, Ann. Math. 171 (2010); arXiv math/0606088, read in full text)

- Definition 1.5 (complexity): "Ψ has i-complexity at most s if one can cover the t−1 forms
  {ψj : j ∈ [t]\{i}} by s+1 classes, such that ψi does not lie in the affine-linear span of any of these classes."
- Example 4 ("Balog's example"): Ψ(n1,…,nd) = (ni + nj + 1)_{1⩽i⩽j⩽d}, "which counts d-tuples of odd primes
  p1,…,pd, all of whose midpoints (pi+pj)/2 are also prime, has complexity 1, even though t is quite large."
  Their proof is the partition argument we used. Our system has the same linear parts up to scalar
  multiples (forms x_g and x_g + x_h), so it also has complexity 1.
- §1, after Lemma 1.6: "For systems of complexity 0, the generalised Hardy-Littlewood conjecture follows easily
  from the prime number theorem in APs (1.5). For systems of complexity 1, the conjecture can be treated by the
  Hardy-Littlewood circle method (see e.g. [3, 4]). Systems of complexity 2 or higher, on the other hand, are
  largely out of reach of the circle method." [3] = Balog, The Hardy–Littlewood k-tuple conjecture on average
  (1990); [4] = Balog, Linear equations in primes, Mathematika 39 (1992) 367–378.
- Abstract and §1: GI(s), MN(s) "have long been known to be true for s = 1 (essentially by work of
  Hardy-Littlewood and Vinogradov)"; "the case s = 1 is classical".
- Corollary 1.9 (qualitative, complexity ⩽ s, GI(s) and MN(s) assumed — so unconditional for s = 1):
  if for each prime p some n makes all forms coprime to p, and some n in an open convex cone K makes all linear
  parts positive, then infinitely many n ∈ K make all forms prime.

## Consequence for the route

- The existence step needs only the complexity-1 case of the generalised Hardy–Littlewood conjecture. Local
  solvability: put every prime up to (number of forms) into M with residues making all forms nonzero mod p
  (as in a5_construct.py); larger p are handled by choosing n mod p. Positivity at ∞ is clear.
- C18 currently uses Green–Tao 2008 (long progressions; complexity k − 2, unbounded). The route replaces it with
  complexity-1 input, which Green–Tao themselves call classical (circle method).

## Still open

- (Resolved below: Balog 1992 read in full.)
- Henriot, On systems of complexity one in the primes (arXiv 1403.7040): "Systems of complexity at most one may
  be analyzed by methods of classical Fourier analysis", but its theorem is a density (Roth-type) result in
  dense subsets of the primes, not a count; not needed here.
- The combinatorial half (Cayley-star design gives exactly Γ, profiles distinct, small cases) is unwritten.

Sources: arxiv.org/abs/math/0606088 (full text read); cambridge.org Mathematika 39 (1992) 367–378 page (§1 only);
arxiv.org/abs/1403.7040 (introduction read).

## Balog 1992 read (scanned copy with OCR layer, user's download; not committed)

A. Balog, Linear equations in primes, Mathematika 39 (1992) 367–378.

- Scope (§2): homogeneous systems Ap = 0, A ∈ Z^{k×n}, unknowns p1, …, pn positive primes. Local conditions:
  "(C1) Ax = 0 has a solution x = (x1,…,xn) in real numbers with x1 > 0,…,xn > 0. (C2) Ax = 0 (mod p^a)
  has a solution x in integers with p ∤ x1,…,xn for all prime powers p^a."
- Structure condition: A "admissible" (defined inductively through block forms (2), (3) whose blocks have
  full rank / strong full rank, up to rational row operations and column interchanges).
- THEOREM: "If A = (aij) ∈ Z^{k×n} is an admissible matrix satisfying the local solvability conditions (C1) and
  (C2) then the number of solutions of (1) in positive primes pi ⩽ X, i = 1,…,n, is ≫ X^{n−k}/(log X)^n
  whenever X > X0(A). The implied constant depends on A." [(4) OCR-damaged; the user checked it by eye against the scan on 2026-12-12: this lower bound.]
- Corollary 3: for every m ⩾ 2 there are distinct primes p1 < … < pm with every (pi + pj)/2 prime; the matrix
  (rows pi + pj − 2qij = 0) "is obviously admissible".
- Method: Hardy–Littlewood circle method plus the prime k-tuples conjecture on average (Balog 1990, a
  Bombieri–Vinogradov-type result). No Green–Tao input (the paper predates it).

## Consequence

Our system is homogeneous: p_g + p_h − 2 D_gh c_gh = 0 for every pair {g, h}, unknowns p_g and c_gh all prime.
Its matrix is Corollary 3's matrix with the column of c_gh multiplied by D_gh. Multiplying columns by nonzero
constants multiplies every minor by a nonzero constant, so full rank and strong full rank, and hence
admissibility, are unchanged (to be written out carefully).
- No congruence conditions need imposing: if c_gh is a prime larger than every auxiliary prime, then
  p_g + p_h = 2 D_gh c_gh has exactly the designed factorization (v2 = 1, exact aux exponents, one private
  prime). Every sum outside the stars is 2 c_gh.
- (C1): x_g = 1, c_gh = 1/D_gh. (C2): mod 2^a take every x_g = 1; mod an aux prime ℓ^a use the star residues
  (center r, leaves −r with exact valuations i, all other elements one residue t ∉ {0, ±r}, possible for
  ℓ ⩾ 5); mod any other p^a take every x_g = 1. All c_gh are then units.
- Distinctness (p_g distinct, c_gh distinct and different from the p_g and the aux primes) must be shown to
  cost only lower-order terms. Balog gets distinct primes in Corollary 3; check how, and adapt.

So the existence step of the Cayley-star route follows from Balog 1992's Theorem, with no Green–Tao.
Remaining for a proof: (i) the combinatorial lemma (the design's symmetry group is exactly Γ, profiles
distinct, small groups); (ii) admissibility under column scaling, written out; (iii) distinctness.
