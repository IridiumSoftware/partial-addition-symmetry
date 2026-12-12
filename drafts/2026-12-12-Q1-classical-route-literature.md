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

- Citation. Green–Tao 2010 Cor 1.9 at s = 1 is a clean, unconditional citation, but it is a theorem of the
  Green–Tao paper (their transference machinery plus the classical GI(1), MN(1)). For a proof that cites only
  classical work we need a circle-method theorem covering general complexity-1 systems with coefficients and
  congruence conditions. Balog 1992 is the reference Green–Tao give, but it is paywalled: only §1 was readable
  ("Almost no other general result has appeared so far, due probably to the fact that such a theorem is clumsy
  to state"). Whether its theorem covers our system, or only Balog's midpoint system, is unverified.
- Henriot, On systems of complexity one in the primes (arXiv 1403.7040): "Systems of complexity at most one may
  be analyzed by methods of classical Fourier analysis", but its theorem is a density (Roth-type) result in
  dense subsets of the primes, not a count; not needed here.
- The combinatorial half (Cayley-star design gives exactly Γ, profiles distinct, small cases) is unwritten.

Sources: arxiv.org/abs/math/0606088 (full text read); cambridge.org Mathematika 39 (1992) 367–378 page (§1 only);
arxiv.org/abs/1403.7040 (introduction read).
