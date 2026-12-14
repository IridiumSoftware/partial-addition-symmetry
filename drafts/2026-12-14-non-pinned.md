# Research question 2 / Lemma 5: sets that are not pinned (discovery notes, 2026-12-14)

Claims C43–C47 (C43, C44 COMPUTED; C45–C47 CONJECTURE). Not in the note; needs claim-reviewer review.
Code: `scripts/nonpinned.py`. Output: `results/nonpinned.json` (seed 20261214, commit hash inside). Tests: `test_C43_*`, `test_C44_*`.

## Question

Lemma 5: if E is pinned (every φ ∈ G_E fixes E pointwise), then G_E = ∏ Sym(C) over the profile classes C, the classes of primes with equal valuation profile (v_p(d))_{d ∈ D}, D = E ∪ (E + E). For E that is not pinned the note has no criterion, only examples: {3, 5}, {5, 6, 7}, {21, 55}, {3, 7, 19}, {99, 147, 847}. The chemistry paragraph says colour refinement is exact for pinned E and not otherwise, citing the diagonal and dihedral examples.

This session compares three partitions of P(E), for finite E that are not pinned:

- **profile classes** (Lemma 5's classes, over D);
- **refinement classes**, the final colouring of `refine.refine` (colour refinement on primes, elements of D, exponent-labelled incidences, membership in E and the addition triples);
- **orbits** of H_E, computed exactly with `refine.solve` and cross-checked against `brute.py`.

It asks what replaces Lemma 5 when E is not pinned.

## Method

`scripts/nonpinned.py`, seed 20261214:

- every 2- and 3-element subset of [1, 60] and of the odd primes below 100 (37,610 sets, exhaustive);
- 20,000 random 4-subsets of [1, 60]; 3,000 random 4-subsets of the odd primes below 100; 5,000 random 5-subsets of [1, 100]; 3,000 random 5-subsets of the odd primes below 200 (draws; 68,579 distinct sets in all);
- a graph probe: E = {p_u p_v : uv an edge} for the 2-regular graphs C3 + C4, C3 + C3, C6 and C3 + C5, with 8 random labellings by odd primes below 60 each (32 sets). Colour refinement cannot tell the vertices of these graphs apart, so if refinement could fail on E, a failure might show up here;
- the 19 examples of the table below, each cross-checked against `brute.py` (the Z/6 set only in the slow test, ~4 min).

For each set: H_E exactly, its order and type, its image in Sym(E), the three partitions, whether H_E is the Young subgroup ∏ Sym(orbit), and three candidate criteria for Young (Ya, Yb, Yc below).

## Examples (C43)

All 19 sets are not pinned. Partitions list only classes of size > 1. "Moved outside E" lists the moved primes that divide no element of E.

| E | H_E | image in Sym(E) | orbits of H_E on P(E) | profile classes | refinement classes | moved outside E | Young |
| --- | --- | --- | --- | --- | --- | --- | --- |
| {3, 5} (note) | Z/2 | Z/2, swaps 3, 5 | {3, 5} | none | = orbits | none | yes |
| {5, 6, 7} (note) | Z/2 | Z/2, swaps 5, 7 | {5, 7}, {11, 13} | none | = orbits | 11, 13 | no (diagonal) |
| {21, 55} (note) | D4 | Z/2 | {3, 5, 7, 11} | {3, 7}, {5, 11} | = orbits | none | no |
| {3, 7, 19} (note) | S3 | S3 | {3, 7, 19}, {5, 11, 13} | none | = orbits | 5, 11, 13 | no (diagonal) |
| {99, 147, 847} (note) | Z/3 | Z/3 | {3, 7, 11}, {41, 43, 71} | none | = orbits | 41, 43, 71 | no |
| {147, 207, 2527, 10051} (note) | Z/4 | Z/4 | {3, 7, 19, 23}, {59, 191, 223, 331}, {1367, 5099} | none | = orbits | the 6 sum primes | no |
| {101, 269, 953, 1021} (C33) | Z/3 | Z/3, fixes 1021 | {101, 269, 953}, {5, 17, 47}, {7, 11, 43}, {13, 31, 37} | none | = orbits | 9 sum primes | no |
| {13, 31, 61, 103} (C33) | D4 | D4 (faithful) | {13, 31, 61, 103}, {11, 23, 29, 41}, {37, 67} | none | = orbits | 6 sum primes | no |
| {293, 1433, 1481, 2053, 2081} (C33) | Z/6 | Z/3 on {1433, 1481, 2081} | {1433, 1481, 2081}, {17, 23}, and four triples of sum primes | {17, 23} | = orbits | 14 sum primes | no |
| {1, 6, 10} | Z/2 | Z/2, swaps 6, 10 | {3, 5}, {7, 11} | none | = orbits | 7, 11 | no (diagonal; 1 ∈ E) |
| {2, 3, 11} | Z/2 | Z/2, swaps 3, 11 | {3, 11}, {5, 13} | none | = orbits | 5, 13 | no (diagonal; 2 ∈ E) |
| {13, 17} | (Z/2)² | Z/2 | {13, 17}, {3, 5} | {3, 5} | = orbits | 3, 5 | yes |
| {26, 34} | (Z/2)² | Z/2 | {13, 17}, {3, 5} | {3, 5} | = orbits | 3, 5 | yes |
| {9, 15, 25} | Z/2 | Z/2, swaps 9, 25, fixes 15 | {3, 5} | none | = orbits | none | yes |
| {33, 35} | D4 | Z/2 | {3, 5, 7, 11} | {3, 11}, {5, 7} | = orbits | none | no |
| {29, 33, 41} | (Z/2)³ | Z/2 | {29, 41}, {3, 11}, {5, 7}, {31, 37} | {3, 11}, {5, 7} | = orbits | 5, 7, 31, 37 | no |
| {6, 14, 38} | S3 | S3 | {3, 7, 19}, {5, 11, 13} | none | = orbits | 5, 11, 13 | no (diagonal) |
| {3, 11, 23, 71} | S4 | S4 | {3, 11, 23, 71}, {7, 13, 17, 37, 41, 47} | none | = orbits | 6 sum primes | no |
| {17, 29, 48} | D4 | Z/2 | {17, 29}, {5, 7, 11, 13} | {5, 13}, {7, 11} | = orbits | 5, 7, 11, 13 | no |

Shapes covered: Z/2, (Z/2)², (Z/2)³, Z/3, Z/4, Z/6 = Z/2 × Z/3, S3, D4, S4; sets of primes and composite sets; 1 ∈ E and 2 ∈ E. The search found no new Z/3 or Z/4 below 100: in the sample, odd order and 4-cycles occur only for the designed chiral sets. Types seen among the 2,920 sets in the sample that are not pinned: Z/2, (Z/2)², (Z/2)³, S3, D4, S4. S4 = {3, 11, 23, 71} and {3, 23, 59, 83} acts on E as the full S4 but is coupled to a 6-element orbit of sum primes, the 6 pairwise sums' private primes.

In every row, profile classes are strictly finer than orbits, and refinement classes equal orbits.

## What the search shows (C44)

Exhaustive part (all 2- and 3-subsets of [1, 60] and of the odd primes below 100; 37,610 sets, 2,590 not pinned; `test_C44_exhaustive_small_sets`):

- for every set that is not pinned: profile classes refine the orbits, never equal them; refinement classes equal the orbits; the kernel of H_E → Sym(E) has order ∏ |C|! over the profile classes;
- for every pinned set (35,020): profile classes = refinement classes = orbits;
- H_E is Young for 354 of the 2,590, exactly when Ya ∧ Yb ∧ Yc holds (below). By size: 260 Z/2 and 90 (Z/2)² with |E| = 2, and 4 Z/2 with |E| = 3 (such as {9, 15, 25}).

Seeded sample (68,579 sets, 2,920 not pinned; `results/nonpinned.json`, `test_C44_seeded_sample_and_graph_probe`, slow): no exceptions to any of these. Graph probe: refinement classes = orbits in all 32. The generic sums p_u p_v + p_x p_y carry primes with irregular exponents, and these break both the graph symmetry and the refinement's blind spot. The probe therefore says little about C46.

## Conjectures

### C45. H_E is an extension of ∏ Sym(profile class) by its action on E

*Statement.* For every finite E, let ρ: H_E → Sym(E) restrict φ to E (well defined by Lemma 1). Then:

1. ker ρ = ∏ Sym(C) over the profile classes C in P(E), and it is normal in H_E;
2. |H_E| = |ρ(H_E)| · ∏ |C|!;
3. every profile class lies inside one orbit of H_E;
4. profile classes = orbits if and only if E is pinned.

*Replaces in Lemma 5:* "G_E = ∏ Sym(C)" becomes "H_E is an extension of ∏ Sym(C) by the permutation group it induces on E", with Lemma 5 the case ρ trivial.

*Proof sketch (kept at CONJECTURE until reviewed).* φ fixes E pointwise ⇔ φ fixes D pointwise, since φ(a + b) = φ(a) + φ(b) = a + b. φ fixes d ⇔ v_σ(p)(d) = v_p(d) for every p. So ker ρ is the set of σ ∈ Sym(P(E)) preserving every profile, and each such σ fixes D, hence maps E onto E and is additive: it lies in H_E. That is Lemma 5's argument applied to the kernel. (2) is the first isomorphism theorem. (3) holds because Sym(C) ⊆ H_E. For (4), if E is pinned, then H_E = ker ρ and its orbits are the classes. If not, take φ with φ(a) ≠ a for some a ∈ E. Then φ ∉ ker ρ, so some p has profile(σ(p)) ≠ profile(p): p and σ(p) share an orbit but not a class.

*Supporting:* all 19 table rows, all 2,920 sets in the sample that are not pinned (kernel order and strict refinement checked for each). *Contradicting:* none. (Does ρ split, so H_E = ker ρ ⋊ ρ(H_E)? It does in the table: D4 = (Z/2)² ⋊ Z/2 for {33, 35}, Z/6 = Z/2 × Z/3. Not checked in general.)

### C46. Colour refinement computes the orbits of H_E

*Statement.* For every finite E, the refinement classes of `refine.refine` equal the orbits of H_E on P(E).

*Replaces in Lemma 5:* the computable description of the classes. For pinned E these are profile classes. In general the conjecture says the orbits are still computable without search, though H_E itself is not ∏ Sym(orbit) (C47).

*Half of it is easy.* Orbits always refine the refinement classes: every φ ∈ H_E is an automorphism of the coloured structure, so it preserves the stable colouring. The conjecture is the converse, that refinement never merges two orbits.

*Supporting:* all 19 table rows; all 2,920 sets that are not pinned and all 65,659 pinned sets in the sample; 32/32 graph-probe sets. *Contradicting:* none.

*Why this may be false.* Colour refinement (1-WL) fails on graphs in general, for example on regular graphs that are not vertex-transitive. C18 and C36 encode an arbitrary finite group, via a graph, into H_E for a set of primes. A rigid regular graph (such as the Frucht graph) pushed through the C36 Cayley-star encoding, or the C18 Step 2 encoding, is the natural test, but its primes are far too large to compute here. The arithmetic structure is richer than the graph (exponents, membership in E, every pairwise sum), so the encodings may or may not leave the refinement blind. Treat C46 as a conjecture about the small range, with a specific route to a counterexample.

*Note for the integration session.* The chemistry paragraph says refinement "is not exact" for the diagonal and dihedral examples. For {5, 6, 7} and {21, 55} the refinement classes *equal* the orbits (C43). What fails there is that H_E is not ∏ Sym(class). The paragraph conflates the two. Also, the claim that refinement is exact for pinned E is borne out in every pinned set of the sample, but no proof is written down: a pinned E fixes D, yet that alone does not stop refinement from merging two elements of D. Both points concern C27 (ANALOGY); this session does not edit the note.

### C47. When H_E is a Young subgroup

*Statement.* For finite E that is not pinned, H_E = ∏ Sym(O) over its orbits O on P(E) if and only if all three hold:

- (Ya) H_E acts on E as a Young subgroup of Sym(E): ρ(H_E) = ∏ Sym(orbit on E);
- (Yb) each element of E that H_E moves has exactly one prime factor that H_E moves;
- (Yc) each moved prime that divides no element of E lies in a profile class that is itself an orbit of H_E.

*Replaces in Lemma 5:* the conclusion "G_E is Young", which holds for every pinned E, by a condition that says when it survives.

*What each condition excludes, in the table.* Yc fails for the diagonal sets {5, 6, 7}, {3, 7, 19}, {1, 6, 10}, {2, 3, 11}, {6, 14, 38} and {29, 33, 41} (31 | 29 + 33 and 37 | 33 + 41 swap with 29 ↔ 41): sum primes are coupled to an orbit on E. It also fails for {17, 29, 48}, where the swap on E merges the two kernel classes {5, 13} and {7, 11} into one orbit of size 4. Yb fails for {21, 55} and {33, 35}: two moved primes per element give a 4-orbit with D4. Ya fails for the cyclic groups and for {13, 31, 61, 103}. All three hold for {3, 5}, {13, 17}, {26, 34} and {9, 15, 25}, which are Young.

*Supporting:* exact agreement on all 2,920 sets that are not pinned in the sample (354 Young, 2,566 not), and on the 19 table rows. *Contradicting:* none. The fit is post hoc: Yb and Yc were added after earlier, weaker criteria failed on the sample. The first candidate, Ya plus "moved primes outside E lie in nontrivial profile classes", had 20 false positives, such as {21, 30, 55} and {17, 29, 48}. Adding Yb left 10, all of the {17, 29, 48} type, which Yc removes. The sample is therefore not independent evidence for the exact form of the criterion; a fresh sample (larger elements, |E| ≥ 4) is the honest test. Every Young case found has |E| ≤ 3 and H_E of order ≤ 4.

## What was not tried

- Infinite sets that are not pinned (out of scope), conditions for E to be pinned (out of scope).
- A counterexample search for C46 using the C18 or C36 encodings of rigid regular graphs; the primes are too large for this solver. An intermediate try would be graph-like sets whose sums are controlled, so that the sum primes do not separate everything as the probe's generic sums did.
- Whether ρ splits (H_E = ker ρ ⋊ ρ(H_E)) beyond the table.
- An independent test of C47 on a fresh sample (|E| ≥ 4, elements up to 10³).
- nauty/bliss for larger E, as the note suggests.
- Nothing here is proved; C45's sketch is short and is the obvious candidate for review.
