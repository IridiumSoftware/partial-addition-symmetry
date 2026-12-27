# K1 (C50) under Schinzel's Hypothesis H (discovery notes, 2026-12-24)

Status: run on 2026-12-24; results below. Claim: C66 (CONJECTURE: a conditional proof, assuming H, with a computed certificate; PROOF, conditional on Hypothesis H, since integration). **Integrated into the note 2026-12-25** (Question 3, first sub-item). Code: `scripts/hypH.py`. Output: `results/hypH.json`.

Remark, 2026-12-26: the statement of Hypothesis H below was written from memory. It has now been checked against the primary source (Schinzel–Sierpiński 1958, p. 188, with the correction of 1959) and is equivalent to it: reviews/2026-12-26-C66-hypothesis-H-source.md. Nothing below was changed.

## Pre-registration (written before the script existed and before any computation)

This section is not edited after its commit. Later sections may only add to it.

### Aim

Show that, assuming Hypothesis H, some asymmetric 4-cycle-free cubic graph from C65 has a uniform labelling. By C62 and Lemma 4 this gives a pinned finite E that `refine.refine` does not separate, so C50 (K1) is false under H, and so is C46 restricted to pinned E (C58).

**Hypothesis H** (Schinzel–Sierpiński, 1958). Let f₁, …, f_k ∈ ℤ[t] be irreducible with positive leading coefficients, and suppose no prime divides f₁(t)···f_k(t) for every integer t. Then for infinitely many positive integers t, all the f_i(t) are prime.

H is an open conjecture. No novelty is claimed for this use of it.

### Construction

X is one of the 5 graphs of C65 (14 vertices, 21 edges). All 5 are run and each is reported.

*Vertex polynomials.* M = 4 · ∏(odd primes r ≤ 392), and p_v(t) = a_v t + b_v with a_v = M·α_v, b_v = 1 + M·β_v. Here α_v is uniform in 1, …, 10⁶ and β_v uniform in 0, …, 10⁶, drawn with seed 20261224; graph number i (0 to 4, in the order of `results/cubic.json`) has its own generator `random.Random('20261224-i')`, and draws (α_v, β_v) for v = 0, …, 13 in turn.

*Redraws.* The claim is that suitable α, β exist, so redrawing is legitimate. A draw can fail check (a), for example when a prime above 392 divides both a_v and b_v. If any of the checks (a) to (e) fails, the failure is recorded with its reason and all of the graph's α, β are drawn again from the same generator, at most 20 times. Every failed draw is reported.

*The 224 polynomials.*

- 14 vertex polynomials p_v.
- 42 adjacent cofactors q_{v;w,x} = (p_w + p_x)/2, for each vertex v and each pair {w, x} of its neighbours. Linear. To check: the 42 pairs {w, x} are different (this is "no 4-cycle", C61).
- 168 disjoint cofactors q′ = (p_u p_w + p_x p_y)/2, for each pair of disjoint edges uw, xy. Quadratic. To check: 42 + 168 = C(21, 2) = 210, and the degrees add up to 14 + 42 + 2 · 168 = 392.

### Checks (exact integer arithmetic)

- (a) Every polynomial has integer coefficients, content 1 and a positive leading coefficient.
- (b) Every polynomial is irreducible over ℚ. Linear ones are. For each quadratic: the discriminant is not a perfect square, and `sympy.factor_list` returns one factor of multiplicity 1.
- (c) For each prime r ≤ 392, 2 included, every polynomial is ≡ 1 mod r coefficient by coefficient. Verified on the coefficients, not deduced from the construction. Likewise every p_v ≡ 1 mod 4, and every p_w + p_x and p_u p_w + p_x p_y above is ≡ 2 mod 4.
- (d) The 224 polynomials are pairwise distinct.
- (e) For all t ≥ 1: every value is > 2 (all coefficients are ≥ 0 and the value at 1 is > 2), every vertex value is odd (a_v even, b_v odd), and the vertex values are distinct (no two p_v agree at a positive integer).

The graph hypotheses are checked as well, in plain Python from the graph6 string: simple, 3-regular, no two vertices with two common neighbours, two disjoint edges, only the identity automorphism.

### Sanity check (not evidence for the claim)

With E(t) = {p_u(t) p_w(t) : uw an edge} and D = E ∪ (E + E), at t = 1, 2, 3, every sum should be 2 · p_v · q(t) (adjacent), 2 · q′(t) (disjoint) or 2 · p_u · p_w (double). The cofactors need not be prime.

A full `factorint` of these numbers is not feasible: M has over 150 digits, so the elements of D have over 300, and the cofactors are in general hard composites. So the check is in two parts:

- *Real M:* the predicted products are compared exactly with the sums, and `factorint` is run by trial division up to 1000 only. It must find 2 exactly once in each sum, never in E, and no other prime ≤ 392.
- *Small M:* the same α, β with M replaced by 4 · 3 · 5 · 7. Here `factorint` factors every element of D completely, and the result must be the combined factorisation of the predicted factors.

No search is made for a t that makes everything prime.

### The conditional argument

Assume that checks (a) to (e) and the graph checks pass for X.

*No fixed prime divisor.* Let F be the product of the 224 polynomials; deg F = 392. Let r be prime.

- If r ≤ 392, every factor is ≡ 1 mod r by (c), so F(t) ≡ 1 mod r for every t.
- If r > 392, each factor has content 1 by (a), so it is nonzero in 𝔽_r[t]. Since 𝔽_r[t] is an integral domain, F is nonzero in it. Its degree there is at most 392, so it has at most 392 < r roots in 𝔽_r. So some t has F(t) ≢ 0 mod r.

*Hypothesis H applies.* By (a) and (b) each polynomial is irreducible with a positive leading coefficient. So under H there are infinitely many positive integers t for which all 224 values are prime.

*A uniform labelling.* By (d), two of the polynomials differ by a nonzero polynomial of degree at most 2, so they agree for at most 2 values of t. Leave out these finitely many t. For any remaining t with all 224 values prime, label v by p_v(t):

- The labels are distinct odd primes: distinct by (d) and the choice of t, odd by (e).
- For adjacent edges wv, vx: p_w + p_x = 2q with q = q_{v;w,x}(t) prime. By (e) q > 2, so q is odd. So the sum of the two edge products is 2 · p_v · q, and e = 1 for every such pair.
- For disjoint edges uw, xy: p_u p_w + p_x p_y = 2q′ with q′ prime and > 2, hence odd. So f = 1 for every such pair.
- The 42 + 168 new primes are distinct, and none is a label, by the choice of t.

This is a labelling as in C62, with e = f = 1.

*The hypotheses of C62 on X.* X is finite, simple and 3-regular, so d = 3 ≥ 2; it has two disjoint edges; and no two of its vertices have two common neighbours (C65, and checked again here).

*Conclusion.* Let E be the set of the 21 edge products. By C62, H_E ≅ Aut(X) = 1, and the stable colouring of `refine.refine` gives all 21 elements of E one colour. By Lemma 4, every φ ∈ G_E is an element of H_E = 1 times a permutation of P ∖ P(E), which fixes E pointwise. So E is pinned, finite and nonempty, and C46d fails for it: C50 is false. By C58, C46's conclusion fails for this pinned E too. Directly: the 14 labels form one refinement class, but under H_E = 1 each is an orbit by itself.

### What this will and will not show

- If one graph passes: C50 (K1), and C46 restricted to pinned E, are false **assuming H**. Nothing unconditional about C50 follows. No uniform labelling is exhibited.
- It would also give C63, assuming H, for the graphs that pass, and for no others.
- If a graph fails after 20 draws, or a count or the sanity check fails, that is reported and the argument is not claimed for that graph.
- C66 enters `claims.md` as CONJECTURE: a conditional proof with a computed certificate, held below PROOF until integration by the discovery-session rule.

### Prediction

All 5 graphs pass, at the first draw or after a few redraws for content.

### Not run

No search for an actual labelling, no degree d ≥ 4, no change to the note or to the C50, C63 and C65 rows, no literature search.

## Results (added after the run; the pre-registration above is unchanged)

From `results/hypH.json` (commit e10ec9f, seed 20261224). M has 159 digits.

| graph6 | graph checks | counts | (a) | (b) | (c) | (d) | (e) | failed draws | sanity |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `M?AA@ASqAcF?BOGo?` | pass | pass | pass | pass | pass | pass | pass | 0 | pass |
| `M?AAD?ooQWDOD_EG?` | pass | pass | pass | pass | pass | pass | pass | 0 | pass |
| `M?AAD?WoR_AoJ?Ag?` | pass | pass | pass | pass | pass | pass | pass | 0 | pass |
| `M?AAD?WKHWI_Aoo_?` | pass | pass | pass | pass | pass | pass | pass | 0 | pass |
| `M?AA@_gwCQAcE_P_?` | pass | pass | pass | pass | pass | pass | pass | 0 | pass |

So the conditional argument applies to each of the 5 graphs. The prediction was right, and no redraw was needed.

The sanity check covered 252 elements of D for each graph and each t = 1, 2, 3, once with the real M (trial division up to 1000 only) and once with M replaced by 420 (full factorisation).

### Hypotheses of C62 that need an argument beyond the polynomial identities

- *Labels, q and q′ prime:* only from H, for the chosen t.
- *New primes distinct, and none a label:* true only after leaving out the finitely many t at which two of the polynomials agree. This uses (d), and that H gives infinitely many t.
- *q and q′ odd:* the values are prime and > 2 by (e). That e = f = 1 for every pair follows from this, or from the sums being ≡ 2 mod 4 by (c).
- *No two vertices with two common neighbours, and Aut(X) = 1:* properties of the graphs from C65, checked again here.

The other hypotheses (finite, simple, 3-regular, two disjoint edges, labels odd and distinct) are met directly. The labels are distinct at every t ≥ 1 by (e), so the argument's use of (d) for them is not needed.
