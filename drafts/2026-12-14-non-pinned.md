# Research question 2 / Lemma 5: sets that are not pinned (discovery notes, 2026-12-14)

Claims C43–C47 (C43, C44 COMPUTED; C45 PROOF; C46, C47 CONJECTURE). Reviewed in reviews/2026-12-14-proof-C45.md and fixed as listed there; integrated into the note on 2026-12-14 (C45 as a proposition after Lemma 5, C46 and C47 as open questions). C46 was refuted on 2026-12-22 by C60 (drafts/2026-12-22-C46-controlled-sums.md); its proved parts are now C64. C47 was refuted on 2026-12-30 by C78 (drafts/2026-12-30-C47-counterexample.md); the exact test for a product is C45. The C46 and C47 sections below are as written before that.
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

Shapes covered: Z/2, (Z/2)², (Z/2)³, Z/3, Z/4, Z/6 = Z/2 × Z/3, S3, D4, S4; sets of primes and composite sets; 1 ∈ E and 2 ∈ E. The search found no new Z/3 or Z/4: no group of odd order and no cyclic group of order 4 occurs in the sample. Z/3, Z/4 and Z/6 occur only for the designed chiral sets and the C33 certificates, which are not in the sample. Types seen among the 2,920 sets in the sample that are not pinned: Z/2, (Z/2)², (Z/2)³, S3, D4, S4. S4 = {3, 11, 23, 71} and {3, 23, 59, 83} acts on E as the full S4 but is coupled to a 6-element orbit of sum primes, the 6 pairwise sums' private primes.

In every row, profile classes are strictly finer than orbits, and refinement classes equal orbits.

## What the search shows (C44)

Exhaustive part (all 2- and 3-subsets of [1, 60] and of the odd primes below 100; 37,610 sets, 2,590 not pinned; `test_C44_exhaustive_small_sets`):

- for every set that is not pinned: profile classes refine the orbits, never equal them; refinement classes equal the orbits; the kernel of H_E → Sym(E) has order ∏ |C|! over the profile classes;
- for every pinned set (35,020): profile classes = refinement classes = orbits;
- H_E is Young for 354 of the 2,590, exactly when Ya ∧ Yb ∧ Yc holds (below). By size: 260 Z/2 and 90 (Z/2)² with |E| = 2, and 4 Z/2 with |E| = 3 (such as {9, 15, 25}). This criterion was fitted to this exhaustive part (C47).

Seeded sample (68,579 sets, 2,920 not pinned; `results/nonpinned.json`, `test_C44_seeded_sample_and_graph_probe`, slow): no exceptions to any of these. The sample contains the exhaustive part, so only 330 of its 2,920 sets that are not pinned are new; they have |E| ∈ {4, 5}, and none of them is Young. Graph probe: refinement classes = orbits in all 32, but 30 of the 32 have trivial H_E and the other 2 have order 2. The generic sums p_u p_v + p_x p_y carry primes with irregular exponents, and these break both the graph symmetry and the refinement's blind spot. The probe therefore says little about C46.

## Proposition and conjectures

### C45 (PROOF). H_E is an extension of ∏ Sym(profile class) by its action on E

*Statement.* Let E be any set, and let ρ: H_E → Sym(E) restrict φ to E. Write each φ ∈ H_E as φ_σ, where σ ∈ Sym(P) is the identity off P(E) (Lemma 4). Profile classes are taken inside P(E). Then:

1. ker ρ = ∏ Sym(C) over the profile classes C in P(E), and it is normal in H_E;
2. if E is finite, |H_E| = |ρ(H_E)| · ∏ |C|!;
3. every profile class lies inside one orbit of H_E;
4. profile classes = orbits if and only if E is pinned.

*Replaces in Lemma 5:* "G_E = ∏ Sym(C)" becomes "H_E is an extension of ∏ Sym(C) by the permutation group it induces on E". When ρ is trivial, (1) and Lemma 4 give G_E = ∏ Sym(C) × Sym(P ∖ P(E)), which is Lemma 5: P ∖ P(E) is the class of the zero profile.

*Proof (reviewed: reviews/2026-12-14-proof-C45.md; fixes 1–6 applied).* ρ is well defined, because φ(E) = E by Lemma 1 and φ is injective. It is a homomorphism, because each factor maps E onto E.

(1) If φ_σ fixes E pointwise, it fixes E + E too, since φ(a + b) = φ(a) + φ(b) = a + b; so it fixes D. Since v_σ(p)(φ_σ(d)) = v_p(d), we get v_σ(p)(d) = v_p(d) for every d ∈ D. So σ preserves every profile: it maps each class C into itself, and so does σ⁻¹, so it maps C onto itself. Conversely, let σ be the identity off P(E) and map each class onto itself. Then φ_σ(d) = ∏ σ(p)^v_p(d) = d for every d ∈ D. So φ_σ fixes E pointwise, hence maps E onto E and is additive on E. It lies in G_E by Lemma 1, and in H_E because it fixes P ∖ P(E). So ker ρ = ∏ Sym(C), and it is normal, being a kernel.

(2) This is the first isomorphism theorem.

(3) This holds because Sym(C) ⊆ H_E.

(4) By Lemma 4, G_E = H_E × Sym(P ∖ P(E)), and the second factor fixes D pointwise. So E is pinned if and only if ρ is trivial. If E is pinned, then H_E = ker ρ = ∏ Sym(C), whose orbits are the classes. If not, take φ_σ ∈ H_E and a ∈ E with φ_σ(a) ≠ a. By the converse half of (1), σ does not preserve every profile: some p has profile(σ(p)) ≠ profile(p). Since σ is the identity off P(E), p lies in P(E). So p and σ(p) share an orbit but not a class, and by (3) the classes strictly refine the orbits. ∎

Edge cases. If E = ∅, then P(E) = ∅ and H_E = 1. If 1 ∈ E, it adds a coordinate that is zero in every profile, and φ(1) = 1. If E ≠ ∅, the prime 2 is alone in its class, since v_2(2a) = v_2(a) + 1 while v_q(2a) = v_q(a) for odd q (consistent with Lemma 3).

*Computed checks:* all 19 table rows (with the kernel checked as a set) and all 2,920 sets in the sample that are not pinned (kernel order and strict refinement). Now that C45 is proved, these are sanity checks of the solver, not evidence for C45. *Splitting* (is H_E = ker ρ ⋊ ρ(H_E)?) is not part of the proposition. It holds for {33, 35}, where (3 5)(7 11) is an involution lifting the swap of 33 and 35, and for the Z/6 set, by coprime orders. The other rows with a nontrivial kernel were not checked.

### C46. Colour refinement computes the orbits of H_E

*Statement.* For every finite E, the stable colouring of colour refinement (1-WL) on the coloured structure below, as computed by `refine.refine`, has the orbits of H_E on P(E) as its classes on primes. The structure: primes and elements of D as vertices; exponent-labelled incidences; membership in E; the addition triples (a, b, a + b) with a, b ∈ E.

*Replaces in Lemma 5:* the computable description of the classes. For pinned E these are profile classes. In general the conjecture says the orbits are still computable without search, though H_E itself is not ∏ Sym(orbit) (C47).

*Proved half: orbits refine the refinement classes* (reviewed; reviews/2026-12-14-proof-C45.md, C46 item 1). Let φ = φ_σ ∈ H_E act by p ↦ σ(p) on primes and d ↦ φ(d) on D. Then:

- φ permutes D (Lemma 4's proof) and P(E).
- φ preserves the initial colours: membership in E by Lemma 1, and the prime/element split trivially.
- φ preserves exponent-labelled incidences, since v_σ(p)(φ(d)) = v_p(d).
- φ maps the triples {a, b} ⊆ E, a = b allowed, with their sums a + b, bijectively onto triples, since φ(a + b) = φ(a) + φ(b). So the multisets of `as_summand` and `as_sum` are preserved.

Each round of `relabel` applies one map, from signature to colour, to every vertex. So by induction col(φx) = col(x) in every round. Each signature contains the old colour, so the partition only gets finer, and the stopping rule (class count unchanged) gives the stable colouring. Hence every orbit lies in one refinement class. The same holds for every φ ∈ G_E, not only H_E: by Lemma 4, φ = φ′τ with φ′ ∈ H_E and τ a permutation of P ∖ P(E). τ fixes P(E) and every d ∈ D, since every prime of d lies in P(E), so φ acts on the structure as φ′ does. This is what statements about "pinned", which quantify over G_E, use (gap 6 of reviews/2026-12-19-proof-C50.md). `refine.solve` searches images only inside refinement classes, so the C44 data relies on this half. The conjecture is the converse: refinement never merges two orbits.

*Proved special case* (reviewer, C46 item 2). If the stable colouring gives each element of E its own colour, then refinement is exact and E is pinned. Proof: distinct c ∈ (E + E) ∖ E have disjoint sets of representing pairs {a, b}, so their `as_sum` signatures differ, and D becomes discrete. A prime's signature is then its multiset of (d, v_p(d)), which is its profile. So refinement classes ⊆ profile classes ⊆ orbits ⊆ refinement classes. E is pinned because the orbits on E lie in colour classes. The open case for pinned E is a pinned E on which refinement does not separate the elements of E. So "refinement is exact for pinned E" is observed (C44), not proved.

*Supporting:* all 19 table rows; all 2,920 sets that are not pinned and all 65,659 pinned sets in the sample; 32/32 graph-probe sets, of which 30 have trivial H_E, so the probe says little. *Contradicting:* none.

*Why this may be false.* Colour refinement (1-WL) fails on graphs in general, for example on regular graphs that are not vertex-transitive. C18 and C36 encode an arbitrary finite group, via a graph, into H_E for a set of primes. A rigid regular graph (such as the Frucht graph) pushed through the C36 Cayley-star encoding, or the C18 Step 2 encoding, is the natural test, but its primes are far too large to compute here. The arithmetic structure is richer than the graph (exponents, membership in E, every pairwise sum), so the encodings may or may not leave the refinement blind. Treat C46 as a conjecture about the small range, with a specific route to a counterexample.

*Integrated 2026-12-14.* The chemistry paragraph (C27) said that profile classes are what colour refinement computes, that refinement is exact for pinned E, and that it is not exact for the diagonal and dihedral examples. The first is false for E that is not pinned: for {21, 55}, the profile classes are {3, 7} and {5, 11}, but the refinement class is {3, 5, 7, 11}. The second is observed, not proved. The third is contradicted by C43: for {5, 6, 7} and {21, 55}, the refinement classes equal the orbits, and what fails is H_E = ∏ Sym(class). The note now says all this.

### C47. When H_E is a Young subgroup

*Statement.* For finite E that is not pinned, H_E = ∏ Sym(O) over its orbits O on P(E) if and only if all three hold:

- (Ya) H_E acts on E as a Young subgroup of Sym(E): ρ(H_E) = ∏ Sym(orbit on E);
- (Yb) each element of E that H_E moves has exactly one prime factor that H_E moves;
- (Yc) each moved prime that divides no element of E lies in a profile class that is itself an orbit of H_E.

*Replaces in Lemma 5:* the conclusion "G_E is Young", which holds for every pinned E, by a condition that says when it survives.

*What each condition excludes, in the table.* Yc fails for the diagonal sets {5, 6, 7}, {3, 7, 19}, {1, 6, 10}, {2, 3, 11}, {6, 14, 38} and {29, 33, 41} (31 | 29 + 33 and 37 | 33 + 41 swap with 29 ↔ 41): sum primes are coupled to an orbit on E. It also fails for {17, 29, 48}, where the swap on E merges the two kernel classes {5, 13} and {7, 11} into one orbit of size 4. Yb fails for {21, 55} and {33, 35}: two moved primes per element give a 4-orbit with D4. Ya fails for the cyclic groups and for {13, 31, 61, 103}. All three hold for {3, 5}, {13, 17}, {26, 34} and {9, 15, 25}, which are Young.

*Evidence, and how weak it is.* The criterion agrees exactly with H_E on all 2,920 sets that are not pinned in the sample (354 Young, 2,566 not). *Contradicting:* none. The fit is post hoc: Yb and Yc were added after earlier, weaker criteria failed. The first candidate, Ya plus "moved primes outside E lie in nontrivial profile classes", had 20 false positives, such as {21, 30, 55} and {17, 29, 48}. Adding Yb left 10, all of the {17, 29, 48} type, which Yc removes. These false positives are 3-subsets of [1, 60], so the criterion was fitted to the exhaustive part itself. The 19 table rows are illustrations, partly used in the fit ({17, 29, 48} motivated Yc), not independent evidence. Outside the fitting range, only the 330 sets with |E| ∈ {4, 5} remain, and in none of them is H_E Young or does the criterion hold. So the "if" direction has no instance with |E| ≥ 4, and the "only if" direction has 330 instances, all with both sides false. `results/nonpinned.json` (from 25d7161) records which conditions fail there: Yc in all 330, Ya also in 50, Yb in 4. Every Young case found has |E| ≤ 3 and |H_E| ≤ 4. A fresh sample (larger elements, |E| ≥ 4) is the honest test.

## What was not tried

- Infinite sets that are not pinned (out of scope), conditions for E to be pinned (out of scope).
- A counterexample search for C46 using the C18 or C36 encodings of rigid regular graphs; the primes are too large for this solver. An intermediate try would be graph-like sets whose sums are controlled, so that the sum primes do not separate everything as the probe's generic sums did.
- Whether ρ splits (H_E = ker ρ ⋊ ρ(H_E)) beyond {33, 35} and the Z/6 set.
- An independent test of C47 on a fresh sample (|E| ≥ 4, elements up to 10³).
- nauty/bliss for larger E, as the note suggests.
- C45 is proved (reviewed); C46 and C47 are open. (2026-12-22: C46 is refuted by C60. 2026-12-30: C47 is refuted by C78.)
