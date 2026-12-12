# Q1 (explicit prime certificates): working notes, 2026-12-11

Not a result. Notes to resume from; nothing here is in claims.md.

## Target
Sets E of primes with H_E exactly Z/3, Z/4, Z/5, D4 (later A5). Already known with E prime:
Z/2 ({3, 5}), S3 ({3, 7, 19}, C16). The Z/3-Z/5 and D4 examples in C16/C17 use composite E.

## Route A: all averages prime (Step 1 generalised)
If every pairwise average of E is prime, H_E = A(E) (Freiman group). Smallest sets found by
exhaustive search (q1-scratch/search1.py, search2.py):
- Z/3: S = {0, 3, 4, 5, 10, 16}, 18 distinct sums (k = 6, span 16). Orbits on S+S: E = {0,6,32},{8,10,20};
  averages {3,16,19},{4,13,21},{5,7,26},{9,14,15}.
- k = 7, span <= 22: more Z/3 and D4 (25 sums), e.g. D4 from (0,2,5,6,12,13,16). No Z/4, Z/5, Z/6.
- k = 8 search was not finished.
Cost: needs all 18 values a + D*m (m in S+S) prime at once: ~1e-13 per a. Too hard in Python.

## Error found and fixed (do not repeat)
Composite averages do NOT work even if pairwise coprime: an average 2*x*y with x, y private primes
lets phi swap x and y, an extra Z/2 in H_E. Candidate a = 206312479, D = 200560490130 (six E primes,
all averages squarefree semiprimes) is therefore NOT a Z/3 certificate (H_E has order ~3*2^12).
Averages must be prime, or have all exponents distinct.

## Route B (in progress): random search over small primes
Small primes give shared label primes (3, 5, 7 divide many sums), so rich structure for free.
refine.solve is fast on primes < 600 (300 sets in 0.1 s). First run: order 8 from
{83, 179, 239, 383, 389} (type not yet identified). Script: q1-scratch/primeset_search.py
(run from scripts/: ../.venv/bin/python ../drafts/q1-scratch/primeset_search.py SEED SECS 4,5,6,7 600).
Next: run it for longer, identify group types, verify any hit in GAP (cross_check.g HE) as the
independent check, then add EVIDENCE/COMPUTED rows with tests named after the claim ID.

## Solver note
refine.solve and GAP both stall when a class of ~12 label primes has private primes (backtracking
only checks a sum once all its primes are assigned). Fine for small primes.

## Addendum: k = 8 Freiman search finished (span <= 22)
- Z/4 first appears at k = 8: S = (0, 1, 3, 5, 8, 10, 12, 13), 25 distinct sums.
- D4 at k = 8 with span 12: (0, 1, 2, 5, 7, 10, 11, 12), 25 sums.
- Still no Z/5 or Z/6 up to k = 8. Route A would need 25 simultaneous primes for these.

## Session 2 (2026-12-11 evening): Route B works
Random search over small primes found, each confirmed by refine.solve and brute.H (test_C33_prime_certificates):
- D4: {13, 31, 61, 103}. Hand proof: mod 4 split {13, 61} / {31, 103}; cross sums 4*prime (44, 92, 164, 116)
  form a 4-cycle, diagonals 2*prime (74, 134); 2 fixed preserves v2, odd parts prime so no extra swaps. GAP: [8,3].
- Z/3: {101, 269, 953, 1021}. 1021 fixed; spokes 2*3*(shared)*(private); each triangle sum shares one prime with
  the spoke at one endpoint (5, 17, 47), consistently oriented, so reflections die. GAP timed out (25 min).
- Z/4: {73, 113, 157, 677}. Directed 4-cycle 73 -> 113 -> 677 -> 157; 3 and 5 swap, exponents 5^3, 3^3. GAP: [4,1].
- Z/6: {293, 1433, 1481, 2053, 2081}. Not yet analysed by hand; no GAP run.
- Z/5: none among 4.5 million random sets of 5-6 primes < 3000. Needs a designed search
  (e.g. hub + oriented 5-cycle as in the Z/3 example, with the 5 chords rotation-invariant).

## GAP check done (2026-12-11, late)
The original cross_check.g stalls on Z/3 (set-of-sets stabilizer in Sym(15)). drafts/q1-scratch/gap_he2.g first
restricts to permutations preserving each prime's signature (which elements of D it divides, with what exponent,
whether in E or E+E), a necessary condition; the exact filter is unchanged. Results: D4 [8,3], Z/3 [3,1] (10 ms),
Z/4 [4,1], Z/6 [6,2] (7 min); Z/3 and Z/6 elements identical to refine.solve.
Caveat on Z/6: its Z/2 is the private-pair swap 17 <-> 23 (293 + 2053 = 2*3*17*23), fixing E; the Z/3 rotates
1433 -> 2081 -> 1481. So it is a genuine H_E = Z/6, but a cheap one. A Z/6 acting faithfully on E would be nicer.

## Session 3 (2026-12-12): Z/5 by construction
Why random search fails (my argument, unreviewed): if sigma rotates p0..p4, a fixed odd prime l divides p+q iff
q = -p mod l, a bipartite pattern; 2 gives cliques (v2 = 1) vs bipartite (v2 >= 2). sigma-invariant graphs on
5 points (C5, pentagram, K5) all have odd cycles, so all p_i lie in one class mod 4, every sum is 2*(odd), and
every odd prime in those sums moves in a 5-cycle. Also A(S) = Z/p is impossible for odd prime p (circulant
relations need Phi_p | c, which forces equal coefficients), so the prime-average route cannot give Z/5.
Design (drafts/q1-scratch/z5_construct.py): side q_i + q_{i+1} = 2*l_i*x_i, chord q_i + q_{i+2} = 2*l_i*y_i,
15 odd primes distinct. Chiral by construction. N = 3000, 90 s: 17 candidates, all H_E = Z/5 (refine.solve).
Smallest max: {283, 619, 751, 1051, 1663} (design order as listed; e.g. 283+619 = 2*11*41, 283+751 = 2*11*47);
the generator's cycle is 283 -> 1051 -> 619 -> 1663 -> 751; brute.H agrees; GAP [5,1].
Recorded as C34.

## Session 4 (2026-12-12): Z/2, S3, A5
- Z/2 = {3, 5} (3 + 5 = 8), added to C33; S3 = {3, 7, 19} was already C16.
- A5 by construction (drafts/q1-scratch/a5_construct.py), recorded as C35. Why this design (my argument,
  unreviewed): A5 must act on E (H_E with E fixed is a product of symmetric groups), so on 5 points. A single
  prime's divisibility pattern on E is a union of complete bipartite graphs, and each has a transposition
  among its automorphisms, so plain gadgets give S5-invariant families. With exponents 1 and 2 on a 4-cycle
  (opposite edges same exponent) the automorphism group is V4, inside A5: its A5-orbit (15 gadgets) is half
  of its S5-orbit. Each sum is then 2 * three aux primes * three aux primes squared * a cofactor, and the
  cofactors must be prime: a 5-partite clique search over primes in the CRT classes (M has 43 digits).
- refine.solve and gap_he2.g stall (15 aux primes in one refinement class). New exact checker
  scripts/images.py: since 2 is fixed, phi is determined by phi on E, and image sums are tested by trial
  division over P. Same method in GAP: scripts/gap/images.g. Both: |H_E| = 60, A5 ([60,5]), 0.2 s / 55 ms.
