# C46 against sets with controlled sums (discovery notes, 2026-12-22)

Status: C60–C63 are in the note since 2026-12-22 (Question 3, first sub-item). C60 COMPUTED (it refutes C46); C61 PROOF (impossibility) + COMPUTED (3 sets); C62 PROOF (the note has the full proof; the version below is the sketch); C63 CONJECTURE. The proved parts of C46 are now C64. The text below is the discovery draft. Code: `scripts/controlled.py`. Output: `results/controlled.json`. Tests: `test_C60_*` onward.

## Pre-registration (written before the script existed and before any search)

This section is not edited after its commit. Later sections may only add to it.

### Question

C46: for every finite E, the stable colouring of `refine.refine` has the orbits of H_E on P(E) as its classes on primes. The graph probe of C44 was weak because its sums were generic. Here E = {p_u p_v : uv an edge of X} for a 2-regular graph X that is not vertex-transitive, with the vertex primes chosen so that every sum has the same shape.

### Shape conditions

X is a finite graph, p an injective map from its vertices to odd primes, E = {p_u p_v : uv ∈ X}.

- **(S-adj)** For edges uv, vw with u ≠ w: p_u + p_w = 2^e · q, q an odd prime, the same e for all such pairs. So p_u p_v + p_v p_w = 2^e · p_v · q.
- **(S-non)** For disjoint edges uv, xy: p_u p_v + p_x p_y = 2^f · q′, q′ an odd prime, the same f for all such pairs.
- **(S-new)** The primes q (one for each pair of adjacent edges) and q′ (one for each pair of disjoint edges) are pairwise distinct and differ from every vertex prime.

### Derived before any search (arguments, not predictions)

1. *Strict C3+C4 is impossible.* In C4 = (v3, v4, v5, v6), v3 and v5 have two common neighbours, v4 and v6. The adjacent pairs {v3v4, v4v5} and {v5v6, v6v3} have sums p_v4 (p_v3 + p_v5) and p_v6 (p_v3 + p_v5), with the same q. So (S-new) fails for every choice of primes. The same happens for every graph with a 4-cycle, including the triangular prism and K_{3,3}. Two edges of the triangle never share their q in this way.
2. *Relaxed C3+C4.* Weaken (S-new) for C3+C4 to: the q are distinct except for this forced coincidence. Then a triangle q divides one adjacent sum and a square q divides two, so refinement can tell them apart.
3. *C3+C5 has no such obstruction.* Two vertices of C3+C5 have at most one common neighbour. It has 8 vertices and 8 edges; each edge is adjacent to 2 edges and disjoint from 5. There are 8 sums of type (S-adj) and 20 of type (S-non).
4. *e = f = 1 is forced* when X contains a triangle and an odd cycle or a triangle as its other component. Two of the three triangle primes agree mod 4, so their sum is 2 mod 4 and e = 1. Then all pairs with a common neighbour agree mod 4, so p is constant mod 4 on each odd cycle. Every p_u p_v is then 1 mod 4 and f = 1. For relaxed C3+C4, e = 1 for the same reason, and p is constant mod 4 on each of the two opposite pairs of the square. The search tries f = 1 only there as well, which restricts it.

### Search

- Order: C3+C3 first (N = 1 check; its vertices are one orbit, so refinement should merge them correctly), then relaxed C3+C4, then strict C3+C5.
- Method: depth-first over the second component (C3, C4 or C5), pruned by every sum already determined; then, for each complete cycle, all triangles whose pair sums and cross sums with the cycle have the required shape.
- Vertex primes: odd primes below N, for N = 500, 1000, 2000, 5000, 10000 in turn. e = f = 1.
- Seed 20261222 (`random.Random`), used only to shuffle the order in which primes are tried in the cycle. At most 20,000 complete cycles and at most 20 minutes for each (graph, N). A graph stops at the first N that gives a set, after at most 3 sets.
- A run that ends by a cap is not exhaustive, and is reported as such.

### Predictions

- (a) Existence. C3+C3: yes, N ≤ 1000. Relaxed C3+C4: yes, N ≤ 5000. Strict C3+C5: yes within N ≤ 10000, confidence about 80%; there is no congruence obstruction (all p ≡ 1 mod m makes every sum ≡ 2 mod m), and the only issue is density.
- (b) Refinement. C3+C5: triangle and pentagon primes get the same colour. This should be certain once the shape holds, because the partition into {2}, vertex primes, q's, q′'s, E, doubles 2a, adjacent sums and disjoint sums is equitable. Relaxed C3+C4: separated, by item 2.
- (c) Orbits. H_E ≅ Aut(X): order 72 for C3+C3, 48 for relaxed C3+C4, 60 for C3+C5 (S3 × D5). For C3+C5 the triangle primes and pentagon primes are two different orbits.

### What counts as a counterexample to C46

A finite E for which some class of `refine.refine` on primes contains two primes in different orbits of H_E. It is verified by:

1. factorising every element of D with sympy and checking the shape conditions from the factorisations, separately from the search code's sieve;
2. running `refine.refine` itself (C46 is a statement about that function);
3. computing all of H_E with `fastH.H_elements`, and with `brute.H` if it finishes, neither of which uses refinement;
4. a hand argument that no element of H_E maps a triangle prime to a prime of the other cycle.

Such an E is not pinned, so it would say nothing directly about C50.

### Not run

A rigid regular graph would give a pinned E and test C50. The Frucht graph has 12 vertices and 18 edges, so 153 sums would have to have the right shape at once. That is far beyond this search, and it is not attempted.

## Results (added after the run; the pre-registration above is unchanged)

Run: `python controlled.py 3 4 5` from commit 2a5cf70, seed 20261222, about 8 s in all; output in `results/controlled.json` (clean tree). No cycle or time cap was hit. The C3+C5 runs are exhaustive within their bounds (odd vertex primes below N, e = f = 1, up to automorphisms of X: least label first, one reflection, triangle sorted). The C3+C3 and C3+C4 runs ended at the 3-set limit and are not exhaustive; only their cycle enumeration was complete, so their rejection counts are partial. The script was proved on C3+C3 at N = 500 before the other runs.

| X | N | complete cycles | rejected by `verify_shape` | sets | \|H_E\| | refinement classes = orbits |
| --- | --- | --- | --- | --- | --- | --- |
| C3+C3 | 500 | 853 | 4 | 3 (stopped at 3) | 72, 72, 72 | yes, all 3 |
| C3+C4, relaxed | 500 | 7,659 | 1 | 3 (stopped at 3) | 48, 48, 48 | yes, all 3; triangle and square separated |
| C3+C5 | 500 | 144 | 0 | 0 | | |
| C3+C5 | 1000 | 981 | 1 | 0 | | |
| C3+C5 | 2000 | 7,295 | 2 | 1 | 60 | **no** |

The search rejections are labellings that pass the sieve but not the full check. The two C3+C5 rejections at N = 2000 were inspected in the session: in one, a new prime equals a vertex prime (421); in the other, a new prime occurs in two sums (149) and another equals a vertex prime (11). The JSON does not record the reasons.

*Correction to pre-registration item 4.* For relaxed C3+C4, f = 1 is forced too, so e = f = 1 restricts nothing there: square–square disjoint sums are ≡ 2ab ≡ 2 mod 4, and then triangle–square sums ≡ 1 + ab ≡ 2 mod 4 force p to be constant mod 4 on the whole square.

### The C3+C5 set (C60)

Triangle 811, 1231, 1663; pentagon 277, 373, 601, 1201, 853 (in cycle order). E = {103321, 224173, 236281, 721801, 998341, 1024453, 1348693, 2047153}. |P(E)| = 37: 2, 8 vertex primes, 8 primes q (one per pair of adjacent edges), 20 primes q′ (one per pair of disjoint edges).

- *Shape*, from sympy factorisations of every element of D (`verify_shape`): every adjacent sum is 2 · p_v · q, every disjoint sum is 2 · q′, every double is 2 · p_u · p_v, and the 28 new primes are distinct and are not vertex primes.
- *Refinement* (`refine.refine`): the stable colouring has 8 classes. On D they are E, the doubles 2a, the adjacent sums and the disjoint sums; on primes they are {2}, the 8 vertex primes, the 8 q's and the 20 q′'s. This partition is equitable, so refinement cannot split it. It merges triangle and pentagon primes.
- *Orbits.* `fastH.H_elements` and `brute.H` give the same H_E, of order 60. Its orbits on P(E) are: triangle primes (3), pentagon primes (5), q's of the triangle (3), q's of the pentagon (5), q′'s of pentagon–pentagon pairs (5), q′'s of triangle–pentagon pairs (15).
- *By hand.* φ ∈ H_E permutes E, so it permutes the primes dividing elements of E, which are the vertex primes. p_u p_v ∈ E exactly when uv is an edge, so the induced permutation of vertices is an automorphism of X = C3 + C5. That automorphism preserves components, which have different sizes, so no φ maps a triangle prime to a pentagon prime.

So the refinement class of vertex primes is the union of two orbits, and **C46 fails for this finite E**. E is not pinned (H_E acts on E as S3 × D5), so this is not a C50 case and says nothing directly about C50.

*Why the orbit computation does not depend on refinement.* `fastH.H_elements` runs over all 8! permutations of the primes of E, keeps those with φ(E) = E, and extends each to the primes of the sums by matching factorisations, branching over every free target with the right exponent. `brute.H` lets every prime go to every prime of P(E) and checks φ(E) = E and additivity on all pairs. Neither reads a colour. (`refine.solve`, which searches only inside refinement classes, is not used here.)

Predictions against outcome: (a) C3+C3 yes (N = 500), relaxed C3+C4 yes (N = 500), C3+C5 yes (N = 2000, sooner than the 10⁴ allowed). (b) C3+C5 merged, relaxed C3+C4 separated: both as predicted. (c) Orders 72, 48, 60 as predicted; for C3+C5 the triangle and pentagon primes are two orbits, as predicted. The heuristic count I made while writing the script (a few sets expected at N = 10⁴) was too pessimistic.

### Relaxed C3+C4 (C61)

Strict C3+C4 is impossible for every labelling (pre-registration, item 1). In the relaxed sets the two opposite pairs {v3, v5}, {v4, v6} of the square each give one new prime that divides two adjacent sums, and no triangle prime has that property. This is the datum that splits the triangle primes from the square primes: a square vertex prime is the middle prime of two adjacent sums, and their q's are the two shared primes (their incidence counts differ from those of a triangle q). In all 3 sets the refinement classes are the orbits (|H_E| = 48 = |Aut(C3 + C4)|), by `fastH` and `brute`. The same obstruction rules out the strict shape for any graph with a 4-cycle, including the triangular prism and K_{3,3}, so those were not run. The impossibility is an unreviewed two-line argument; the 3 computed sets are evidence only about themselves.

### What the construction shows in general (C62, C63; conjectures)

The C3+C5 computation is an instance of a pattern. Let X be a finite d-regular graph (d ≥ 2) in which no two vertices have two common neighbours (no 4-cycles) and which has two disjoint edges (this excludes only X = C3). Let p be a labelling with the shape. Then, I believe:

- The stable colouring of `refine.refine` is the 8-class partition above. *No finer:* each class has the same counts into each other class. A vertex prime divides d elements of E, d doubles and C(d, 2) adjacent sums; each q and each q′ divides exactly one sum; each element of E has 2(d − 1) adjacent partners and |E| − 2d + 1 disjoint ones. *No coarser:* after round 1, the primes 2, the vertex primes and the primes dividing a single sum have different incidences. After round 2, doubles (2 and two vertex primes), adjacent sums (2 and one vertex prime) and disjoint sums (2 only) differ, and then q and q′ differ. For X = C3 there are no disjoint sums and 6 classes.
- H_E ≅ Aut(X), acting on the vertex primes as Aut(X) acts on the vertices. Every automorphism σ of X extends to H_E: send p_v to p_σv, q_{uw} to q_{σu σw}, and q′ similarly; this is additive on E by construction. Conversely, φ ∈ H_E permutes the primes dividing elements of E, which are the vertex primes, and p_u p_v ∈ E exactly when uv is an edge, so φ induces an automorphism of X. If that automorphism is trivial, φ fixes E, hence fixes each adjacent sum 2^e · p_v · q and so q, and each disjoint sum 2^f · q′ and so q′. So the kernel is trivial. (This replaces the Whitney's-theorem step of the first version.)

So C46 would fail for every such labelling of every regular graph without 4-cycles that is not vertex-transitive (C62). If X is also asymmetric, then H_E = 1, so G_E fixes E pointwise, E is pinned, and the colouring puts all of E in one class. That is a counterexample to C50 (K1), provided such a labelling exists (C63). Asymmetric cubic graphs without 4-cycles should exist (not checked here). The standard facts I am relying on, from memory and uncited: random cubic graphs are asymmetric with probability tending to 1, and the number of 4-cycles tends to Poisson(2), so P(no 4-cycle) → e^−2.

Whether labellings exist is a prime-pattern question with one condition per pair of edges (C(#edges, 2)). There is no local obstruction: if every vertex prime is ≡ 1 mod 4 · ∏ r over small primes r, every adjacent and disjoint half-sum is odd and ≡ 1 mod each r. What remains is a multivariate Bateman–Horn-type heuristic for many quadratic forms, which is not a theorem, plus distinctness.

*Doubt.* The two bullets are proof sketches, not reviewed. The existence of labellings for an asymmetric graph is out of reach here. The Frucht graph has 4-cycles (vertex pairs 1, 10 and 2, 11 in LCF order each have two common neighbours; checked in the session), so the strict shape is impossible for it, as for every graph with a 4-cycle (C61). The pre-registration's "out of reach" is therefore wrong for Frucht. The relevant candidates are asymmetric regular graphs without 4-cycles. A cubic one has at least 12 vertices and 18 edges, so at least 153 sums must have the shape at once, against 28 for C3+C5, and the smallest such graph may be larger.

## Not run

- The triangular prism + K_{3,3}: the strict shape is impossible (4-cycles); a relaxed version is expected to be separated by the shared q's, as in C61 (not tested).
- A rigid regular graph: Frucht is excluded by the 4-cycle obstruction (C61); an asymmetric regular graph without 4-cycles is out of reach, as above.
- Other regular graphs that are not vertex-transitive and have no 4-cycles (C3 + C6, C5 + C6, C3 + C7, …): would test C62 further. Not run, so that this session stays within the step-5 budget.
