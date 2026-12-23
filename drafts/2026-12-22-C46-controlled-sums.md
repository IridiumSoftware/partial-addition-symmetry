# C46 against sets with controlled sums (discovery notes, 2026-12-22)

Status: discovery draft. Code: `scripts/controlled.py`. Output: `results/controlled.json`. Tests: `test_C60_*` onward.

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
