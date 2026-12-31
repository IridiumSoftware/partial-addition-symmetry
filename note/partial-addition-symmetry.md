# Partial Addition and Multiplicative Symmetry

Dec 3, 2026 · @Aaron

## Summary

Allow addition only on a set E of positive integers, and let G\_E be the group of prime permutations that survive. It lies between Sym(P), with no addition, and the trivial group, with full addition. The thesis of this note has two halves: partial addition can express every finite group, up to isomorphism, and we expect that a typical infinite E leaves no symmetry. The first half is proved. The second is known only for particular sets and families, some of them by transfer from the literature; for random infinite sets it is a conjecture (C24). Colour refinement (1-WL) runs through both halves. It is exact on every finite set that our certificates cover, but not on every finite set.

*Rigidity.* G\_E is trivial exactly when E is pinned, meaning that no symmetry moves an element of E, and the valuation profiles separate the primes (C7, C45). Eight conditions, S1 to S8, each force a finite nonempty E to be pinned (C48, C57). For such E refinement isolates the prime 2 (C54) and separates the elements of E (C56), so its classes on primes are exactly the orbits (C64). A random k-element subset of \[1, N\] satisfies S5, and so is pinned, with probability tending to 1 as N → ∞ for fixed k (C67). For (log N)^c ≤ k ≤ N − (log N)^c, with any fixed c > 7, refinement separates such a subset, which is therefore pinned, again with probability tending to 1 (C68). Both results concern finite sets, and pinning rather than rigidity. G\_E is trivial for the primes, the odd primes, the squares, the triangular numbers, and the Fibonacci and Lucas numbers (C11–C13, C30, C31). No finite E is rigid, but rigid sets can be arbitrarily thin (C59).

*Expressiveness.* Every finite group is, up to isomorphism, the constrained part H\_E of G\_E for some finite set E of primes (C18, C36), and the whole of G\_E for some infinite E (C32). Every countable product of finite symmetric groups occurs as well, for instance (Z/2)^ℕ (C40, C41), and so does every such product times Sym(ℕ) (C69). Every group that is not a product of symmetric groups comes from symmetries that move E itself (C45). Refinement can fail: for one explicit set of eight products it merges two orbits (C60, computed), and the reason is general (C62). Whether it can fail for a pinned finite E is open. Assuming Schinzel's Hypothesis H, it does (C66), and Conjecture C50 (K1) is then false.

## Motivation

This note tracks two thresholds: where symmetry dies, and where decidability dies. They do not line up, and the gap between them gives a new handle on where arithmetic goes wild.

**The core puzzle.** Each operation alone is simple. Addition on ℕ has no symmetry, and multiplication has Sym(P), an uncountable group. Together they are rigid. Partial addition fills in the region between, which the literature search behind this note did not find mapped. The hard prime problems live there: Goldbach's conjecture already enters Chen–Chen's proof, and twin primes enter Question 5.

**A finer invariant.** Additive uniqueness asks whether the identity is the only solution. G\_E is a group, so it records how much freedom survives, not just whether any does. It also sees structure that size misses. Up to 10¹² there are 58 Fibonacci numbers and 40 powers of 2, and both counts grow like a constant times log x. Yet one set leaves no symmetry, and the other leaves a full copy of Sym(ℕ).

**A handle on wildness.** Defining addition forces rigidity, but rigidity does not force defining addition: Maurin's structure (ℕ⁺, ·, <\_P) is rigid, yet its theory is decidable, while Robinson's (ℕ, ·, S) is rigid and undecidable. G\_E measures the first threshold exactly. The family (ℕ, ·, R\_E) is therefore a laboratory for asking where the second threshold falls, and why the two come apart.

## 2. Framework

### 2.1 Definitions

The objects are the groups G\_E, defined as automorphism groups so that they are genuinely groups. Write ℕ⁺ for the positive integers and P for the primes.

**Theorem (automorphisms of (ℕ⁺, ·); C1).** Every permutation σ of P extends to a unique completely multiplicative bijection φ\_σ of ℕ⁺, and every automorphism of (ℕ⁺, ·) arises this way: an automorphism fixes 1, maps the irreducible elements, which are exactly the primes, onto the primes, and is determined by those images. So Aut(ℕ⁺, ·) ≅ Sym(P), with the topology of pointwise convergence.

This topology on Sym(P) is used throughout: a basic open set prescribes the values of σ at finitely many primes.

For E ⊆ ℕ⁺, the partial addition table on E is the ternary relation

```latex
R_E = \{\, (a,\, b,\, a+b) \;:\; a, b \in E \,\}
```

Define G\_E = Aut(ℕ⁺, ·, R\_E), viewed as a subgroup of Sym(P). Also write S\_E for the set of automorphisms φ satisfying φ(a+b) = φ(a) + φ(b) for all a, b ∈ E.

### 2.2 Basic lemmas

**Lemma 1 (characterization; C2).** For every E, φ ∈ G\_E if and only if φ(E) = E and φ is additive on E. So G\_E = {φ ∈ S\_E : φ(E) = E}; in particular G\_∅ = Sym(P).

*Proof.* E is the set of first coordinates of R\_E, so an automorphism preserves E, and it is additive on E by definition. Conversely, if φ(E) = E and φ is additive on E, write a = φ(a′), b = φ(b′); then φ(a′ + b′) = a + b, so φ⁻¹ is additive on E too. ∎

**Lemma 2 (G\_E is closed; C3).** G\_E is a closed subgroup of Sym(P).

*Proof.* φ\_σ(n) depends only on σ at the primes dividing n. Each condition in Lemma 1 therefore involves finitely many values of σ or σ⁻¹, so G\_E is an intersection of clopen sets. ∎

**Lemma 3 (2 is always pinned; C4).** If E is nonempty, every φ ∈ S\_E fixes 2.

*Proof.* Take a ∈ E. Then φ(2)φ(a) = φ(2a) = φ(a + a) = 2φ(a), and φ(a) ≠ 0. ∎

The next Lemma is the structural backbone of the paper. It splits G\_E into a part that depends on the arithmetic of E and a symmetric group on the remaining primes.

**Lemma 4 (free primes split off; C5).** Let D = E ∪ (E + E), and let P(E) be the primes dividing some element of D. Then G\_E = H\_E × Sym(P ∖ P(E)), where H\_E is the part of G\_E fixing P ∖ P(E) pointwise.

*Proof.* Each φ ∈ G\_E maps D onto D, so σ preserves P(E). Any σ fixing P(E) pointwise fixes D pointwise, so it lies in G\_E. Splitting each σ ∈ G\_E into its two halves gives the product. ∎

H\_E is the *constrained part* of G\_E. The primes in P(E) are *in reach*, and the others are *free*. E is *covering* if every prime is in reach.

Any finite E leaves infinitely many primes free, and G\_E contains a copy of Sym(ℕ).

**Theorem (initial segments; C6).** G\_{1,…,N} is exactly Sym(primes > 2N), because additivity forces φ(n) = n for every n ≤ 2N.

**Lemma 5 (pinned sets give Young subgroups; C7).** Call E *pinned* if every φ ∈ G\_E fixes E pointwise, not merely maps E onto itself. Give each prime p its valuation profile (v\_p(d)) for d ∈ D. If E is pinned, G\_E is the product of Sym(C) over the classes C of primes with equal profiles.

*Proof.* If φ ∈ G\_E fixes E pointwise, it fixes E + E too, since φ(a + b) = φ(a) + φ(b) = a + b. And φ\_σ fixes d exactly when v\_σ(p)(d) = v\_p(d) for every p, so σ preserves every profile. Conversely, a σ that preserves every profile fixes D pointwise, so it maps E onto E and is additive on E. ∎

For pinned E this gives a clean trichotomy. G\_E is trivial when profiles separate all primes. It is profinite when every class is finite. Otherwise it contains Sym(C) for an infinite class C.

E is *rigid* if G\_E is trivial. A rigid set is pinned; a pinned set need not be rigid.

### 2.3 Pinning and valuation profiles

Lemma 5 settles pinned sets. For every E, pinned or not, the profile classes give the symmetries that fix E pointwise, and what remains is a permutation group on E.

**Proposition (sets that are not pinned; C45).** Let ρ: H\_E → Sym(E) restrict φ to E. Write each φ ∈ H\_E as φ\_σ, with σ the identity off P(E) (Lemma 4), and take the profile classes inside P(E). Then:

1. ker ρ is the product of Sym(C) over the profile classes C, so H\_E is an extension of this product by the permutation group it induces on E;
2. if E is finite, |H\_E| = |ρ(H\_E)| · ∏ |C|!;
3. every profile class lies inside one orbit of H\_E;
4. the profile classes are the orbits of H\_E exactly when E is pinned.

When E is pinned, ρ is trivial, and (1) with Lemma 4 gives Lemma 5: P ∖ P(E) is the class of the zero profile.

*Proof.* ρ is well defined, because φ(E) = E by Lemma 1 and φ is injective, and it is a homomorphism. For (1), if φ\_σ fixes E pointwise, it fixes E + E too, so it fixes D. As in Lemma 5, σ then preserves every profile, so σ and σ⁻¹ map each class into itself. Conversely, let σ be the identity off P(E) and map each class onto itself. Then φ\_σ fixes D pointwise, so it maps E onto E and is additive on E. It lies in G\_E by Lemma 1, and in H\_E because it fixes P ∖ P(E). (2) is the first isomorphism theorem, and (3) holds because each Sym(C) lies in H\_E. For (4), Lemma 4 gives G\_E = H\_E × Sym(P ∖ P(E)), whose second factor fixes D pointwise, so E is pinned exactly when ρ is trivial. If E is pinned, H\_E = ∏ Sym(C), whose orbits are the classes. If not, take φ\_σ ∈ H\_E moving some a ∈ E. By the converse half of (1), σ moves some prime p to a prime with a different profile. Here p lies in P(E), since σ is the identity off P(E). So p and σ(p) share an orbit but not a class, and by (3) the classes strictly refine the orbits. ∎

Whether ρ splits, so that H\_E is a semidirect product, was checked only in two examples: {33, 35}, where (3 5)(7 11) lifts the swap of 33 and 35, and the Z/6 set of the explicit certificates (Appendix A.4).

### 2.4 Additivity on pairs

**Why the relation, not the equation.** The number-theory literature uses the functional equation alone, without φ(E) = E. The sets S\_E need not be closed under composition, so they are not groups in general. They still matter here because G\_F ⊆ S\_E whenever E ⊆ F.

**The Galois connection.** The relation “φ is additive on the pair (a, b)”, that is, φ(a + b) = φ(a) + φ(b), gives a Galois connection between sets of pairs and sets of automorphisms. For a set Q of pairs of positive integers, let Add(Q) be the set of automorphisms of (ℕ⁺, ·) that are additive on every pair in Q. For a set Φ of automorphisms, let Pairs(Φ) be the set of pairs on which every φ ∈ Φ is additive. Then Φ ⊆ Add(Q) if and only if Q ⊆ Pairs(Φ). So both maps reverse inclusion, and their two composites are closure operators. Call the sets of the form Add(Q) *Galois-closed*. The following is immediate:

- S\_E = Add(E × E), so S\_E is Galois-closed, and by Lemma 1 G\_E consists of the φ ∈ S\_E with φ(E) = E;
- every Add(Q) is closed in Sym(P), by the argument of Lemma 2;
- Add(Q) need not be a group, since S\_E need not be one.

Which Galois-closed sets are groups, and how they relate to the groups G\_E, is not answered here (Section 6.1).

### 2.5 Monotonicity and transfer

**Theorem (non-monotonicity; C8).** E ↦ G\_E is not order-reversing. For E = {3}, Lemma 1 forces φ(3) = 3, and the only sum, 6 = 3 + 3, adds nothing beyond Lemma 3; so G\_{3} = Sym(P ∖ {2, 3}). For E = {3, 5}, φ may fix or swap 3 and 5, and the sums 6, 8 and 10 add nothing more, since the swap fixes 8 = 3 + 5. So (3 5) lies in G\_{3,5} but not in G\_{3}, although {3} ⊆ {3, 5}. It does lie in S\_{3}, which drops the condition φ(E) = E; Question 4 is about that gap. On pinned sets, E ↦ G\_E is order-reversing.

**Theorem (transfer; C9).** Call E an additive uniqueness (AU) set for a class 𝓕 of functions if the identity is the only f ∈ 𝓕 with f(a + b) = f(a) + f(b) for all a, b ∈ E. If E is AU for a class containing every φ\_σ, then G\_F is trivial for every F ⊇ E, because G\_F ⊆ S\_F ⊆ S\_E = {id}. Only two-term results transfer this way. A k-additive uniqueness result for k ≥ 3 says nothing about R\_E, which records only two-term sums.

### 2.6 Levels of realisation

A set E can realise a group Γ as the whole group G\_E or as its constrained part H\_E, and it can do so at three levels. Every realisation theorem below names the group and the level.

- *Abstract level.* Γ is isomorphic to G\_E, or to H\_E, as a group.
- *Permutation level.* Γ is a permutation group on a countable set Ω, and an injection of Ω into P carries Γ, with its action, to G\_E, or to H\_E, which fixes every prime outside the image. The action is prescribed; the construction may choose the injection. In the *strong form* the injection is given in advance, so a given subgroup of Sym(P) is realised as it stands.
- *Topological level.* Γ is a topological group, and it is isomorphic to G\_E as a topological group.

The permutation level implies the topological one, if Γ carries the topology of pointwise convergence on Ω, and the topological level implies the abstract one. The theorems of Section 4 do not reach the strong form, which is the subject of Section 6.4.

## 3. Rigidity

A set E is rigid exactly when it is pinned and the profiles in D separate the primes. If both hold, Lemma 5 gives G\_E = 1. If G\_E = 1, E is pinned, and Lemma 5 makes every profile class a singleton. This section gives certificates for pinning, and proves rigidity for natural families and for arbitrarily thin sets. That a typical infinite set is rigid is a conjecture, not a theorem (C24, Open questions).

### 3.1 Certificates for pinned sets

**Proposition (when a pair is pinned; C51).** Let E = {a, b} with a ≠ b. For x ≠ y let T(x, y) be the set of odd primes p with (v\_p(a), v\_p(b)) = (x, y). Then E is not pinned if and only if v\_2(a) = v\_2(b) and |T(x, y)| = |T(y, x)| for all x ≠ y.

The proof is in Appendix C.1.

For example, {45, 75} = {3²·5, 3·5²} is not pinned: (3 5) swaps the two elements and fixes 120 = 2³·3·5 (C78). But {45, 147} = {3²·5, 3·7²} is pinned: 3 lies in T(2, 1), and T(1, 2) is empty.

**Proposition (sufficient conditions for pinned E; S1–S5, C48).** Let E be nonempty, and let F₀ be the set of elements of E that are 1 or a power of 2. For a prime p let deg(p) be the number of elements of D that p divides. E is pinned if any one of these conditions holds. They are called S1 to S5:

1. a ↦ v\_2(a) is injective on E;
2. a ↦ (v\_2(a), the sorted list of exponents of the odd primes of a) is injective on E;
3. a ↦ (v\_2(a), (v\_2(a + b)) for b ∈ F₀) is injective on E ∖ F₀;
4. E is the smallest subset F of E that contains F₀ and is closed under two rules: if a, b ∈ F and a + b ∈ E, then a + b ∈ F; and if b, c ∈ F, a ∈ E and a + b = c, then a ∈ F;
5. E is finite, and a ↦ (v\_2(a), the multiset of pairs (v\_p(a), deg(p)) over the odd primes p dividing a) is injective on E.

*Proof.* Let φ = φ\_σ ∈ G\_E. By Lemma 1, φ(E) = E, and by Lemma 3, σ fixes 2 and so permutes the odd primes. Since v\_σ(p)(φ(n)) = v\_p(n), φ preserves v\_2(n) and the list of odd exponents of every n ≥ 1. Also φ(1) = 1 and φ(2^k) = 2^k, so φ fixes F₀ pointwise.

For (1) and (2), φ(a) ∈ E has the same value as a under the map, so φ(a) = a. For (3), φ is a bijection of E that fixes F₀ pointwise, so it maps E ∖ F₀ onto itself. For a ∈ E ∖ F₀ and b ∈ F₀, φ(a + b) = φ(a) + b, so v\_2(φ(a) + b) = v\_2(a + b). Again φ(a) has the same value as a, so φ(a) = a.

For (4), every element of F is reached from F₀ in finitely many steps, so we use induction on the steps. If φ fixes a and b, then φ(a + b) = φ(a) + φ(b) = a + b. If φ fixes b and c, and a + b = c with a ∈ E, then φ(a) = φ(c) − φ(b) = c − b = a. So φ fixes F = E pointwise.

For (5), φ(D) = D, and p divides d exactly when σ(p) divides φ(d), so deg(σ(p)) = deg(p). Hence φ(a) has the same value as a, and φ(a) = a. ∎

The pinning steps in the examples of this paper are instances. The powers of 2 and the even perfect numbers satisfy (1). The sets {1} ∪ {m\_n} of Appendix C.6 (a profinite factor) and {1} ∪ {f\_n} of Section 4.3 satisfy (3) with F₀ = {1}, since v\_2(m\_n + 1) = v\_2(f\_n + 1) = n. So do the set of the Proposition (rigid sets can be arbitrarily thin) and that of the Theorem (profinite times Sym(ℕ)) (Section 4.4). The Fibonacci and Lucas numbers satisfy (4), through their recurrences. The instances of (3) and (4) use 1 ∈ E. No condition here is claimed to be necessary: {45, 147} is pinned but fails (2), since both elements are odd with exponents 1 and 2.

These conditions can be iterated: whatever is known to be fixed helps to fix more. The next Proposition does this for finite nonempty E, with D, F₀ and deg(p) as above. It has three versions, called S6, S7 and S8. These are names of conditions, not symmetric groups. The definitions come first. The word *marked* has the meaning given here only in this Proposition, its proof and the remarks on it, and in the Proposition (the conditions make refinement separate E) of Section 5.3 and its proof.

*States.* A state is a pair (M, F), where M is a finite set of primes and F is a subset of E. The primes in M and the elements in F are called *marked*, all other primes and elements of E *unmarked*. The start is the state ({2}, F₀).

*Data.* Fix a state (M, F). For every integer n ≥ 1, define:

- h\_M(n): the family (v\_q(n)) for q ∈ M, together with the multiset of the exponents v\_p(n) over the unmarked primes p dividing n;
- g\_M(n): the multiset of the pairs (v\_p(n), deg(p)) over the unmarked primes p dividing n;
- ε\_M(n): the family (v\_q(n)) for q ∈ M, together with g\_M(n) and the information whether n ∈ E.

*Keys.* In the state (M, F), every unmarked a ∈ E has a key, which depends on the version:

- for S6, K₆(a) consists of h\_M(a), the family (h\_M(a + b)) for b ∈ F, and g\_M(a);
- for S7, K₇(a) consists of the three entries of K₆(a) and the multiset of the h\_M(a + b) over all b ∈ E;
- for S8, K₈(a) consists of h\_M(a), the family (ε\_M(a + b)) for b ∈ F, g\_M(a), and the multiset of the ε\_M(a + b) over all b ∈ E.

In the last entry of K₇ and K₈, b runs over all of E, marked or not. The term b = a is included, and it contributes the data of 2a.

*Rules.* From the state (M, F), three rules permit marking something new:

- R1 permits marking an unmarked a ∈ E if no other unmarked element of E has the same key;
- R2 permits marking an unmarked prime p if there is a d, either in F or of the form a + b with a, b ∈ F (a = b allowed), such that p divides d and no other unmarked prime p′ dividing d has v\_(p′)(d) = v\_p(d);
- R3 permits marking an unmarked a ∈ E if a = b + c with b, c ∈ F, or if a + b = c with b, c ∈ F.

*Runs and passing.* A step chooses one rule and marks one or more things that this rule permits from the current state. A run is a sequence of steps from the start. Only elements of E and primes dividing an element of D can be marked in a step. There are finitely many of these, and each step marks something new, so every run is finite. A run is complete if no rule permits anything new from its last state. E *passes* S6, S7 or S8 if, with the keys of that version, some complete run ends with every element of E marked.

**Proposition (iterated conditions for pinned E; S6–S8, C57).** Let E be finite and nonempty. If E passes S6, S7 or S8, then E is pinned.

The proof is in Appendix C.2.

S6 contains the conditions (1)–(5) of the Proposition before it: a finite nonempty E that satisfies one of them passes S6. At the start, the key K₆(a) determines v\_2(a), the sorted list of exponents of the odd primes of a, the family (v\_2(a + b)) for b ∈ F₀, and the multiset in (5). So under (1), (2), (3) or (5), the elements of E ∖ F₀ have pairwise different keys, and one step with R1 marks all of them (if E = F₀, all of E is marked at the start). The two rules in (4) are the two cases of R3, so under (4) R3, applied repeatedly from F₀, marks all of E. In each case, continue until the run is complete; nothing is ever unmarked.

S6, S7 and S8 are not claimed to be necessary for E to be pinned. S7 and S8, and R3 as a separate rule, were added after fitting, that is, after the conditions had been tried on a computed sample of sets. The proof does not depend on how the conditions were found. Nothing is claimed here for infinite E.

**Computation (what each condition captures; C49).** The counts are for the fitting set: the 2- and 3-element subsets of \[1, 60\] and of the odd primes below 100, of which 35,020 are pinned (Appendix B). The sets named in the last column are those of this paper whose pinning step uses the condition.

| Condition | What it uses | What it captures |
| --- | --- | --- |
| S1 | v\_2(a) | 11,215 sets; the powers of 2, the even perfect numbers |
| S2 | adds the odd exponents of a | 25,496 sets |
| S3 | v\_2(a), and v\_2(a + b) for b ∈ F₀ | 13,722 sets; the constructions of C14, C40, C59 and C69 |
| S4 | sums and differences inside E, starting from F₀ | 60 sets; the Fibonacci and Lucas numbers |
| S5 | v\_2(a), and each odd exponent of a with deg(p) | 28,678 sets; random k-element sets for fixed k (C67) |
| S6 | iterates S1–S5, and also fixes primes | 33,104 sets |
| S7 | adds the sums of a with every element of E | 34,561 sets |
| S8 | adds deg(p) and membership in E for the sums | 34,988 sets |

**Example (S6 fails, S7 succeeds).** Let E = {3, 5, 11}. F₀ is empty, and each of 3, 5 and 11 is an odd prime that divides two elements of D. So at the start all three have the same key K₆, no rule permits anything, and S6 fails. The keys of S7 also record the sums with every element of E. These are 6, 8, 14 for 3; 8, 10, 16 for 5; and 14, 16, 22 for 11. Their values of v\_2 are 1, 3, 1, then 3, 1, 4, then 1, 4, 1. So the three keys K₇ are different, one step with R1 marks all of E, and E passes S7.

**Example (S7 fails, S8 succeeds).** Let E = {2, 3, 5}, so F₀ = {2}. The sums with the marked element 2 are 5 for 3 and 7 for 5, both odd primes. The sums with every element of E are 5, 6, 8 for 3 and 7, 8, 10 for 5, and as multisets they give the same data h\_M. Both 3 and 5 divide two elements of D. So 3 and 5 have the same key K₇, R2 and R3 permit nothing, and S7 fails. The keys of S8 also record whether a sum lies in E: 3 + 2 = 5 does, and 5 + 2 = 7 does not. So the keys K₈ are different, one step marks 3 and 5, and E passes S8.

### 3.2 Natural families

The proofs of the results marked *Theorem* without *by transfer* are in Appendix C.3. *By transfer* means that the Theorem (transfer) is applied to a result on additive uniqueness.

| Set E | Result | Status |
| --- | --- | --- |
| Fibonacci numbers | G\_E trivial | Theorem (via Lengyel 1995; C11) |
| Lucas numbers | G\_E trivial | Theorem (via Lengyel 1995; C30) |
| Odd primes | G\_E trivial | Theorem (via Chen–Chen 2010; C12) |
| Squares | G\_E trivial | Theorem (C31); also via Chung 1996, by transfer (C13) |
| Primes | G\_E trivial | Theorem (via Spiro 1992, by transfer; C13) |
| Triangular numbers | G\_E trivial | Theorem (via Chung–Phong 1999, by transfer; C13) |
| Primes minus 1 | G\_E trivial | Theorem (via Park 2020, by transfer; C13) |
| Primes up to N | every prime in reach is fixed, for every N | Theorem (C29); computed for N ≤ 10⁴ (C23) |
| Squares up to N | every prime in reach is fixed, for every N | Theorem (C31); computed for N ≤ 10⁵ (C23) |

### 3.3 Finitely generated sets

Not every natural set is rigid. A set inside a finitely generated multiplicative monoid never is, and the powers of 2 are the simplest case.

**Theorem (bases theorem, finitely generated sets; C19).** Let S be the multiplicative monoid generated by positive integers b₁, …, b\_k, and let E ⊆ S be nonempty. If p is an odd prime dividing no b\_i, and every b\_i has odd order mod p, then p divides no element of D.

*Proof.* Elements of S are units mod p. If p divided x + y with x, y ∈ S, then −1 ≡ y/x would lie in the subgroup generated by the b\_i. That subgroup has odd order, but −1 has order 2. ∎

**Corollary (infinitely many free primes; via Chebotarev's theorem; C19).** Such primes are plentiful. Every prime p ≡ 3 mod 4 at which each b\_i is a quadratic residue qualifies, since each order then divides the odd number (p − 1)/2. Chebotarev's theorem gives these primes positive density, because Q(√b₁, …, √b\_k) is real and so does not contain i; with K = Q(√b₁, …, √b\_k), Gal(K(i)/Q) ≅ Gal(K/Q) × Z/2, and the primes whose Frobenius is (id, complex conjugation), excluding the finitely many p ∣ b\_i, have density 1/(2\[K:Q\]). By Lemma 4, G\_E contains a copy of Sym(ℕ).

**Corollary (rigidity needs infinitely many primes; via Chebotarev's theorem; C20).** If G\_E is trivial, infinitely many primes divide elements of E. Powers of any integer, and sets like {2^a 3^b}, can never be rigid.

*Proof.* If E = ∅, G\_E = Sym(P). Otherwise, if only finitely many primes divide elements of E, E lies in the monoid they generate, and the bases theorem with Lemma 4 gives G\_E ⊇ Sym(ℕ). ∎

**Computation (free shares; C21).** A computer check matched the predicted free primes exactly, for every prime below 3000 and eight base sets. Below 10⁶, the share of primes left free is 0.292 for powers of 2, close to the density 7/24 (via Hasse 1966, cited through Moree's survey and Pappalardi 2015), and about 1/3 for powers of 3, 5, 6 or 10. For the bases {2, 3}, {2, 3, 5} and {2, 3, 5, 7} it is 0.130, 0.063 and 0.031. For prime bases these shares match the densities given by Pappalardi's (2015) formula: 7/24 for powers of 2, 1/3 for powers of 3 or 5, and 29/224 ≈ 0.129, 121/1920 ≈ 0.063 and 497/15872 ≈ 0.031 for the three base sets.

**Prior work.** The divisibility step is classical in spirit (C26). A prime p not dividing ab divides some a^k + b^k exactly when a/b has even order mod p, and Moree and Sury (2007) compute densities of such primes. Pappalardi (2015) computes, for any finitely generated group of rationals, the density of primes at which the reduction's order is divisible by a given m; m = 2 gives the complement of the free share here. The qualitative part, that infinitely many primes divide no element of D, is also a special case of a known local-global principle: if −1 lay in the reduction of ⟨b₁, …, b\_k⟩ modulo almost every prime, it would lie in ⟨b₁, …, b\_k⟩ itself (Schinzel's theorem on detecting linear dependence in the multiplicative group; see Perucca 2010, Theorem 9 in the arXiv numbering). What appears new is the consequence for G\_E.

**Theorem (powers of 2; C10).** Let E be the set of powers of 2, with or without 1, and let Q′ be the set of odd primes p for which ord\_p(2) is odd. Then G\_E = Sym(Q′), and Q′ is infinite.

*Proof.* Whether or not 1 ∈ E, the odd parts of D are the same. φ fixes 2, hence every 2^k, so E is pinned and Lemma 5 applies; φ must fix every 2^c + 1. An odd prime p divides some 2^c + 1 exactly when ord\_p(2) is even: if 2^c ≡ −1 then the order is even, and if ord\_p(2) = 2c then 2^c ≡ −1. So the free primes are exactly Q′, and reach is P ∖ Q′, of density 17/24 among the primes, the complement of the 7/24 above (this density via Hasse 1966, through Moree's survey and Pappalardi 2015; C70). Q′ is infinite: for p ≡ 7 mod 8, 2 is a quadratic residue, so ord\_p(2) divides the odd number (p − 1)/2, and Dirichlet gives infinitely many such p. If ord\_p(2) = 2c, then v\_p(2^m + 1) > 0 exactly when m is an odd multiple of c, so the profile of p determines c.

Lifting the exponent says that for an odd prime r dividing 2^c + 1 and odd k, v\_r(2^(ck) + 1) = v\_r(2^c + 1) + v\_r(k). Taking k = p raises the valuation for p but not for any other prime r with ord\_r(2) = 2c. So σ(p) = p, and G\_E = Sym(Q′). ∎

The set is exponentially sparse, yet G\_E contains a copy of Sym(ℕ).

The Fibonacci numbers grow exponentially too, yet they are rigid. The difference is covering: every prime divides some Fibonacci number, but not every prime divides some 2^c + 1.

### 3.4 Thin rigid sets

**Proposition (rigid sets can be arbitrarily thin; C59).** Let h: ℕ⁺ → \[1, ∞) be nondecreasing and unbounded. Then there is a set E ⊆ ℕ⁺ with G\_E trivial and |E ∩ \[1, N\]| ≤ h(N) for every N ≥ 1. No finite E has G\_E trivial. So rigidity requires E to be infinite, and no growth rate beyond that.

*Proof.* List the unordered pairs of distinct odd primes as {r\_n, r′\_n}, n ≥ 1. Choose integers 1 < g\_1 < g\_2 < … inductively so that

- (a) g\_n ≡ 2^n − 1 mod 2^(n+1);
- (b) g\_n ≡ 0 mod r\_n and g\_n ≡ 1 mod r′\_n;
- (c) h(g\_n) ≥ n + 1.

The moduli 2^(n+1), r\_n and r′\_n are pairwise coprime, so the Chinese remainder theorem gives a residue class satisfying (a) and (b). It contains arbitrarily large integers, and h is nondecreasing and unbounded, so (c) and g\_n > g\_(n−1) can also be met. Let E = {1} ∪ {g\_n : n ≥ 1}.

*E is thin.* If N < g\_1, then |E ∩ \[1, N\]| = 1 ≤ h(N). If g\_n ≤ N < g\_(n+1), then |E ∩ \[1, N\]| = n + 1 ≤ h(g\_n) ≤ h(N).

*E is pinned.* By (a), g\_n + 1 ≡ 2^n mod 2^(n+1), so v\_2(g\_n + 1) = n. Each g\_n is odd and greater than 1, so F₀ = {1}, and a ↦ v\_2(a + 1) is injective on E ∖ F₀. So condition (3) of the Proposition (sufficient conditions for pinned E) holds.

*Profiles separate all primes.* E is pinned, so by Lemma 5 G\_E is the product of Sym(C) over the profile classes C, and it is enough that no two primes share a profile. Two distinct odd primes are {r\_n, r′\_n} for some n. By (b), r\_n divides g\_n ∈ D and r′\_n does not, so their profiles differ. The prime 2 divides 2 = 1 + 1 ∈ D, and no odd prime does. So every class is a singleton, and G\_E is trivial.

*Finite sets.* If E is finite, so is D, and infinitely many primes divide no element of D. By Lemma 4, G\_E contains a copy of Sym(ℕ). ∎

*Remark.* Thinness does not decide rigidity either way. A set of powers of 2 lies in the monoid generated by 2, so by the Corollary (rigidity needs infinitely many primes) it is never rigid. For h as above, E = {2^(k\_n) : n ≥ 1} with k\_1 < k\_2 < … and h(2^(k\_n)) ≥ n is just as thin. No literature search was made for the Proposition.

### 3.5 Random sets

For random sets, what is proved concerns finite sets, and pinning rather than rigidity. A uniformly random k-element subset of \[1, N\] is pinned with probability tending to 1 as N → ∞, for k in two ranges (C67 and C68, Section 5.4). For random infinite sets, rigidity is Conjecture C24 (Open questions).

## 4. Realisation

Designed sets behave differently from the families of Section 3. They realise every finite group, every countable product of finite symmetric groups, and every such product times Sym(ℕ). The theorems on finite groups are not elementary: they use deep results on primes and build on known constructions. The theorems on products are elementary. The levels are defined in Section 2.6. Explicit sets for small groups are in Appendix A.4.

### 4.1 Every finite group as H\_E

**Theorem (every finite group occurs; via Green–Tao 2008 and Frucht 1939; C18).** *Level: abstract, for H\_E.* For every finite group Γ there is a finite set E of primes with H\_E ≅ Γ.

For a finite set S of integers, let A(S) be the group of permutations π of S such that s + t = u + v if and only if π(s) + π(t) = π(u) + π(v), for all s, t, u, v ∈ S.

*Step 1: H\_E ≅ A(S) for some E.* Let S be a finite nonempty set of even integers in \[0, M\], with M ≥ 2. By Green and Tao (2008) there are primes q\_m = a + dm for 0 ≤ m ≤ M, with d ≥ 1. All are odd: if 2 were one, it would be q\_0, and q\_2 = 2 + 2d would be even. Let E = {q\_s : s ∈ S}. Since q\_s + q\_t = 2q\_((s+t)/2), the primes in reach are 2 and the q\_((s+t)/2).

Let φ ∈ H\_E. It permutes E, so φ(q\_s) = q\_π(s) for a permutation π of S. It fixes 2, so additivity gives φ(q\_((s+t)/2)) = q\_((π(s)+π(t))/2). Since φ is a well-defined bijection, π ∈ A(S). This formula also shows that π determines φ. Conversely, for π ∈ A(S) the same formula defines a permutation of the q\_((s+t)/2). Fixing every other prime, it maps E onto E and is additive on E. So H\_E ≅ A(S).

*Step 2: A(S) can be Aut of any finite graph.* Let X be a finite simple graph on vertices 1, …, n, with n ≥ 1. Let S consist of 2·5^v for each vertex v, and 5^u + 5^v for each edge uv; every element is even. Apply Step 1 with M = max S, so M ≥ 10. Sums of two elements have base-5 digits at most 4, so no carries occur, and coincidences can be read digit by digit. Every π ∈ A(S) preserves the relation "z is the midpoint of two distinct elements x, y of S". Each edge element is the midpoint of its two vertex elements, and of no other pair: the digits of x and y must vanish outside u and v, leaving only three candidates in S, and of the three pairs only {2·5^u, 2·5^v} has sum 2·5^u + 2·5^v. A vertex element is never such a midpoint, since 4·5^v = x + y forces x = y. So π permutes the vertex elements and maps edges injectively to edges, hence onto, since X is finite, and it is determined by the vertices. Conversely, every automorphism of X permutes the digit positions and lies in A(S). So A(S) ≅ Aut(X).

*Step 3.* By Frucht (1939), every finite group is Aut(X) for some finite graph X. ∎

**Theorem (every finite group occurs, second proof; via Balog 1992; C36).** *Level: abstract, for H\_E.* For every finite group Γ there is a finite set E of primes with H\_E ≅ Γ.

This is the same statement, proved without the theorem of Green and Tao (2008). Step 1 above needs a long progression of primes, which is where that theorem enters. A different construction needs only primes that satisfy a system of linear equations of complexity 1, the case the circle method handles (Green and Tao 2010, §1). It takes one prime p\_g for each g ∈ Γ, and an auxiliary prime ℓ\_g whose exponent in p\_g + p\_h records g⁻¹h. The proof is in Appendix C.4.

**Prior work on the theorem.** The graph encoding in Step 2 is close to one of Doignon (2016), who shows that every finite group is the automorphism group of a polytope with vertices 0, e\_v and e\_u + e\_v. A(S) is the group of Freiman automorphisms of S of order 2. Balog (1992, Corollary 3) showed that for every m there are m primes whose pairwise averages are all prime; when those averages are distinct from each other and from the m primes, such a set has H\_E ≅ S\_m. We have not found in the literature that every finite group occurs as A(S), but given Frucht's theorem the proof is short and the result may be folklore, so we do not claim it as new. We have also not found the theorem for H\_E, in zbMATH, arXiv and the web; MathSciNet was not searched.

### 4.2 Every finite group as G\_E

**Theorem (every finite group is a whole G\_E; via Frucht 1939, Maynard 2016, Green–Tao 2010 and 2012, and Green–Tao–Ziegler 2012; C32).** *Level: abstract, for G\_E.* For every finite group Γ there is an infinite set E with G\_E ≅ Γ.

The proof uses three results as black boxes.

- *Frucht (1939).* Γ ≅ Aut(X) for a finite simple graph X, on vertices 1, …, m with m ≥ 1.
- *Maynard (2016), Theorem 3.4.* For each m there is a k such that, for any admissible set of k linear forms a\_i n + b\_i (a\_i, b\_i ≥ 1), infinitely many n make at least m of the forms prime. (The theorem counts n in \[x, x + y\]; fix ε ≤ 5/12 and the forms, take y = x and let x → ∞.)
- *Green and Tao (2010), Corollary 1.9.* Integer affine-linear forms, no two affinely dependent, with no local obstruction, are simultaneously prime at infinitely many integer points of an open convex cone on which their linear parts can all be positive. It is stated there conditionally on two conjectures, GI(s) and MN(s), since proved by Green, Tao and Ziegler (2012) and by Green and Tao (2012).

*Idea, in two stages.* E = {e\_1, …, e\_m} ∪ {f\_1, f\_2, …}.

- *Stage 1, a finite encoding of the group.* The e\_i are primes that Γ permutes, one for each vertex of X, and e\_i + e\_j = 2q\_ij with q\_ij prime. The element f\_1 records the graph: q\_ij divides f\_1 exactly when ij is an edge.
- *Stage 2, an infinite completion.* The f\_n are composite and fixed, and they reach every prime. Pairs of them separate the primes that Γ does not move, and this removes the extra symmetry. Each mixed sum is f\_n + e\_i = d·r\_(n,i), with d fixed and r\_(n,i) a new prime, so φ can permute the r\_(n,i) along with the e\_i. Asking for m such primes in a fixed pattern, infinitely often, is a demand of the kind made in Dickson's conjecture. Maynard's theorem meets it, but does not let us choose the pattern.

Nothing is claimed about the group of the first stage alone. The proof is in Appendix C.5.

E must be infinite here, by Lemma 4. Every nontrivial element of this G\_E moves infinitely many primes, the r\_(n,i).

**Prior work on this theorem.** Step 1 of the proof (Appendix C.5) is close to an argument of Banks, Freiberg and Turnage-Butterbaugh (2015), who also use maximality over subsets of an admissible tuple, within one residue class. The extension to all refinements is short and may be known, so we do not claim it as new. We have not found the theorem itself in the literature (zbMATH, arXiv and the web); MathSciNet was not searched.

### 4.3 Products of symmetric groups

**Theorem (G\_E can be infinite and profinite; C40).** *Level: permutation and topological, for G\_E. The sizes are prescribed; the construction chooses the sets C\_k.* For any sizes c\_1, c\_2, … ≥ 1 there are an infinite set E and disjoint sets C\_k of c\_k odd primes with G\_E = ∏\_k Sym(C\_k), fixing every other prime. With every c\_k = 2, G\_E ≅ (Z/2)^ℕ.

The proof is in Appendix C.6. It uses only the Chinese remainder theorem and the infinitude of primes. The same section has an earlier and weaker construction (C14).

**Corollary (finite products; C41).** *Level: permutation, for G\_E. The sizes are prescribed; the construction chooses the sets C\_k.* For any K ≥ 0 and sizes c\_1, …, c\_K ≥ 1 there are an infinite set E and disjoint sets C\_1, …, C\_K of c\_1, …, c\_K odd primes with G\_E = ∏\_(k≤K) Sym(C\_k), fixing every other prime. So G\_E ≅ S\_(c\_1) × … × S\_(c\_K).

*Proof.* Apply the Theorem with c\_k = 1 for k > K; no step of its proof assumes c\_k ≥ 2. Each C\_k with k > K is then a singleton class, whose factor Sym(C\_k) is trivial. ∎

K = 0 gives trivial G\_E, which the Fibonacci numbers and the odd primes already give (Section 3.2). Every finite group is a whole G\_E (Theorem, every finite group is a whole G\_E), so the corollary adds no new abstract groups. What it adds is an elementary proof, without Maynard or Green–Tao, and explicit support: G\_E moves only the c\_1 + … + c\_K primes of C\_1, …, C\_K. The C\_k are chosen by the construction; whether prescribed classes occur is open (Section 6.4).

**Proposition (covering does not force triviality; C42).** Let E be the set of the Theorem (G\_E can be infinite and profinite), built with c\_k ≥ 2 for some k. Then E is pinned and covering: every prime divides some element of D. Yet G\_E = ∏\_k Sym(C\_k) is nontrivial.

The proof is in Appendix C.6.

### 4.4 Free primes

**Theorem (profinite times Sym(ℕ); C69).** *Level: permutation and topological, for G\_E. The sizes are prescribed; the construction chooses the sets C\_k and Λ.* For any sizes c\_1, c\_2, … ≥ 1 there are an infinite pinned set E, disjoint sets C\_k of c\_k odd primes, and an infinite set Λ of odd primes, disjoint from every C\_k, with G\_E = ∏\_k Sym(C\_k) × Sym(Λ), fixing every other prime. With every c\_k = 2, G\_E ≅ (Z/2)^ℕ × Sym(ℕ).

The proof is in Appendix C.7. It varies the construction of Section 4.3, and it is elementary too. This E is not covering, by design: no prime of Λ divides an element of D. No literature search was made for this result.

### Conjecture C50 under Hypothesis H

A second route is also untested. Steps 1 and 2 of the Theorem (every finite group occurs), applied to a rigid regular graph, also give a finite E with H\_E = 1. The elements of that E are primes q\_s with the same local data. They are separated only through the midpoint relation q\_s + q\_t = 2q\_((s+t)/2), on which refinement may be blind. These elements are not products over edges, so the obstruction from 4-cycles does not apply to them. The primes are beyond the present solver.

*Remark (fractional isomorphism).* For graphs, colour refinement is known to be equivalent to fractional isomorphism (Ramana, Scheinerman and Ullman 1994, Theorem 2.2, which credits the equivalence to Tinhofer 1986). That is a statement about pairs of graphs. The remark needs a form for two vertices of one graph: they share a stable colour exactly when some fractional automorphism has a positive entry at that pair. This form follows from Theorem 4.1 of Grohe, Kersting, Mladenov and Selman (2014). By that theorem, every equitable partition gives a fractional automorphism that is positive exactly inside its classes, and the positive entries of any fractional automorphism stay inside the classes of some equitable partition. The stable colouring is the coarsest equitable partition. The refinement used here treats the addition triples as ternary relations, not as vertices of a graph. Carrying either form over to this structure, through the incidence graph with one vertex for each triple, is not checked here. If the form for two vertices carried over, C50 would read: no pinned finite E has a fractional automorphism that mixes two elements of E, that is, one with a positive entry at a pair of different elements of E.

## 5. Colour refinement

For finite E, colour refinement (1-WL) partitions the primes in reach without a search. This section asks what that partition says about G\_E. Sections 2 to 4 do not use refinement. The procedure runs on a structure with ternary addition triples, not on a plain graph, so results about 1-WL on graphs do not carry over without a check.

### 5.1 Definition

*The refinement rule.* The vertices are the primes in P(E) and the elements of D. A prime that is also an element of D gives two different vertices, one of each kind. There is one addition triple (a, b, a + b) for each unordered pair {a, b} from E, with a = b allowed. At the start there are three colours: one for the primes, one for the elements of E and one for the elements of D outside E. In each round, every vertex gets a new colour, which records its old colour and the following data, all in the old colours:

- for a prime p, the multiset of pairs (colour of d, v\_p(d)) over the d ∈ D that p divides;
- for d ∈ D, the multiset of pairs (colour of p, v\_p(d)) over the primes p dividing d;
- for d ∈ D, the multiset of pairs (colour of the other summand, colour of the sum) over the triples in which d is a summand, where the triple (d, d, 2d) is listed twice, once for each place of d;
- for d ∈ D, the multiset of unordered pairs {colour of a, colour of b} over the triples with a + b = d.

Two vertices get the same new colour exactly when all of this agrees, so each round refines the one before. The process stops when a round leaves the number of classes unchanged. The partition is then unchanged too. So two vertices with the same final colour have the same data in terms of the final classes. This is what “by stability” means below.

### 5.2 Separating, determining, orbit-exact

Three properties of the stable colouring are kept apart. Let E be finite.

- Refinement *separates* E if each element of E gets its own stable colour.
- Refinement *determines* the group if H\_E is the product of the groups Sym(K) over the stable classes K of primes. With Lemma 4 this gives all of G\_E.
- Refinement is *orbit-exact* on E if its classes on primes are the orbits of H\_E on P(E).

**Proposition (the orbits refine the refinement classes; C64 (1)).** Let E be finite. Then every orbit of H\_E on P(E) lies in one stable class.

*Proof.* Every φ ∈ H\_E preserves the graph. It permutes D and P(E) (Lemma 4), keeps membership in E (Lemma 1), keeps exponent labels, since v\_σ(p)(φ(d)) = v\_p(d), and maps addition triples to addition triples, since φ(a + b) = φ(a) + φ(b). Each round of refinement applies one rule to every vertex, so by induction every round’s colouring is constant on orbits. Each round refines the one before, so the process stops, and each orbit lies in one stable class. The same holds for every φ ∈ G\_E, not only H\_E. By Lemma 4, φ is an element of H\_E times a permutation of P ∖ P(E), and that permutation fixes P(E) and every element of D. ∎

**Proposition (separation is enough; C64 (2)).** Let E be finite. If refinement separates the elements of E, then it is orbit-exact and E is pinned.

*Proof.* Suppose each element of E has its own stable colour. Every φ ∈ G\_E maps E onto E (Lemma 1) and keeps colours, so it fixes each element of E: E is pinned. Elements of D outside E are told apart from E by membership. Two of them have disjoint sets of representing pairs {a, b} ⊆ E, so by stability their colours differ, and D is discrete. By stability again, two primes of one colour have the same multiset of pairs (d, v\_p(d)), that is, the same profile. So refinement classes ⊆ profile classes ⊆ orbits ⊆ refinement classes, the middle step by part (3) of the Proposition (sets that are not pinned). All three partitions of P(E) coincide. ∎

**Lemma (refinement on pinned sets; C58).** Let E be finite, nonempty and pinned. Then refinement separates the elements of E if and only if its classes on primes are the orbits of H\_E on P(E).

*Proof.* (⇒) This is the Proposition (separation is enough), which does not use that E is pinned. (⇐) Assume the classes on primes are the orbits. Since E is pinned, the orbits are the profile classes (Proposition, sets that are not pinned, part (4)). So each colour class K of primes lies in one profile class, and this inclusion is all that is used. Every coloured prime lies in P(E), since the graph’s primes are those dividing an element of D. Let a ∈ E. Since a ∈ D, the profiles record v\_p(a), so v\_p(a) is the same for all p ∈ K; call it e\_K(a). Each K is finite, because P(E) is. Now suppose a, b ∈ E have the same stable colour. By stability they have the same multiset of pairs (colour of p, v\_p) over the primes dividing them. The last round compares the colours of the round before, but the two partitions are the same, so the classes K are too. If e\_K(a) > 0, the pair (K, e\_K(a)) occurs exactly |K| times in the multiset of a, and otherwise not at all; the same holds for b. So e\_K(a) = e\_K(b) for every K, and a = ∏\_K (∏K)^(e\_K(a)) = b. ∎

**Which implies which.** Let E be finite and nonempty.

- Separating implies determining. If refinement separates E, then E is pinned, and the stable classes are the profile classes, by the proof of the Proposition (separation is enough). For pinned E, H\_E is the product of Sym(C) over the profile classes C in P(E) (Lemma 5).
- Determining implies orbit-exact, since the orbits of a product of the groups Sym(K) are the classes K.
- Neither converse holds. For {3, 5}, H\_E = Sym({3, 5}) and refinement determines it, but it does not separate E, since E is not pinned. For {21, 55} and {5, 6, 7}, refinement is orbit-exact, but H\_E is not the product of the symmetric groups on the classes (C43, C44, computation; Appendix A.2).
- For pinned E the three properties are equivalent, by the Lemma (refinement on pinned sets).

**Conjecture (refinement is always orbit-exact; C46), refuted by C60.** For every finite E, refinement is orbit-exact. This holds for every set in the search over small sets (C44, computation; Appendix B), but a set of eight products is a counterexample (Section 5.5).

### 5.3 Certified sets

A finite nonempty E is *certified* if it satisfies one of the conditions S1–S5 or passes S6, S7 or S8 (Section 3.1). These are names of conditions, not symmetric groups. Refinement separates every certified set, and so it is orbit-exact there. The first step is that it always isolates the prime 2.

**Proposition (refinement isolates 2; C54).** Let E be finite and nonempty. Then 2 ∈ P(E), and no other prime of P(E) has the same stable colour as 2. No element of D has it either, since primes and elements of D start with different colours. So 2 is alone in its class.

This does not follow from Lemma 3. That lemma makes {2} an orbit, but a refinement class can contain several orbits, as the counterexample in Section 5.5 shows.

The proof is in Appendix C.8.

**Proposition (refinement separates pinned sets with at most two elements; C76).** Let E be pinned, with one or two elements. Then refinement separates the elements of E. So Conjecture C50 holds for |E| ≤ 2, and a counterexample to it has at least three elements.

The proof is in Appendix C.9.

**Proposition (the conditions make refinement separate E; C56).** Let E be finite and nonempty. If E satisfies one of the conditions (1)–(5) of the Proposition (sufficient conditions for pinned E), or passes S6, S7 or S8, then refinement separates the elements of E: each of them is alone in its class.

The proof is in Appendix C.10. Here *alone in its class* means that no other vertex has the same stable colour. No converse is claimed: refinement may separate the elements of a set that satisfies none of these conditions.

### 5.4 Random finite sets

**Theorem (random finite sets; via Hardy–Ramanujan 1917; C67).** There is an absolute constant C with the following property. Let N ≥ 3 and 2 ≤ k ≤ N, and let E be a uniformly random k-element subset of \[1, N\]. Then E satisfies condition (5) of the Proposition (sufficient conditions for pinned E) with probability at least 1 − C·k²/√(log log N). When it does, E is pinned, refinement separates the elements of E, and its classes on primes are the orbits of H\_E.

So the probability that E is pinned and separated tends to 1 as N → ∞ when k is fixed, and also when k grows more slowly than (log log N)^(1/4).

The proof is in Appendix C.11. It uses only the number of odd primes dividing each element. It ignores v\_2, the exponents and the numbers deg(p), so the bound is weak.

**Remark (an explicit constant; via Durkan 2026, a preprint).** The proof uses two constants C₁ and C₂ from a bound of Hardy and Ramanujan. Durkan (2026, Theorem 1.2) gives C₁ = 1.95 and C₂ = 4.096. With these, condition (5) fails with probability at most

```latex
k(k-1)\,\frac{C_0}{\sqrt{\log\log N + 4.096}}, \qquad C_0 = \frac{1.95\, e^{4.096}}{\sqrt{\pi}} \approx 66.12
```

For k = 2 the explicit bound is below 1 only if log log N > 17,483, that is, N > exp(exp(17,483)), so it says nothing about any N within reach of computation. The constant rests on an unrefereed preprint, whose proof was checked here, and through it on estimates of Rosser and Schoenfeld (1962), which were not read.

**Theorem (random finite sets, dense end; C68).** Let N ≥ 112 and 1 ≤ k < N, and let E be a uniformly random k-element subset of \[1, N\]. Put κ = k(N − k)/N, let y be the least integer with lcm(1, …, y) ≥ N, and let π(y) be the number of primes up to y. Here log is the natural logarithm. Then y ≤ log₂(3N) + 2, and refinement fails to separate the elements of E with probability at most ε₁ + ε₃, where

```latex
\varepsilon_1 = (16\log y + 32e^2)\,\frac{y^2(y+1)^2}{k} + N e^{-k/(2y)}, \qquad \varepsilon_3 = \pi(y)\left(\frac{y^{5/2}}{\sqrt{2\kappa}} + \frac{8y^3}{\kappa}\right)
```

When refinement does separate the elements of E, E is pinned, and the classes on primes are the orbits of H\_E.

**Corollary (the range of k; C68).** If k = k(N) varies with N so that κ/(log N)^7 → ∞, then the probability that E is pinned and separated tends to 1 as N → ∞. For every fixed c > 7 this holds uniformly in the range (log N)^c ≤ k ≤ N − (log N)^c.

*Proof of the Corollary.* Since y = O(log N) and π(y) ≤ y, ε₃ is at most y^(7/2)/√(2κ) + 8y⁴/κ, which tends to 0. Since k ≥ κ, the first term of ε₁ is O(y⁴ log y/κ), which tends to 0, and k/(2y) grows faster than (log N)⁶, so N·e^(−k/(2y)) tends to 0. For the range, the larger of k and N − k is at least N/2, so κ is at least half the smaller one, that is, k ≥ κ ≥ κ₀ with κ₀ = (log N)^c/2. Since ε₁ decreases in k and ε₃ decreases in κ, ε₁ + ε₃ is at most its value with κ₀ in place of both k and κ. This value does not depend on k, and it tends to 0 by the same estimates, because κ₀/(log N)^7 → ∞. ∎

The proof of the Theorem is in Appendix C.12. In outline, the prime r ≤ y divides more elements of E than any larger prime does, so each prime up to y is alone in its class. Then the colour of a ∈ E determines how many b ∈ E satisfy q ∣ a + b, for the largest power q ≤ y of each such prime. That is the number of elements of E in the residue class of −a mod q. These numbers are different for different classes, so the colour determines a mod q for every such q, and the Chinese remainder theorem gives a. The proof does not use S1–S8, and it does not show that E satisfies any of them.

*What is not covered.* For uniformly random k-element subsets of \[1, N\], two ranges of k remain open here. One lies between the two Theorems: k at least of order (log log N)^(1/4), but at most of order (log N)^7. The other is at the top: N − k at least 1, but at most of order (log N)^7. The case k = N, that is, E = \[1, N\], is not open. There κ = 0 and the argument fails, because the residue classes mod q have at most two different sizes. But \[1, N\] satisfies condition (4) of the Proposition (sufficient conditions for pinned E), since 1 ∈ F₀ and each step n + 1 stays in E. So refinement separates its elements, by the Proposition (the conditions make refinement separate E). The explicit bound is also far from sharp: for k = N/2 it is about 204 at N = 10⁵ and about 0.42 at N = 10¹⁰.

Both Theorems are about finite sets, which are never rigid (Lemma 4). They do not bear on Conjecture C24, which is about the rigidity of infinite random sets. For the first, a limited search for prior art (web and zbMATH) found nothing; for the second, no search was made. MathSciNet was not searched.

### 5.5 Limits

Refinement classes are unions of orbits. For the next set, one class contains two orbits. The Proposition after it explains why.

**Computation (refinement merges two orbits; C60).** Let X be the disjoint union of a triangle and a pentagon. Label the triangle with the primes 811, 1231, 1663, and the pentagon, in cyclic order, with 277, 373, 601, 1201, 853. Let E be the set of the eight products p\_u p\_v over the edges uv of X: E = {103321, 224173, 236281, 721801, 998341, 1024453, 1348693, 2047153}. Refinement puts all eight labels in one class. But H\_E has order 60, and the triangle labels and the pentagon labels are two separate orbits (H\_E was computed without using colours). That the orbits are separate is also clear by hand. Every φ ∈ H\_E maps E onto E (Lemma 1), so it permutes the primes dividing elements of E, which are the labels. Since p\_u p\_v ∈ E exactly when uv is an edge, φ induces an automorphism of X, and no automorphism maps the triangle to the pentagon. This E is not pinned.

**Uniform sums.** Let X be a finite simple graph whose vertices v are labelled by distinct odd primes p\_v, and let E = {p\_u p\_v : uv an edge}. Two edges are adjacent if they share exactly one vertex, and disjoint if they share none. Call the labelling *uniform* if there are fixed e, f ≥ 1 such that:

- for any two adjacent edges uv and vw, p\_u + p\_w = 2^e · q with q an odd prime;
- for any two disjoint edges uv and xy, p\_u p\_v + p\_x p\_y = 2^f · q′ with q′ an odd prime;
- the primes q, one for each pair of adjacent edges, and q′, one for each pair of disjoint edges, are all distinct, and none is a label.

The labelling of the triangle and pentagon is uniform, with e = f = 1.

**Proposition (uniform graph sets; C62).** *Level: abstract, for H\_E, with the action on the labels.* Let X be a finite simple d-regular graph, d ≥ 2, with two disjoint edges (this excludes only the triangle), and let E come from a uniform labelling of X. Then the stable colouring has exactly eight classes. On D they are E, the doubles 2a, the sums of adjacent edges and the sums of disjoint edges; on primes they are {2}, the labels, the primes q and the primes q′. And H\_E ≅ Aut(X), acting on the labels as Aut(X) acts on the vertices. So if X is not vertex-transitive, the class of labels is a union of two or more orbits.

The proof is in Appendix C.13.

**Conjecture (refinement separates pinned sets; C50).** Refinement separates every pinned finite nonempty E.

C50 is open. It is proved for |E| ≤ 2 (C76), so a counterexample has at least three elements, and it is false if Hypothesis H holds (see below). By the Lemma (refinement on pinned sets), it says exactly that refinement is orbit-exact on every pinned E. The counterexample above is not pinned, so it does not settle this. The structure theory of Sections 2 to 4 does not depend on C50, and no result in this paper uses it.

No pinned set in the computations of Appendix B is a counterexample (C49, C53, C75 and C77), but the test is weak. Only 57 of these sets test C50 at all. They are small, none was built to defeat refinement, and none is held out. For the others the separation is proved (C56).

Under C50, pinning would be decided by one refinement run on a structure of size polynomial in |E| and log max E. That is polynomial time given the factorisations of E ∪ (E + E) or a factoring oracle, polynomial in max E for unary input, and polynomial in the binary input length only if factoring is. Pinning of finite E is decidable anyway, by search; what C50 would add is the cost.

**A route to a pinned counterexample.** Suppose X is also asymmetric, meaning that Aut(X) is trivial. By the Proposition (uniform graph sets), H\_E = 1, so E is pinned (Lemma 4), yet all of E has one colour. So a uniform labelling of a single asymmetric regular graph of degree d ≥ 2 would refute C50.

**Proposition (4-cycles exclude uniform labellings; C61).** A finite simple graph with a 4-cycle has no uniform labelling.

*Proof.* If v₁v₂v₃v₄ is a 4-cycle, then {v₁v₂, v₂v₃} and {v₃v₄, v₄v₁} are two different pairs of adjacent edges, and for both the prime q is the odd part of p\_(v₁) + p\_(v₃). So the primes q are not distinct. ∎

**Computation (a triangle and a 4-cycle; C61).** For a triangle and a 4-cycle, three labellings that are uniform except for these forced coincidences were computed. In each, refinement separates the two components and its classes are the orbits.

**Conjecture (uniform labellings; C63).** Every finite d-regular graph, d ≥ 2, without 4-cycles has a uniform labelling.

C63 rests on a heuristic for prime patterns, not a theorem. It asks for one prime for each pair of edges, all at once. No congruence stands in the way, but uniform labellings are known here only for two triangles and for the triangle with the pentagon.

**Computation (asymmetric cubic graphs; C65).** The smallest connected asymmetric cubic graphs without 4-cycles have 14 vertices and 21 edges, and up to isomorphism there are exactly five of them. So a uniform labelling of one of them has to satisfy 210 conditions, one for each pair of edges, against 28 for the counterexample; this is beyond the present search. The Frucht graph is not one of them, since it has 4-cycles.

**Hypothesis H.** Schinzel’s Hypothesis H (Schinzel and Sierpiński 1958, p. 188, with the correction of 1959, which adds the missing word “irreducible”) is an open conjecture. It says the following. Let f₁, …, f\_k be irreducible polynomials in t with integer coefficients and positive leading coefficients, and suppose that no prime divides the product f₁(t) · … · f\_k(t) for every integer t. Then for infinitely many positive integers t, all the f\_i(t) are prime.

**Theorem (a pinned counterexample; assuming Hypothesis H, with a computed certificate; C66).** Assume H. Then there is a pinned finite E whose elements all have one stable colour. So C50 is false, and C46 fails for this pinned E too.

The proof is in Appendix C.14. This does not refute C50 unconditionally, and no labelling is exhibited.

## 6. Toward Question Q3

### 6.1 The question

**Question Q3.** Which closed subgroups of Sym(P) occur as G\_E?

Every closed subgroup of Sym(P) is the automorphism group of some structure, so the question is whether partial addition tables are enough. It can be asked at each level of Section 2.6.

- *Abstract level.* Which groups are isomorphic to some G\_E?
- *Permutation level.* Which permutation groups occur, on primes that a construction may choose? In the strong form: which subgroups of Sym(P) occur as they stand, among the finite ones and among the infinite closed ones?
- *Topological level.* Which topological groups are isomorphic to some G\_E?

A true dictionary in the style of Galois theory also needs a correspondence. The Galois connection of Section 2.4 is a candidate. Which of its closed sets are groups, and do they match the realisable G\_E?

### 6.2 Necessary conditions

The following is proved for every E.

- G\_E is closed in Sym(P) (Lemma 2; C3).
- If E is nonempty, G\_E fixes 2 (Lemma 3; C4).
- G\_E = H\_E × Sym(P ∖ P(E)) (Lemma 4; C5). If E is finite, P ∖ P(E) is infinite. So a G\_E that contains no copy of Sym(ℕ) needs an infinite E.
- H\_E is an extension of ∏ Sym(C), over the profile classes C in P(E), by the permutation group ρ(H\_E) that it induces on E (Proposition, sets that are not pinned; C45). If E is pinned, ρ is trivial, and G\_E is a product of symmetric groups (Lemma 5; C7).

### 6.3 What is realised

| Level | Group | Result |
| --- | --- | --- |
| Abstract, as H\_E with E finite | every finite group | C18, C36 (Section 4.1) |
| Abstract, as G\_E with E infinite | every finite group | C32 (Section 4.2) |
| Permutation and topological, as G\_E | every countable product of finite symmetric groups, on disjoint sets of prescribed sizes | C40, C41 (Section 4.3) |
| Permutation and topological, as G\_E | every such product times Sym(ℕ) | C69 (Section 4.4) |
| Permutation, strong form | none of these | open |

In the third and fourth rows the construction chooses the primes. In particular (Z/2)^ℕ occurs, on pairs of primes that the construction chooses.

### 6.4 Prescribed partitions

The first concrete case of the strong form is a product of symmetric groups. Prescribe a partition of P ∖ {2}. Is there a set E for which G\_E is the product of the groups Sym(C) over its classes C? The theorems of Section 4.3 and Section 4.4 prescribe the sizes of the classes, not the classes.

*Proved constraints.* We know only those of Section 6.2. No partition of P ∖ {2} is shown here to be impossible.

*An artifact of the construction.* At stage n the construction (Appendix C.6) takes the class C\_n from the primes that divide no earlier element of D. A prescribed finite class may contain a prime that does divide an earlier element of D, and then the step fails. This is a limit of the construction, not a proof that the class cannot occur. Whether another construction avoids it is open.

### 6.5 Extensions

For sets that are not pinned, the question is about extensions. Which extensions of a product ∏ Sym(C) by a permutation group on E occur as H\_E? The cases in this paper are these.

- *Trivial quotient.* If E is pinned, H\_E = ∏ Sym(C).
- *Trivial kernel.* In the constructions behind C18, C36 and C32, a symmetry is determined by how it permutes E.
- *Both nontrivial.* For {21, 55}, the kernel Sym{3, 7} × Sym{5, 11} is extended by the swap of 21 and 55, giving the dihedral group of order 8. For {17, 29, 48}, the kernel Sym{5, 13} × Sym{7, 11} is extended by the swap of 17 and 29 (C16 and C43, computation; Appendix A.2).

Whether the extension splits was checked only in two examples (Section 2.3).

### 6.6 A direction: rings of integers

*This is a direction, not a result.* The definition of G\_E can be tried in a ring of integers O\_K. Take the nonzero elements under multiplication, with the addition triples on a set E, and a convention for sums equal to 0. Units then add symmetry, and where elements do not factor uniquely, prime ideals take the place of primes. With full addition the group is the automorphism group of the ring O\_K, which is Gal(K/Q) when K/Q is Galois. None of the results above is claimed in this setting.

## Related work

The closest literature is on additive uniqueness (AU) sets. It asks a yes-or-no question about functional equations; no paper found studies the group that survives.

| Work | Set E | Result |
| --- | --- | --- |
| [Spiro 1992](<https://doi.org/10.1016/0022-314X(92)90022-H>) | Primes | AU for multiplicative f with f(p₀) ≠ 0 at some prime; she coined the term and posed the open questions |
| [Chung–Phong 1999](https://doi.org/10.5486/PMD.1999.1950) | Triangular, tetrahedral numbers | AU for all multiplicative functions |
| [Chen–Chen 2010](https://publi.math.unideb.hu/paper/1460/download/10_5486_PMD_2010_4417.pdf) | Odd primes | For multiplicative f not vanishing at some odd prime: exactly two solutions, n ↦ n and g₂ (1 on odd n, 2 on even n); answers two of Spiro's questions negatively |
| [Park 2016](https://arxiv.org/pdf/1612.00897) | Squares | Not AU for sums of two over all multiplicative functions (Chung); AU for sums of two over completely multiplicative nonnegative functions; AU for sums of k ≥ 3 |
| [Park 2020](https://arxiv.org/abs/1708.03037) | Primes − 1 | AU for all multiplicative functions, at the density of the primes |
| [Park 2026](https://arxiv.org/abs/2609.08137) | Fibonacci numbers | Not AU, even with positive integer values; answers another Spiro question |

There are many further variants: shifted equations f(p + q + n₀), k-fold sums, and pentagonal and hexagonal numbers. Kátai's older notion of [sets of uniqueness](https://rd.springer.com/chapter/10.1007/978-3-0348-7023-8_11) is the analogue for additive functions.

Three differences make G\_E a new object rather than a repackaging. The AU literature allows any multiplicative function, not only bijective, completely multiplicative ones. It drops the condition φ(E) = E, so its solution sets are not groups. And it asks only whether the identity is unique. The transfer lemma is the bridge: every AU result gives a trivial G\_E, but not conversely (odd primes, Fibonacci numbers).

**Random structures.** For graphs, it is classical that a simple invariant separates the points of a typical finite structure. Babai, Erdős and Selkow (1980, Theorem 1.2) label almost all graphs canonically, using only the degrees and the adjacencies to a few vertices of highest degree. The two Theorems on random finite sets are analogues, not consequences: there the edges are random, while here only E is random and its structure is fixed by arithmetic. The closer analogue is the one at the dense end, for (log N)^c ≤ k ≤ N − (log N)^c with a fixed c > 7. It too starts from a count, the number of elements of E that a prime divides, which singles out a few vertices, here the small primes. The other elements are then told apart by how they are related to these.

**Arithmetic topologies.** The nearest programme outside additive uniqueness asks the same kind of question about topologies on ℕ. The Golomb and Kirch spaces are topologically rigid (Banakh–Spirito–Turek 2021; Banakh–Stelmakh–Turek 2021). [Meng (2026)](https://arxiv.org/abs/2611.37289) interpolates between them with a height function on the primes. When all but finitely many primes have positive height, every self-homeomorphism is completely multiplicative, so it lies in Sym(P) (Proposition 4.19, Corollary 4.20), and the space is in fact rigid (Theorem 4.25). Both programmes switch arithmetic structure on step by step and ask which symmetries survive. They differ in the object (a topology, not the relation R\_E) and in the groups that survive: there, the groups determined so far are products of symmetric groups or trivial; here, every finite group occurs as a whole G\_E.

**Noncommutative geometry.** Two of Connes's constructions start, as this note does, from the multiplicative structure of the integers. Bost and Connes (1995) built a quantum statistical system whose partition function is the Riemann zeta function. At inverse temperature 1 it has a phase transition that spontaneously breaks a symmetry group isomorphic to the Galois group of the maximal abelian extension of Q. Connes and Consani's arithmetic site (2014) is a topos dual to the multiplicative monoid of positive integers, with the tropical semiring as its structure sheaf; its points recover the adele class space behind their approach to the Riemann hypothesis.

The symmetries there are not the Sym(P) studied here, so the link is thematic: each asks what remains of multiplicative symmetry once additive structure comes back. A partial addition table is an elementary, exactly computable version of that question, and a natural point of contact with both programmes.

## The logic thread

Rigidity is a weaker threshold than defining addition, and known results already separate the two. Any expansion of (ℕ, ·) that defines + is rigid, because Aut(ℕ, +, ·) is trivial. The converse fails. "Rigid" here means a structure with no nontrivial automorphisms; Engler and Zayton (2026) use the word differently, for theories whose self-interpretations are all definably isomorphic to the identity.

| Structure | Automorphisms | Defines +? | Theory | Source |
| --- | --- | --- | --- | --- |
| (ℕ, ·), Skolem arithmetic | Sym(P) | No | Decidable | [Skolem; Mostowski 1952](https://en.wikipedia.org/wiki/Skolem_arithmetic) |
| (ℕ⁺, ·, <\_P), order on primes only | Trivial | No | Decidable | [Maurin 1997](https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/theory-of-integer-multiplication-with-order-restricted-to-primes-is-decidable/44FF4D5D1B5A054B18123DAB8EB06961) |
| (ℕ, ·, <\_Π), order on prime powers | Trivial | Yes | Undecidable | [Bès–Richard 1998](https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/undecidable-extensions-of-skolem-arithmetic/652C70229877D78E1ABE445B4491D912) |
| (ℕ, ·, S) or (ℕ, ·, <) | Trivial | Yes | Undecidable | Robinson 1949 |

Maurin's structure is rigid, since an order-automorphism of the primes is the identity. It cannot define +, because its theory is decidable and arithmetic's is not. So a trivial G\_E is necessary for (ℕ, ·, R\_E) to define addition, but not sufficient. Bès and Richard also show that coprimality plus the order on primes and their squares is already undecidable.

The mirror image is addition plus a little multiplicative information. [Bateman, Jockusch and Woods (1993)](https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/decidability-and-undecidability-of-theories-with-a-predicate-for-the-primes/58C09C04699689A1CFA6FB750600F298) showed that (ℕ, +, P) defines multiplication, assuming Dickson's conjecture. A [November 2026 preprint by Nieuwveld](https://arxiv.org/abs/2611.32977) proves its theory undecidable unconditionally, without defining multiplication. The structure (ℕ, ·, R\_P) studied here is the dual: all of multiplication, plus addition on primes only.

Julia Robinson asked whether successor and coprimality define all of arithmetic. That question led to the [Erdős–Woods conjecture](https://arxiv.org/pdf/math/0312440): there is a k such that n is determined by the radicals of n, n + 1, …, n + k. Woods also proved [Th(ℕ, S, ⊥) undecidable](https://www.lacl.fr/cegielski/papers/Cegielski_R_2013.pdf). It is the same theme as G\_E in another form: how much additive information pins down multiplicative structure.

## Open questions

The labels Q1 to Q9 are those of earlier versions of this note.

**Q1. Triviality criterion.** Call E covering if every prime divides some element of D. By Lemma 4, a trivial G\_E leaves at most one prime uncovered. Covering does not force G\_E to be trivial, even for pinned E (Proposition, covering does not force triviality, in Section 4.3). For pinned E, triviality means that profiles separate every pair of primes; covering only gives each prime a nonzero profile. For which natural families does covering imply separation? Every set inside a finitely generated monoid fails covering (Section 3.3). The Fibonacci and Lucas numbers satisfy it (Section 3.2). For other Lucas sequences, lifting the exponent suggests covering is the whole story.

**Q3, refinement on pinned sets.** Two questions about Conjecture C50 remain.

- (a) Is there an unconditional counterexample to C50? It must have at least three elements (claim C76). The construction in Section 5.5 needs one prime condition for each pair of edges, and this is why it needs H. A proof that avoids H needs a new idea, for example sums that are forced to coincide, or that share primes in a uniform way. An explicit labelling found by a larger search would also settle (a), and so might the second route there.
- (b) Is there a positive statement for typical finite E? No finite E is rigid, so the question is about pinning: does a typical finite E satisfy one of S1–S8, or is it at least separated by refinement? For every finite nonempty E that satisfies one of them, refinement is proved to be orbit-exact (claim C56, with the Proposition (separation is enough)). For a random k-element subset of \[1, N\] the answer is yes if k is fixed and N → ∞, or if k grows more slowly than (log log N)^(1/4): S5 alone suffices (Theorem, random finite sets; claim C67). That proof counts odd prime factors and nothing else. Refinement also separates E, with probability tending to 1, if k(N − k)/N grows faster than (log N)^7, for instance if (log N)^c ≤ k ≤ N − (log N)^c for a fixed c > 7 (Theorem, random finite sets, dense end; claim C68). That proof does not show that E satisfies one of S1–S8. Two ranges of k remain open: from order (log log N)^(1/4) to order (log N)^7, and 1 ≤ N − k at most of order (log N)^7. For k = N, E = \[1, N\] satisfies S4. In the first range, one could also use v\_2, the exponents, the numbers deg(p), and the data of the sums that S6–S8 use. C56 does not settle C50. It gives that a pinned E that refinement does not separate must fail S8, and S8 is not necessary for E to be pinned: 32 of the 35,020 pinned sets of the fitting sample fail it (claim C49, computation).

**Q4. Group versus equation.** Always G\_E ⊆ S\_E ∩ Aut, and the two can differ: for E = {3}, the right side is the stabilizer of 2, while G\_E also fixes 3. Is there an E with G\_E trivial but S\_E ∩ Aut nontrivial?

**Q8. Random sets.** Put each n in E independently with probability p\_n. If Σ p\_n is finite, E is finite almost surely, and G\_E contains Sym(ℕ) by Lemma 4. Conjecture (claim C24): if Σ p\_n diverges, G\_E is trivial almost surely. That includes p\_n = 1/n, which gives about log x members up to x, as thin as the Fibonacci numbers. Some rigid set exists at every rate, however slow (Proposition, rigid sets can be arbitrarily thin), but it is built by choice and says nothing about a typical set. The two Theorems on random finite sets are not a step towards the conjecture either. They concern a uniformly random k-element subset of \[1, N\], and show that it is pinned with probability tending to 1 as N → ∞, if k grows more slowly than (log log N)^(1/4) (k ≥ 2 fixed included) or if k(N − k)/N grows faster than (log N)^7. Between these ranges, and for 1 ≤ N − k at most of order (log N)^7, nothing is proved here. A finite set is never rigid, and a set can fail to be pinned although a subset of it is pinned (Section 2.5).

Heuristic: each prime r should divide infinitely many sums a + b, roughly a fraction 1/r of them, and two primes should almost never share a profile. Both steps still need proof, since small elements of E can create early coincidences. The hardest step is pinning. By the Proposition (sets that are not pinned), it is the only step that is not bookkeeping: once E is pinned, Lemma 5 decides rigidity from the profiles.

Evidence from 30 random sets per rate, truncated at N = 10² to 10⁶: the share of the 25 primes below 100 that get pinned stays at 0.07 for p\_n = 1/n², where E is finite. For p\_n = 1/n it climbs 0.35, 0.54, 0.65, 0.75, 0.80, and for p\_n = n^(−0.75) it reaches 1.00 by N = 10⁵. Appendix B splits the same measure, on a second sample, into reach, separation and pinning (claim C55, evidence; the exact values are claim C75). If the conjecture holds, the threshold is simply finite versus infinite, and infinite sets that keep symmetry, like the powers of 2, need arithmetic structure. Questions 3 and 8 fit together: Question 8 asks what a typical set does, and Question 3 classifies the structured sets that escape it.

### Further directions

**Q5. Rate of collapse.** Let ρ\_E(N) count the primes fixed by all of G\_(E ∩ \[1, N\]). For the primes and the squares, every prime in reach is fixed at every N (Section 3.2), so the rate is governed by reach; before the proofs this had been computed for the primes up to 10⁴ and the squares up to 10⁵ (claim C23). For the primes, the only prime above N in reach is a twin, such as 31 = 29 + 2 at N = 30. In computations, sparse sets keep a few unpinned primes at the frontier: 29 and 113 from 2¹⁴ + 1 = 5·29·113 for powers of 2, and four primes for Fibonacci numbers at 10⁵. For the powers of 2, the reach of the whole set is P ∖ Q′, the union of the reaches of its truncations, of density 17/24 (Section 3.3, Powers of 2). With 1 ∈ E, as in Appendix D, the reach at N = 2^K consists of 2 and the primes p with ord\_p(2) = 2c, 1 ≤ c ≤ K. Primitive divisors (Bang 1886, Zsigmondy 1892) and the size of 2^c + 1 give K ≤ |P(E ∩ \[1, N\])| ≤ (log 2/2 + o(1)) K²/log K for K ≥ 3, and for 20 ≤ K ≤ 60 the count lies between 0.359 and 0.408 times K log K, with the natural logarithm. For the Fibonacci numbers up to F\_n, Carmichael's theorem (1913) gives a lower bound linear in n, and counting prime factors in D an upper bound O(n³/log n). At the end of the computed range most of reach comes only from the sums F\_i + F\_j with |i − j| odd and at least 5 and both indices at least 3, for which no product formula is known to us: at n = 60, 784 of the 906 primes in reach divide only such sums, while the powers of 2 reach 58 primes at the same N ≈ 1.5 · 10¹². Reach bounds ρ\_E(N) from above, with equality at every N for the primes and the squares, but not at every N for these two sets. Two primes p < q of order 2c with equal valuations in 2^c + 1 enter reach at N = 2^c and are separated only at N = 2^(cp); at N = 2⁶⁰ only 29 of the 99 primes in reach are fixed, and at N = F\_60 only 609 of the 906 (claims C70–C74; statements, proofs and computation in Appendix D). We found no source that settles which end of these bounds is the truth. What is the true order of reach for sparse sets, and how does ρ\_E(N) for random E compare with the primes and the Fibonacci numbers?

**Q6. Definability and decidability.** For E = primes, Fibonacci numbers, or powers of 2, is Th(ℕ, ·, R\_E) decidable? Does it define +? A rigid but decidable case would be a Maurin-type phenomenon inside this family.

**Q7. Variants.** Asymmetric partial addition R\_(A,B) = {(a, b, a + b) : a ∈ A, b ∈ B}; successor is R\_(ℕ,{1}), which already defines + (Robinson). k-fold sums, matching k-additive uniqueness. Other unique-factorization monoids, such as the Gaussian integers or F\_q\[t\], where units add symmetry.

**Q9. Construction history and rigidity.** Assembly theory (Sharma, Cronin and colleagues, 2023) scores an object by the fewest joining steps needed to build it, reusing parts already built. For integers built by addition, this is the shortest addition chain. The powers of 2 and the Fibonacci numbers up to N each cost a constant times log N steps, yet one keeps Sym(ℕ) and the other is rigid, so plain assembly cost does not track G\_E. A refinement that separates mixing steps, a + b with a ≠ b, from doubling steps, a + a, might. One half already follows from the bases theorem: a set built only by doubling from finitely many seeds lies in a finitely generated monoid, so it can never be rigid. Does enough mixing force rigidity, and does a mixing index predict ρ\_E(N)? If so, the chemical version would ask whether joining distinct fragments, rather than copies, predicts which atoms end up inequivalent. Assembly theory's claims about selection are disputed; Abrahão and colleagues argue it reduces to Lempel–Ziv-type compression. This question uses only its combinatorics.

## Implications

Beyond number theory, the note offers an exactly computable model of one phenomenon: a large symmetry broken by a coupling that is only partly switched on. Each connection below is labelled by how firm it is.

**Physics: degeneracy** *(precise correspondence).* Profile classes behave like degenerate levels. Each d ∈ D acts as an observable with value v\_p(d) on the prime p. For pinned E, G\_E is trivial exactly when these observables separate all primes, like a complete set of commuting observables. The Fibonacci argument is a perturbation lifting a degeneracy: 557 and 2417 agree until F\_(31·557) splits them. Primes the powers of 2 never reach act like a decoupled sector that keeps its full symmetry.

**Physics: diagonal breaking** *(precise correspondence).* In E = {5, 6, 7}, swapping 5 and 7 forces 11 and 13 to swap. This is breaking to a diagonal subgroup, the pattern of chiral symmetry breaking, where SU(N) × SU(N) breaks to the diagonal SU(N). A coupling between two sectors locks their symmetries together.

**Physics: the two patterns together** *(precise correspondence).* Degeneracy and diagonal breaking are the two halves of the Proposition (sets that are not pinned). Degeneracy is the kernel: the product of Sym(C) over the profile classes, the symmetries that fix E. Diagonal breaking is the quotient: the permutation group that H\_E induces on E. In {5, 6, 7} the kernel is trivial. In {21, 55} both occur: the kernel Sym{3, 7} × Sym{5, 11} is extended by the swap of 21 and 55, giving the dihedral group of order 8. The constructions behind "every finite group occurs" use only the second kind: there a symmetry is determined by how it permutes E, so the kernel is trivial.

**Physics: realizability as an isotropy question** *(precise correspondence).* In Landau theory and Higgs model-building, a given representation can break a symmetry only to its isotropy subgroups, and not every subgroup qualifies. Question 3 asks the same of partial addition tables. Every finite group occurs, as an abstract group, as a constrained part H\_E (Theorem, every finite group occurs). For such a finite E the full residual group is H\_E × Sym(ℕ); for a suitable infinite E, it is exactly the given finite group (Theorem, every finite group is a whole G\_E).

**Chemistry: equivalent atoms and canonical labelling** *(precise correspondence for the graph; for refinement, proved in part, with a computed counterexample).* For finite E, H\_E is the automorphism group, restricted to the primes, of a coloured graph: primes and elements of D as vertices, exponent-labelled edges, the addition triples, and E marked. Tools such as nauty or bliss could therefore push the Question 3 search far past brute force. Colour refinement, which the Morgan algorithm applies to atoms in a molecular graph, gives classes of primes that the orbits of H\_E always refine. They were exactly the orbits in every set of the search over small sets (claim C44, computation), but not for the graph set of a triangle and a pentagon in Section 5.5 (claim C60, computation). So refinement alone does not find the equivalent primes, just as it can fail to find the equivalent atoms in a graph; an exact method must also search. Exactness is proved when refinement separates the elements of E. Whether that covers every pinned E is open (Conjecture C50); assuming Hypothesis H, it does not (claim C66). For pinned E the orbits are the profile classes (Lemma 5). There exactness is proved for every finite nonempty E that satisfies one of S1–S8 (claim C56) and for every pinned E with one or two elements (claim C76); for the other pinned sets in the computations it is only observed. The diagonal and dihedral examples do not show refinement failing: their refinement classes are the orbits. What fails there is that H\_E is not the product of the symmetric groups on those classes.

**Measurement and sampling: identifiability and aliasing** *(strong analogy).* Lay out primes against elements of D, filled with valuations. For pinned E, G\_E is trivial exactly when all rows differ: a separating design, as in group testing and identifying codes. The powers of 2 are a structured design with a blind spot. Primes where 2 has odd order sit in its null space, much as regular sampling aliases some frequencies. Question 8 is the compressed-sensing lesson in arithmetic form: if Conjecture C24 holds, random designs identify generically, while structured ones can alias. That is why density does not decide the outcome.

**Logic, statistics and learning: identifiable versus tractable** *(precise in logic; analogy beyond).* Maurin's structure tells every element apart, yet its theory is decidable and cannot define addition. Statistics shows the same split: a model can be identifiable while estimation stays intractable. Likewise, removing parameter symmetries in a neural network does not make training easy. So "where arithmetic goes wild" concerns expressive power, meaning the ability to define addition, not symmetry. The family (ℕ, ·, R\_E) is a place to measure that gap.

**Closure and structure** *(speculative).* Closing multiplication under a little addition can force rigidity. What survives can be a product of symmetric groups or a diagonal piece, as in gauge groups and their breaking patterns, but it can also be any finite group (Theorem, every finite group is a whole G\_E). Whether the resemblance is more than structural is open; the rigorous anchor is Question 3. There is precedent for tying Rosen's closure to ring structure: Letelier and colleagues (2006) built an algebraic (M,R) system on Z₁₂, where distributivity and invertible elements supply the replacement map, though they do not study symmetry. In category theory, distributivity is Beck's distributive law, which makes the ring monad the composite of the monoid and abelian-group monads. That gives a precise language for closing multiplication under addition.

## Open checks

As of 30 December 2026. The claim ledger (`claims.md` in the repository) tracks those with a claim ID. Every main proof in the note has had an independent fresh-context review; a human read of each is still pending.

| Statement | Where | What is still open |
| --- | --- | --- |
| G\_E is new, and so is reading the bases theorem as a statement about G\_E; the arithmetic behind it is known (C28) | Related work | zbMATH searched (no prior study found); support-problem papers checked; MathSciNet not searched |
| The theorem that every finite group occurs is new (C18) | Section 4.1 | Searched zbMATH, arXiv and the web (not found); MathSciNet not checked |
| The theorem that every finite group is a whole G\_E is new (C32) | Section 4.2 | Searched zbMATH, arXiv and the web (not found); MathSciNet not checked |
| Rigid sets can be arbitrarily thin (C59) | Section 3.4 | No literature search made |
| Profinite times Sym(ℕ) (C69) | Section 4.4 | No literature search made |
| Reach for sparse sets: bounds and profile classes (C72) | Appendix D; Question 5 | No literature search on the rate of reach beyond four web searches, which found no result on the order of the number of primes p with ord\_p(2) ≤ x. Bang 1886, Zsigmondy 1892 and Carmichael 1913 were not read; the statements used were checked in Yabuta 2001, Theorem 1 |
| Random finite sets (C67) | Section 5.4 | The constant 66.12 rests on Durkan (2026), an unrefereed preprint whose proof was checked here, and through it on estimates of Rosser and Schoenfeld (1962), not read. The bound with an unspecified constant needs only Hardy and Ramanujan (1917) and Stirling's lower bound (Robbins 1955); both were read in retyped copies, not scans. Prior art: limited search (web and zbMATH, nothing found); MathSciNet not searched |
| Random finite sets, dense end (C68) | Section 5.4; proof in Appendix C.12 | Two ranges of k are not covered: from order (log log N)^(1/4) to order (log N)^7, and 1 ≤ N − k at most of order (log N)^7. The divisibility in the Lemma (least common multiples) is credited to Nair (1982) from memory; the paper was not read, but the proof is given in full. No literature search made for the result |
| Hasse 1966 (C21, C70) and Tinhofer 1986 | Section 3.3; Related work | Cited through other papers; the originals were not read |
| Fractional isomorphism for the structure used here | Related work | Known for graphs; carrying it over to the addition triples is not checked |
| Distinguishing number and base size of a permutation group | Related work | To be checked: this literature has not been searched, and no result from it is used. It may already use "cost" of distinguishing in another, precise sense |

## Appendix A: Examples

### A.1 Table

| E | G\_E | Reason |
| --- | --- | --- |
| {3, 5} | Z/2 × Sym(P ∖ {2, 3, 5}) | Lemma 4; the swap fixes 8 = 3 + 5 |
| {1, …, N} | Sym(primes > 2N) | Lemma 4 |
| Powers of 2 | Sym(Q′), Q′ = odd primes p with ord\_p(2) odd | Lemma 5 plus lifting the exponent (Section 3.3) |
| Fibonacci numbers | Trivial | Lemma 5 plus Lengyel's valuation formula (Section 3.2) |
| Even perfect numbers (any nonempty set) | Product of Sym(C) over profile classes; contains (5 13), so ≠ 1 | Euclid–Euler, Lemmas 4 and 5 (Appendix A.5) |
| Odd primes | Trivial | Chen–Chen Theorem 1 (Section 3.2) |
| Primes; triangular numbers; primes − 1 | Trivial | Transfer from Spiro; Chung–Phong; Park |
| Squares | Trivial | Transfer: Chung (1996), Corollary: a completely multiplicative solution has f(q) = ±q for q ≡ 3 mod 4, so the only nonnegative one is the identity; also proved in Appendix C.3 (Squares up to N) |
| {1} ∪ {p\_k q\_k} (constructed) | Has a factor (Z/2)^ℕ | Lemma 5 (Appendix C.6) |
| {1} ∪ {f\_n} (constructed) | Exactly ∏\_k Sym(C\_k), e.g. (Z/2)^ℕ: infinite and profinite | Lemma 5 plus separation stages (Section 4.3; proof in Appendix C.6) |
| {1} ∪ {f\_n}, with free primes z\_n (constructed) | Exactly ∏\_k Sym(C\_k) × Sym(Λ), Λ = {z\_n} infinite, e.g. (Z/2)^ℕ × Sym(ℕ) | Lemma 5; the separation stages skip pairs with a free prime (Section 4.4; proof in Appendix C.7) |

### A.2 Diagonal symmetry

*Computation, exact for the finite sets named (claims C15, C16 and C43). Level: abstract, for H\_E.*

Pinned sets give products of symmetric groups, but other sets need not. Take E = {5, 6, 7}. φ must map 6 into E, so it fixes 3. Swapping 5 and 7 is allowed, but it swaps the sums 11 = 5 + 6 and 13 = 6 + 7, so 11 and 13 must swap too. The constrained part is {id, (5 7)(11 13)}: one diagonal swap, not a product of symmetric groups.

An exact computer search over small finite sets found more of these. E = {21, 55} gives the dihedral group of order 8 on {3, 5, 7, 11}. E = {3, 7, 19} gives S₃ acting on two triples at once, {3, 7, 19} and {5, 11, 13}, through the sums 10, 22 and 26.

Some more examples, computed exactly and checked by brute force (claim C43, computation). Classes and orbits of size 1 are omitted.

| E | H\_E | Action on E | Orbits of H\_E on P(E) | Profile classes | Product of symmetric groups |
| --- | --- | --- | --- | --- | --- |
| {9, 15, 25} | Z/2 | swaps 9 and 25, fixes 15 | {3, 5} | none | yes |
| {17, 29, 48} | D₄ | swaps 17 and 29 | {17, 29}, {5, 7, 11, 13} | {5, 13}, {7, 11} | no |
| {3, 11, 23, 71} | S₄ | S₄ | {3, 11, 23, 71}, {7, 13, 17, 37, 41, 47} | none | no |

{9, 15, 25} has three elements, yet H\_E = Sym{3, 5}. In {17, 29, 48} the kernel of the action on E is Sym{5, 13} × Sym{7, 11}, and the swap of 17 and 29 merges these two classes into one orbit. In {3, 11, 23, 71} the full S₄ on E is coupled to the six primes that the six pairwise sums carry privately.

### A.3 Chiral sets and cyclic groups

*Computation, exact for the finite sets named (claim C17). Level: abstract, for H\_E.*

Odd order does occur. Read rᵢrⱼ² as an arrow from rᵢ to rⱼ. Then E = {147, 847, 99} = {3·7², 7·11², 11·3²} is a directed triangle on 3, 7 and 11, whose only symmetries are its rotations. A swap such as 3 ↔ 7 sends 147 to 3²·7 = 63, which is not in E.

The sums are 246 = 2·3·41, 994 = 2·7·71 and 946 = 2·11·43. So the rotation 3→7→11 extends by 41→71→43. Each sum has exactly one private prime, which pins it, so the constrained part is exactly Z/3. Other triples work the same way, such as (3, 7, 19) and (3, 11, 19).

A directed 4-cycle gives Z/4 the same way. For 3→7→19→23→3, E = {147, 2527, 10051, 207}. Every pairwise sum has exactly one prime outside the cycle and 2, and the constrained part is exactly Z/4, checked by computer. A directed 5-cycle gives Z/5: for 3→67→271→367→71→3, E = {13467, 4920547, 36500719, 1850047, 639}.

The encoding also explains the earlier examples: {21, 55} = {3·7, 5·11} is two undirected edges, whose symmetry group has order 8.

Longer cycles meet an obstacle, a kernel effect. When two elements share no prime, their sum usually has several private primes, and two with equal exponents can be swapped freely. Unfiltered tests of directed 4- and 6-cycles gave Z/2 × Z/2 and S₃, not Z/4 and Z/6. The fix is a shape condition. Each sum of neighbouring arrows should be 2^e × (their shared prime) × one new prime, and each other sum 2^f × one new prime, with e and f constant around the cycle. Every 5-cycle found with this shape gave exactly Z/5. The theorem in Section 4.1 avoids the problem by taking E inside an arithmetic progression of primes.

### A.4 Explicit certificates

*Computation, exact for the finite sets named (claims C16 and C33–C36). Level: abstract, for H\_E.*

For small groups a computer finds explicit sets of primes. Each H\_E below was computed exactly and checked independently.

| Γ | E with H\_E ≅ Γ |
| --- | --- |
| Z/2 | {3, 5} |
| Z/3 | {101, 269, 953, 1021} |
| Z/4 | {73, 113, 157, 677} |
| Z/5 | {283, 619, 751, 1051, 1663} |
| Z/6 | {293, 1433, 1481, 2053, 2081} |
| S₃ | {3, 7, 19} |
| D₄ | {13, 31, 61, 103} |
| A₅ | five primes of up to 46 digits, listed below |

For Z/6, the element of order 2 fixes E: it swaps 17 and 23, the two primes that divide only 293 + 2053 = 2·3·17·23.

Random search finds D₄, Z/3, Z/4 and Z/6, but not Z/5. Suppose φ rotates five elements of E and fixes an odd prime ℓ. Then ℓ divides p + q only when q ≡ −p mod ℓ, so the pairs whose sum ℓ divides form a bipartite graph, and the rotation preserves it. Every nonempty rotation-invariant graph on five points has an odd cycle, so this graph is empty: ℓ divides no sum of two different elements. Hence every odd prime dividing those sums is moved by φ. The same argument with 4 in place of ℓ applies because φ fixes 2: 4 divides p + q only when q ≡ −p mod 4, so it divides none of the sums, and all five elements lie in one class mod 4. The Z/5 set is built to fit: listed in order p₀, …, p₄, every sum is 2 times two primes, and pᵢ + pᵢ₊₁ shares exactly one prime with pᵢ + pᵢ₊₂. That pattern survives the rotation but not the reflection.

A₅ must act on five elements of E, and the same constraint means a single prime's divisibility pattern always has an odd symmetry. Exponents break this. A prime that divides two opposite sums of a 4-cycle once, and the other two twice, has only the Klein four-group as symmetries, and all of those are even. Take one such prime from 5 to 59 for each of the 15 patterns in one A₅-orbit, and require each sum's remaining factor to be prime. That gives H\_E ≅ A₅ for

E = {290759666074276174283792341737892724288909653, 808236296552674905360578854128396602196729997, 1081149025818908335002220333587526417255928617, 1542130429328513025881786787847585599877479733, 1896826763190068095379402200483474939025867029}.

The usual solvers do not finish on this set. Since φ fixes 2, it is determined by where it sends E, and enumerating those images gives exactly 60 elements, in Python and separately in GAP.

The construction of the second proof (Appendix C.4) also gives explicit sets: {32164377478001, 136252719920129, 202848083553149} has H\_E ≅ Z/3, and sets of 22 digits give Z/4 and V₄.

### A.5 Even perfect numbers

**Theorem (even perfect numbers; via the Euclid–Euler theorem; C37).** Let E be a nonempty set of even perfect numbers. By the Euclid–Euler theorem, each element is N\_p = 2^(p−1)(2^p − 1) with 2^p − 1 prime. Then p is prime: if p = ab with 1 < a, b, then 2^a − 1 divides 2^p − 1. We show that 5 and 13 lie outside P(E). So (5 13) ∈ G\_E by Lemma 4, and G\_E ≠ 1. Nothing here concerns odd perfect numbers.

*Proof.* Let q be an odd prime and m = ord\_q(2). For p ≥ 2 the exponents p − 1 and p are nonnegative, and 2^k mod q depends only on k mod m. So N\_p mod q depends only on p mod m. Every prime p either divides m or lies in a class r mod m with gcd(r, m) = 1.

- *q = 5, m = 4.* p = 2 gives 6 ≡ 1. p ≡ 1 mod 4 gives 1 · 1 = 1. p ≡ 3 mod 4 gives 4 · 7 = 28 ≡ 3. So every N\_p mod 5 lies in R₅ = {1, 3}. The sums 2, 4 and 6 ≡ 1 are nonzero.
- *q = 13, m = 12.* p = 2 gives 6, and p = 3 gives 28 ≡ 2. The classes 1, 5, 7 and 11 mod 12 give 1 · 1 = 1, 3 · 5 ≡ 2, 12 · 10 ≡ 3 and 10 · 6 ≡ 8. So R₁₃ = {1, 2, 3, 6, 8}, and −R₁₃ = {5, 7, 10, 11, 12} does not meet it.

In both cases 0 ∉ R and R ∩ (−R) = ∅. So q divides no element of E and no sum a + b with a, b ∈ E, the case a = b included. ∎

The proof uses only that p is prime, not which primes are Mersenne exponents. It does need p prime: the composite exponent p = 4 gives 120 ≡ 0 mod 5.

E is pinned. Every φ ∈ G\_E fixes 2 (Lemma 3), so it preserves 2-adic valuations. Distinct elements of E have distinct valuations v\_2(N\_p) = p − 1. Since φ(E) = E (Lemma 1), φ fixes each element of E. So Lemma 5 applies: G\_E is the product of Sym(C) over the profile classes, and 5 and 13 lie in the class of primes that divide no element of D.

**Computation (the 52 known even perfect numbers; C38).** For the 52 known even perfect numbers, a computation over the primes 3 ≤ q ≤ 20000 finds 471 primes in P(E). Among these, the profile classes with more than one element are 25 pairs and one triple, {1511, 2711, 6691}. A class may also contain primes above 20000, so these are only the parts of the classes below 20000. Still, H\_E contains a subgroup isomorphic to (Z/2)^25 × S₃.

**Computation (residue test; C39).** A one-sided residue test gives partial information over a larger range: 632 primes q < 2·10⁶ with ord\_q(2) ≤ 20000, 5 and 13 among them, divide no element of D for any set E of even perfect numbers.

## Appendix B: Computations

Everything here concerns finite sets or truncations. The results are exact for the sets named, and they prove nothing about other sets. Some are sanity checks for proofs, but not part of them. Of the pinned sets counted below as separated by refinement, only 57 test Conjecture C50, and weakly: the pinned sets that fail S8, 32 in the fitting set and 25 in the seeded sample of claim C44 (claim C77). They have at most 5 elements, none above 193, and none was built to defeat refinement. None is held out either: C50 was read off the fitting set, and the seeded sample had been run before C50 was stated. The others satisfy S6 or S8, which proves the separation (claim C56). Claim C55 is evidence only, about infinite random sets; the exact values quoted with it are claim C75, computation. S1–S8 are the conditions of Section 3.1.

**Computation (small sets; C43, C44, C77).** A search over every 2- and 3-element subset of \[1, 60\] and of the odd primes below 100, plus a seeded sample of 4- and 5-element sets (2,920 sets that are not pinned in all), confirmed the Proposition (sets that are not pinned) in every case, and found a product of symmetric groups only for 354 sets, all with |E| ≤ 3. In every set of the search the refinement classes were the orbits. The seeded sample has 30,639 pinned sets with 4 or 5 elements. Refinement separates all of them, and S8 certifies all but 25, for example {10, 13, 34, 37} (claim C77). The examples of claim C43 are in Appendix A.2.

**Computation (fitting set; C49).** The exhaustive part of that search has 37,610 sets, of which 35,020 are pinned. S6 certifies 33,104 of the pinned sets, S7 34,561 and S8 34,988, and no set that is not pinned is certified. So 32 pinned sets fail S8, for example {2, 37, 53}. Refinement separates all 35,020. S7 and S8 were added after this sample had been tried (recorded under claim C57, not part of the computation).

**Computation (held-out set B; C53).** Set B has 4,000 distinct random subsets of \[1, 1000\], 2,000 with 4 elements and 2,000 with 5. An exhaustive search over the permutations of each E, which uses neither refinement nor S1–S8, finds that 3,975 of them are pinned. Refinement separates every one of these and none of the other 25. S6 certifies 3,936 of the pinned sets and S8 all 3,975, and no set that is not pinned is certified. So here the separation also follows from the Proposition (the conditions make refinement separate E), and the count is not a test of Conjecture C50. That the set was held out, that is, not used until the conditions were fixed, is recorded under claim C53 and is not part of the computation.

**Computation (pairs; C52).** The Proposition (when a pair is pinned) agrees with an exhaustive search for symmetries, which uses neither the Proposition nor refinement, on the 1,926 pairs of the fitting set, on 4,999 distinct random pairs from \[1, 10⁴\], and on all 1,008 pairs {2^k p²q, 2^k p r²} with p, q, r distinct odd primes below 30 and k ∈ {0, 1}. Those 1,008 are all pinned. Condition S2 fails on 1,011 of the pinned pairs outside the fitting set: on all 1,008 of that form, such as {45, 147}, and on 3 of the random pairs.

**Computation (held-out set A, random sets; C75), with evidence for Conjecture C24 (C55).** For each of the rates p\_n = 1/n², 1/n and n^(−0.75), 30 random subsets of \[1, 10⁵\] were truncated at N = 10², 10³, 10⁴ and 10⁵. Each contains 1, because p\_1 = 1. The 360 truncations are 247 different sets. For 1/n² no set changes after N = 10², so there the four values of N give one result. All 360 are pinned, and S6 certifies each. So the Proposition (the conditions make refinement separate E) applies to each, and they are not a test of Conjecture C50. H\_E = 1 for 29 of the 30 sets for 1/n², for 28, 24, 19 and 11 of the 30 truncations for 1/n, and for all 30 at every N for n^(−0.75).

For the rate 1/n, the mean share of the 25 primes below 100 that are fixed is 0.34, 0.54, 0.64 and 0.75, and the mean share in reach is 0.35, 0.55, 0.66 and 0.79. So at these N most of the small primes that are not fixed are out of reach. The others are in reach but share their profile with another prime; none is held back by pinning. H\_E = 1 asks more: every prime in reach, the large ones too, must be alone in its profile class. A larger N brings new primes into reach, so this count can fall while the share of small fixed primes rises. For n^(−0.75) every prime in reach is fixed at every N, and from N = 10⁴ on all 25 small primes are.

These values are exact for the truncations (claim C75). What they suggest about Conjecture C24 is evidence only (claim C55): pinning is not monotone in N (Section 2.5), so they settle nothing about the infinite random set. That the set was held out, that is, not used until the conditions were fixed, is recorded under claim C75 and is not part of the computation.

**When H\_E is a product of symmetric groups.** For finite E, H\_E is the product of the groups Sym(O) over its orbits O on P(E) exactly when |ρ(H\_E)| · ∏ |C|! equals ∏ |O|!, where C runs over the profile classes in P(E). This is part (2) of the Proposition (sets that are not pinned; C45), because H\_E always lies in that product.

**Conjecture (a product criterion; C47), refuted by C78.** Let E be finite and not pinned. Then H\_E is the product of the groups Sym(O) exactly when three things hold: H\_E acts on E as a Young subgroup of Sym(E); each element of E that H\_E moves has exactly one prime factor that H\_E moves; and each moved prime that divides no element of E lies in a profile class that is an orbit.

This criterion was fitted to the sets with two or three elements in the search over small sets, and it agrees with H\_E on every set of that search. In general it is false. For E = {45, 75}, H\_E = Sym({3, 5}) is a product, but both elements have two moved primes, 3 and 5, so the second condition fails (C78, computation; the swap (3 5) is in Section 3.1, after the Proposition (when a pair is pinned)).

## Appendix C: Long proofs

### C.1 When a pair is pinned

This proves the Proposition (when a pair is pinned; C51) of Section 3.1.

*Proof.* Each T(x, y) is finite, because x ≠ y forces p to divide a or b. For φ = φ\_σ we use v\_σ(p)(φ(n)) = v\_p(n), for every prime p and every n ≥ 1 (∗).

Suppose E is not pinned. Then some φ = φ\_σ ∈ G\_E moves an element of E. Since φ(E) = E (Lemma 1) and |E| = 2, φ swaps a and b. By Lemma 3, σ(2) = 2, so (∗) gives v\_2(b) = v\_2(φ(a)) = v\_2(a). Let p ∈ T(x, y). Then σ(p) is odd, and by (∗) v\_σ(p)(b) = v\_p(a) = x and v\_σ(p)(a) = v\_p(b) = y. So σ maps T(x, y) into T(y, x). The inverse φ⁻¹ also lies in G\_E and swaps a and b, so σ⁻¹ maps T(y, x) into T(x, y). Hence the two sets have the same size.

Conversely, suppose the condition holds. For each unordered pair {x, y} with x ≠ y, choose one bijection T(x, y) → T(y, x). Let σ be this bijection on T(x, y), its inverse on T(y, x), and the identity on every other prime, including 2. The sets T(x, y) are pairwise disjoint, so σ is a well-defined involution. Put φ = φ\_σ.

- *φ swaps a and b.* For every prime p, v\_σ(p)(a) = v\_p(b): if p ∈ T(x, y), then σ(p) ∈ T(y, x) and both sides are y; otherwise σ(p) = p and v\_p(a) = v\_p(b), for p = 2 by hypothesis. By (∗), v\_σ(p)(φ(b)) = v\_p(b) = v\_σ(p)(a) for every p, and σ is onto, so φ(b) = a. As φ is an involution, φ(a) = b.
- *φ fixes a + b.* By (∗) it is enough that v\_σ(p)(a + b) = v\_p(a + b) for every p. If p ∈ T(x, y), then v\_p(a + b) = min(x, y), because the two exponents differ. Since σ(p) ∈ T(y, x), v\_σ(p)(a + b) is the same number. Every other prime is fixed by σ.
- *φ is additive on E.* φ(a + b) = a + b = φ(a) + φ(b). Since φ(2) = 2, φ(a + a) = 2φ(a) = φ(a) + φ(a), and likewise for b.

So φ(E) = E and φ is additive on E. By Lemma 1, φ ∈ G\_E, and φ moves a, so E is not pinned. ∎

### C.2 Iterated conditions

This proves the Proposition (iterated conditions for pinned E; C57). The statement, and the definitions of states, data, keys, rules and runs, are in Section 3.1.

*Proof.* Fix one of the three versions and let φ = φ\_σ ∈ G\_E. We show by induction on the number of steps that in every state (M, F) of every run, σ(q) = q for all q ∈ M and φ(a) = a for all a ∈ F. This proves the Proposition: if E passes, some run ends with F = E, so φ fixes E pointwise. Throughout we use v\_σ(p)(φ(n)) = v\_p(n), for every prime p and every n ≥ 1.

*Start.* By Lemma 3, which needs E to be nonempty, σ(2) = 2. Also φ(1) = 1 and φ(2^k) = 2^k, so φ fixes F₀ pointwise.

*What the induction hypothesis gives.* Assume the statement for the state (M, F).

- (a) *φ permutes what is unmarked.* σ is a permutation of P that fixes M pointwise, so it permutes the unmarked primes. By Lemma 1, φ(E) = E, and φ is injective, so φ is a bijection of E. It fixes F pointwise, so it maps E ∖ F onto itself.
- (b) *φ preserves deg and membership in E.* By Lemma 1, φ(E) = E and φ is additive on E, so φ(E + E) = E + E and φ(D) = D. A prime p divides d ∈ D exactly when σ(p) divides φ(d). So φ maps the elements of D divisible by p bijectively onto those divisible by σ(p), and deg(σ(p)) = deg(p). For every n ≥ 1, n ∈ E exactly when φ(n) ∈ E, since φ is a bijection of ℕ⁺ with φ(E) = E.
- (c) *φ preserves the data.* For every n ≥ 1, h\_M(φ(n)) = h\_M(n), g\_M(φ(n)) = g\_M(n) and ε\_M(φ(n)) = ε\_M(n). For q ∈ M, σ(q) = q, so v\_q(φ(n)) = v\_q(n). By (a), σ maps the unmarked primes dividing n bijectively onto the unmarked primes dividing φ(n), and it keeps exponents. By (b) it keeps deg too, so the multisets agree. Membership in E is (b). Here n need not be fixed by φ, and it need not lie in E or D.

*Rule R1, version S6.* Let a ∈ E be unmarked. By (a), φ(a) is an unmarked element of E, so it has a key. By (c), h\_M(φ(a)) = h\_M(a) and g\_M(φ(a)) = g\_M(a). For b ∈ F, φ(b) = b, so φ(a) + b = φ(a) + φ(b) = φ(a + b), and by (c) h\_M(φ(a) + b) = h\_M(a + b). So φ(a) has the same key as a. If no other unmarked element of E has this key, then φ(a) = a.

*Rule R1, versions S7 and S8.* The first three entries of the key agree as before; for S8, use ε\_M in place of h\_M in the second entry. For the last entry, let b be any element of E. It need not be marked, so φ(b) may differ from b. Still φ(a) + φ(b) = φ(a + b), so by (c) the sum φ(a) + φ(b) has the same data as a + b, both for h\_M and for ε\_M. As b runs over E, so does c = φ(b), by (a). So the multiset of the data of φ(a) + c over all c ∈ E equals the multiset of the data of a + b over all b ∈ E. The term b = a corresponds to c = φ(a): 2φ(a) = φ(2a) has the same data as 2a. So φ(a) has the same key as a, and again φ(a) = a if no other unmarked element has this key. Only the multiset is preserved, not the function that sends b to the data of a + b. This is why the last entry is a multiset.

*Rule R2.* Let d ∈ F, or d = a + b with a, b ∈ F. Then φ(d) = d, in the second case because φ(a + b) = φ(a) + φ(b) = a + b. By (a), σ permutes the unmarked primes dividing d, and v\_σ(p)(d) = v\_σ(p)(φ(d)) = v\_p(d). If no other unmarked prime dividing d has the exponent of p, then σ(p) = p.

*Rule R3.* If a = b + c with b, c ∈ F, then φ(a) = φ(b) + φ(c) = b + c = a. If a ∈ E and a + b = c with b, c ∈ F, then c = φ(c) = φ(a) + φ(b) = φ(a) + b, so φ(a) = c − b = a.

*Several marks in one step.* A step may mark several things at once. Each argument above uses only the induction hypothesis for the state (M, F) before the step, never that something else marked in the same step is fixed. So everything marked in the step is fixed, and the statement holds for the next state. ∎

### C.3 Natural families

The table of results is in Section 3.2.

**Theorem (Fibonacci numbers; via Lengyel 1995; C11).** For the set E of Fibonacci numbers, G\_E is trivial.

*Proof.* φ(1) = 1, and F\_(n+1) = F\_n + F\_(n−1) gives φ(F\_n) = F\_n by induction. Every prime divides some Fibonacci number (2 ∣ F\_3, 5 ∣ F\_5, and p ∣ F\_(p − (5/p)) otherwise), so no prime is free. Primes in one class share a rank of apparition z.

For p ≠ 2, 5, Lengyel's theorem (§3, p. 236) gives v\_p(F\_n) = v\_p(n) + v\_p(F\_z) whenever z ∣ n. Taking n = z forces v\_p(z) = 0, so v\_p(F\_(zk)) = v\_p(F\_z) + v\_p(k), and k = p separates p from any other prime of rank z. The primes 2 and 5 are alone in their rank classes, since F\_3 = 2 and F\_5 = 5. Hence G\_E is trivial. ∎

Park's counterexample to additive uniqueness uses F\_31 = 557 · 2417, two primes of rank 31. Complete multiplicativity rules that out: v\_557(F\_(31·557)) = 2 but v\_2417(F\_(31·557)) = 1.

**Theorem (Lucas numbers; via Lengyel 1995; C30).** Let E = {L\_n : n ≥ 0} = {2, 1, 3, 4, 7, 11, …}. Then G\_E is trivial.

*Proof.* φ(1) = 1, φ(2) = 2 by Lemma 3, and L\_(n+1) = L\_n + L\_(n−1) gives φ(L\_n) = L\_n by induction, so E is pinned. The identity L\_(n+1) + L\_(n−1) = 5F\_n puts 5F\_n in D for every n ≥ 1. Every prime divides some Fibonacci number, so no prime is free. The prime 5 is alone in its class, since 5 = L\_0 + L\_2 ∈ D. For p ≠ 5, v\_p(5F\_n) = v\_p(F\_n), so primes in one class share a rank of apparition, and the Fibonacci argument separates them, applied to the elements 5F\_(zk) of D. The prime 2 is alone in its rank class, since F\_3 = 2. Hence G\_E is trivial. ∎

**Theorem (odd primes; via Chen–Chen 2010; C12).** For the set E of odd primes, G\_E is trivial.

*Proof.* By Lemma 1, G\_E ⊆ S\_E. Each φ ∈ S\_E is multiplicative, has φ(3) = σ(3) ≠ 0, and satisfies φ(p) + φ(q) = φ(p + q) for all odd primes p, q. Chen–Chen's Theorem 1 covers exactly the multiplicative f that do not vanish at some odd prime, so φ ∈ {g₁, g₂}, where g₁(n) = n and g₂(n) is 1 for odd n and 2 for even n. Since g₂(1) = g₂(3) = 1, g₂ is not injective, so φ = g₁ = id. ∎

The hypothesis matters: f(1) = 1, f(n) = 0 for n > 1 also solves the equation.

**Theorem (primes up to N; C29).** Let E be the set of primes up to N. Every prime dividing an element of D is fixed by every φ ∈ G\_E; for N ≥ 5, by every φ ∈ S\_E.

*Proof.* Write φ(p) = σ(p). By Lemma 3, σ(2) = 2 when N ≥ 2.

Suppose N ≥ 5. Since 5 = 2 + 3 and 7 = 2 + 5 with 2, 3, 5 ∈ E, φ(5) = σ(3) + 2 and φ(7) = σ(5) + 2 = σ(3) + 4. So σ(3), σ(3) + 2 and σ(3) + 4 are all prime. One of them is divisible by 3, hence equal to 3, and since σ(3) ≥ 2 this forces σ(3) = 3.

Now let 5 ≤ p ≤ N be prime, and assume σ fixes every smaller prime. Write p + 3 = 2^a·m with m odd. Then m ≤ (p + 3)/2 < p, so every prime factor of p + 3 is fixed, and φ(p + 3) = p + 3. Additivity on (p, 3) gives φ(p + 3) = σ(p) + 3, so σ(p) = p.

Let q > N be a prime dividing a + b, with a, b ∈ E. If a + b is even, q divides (a + b)/2 ≤ N, which is impossible. So one summand is 2, and q divides p′ + 2 ≤ N + 2 < 2q. Hence q = p′ + 2, and σ(q) = σ(p′) + 2 = q.

For N < 2, D is empty. For N = 2, D = {2, 4} and only 2 is in reach. For N = 3 or 4 and φ ∈ G\_E, E = {2, 3}; φ(E) = E and σ fixes 2, so it fixes 3. The only other prime in reach is 5 = 2 + 3, and σ(5) = σ(2) + σ(3) = 5. ∎

The bound N ≥ 5 is needed for S\_E. For E = {2, 3}, σ(3) = 5, σ(5) = 7 is additive on every pair.

**Theorem (squares up to N; C31).** Let E = {1², 2², …, K²} with K ≥ 1. Every prime dividing an element of D is fixed by every φ ∈ S\_E, hence by every φ ∈ G\_E.

*Proof.* First, φ fixes every prime p ≤ K, by induction on p. Lemma 3 gives φ(2) = 2. Let p be odd, and assume φ fixes every smaller prime, hence every n < p. Put x = (p + 1)/2 and y = (p − 1)/2, so 1 ≤ y < x < p and p² + 1 = 2(x² + y²). Additivity on (x², y²) gives φ(x² + y²) = x² + y², so φ(p² + 1) = p² + 1. Additivity on (p², 1) gives φ(p² + 1) = φ(p)² + 1. So φ(p) = p.

Hence φ fixes every n ≤ K, and by additivity every element of D.

Now let q > K be a prime dividing an element of D. It divides no element of E, so q ∣ a² + b² with a, b ≤ K, and q ∤ ab. So −1 is a square mod q. Since q > K ≥ 1, either q = 2, which φ fixes, or q ≡ 1 mod 4. In the second case, q = x² + y² with x, y ≥ 1 by Fermat's two-square theorem. If q = a² + b², then q ∈ D. Otherwise q ≤ (a² + b²)/2 ≤ K², so x, y < √q ≤ K, and again q ∈ D. Either way φ(q) = q. ∎

**Corollary (squares; C31).** For the set F of all squares, G\_F is trivial.

*Proof.* For every K, G\_F ⊆ S\_E (Section 2.4), so G\_F fixes every prime p ≤ K. So G\_F is trivial. ∎ This does not use Chung's theorem.

### C.4 Every finite group as H\_E: second proof

This proves the Theorem (every finite group occurs, second proof; C36) of Section 4.1.

For |Γ| = 1 or 2 take E = {3} or {3, 5} (Appendix A.4); let Γ have order n ≥ 3. Fix a bijection i from Γ ∖ {1} to {1, …, n − 1}, and distinct primes ℓ\_g ≥ 5, one for each g ∈ Γ. For u ≠ v put D\_uv = ℓ\_u^i(u⁻¹v) · ℓ\_v^i(v⁻¹u). Suppose there are primes p\_g and c\_uv with

p\_u + p\_v = 2 · D\_uv · c\_uv for all u ≠ v,

all distinct from each other, from 2 and from the ℓ\_g. So ℓ\_g divides exactly the sums involving p\_g, and its exponent in p\_g + p\_h records g⁻¹h. Then E = {p\_g : g ∈ Γ} has H\_E ≅ Γ.

Let φ ∈ H\_E. By Lemma 1, φ(p\_g) = p\_π(g) for a permutation π of Γ, and by Lemma 3 φ fixes 2. Since φ maps D onto itself and preserves exponents, it preserves the number of elements of D that a prime divides. Outside 2 and E, each ℓ\_g divides n − 1 ≥ 2 elements and each c\_uv divides one, so φ permutes the ℓ\_g. The ℓ's dividing p\_u + p\_v are ℓ\_u and ℓ\_v, so φ(ℓ\_u) is ℓ\_π(u) or ℓ\_π(v); since n ≥ 3, two choices of v give φ(ℓ\_u) = ℓ\_π(u). Comparing the exponent of ℓ\_π(u) in φ(p\_u + p\_v) = p\_π(u) + p\_π(v) gives i(u⁻¹v) = i(π(u)⁻¹π(v)). So u⁻¹v = π(u)⁻¹π(v) for all u ≠ v, and taking u = 1 gives π(v) = hv with h = π(1). This h determines φ, since φ(c\_uv) must be c\_(hu,hv), and composition multiplies the h's. So φ ↦ h is an injective homomorphism. Conversely, for each h ∈ Γ, consider the permutation p\_g ↦ p\_hg, ℓ\_g ↦ ℓ\_hg, c\_uv ↦ c\_(hu,hv), fixing every other prime. It maps p\_u + p\_v to p\_hu + p\_hv, because (hu)⁻¹(hv) = u⁻¹v, so it lies in H\_E by Lemma 1.

The primes exist. The equations form a homogeneous linear system in N = n + n(n − 1)/2 prime unknowns. Balog (1992, Theorem) shows that such a system has ≫ X^n/(log X)^N solutions in primes up to X, provided three conditions hold:

- **Admissible matrix.** In the column and row order of Balog's Corollary 3 (the case D\_uv = 1: primes whose pairwise averages are prime), the matrix already has his block form. Each diagonal block \[1 | −2·diag(D\_uv)\] has all maximal minors nonzero, and each off-diagonal block is square with determinant ± a product of the −2D\_uv.
- **Solvable in positive reals:** take p\_g = 1, c\_uv = 1/D\_uv.
- **Solvable modulo every prime power q^a, with every unknown prime to q.** If q is not an ℓ, take every p\_g ≡ 1. If q = ℓ\_g₀, take p\_g₀ ≡ 1 and p\_v ≡ −1 + q^i(g₀⁻¹v). Then p\_g₀ + p\_v has exactly the q-valuation of D\_g₀v, every other sum is ≡ −2, and in each case c\_uv can be solved for as a unit.

Solutions in which two unknowns coincide, or one equals 2 or some ℓ\_g, satisfy an extra nonzero linear equation in the p\_g. There are O(X^(n−1)) of them, so suitable primes exist. Balog's proof uses the circle method and an average form of the prime k-tuples conjecture; Green and Tao do not enter.

### C.5 Every finite group as G\_E

This proves the Theorem (every finite group is a whole G\_E; C32).

The three results used as black boxes, and the idea, are in Section 4.2.

*Step 1: a pattern that survives every congruence.* Let k be as in Maynard's theorem (necessarily k ≥ m), and let T = {2·k!·4^j : 1 ≤ j ≤ k}. The sums t + t′ with t ≤ t′ in T are distinct, so no t ∈ T is the midpoint of two other elements of T.

A *state* is a pair (u, W) with W ≥ 1, u ≥ 0 and gcd(u + t, W) = 1 for all t ∈ T. It *extends* (u₀, W₀) if W₀ ∣ W and u ≡ u₀ mod W₀. An m-subset I of T is *dead* at (u, W) if only finitely many g ≡ u mod W have g + t prime for all t ∈ I, and *alive* otherwise. A dead set stays dead at every extension. There are finitely many m-subsets, so some state (u, W) has the most dead ones. Fix it. Every extension of it has the same dead sets.

Some m-subset I is alive at (u, W). The forms Wn + u + t, for t ∈ T, are admissible: at p ∣ W none vanishes, and at p ∤ W they have at most k roots mod p, and only one if p ≤ k, since then p ∣ t. Maynard gives infinitely many n with at least m of them prime, and some m-subset recurs. So:

(∗) For every extension (u′, W′) of (u, W), there are infinitely many g ≡ u′ mod W′ with g + t prime for all t ∈ I.

Write I = {t\_1, …, t\_m}.

*Step 2: the primes e\_i.* Choose B such that W ∣ B, every prime p ≤ 4k² + max T divides B, and the valuations v\_p(B), for p ∣ B, are distinct and at least 2. Let X₀ consist of the (t\_i + t\_j)/2 for i ≤ j, all positive integers. Apply Green and Tao to the forms z and a + Bxz (x ∈ X₀) in the variables (a, z), on the cone 0 < a < z. No two are affinely dependent. There is no local obstruction: for p ∣ B take a = z = 1; for p ∤ B take z = 1 and let a avoid |X₀| ≤ m² < p residues. So there are solutions with z > B. Fix one, and put

- d = Bz, so the primes dividing d have distinct valuations in d;
- q\_x = a + dx for integers x ≥ 0, prime when x ∈ X₀;
- e\_i = q\_(t\_i), and q\_ij = q\_((t\_i + t\_j)/2) for i < j.

The e\_i and q\_ij are distinct primes. They exceed z, so they do not divide d. Also e\_i + e\_j = 2q\_ij.

*Dictionary.* For g large put f = dg − a. Then f + q\_t = d(g + t) for t ∈ T. Let p ∤ d be prime, so p > 4k² + max T and p ∤ W. Call a residue c mod p *allowed* if c ≢ −q\_t for all t ∈ T. Prescribing f mod a power of p, with an allowed residue mod p, amounts to prescribing g there with g + t ≢ 0 mod p for all t ∈ T. So finitely many such prescriptions, together with g ≡ u mod W, form an extension of (u, W), and (∗) applies. At most k residues mod p are not allowed. The residue 0 is allowed if p divides no q\_t with t ∈ T. It is also allowed at p = q\_ij: q\_t − q\_ij = d(t − (t\_i + t\_j)/2) is not divisible by p, since p ∤ d and 0 < |t − (t\_i + t\_j)/2| < p.

*Step 3: the elements f\_n.* Choose f\_n = d·g\_n − a inductively by (∗), with r\_(n,i) = g\_n + t\_i prime. The *marked* primes are the e\_i, the q\_ij and the r\_(n,i). List all ordered pairs of distinct primes as (p\_j, p′\_j), j ≥ 1. At stage n impose the following, at primes not dividing d.

- (a) *Tag.* For a new prime s\_n, unmarked so far, different from every other prime used at this stage, and dividing no q\_t with t ∈ T: s\_n^(b\_n) ∣ f\_n, where b\_1 = 2, and 2^(b\_n) > f\_(n−1) for n ≥ 2.
- (b) *Old marked primes.* For each p among the e\_i and q\_ij, fix once an allowed c\_p ≢ 0, and impose f\_n ≡ c\_p mod p. For each p = r\_(l,i) with l < n, fix once an allowed c\_p that is not 0, e\_i, −f\_1, …, −f\_(l−1) mod p, and impose f\_n ≡ c\_p mod p.
- (c) *Edges.* One exception to (b): for n = 1 and each edge ij of X, q\_ij divides f\_1 exactly once.
- (d) *Separation.* For n = 2j or 2j + 1, let (p, p′) = (p\_j, p′\_j). If neither divides d or is marked before stage 2j, impose f\_(2j) ≡ c and f\_(2j+1) ≡ −c mod p, with c and −c allowed, and f\_(2j) ≡ f\_(2j+1) ≡ c′ mod p′, with c′ ≢ 0 allowed.
- (e) *Size.* g\_n is so large that each r\_(n,i) exceeds 2f\_1, …, 2f\_(n−1), d, every 2e\_j, k + n + 2, every prime named in (a)–(d) at stages up to n, and every r\_(l,j) with l < n. Also f\_n > f\_(n−1), and f\_n exceeds every e\_j.

The choices in (b) and (d) exist: p > 4k² leaves enough residues, and for p = r\_(l,i) the bound k + l + 2 in (e) does. Let E = {e\_i} ∪ {f\_n}. Then D consists of the e\_i, 2e\_i, 2q\_ij, f\_n, 2f\_n, d·r\_(n,i), and f\_l + f\_n for l < n.

*Claim.* No marked prime divides any f\_n or f\_l + f\_n with l ≤ n, except that q\_ij divides f\_1 and 2f\_1 exactly once for each edge ij.

*Proof of the claim.* Marked primes are odd, since 2 ∣ d and they do not divide d. Let p be an e\_i or q\_ij. Each f\_n is ≡ c\_p mod p, apart from f\_1 at edges, which is ≡ 0. So f\_l + f\_n is ≡ 2c\_p or c\_p, except for 2f\_1 at edges. Now let p = r\_(l,i). For n > l, f\_n ≡ c\_p. For n < l, 0 < f\_n < p. And f\_l = d·r\_(l,i) − e\_i ≡ −e\_i. All are nonzero mod p. For sums of two:

- both indices > l: 2c\_p ≢ 0;
- both < l: the sum is at most 2f\_(l−1) < p, by (e);
- one > l and one n < l: c\_p + f\_n ≢ 0, by the choice of c\_p;
- one > l and one = l: c\_p − e\_i ≢ 0;
- one n < l and one = l: f\_n − e\_i is nonzero, since f\_n > e\_i, and smaller than p;
- both = l: −2e\_i ≢ 0, since 0 < 2e\_i < p.

*Step 4: Aut(X) acts.* For π ∈ Aut(X), let φ come from the prime permutation sending e\_i to e\_π(i), q\_ij to q\_π(i)π(j) and r\_(n,i) to r\_(n,π(i)), and fixing every other prime. By the claim, and since π preserves edges, φ fixes every f\_n and every f\_l + f\_n. It also fixes 2 and d. So it maps E onto E, and it is additive on E: φ(e\_i + e\_j) = 2q\_π(i)π(j) = e\_π(i) + e\_π(j), and likewise for i = j; φ(f\_n + e\_i) = d·r\_(n,π(i)) = f\_n + e\_π(i); and φ(f\_l + f\_n) = f\_l + f\_n. So Aut(X) embeds in G\_E.

*Step 5: nothing else acts.* Let φ ∈ G\_E, with prime permutation σ.

- *φ fixes each f\_n.* φ maps primes to primes and composites to composites. The f\_n are composite by (a), so φ permutes the f\_n, and it permutes the e\_i, say φ(e\_i) = e\_π(i). φ preserves the largest exponent in a factorization. That exponent is at least b\_n for f\_n, and at most log₂ f\_(n−1) < b\_n for f\_(n−1). So it increases strictly with n, and φ(f\_n) = f\_n.
- *φ fixes d and its prime factors, and acts on the r\_(n,i) by π.* Applying φ to f\_n + e\_i gives φ(d)·σ(r\_(n,i)) = f\_n + e\_π(i) = d·r\_(n,π(i)). For n large, r\_(n,π(i)) does not divide φ(d), so σ(r\_(n,i)) = r\_(n,π(i)) and φ(d) = d. Then σ(r\_(n,i)) = r\_(n,π(i)) for all n. The primes dividing d have distinct valuations in d, so σ fixes each.
- *π ∈ Aut(X).* φ fixes 2 by Lemma 3, so e\_i + e\_j = 2q\_ij gives σ(q\_ij) = q\_π(i)π(j). By the claim, q\_ij ∣ f\_1 exactly when ij is an edge, and φ(f\_1) = f\_1.
- *π determines φ.* Composing with the inverse of the automorphism from Step 4, assume π = id. Then σ fixes every marked prime and every prime dividing d. Let p be any other prime, and suppose p′ = σ(p) ≠ p. Then p′ is also unmarked and does not divide d. Say (p, p′) = (p\_j, p′\_j). By (d), p divides f\_(2j) + f\_(2j+1), while f\_(2j) + f\_(2j+1) ≡ 2c′ ≢ 0 mod p′. But φ fixes f\_(2j) + f\_(2j+1), so p and p′ have the same valuation there, a contradiction.

So G\_E ≅ Aut(X) ≅ Γ. ∎

### C.6 Products of symmetric groups

We begin with a simpler construction, which gives less than the Theorem (G\_E can be infinite and profinite; C40) of Section 4.3.

**Theorem (a profinite factor; C14).** *Level: abstract, for a direct factor of G\_E.* There is an infinite set E for which (Z/2)^ℕ is a direct factor of G\_E.

*Proof.* Choose distinct odd primes p\_n, q\_n inductively, by Dirichlet's theorem and the Chinese remainder theorem:

- p\_n ≡ q\_n ≡ 1 mod every earlier p\_k and q\_k;
- p\_n and q\_n divide no element of D for the earlier terms, and no earlier m\_k + 1;
- p\_n ≡ 1 and q\_n ≡ 2^n − 1 mod 2^(n+1), so m\_n = p\_n q\_n has v\_2(m\_n + 1) = n.

Let E = {1} ∪ {m\_n}. Take φ ∈ G\_E. By Lemma 1, φ maps E onto E, and φ(1) = 1, so φ(m\_n) = m\_j for some j. Since φ fixes 2, it preserves v\_2, so j = v\_2(m\_j + 1) = v\_2(φ(m\_n + 1)) = v\_2(m\_n + 1) = n. So E is pinned. The case check below shows that p\_k and q\_k divide only m\_k and 2m\_k in D, each once.

**Construction details.** Indices start at n = 1. For n = 1 both congruences read ≡ 1 mod 4, so choose p₁ ≠ q₁ explicitly. Each step is possible: the modulus 2^(n+1) ∏\_(k\<n) p\_k q\_k is coprime to the residues (1 or 2^n − 1 mod 2^(n+1), and 1 mod each earlier prime), so Dirichlet gives infinitely many primes in that class. We can therefore avoid the finitely many prime divisors of D′\_n = D({1, m₁, …, m\_(n−1)}), the earlier primes, and each other. Primes stay distinct across steps, since p\_n ≡ q\_n ≡ 1 mod p\_k, q\_k for k < n.

**Case check.** D = {1, 2} ∪ {m\_n} ∪ {2m\_n} ∪ {m\_n + 1} ∪ {m\_i + m\_j : i < j}. Fix k and let r ∈ {p\_k, q\_k}. Below, condition (a) is the first bullet of the construction (≡ 1 mod every earlier prime) and condition (b) the second (r divides no element of D′\_k).

1. *1 and 2:* r is odd.
2. *m\_n and 2m\_n, n ≠ k:* for n < k, r ∤ m\_n by (b). For n > k, m\_n ≡ 1 mod r by (a).
3. *m\_k and 2m\_k:* v\_r = 1, since p\_k ≠ q\_k and r is odd.
4. *m\_n + 1:*
   - n < k: m\_n + 1 ∈ D′\_k, so r does not divide it by (b).
   - n = k: m\_k + 1 ≡ 1 mod r.
   - n > k: m\_n + 1 ≡ 2 mod r, and r is odd.
5. *m\_i + m\_j, i < j:*
   - i < j < k: the sum lies in D′\_k, so r does not divide it by (b).
   - j = k: the sum ≡ m\_i mod r, and r ∤ m\_i by case 2.
   - i < k < j: the sum ≡ m\_i + 1 mod r, and r ∤ m\_i + 1 by (b), since m\_i + 1 ∈ D′\_k.
   - i = k < j: the sum ≡ 1 mod r.
   - k < i: the sum ≡ 2 mod r.

So p\_k and q\_k have the same profile: valuation 1 at m\_k and 2m\_k, and 0 elsewhere. Any prime with that profile divides m\_k = p\_k q\_k, so {p\_k, q\_k} is exactly one profile class. E is pinned, so Lemma 5 gives the direct factor ∏\_k Sym{p\_k, q\_k} ≅ (Z/2)^ℕ. ∎

The other classes are not controlled. In a computed four-term truncation, extra non-singleton classes appear among the primes of the sums. Separation stages, as in step (d) of the whole-group theorem (Appendix C.5, Step 3), control them all.

**Proof of the Theorem (G\_E can be infinite and profinite).** The statement is in Section 4.3.

The proof uses only the Chinese remainder theorem and the infinitude of primes. Here G\_E fixes E pointwise, so the f\_n below need not be prime; their extra prime factors are separated later.

*Construction.* Fix an enumeration {r\_j, r′\_j}, j ≥ 1, of the unordered pairs of distinct odd primes. Write D\_(<n) = D({1, f\_1, …, f\_(n−1)}) and Δ\_(<n) = C\_1 ∪ … ∪ C\_(n−1), the primes *designated* so far. At stage n ≥ 1:

1. Choose a set C\_n of c\_n odd primes, none dividing an element of D\_(<n), none in Δ\_(<n), and none in a pair {r\_j, r′\_j} with j ≤ n.
2. Choose an integer f\_n > 1 with
    - (A) f\_n ≡ 2^n − 1 mod 2^(n+1);
    - (B) f\_n ≡ ∏C\_n mod (∏C\_n)²;
    - (C) f\_n ≡ 1 mod p for every p ∈ Δ\_(<n);
    - (S) if n ∈ {2j, 2j + 1} with j ≥ 1, a condition for the pair {r, r′} = {r\_j, r′\_j}, set by which of r, r′ lie in Δ\_(<2j). If both, none. If exactly one lies in Δ\_(<2j), f\_(2j) ≡ 1 and f\_(2j+1) ≡ −1 modulo the other. If neither, the same modulo r\_j, and f\_(2j) ≡ f\_(2j+1) ≡ 1 modulo r′\_j.

The moduli are pairwise coprime. 2^(n+1) is the only even one, and C\_n and Δ\_(<n) are disjoint by step 1. A prime constrained in (S) lies in pair j ≤ n, so it is not in C\_n (step 1). By the case split it is not in Δ\_(<2j), and it is not in C\_(2j) or C\_(2j+1), which avoid pairs with index ≤ 2j. So the Chinese remainder theorem gives a residue class, and it contains infinitely many f\_n > 1. Let E = {1} ∪ {f\_n}.

Two facts are used below. (F1) A prime of pair j that is not in Δ\_(<2j) is never designated, since C\_n avoids pair j for n ≥ 2j. (F2) By (A), the f\_n are odd and distinct, and none is 1, so D = {1, 2} ∪ {f\_n, 2f\_n, f\_n + 1 : n ≥ 1} ∪ {f\_l + f\_n : l < n}.

*E is pinned.* Let φ ∈ G\_E. Then φ(1) = 1 and φ(E) = E (Lemma 1). φ is injective, so φ(f\_n) = f\_j for some j. φ fixes 2 (Lemma 3), so it preserves v\_2, and φ(f\_n + 1) = f\_j + 1. So j = v\_2(f\_j + 1) = v\_2(f\_n + 1) = n. By Lemma 5, G\_E is the product of Sym(K) over the profile classes K.

*Each C\_k lies in one class.* Let p ∈ C\_k. By step 1, p divides no element of D\_(<k), which contains 1 and 2. The rest of D, mod p:

- f\_k and 2f\_k: valuation 1, by (B).
- f\_n and 2f\_n, n > k: f\_n ≡ 1, by (C).
- f\_n + 1: ≡ 1 for n = k, and ≡ 2 for n > k.
- f\_l + f\_n, l < n, n ≥ k: if n = k, ≡ f\_l, and f\_l ∈ D\_(<k). If l < k < n, ≡ f\_l + 1 ∈ D\_(<k). If l = k, ≡ 1. If l > k, ≡ 2.

So every prime of C\_k has valuation 1 at f\_k and 2f\_k, and 0 elsewhere.

*Every other pair of primes is separated.*

- 2 and an odd prime: 2 ∈ D.
- p ∈ C\_k and p′ ∈ C\_l with k ≠ l: p divides f\_k, and p′ does not.
- Any other pair of odd primes is {r\_j, r′\_j} for some j. By step 1 and (F1), a prime of the pair is designated exactly when it lies in Δ\_(<2j). At most one of the two is designated, since both would be one of the cases above. Let s = f\_(2j) + f\_(2j+1) ∈ D. If exactly one is designated, the other divides s by (S), while the designated one does not, by the case list above. If neither is, r\_j ∣ s by (S), while s ≡ 2 mod r′\_j.

So the profile classes are {2}, the sets C\_k, and singletons, and Lemma 5 gives G\_E = ∏\_k Sym(C\_k). The C\_k are finite and disjoint, so Sym(P) induces the product topology on this subgroup. So G\_E ≅ ∏\_k S\_(c\_k) is compact and totally disconnected, hence profinite. It is infinite when infinitely many c\_k ≥ 2. ∎

The construction realizes a specific closed subgroup of Sym(P), with the classes C\_k chosen fresh at each stage. A computed check of the case analysis on truncations of up to 41 terms passes. It tests the case list, not the infinite statement.

**Proof of the Proposition (covering does not force triviality; C42).** The statement is in Section 4.3.

*Proof.* E is pinned and G\_E = ∏\_k Sym(C\_k) by the Theorem. Call a prime designated if it lies in some C\_k. Let p be a prime.

- p = 2: 2 = 1 + 1 ∈ D, since 1 ∈ E.
- p ∈ C\_k: by (B), v\_p(f\_k) = 1, so p divides f\_k ∈ D.
- p odd and undesignated: pick a designated prime q, say q ∈ C\_k; one exists since c\_1 ≥ 1. Then {p, q} is pair j for some j. Step 1 at stage k excludes the pairs with index ≤ k, so j ≥ k + 1, hence k < 2j and q ∈ Δ\_(<2j). As p is undesignated, p ∉ Δ\_(<2j). So the exactly-one case of (S) applies, with p the other prime: f\_(2j) ≡ 1 and f\_(2j+1) ≡ −1 mod p, and p ∣ f\_(2j) + f\_(2j+1) ∈ D.

So E is pinned and covering, with G\_E = ∏\_k Sym(C\_k), which is nontrivial because some c\_k ≥ 2. ∎

### C.7 Products of symmetric groups with free primes

This proves the Theorem (profinite times Sym(ℕ); C69) of Section 4.4.

The proof changes the construction and the proof of the Theorem (G\_E can be infinite and profinite), called the *first construction* and the *first proof* from here on. After each f\_n it chooses one more prime z\_n, which divides no element of D so far, and every later f\_m is ≡ 1 mod z\_n. This keeps z\_n out of D for good. Like the first proof, it uses only the Chinese remainder theorem and the infinitude of primes. The sets C\_k and Λ are chosen by the construction; whether prescribed classes occur is open (Section 6.4).

*Construction.* As in the first construction, fix an enumeration {r\_j, r′\_j}, j ≥ 1, of the unordered pairs of distinct odd primes, and call {r\_j, r′\_j} pair j. Also as there, D\_(<n) = D({1, f\_1, …, f\_(n−1)}) and Δ\_(<n) = C\_1 ∪ … ∪ C\_(n−1). Write Λ\_(<n) = {z\_1, …, z\_(n−1)}. Conditions (A), (B) and (C) are those of the first construction; (L) is new, and step 1, (S) and step 3 are changed or new. From here on, a step or condition is meant as stated below, unless the first construction is named. At stage n ≥ 1:

1. Choose a set C\_n of c\_n odd primes, none dividing an element of D\_(<n), none in Δ\_(<n), none in a pair j with j ≤ n, and none in Λ\_(<n).
2. Choose an integer f\_n > 1 with
    - (A) f\_n ≡ 2^n − 1 mod 2^(n+1);
    - (B) f\_n ≡ ∏C\_n mod (∏C\_n)²;
    - (C) f\_n ≡ 1 mod p for every p ∈ Δ\_(<n);
    - (L) f\_n ≡ 1 mod z for every z ∈ Λ\_(<n);
    - (S) if n ∈ {2j, 2j + 1} with j ≥ 1, a condition for pair j. If the pair contains a prime of Λ\_(<2j), none. Otherwise it is the condition of the first construction, set by which of the two primes lie in Δ\_(<2j). If both, none. If exactly one, f\_(2j) ≡ 1 and f\_(2j+1) ≡ −1 modulo the other. If neither, the same modulo r\_j, and f\_(2j) ≡ f\_(2j+1) ≡ 1 modulo r′\_j.
3. Choose an odd prime z\_n that divides no element of D\_(<n+1), is not in Δ\_(<n+1), is not in Λ\_(<n), and is in no pair j with j ≤ n.

Let E = {1} ∪ {f\_n : n ≥ 1} and Λ = {z\_n : n ≥ 1}. As before, a prime is *designated* if it lies in some C\_k. Call it *free* if it lies in Λ. The proof shows that Λ = P ∖ P(E), so these are the free primes of Lemma 4.

*Steps 1 and 3 are possible.* Each excludes only finitely many primes.

*The pair condition in step 3 is needed.* A prime can divide no element of D\_(<n+1) and still be a bad choice for z\_n. Suppose that pair 1 is {101, 3}, with r\_1 = 101, and that C\_1 = {5, 7}, f\_1 = 2485 and z\_1 is not in pair 1. Here f\_1 ≡ 1 mod 4 and f\_1 ≡ 35 mod 35², as (A) and (B) ask. Neither prime of pair 1 is in Δ\_(<2) or Λ\_(<2), so (S) gives f\_2 ≡ 1 mod 101. Modulo 101, the elements 1, 2, f\_1, 2f\_1, f\_1 + 1, f\_2, 2f\_2, f\_2 + 1, f\_1 + f\_2 of D\_(<3) are 1, 2, 61, 21, 62, 1, 2, 2, 62. So 101 divides none of them, it is not in C\_1, it is not in C\_2 by step 1, and it is not z\_1. Only the pair condition excludes it. With z\_2 = 101, stage 3 would need f\_3 ≡ 1 mod 101 by (L) and f\_3 ≡ −1 mod 101 by (S).

*Step 2 is possible.* The moduli are pairwise coprime:

- 2^(n+1) is the only even one.
- C\_n is disjoint from Δ\_(<n) and from Λ\_(<n), by step 1.
- Δ\_(<n) and Λ\_(<n) are disjoint. Take z\_i and C\_k with i, k < n. If k ≤ i, then z\_i ∉ C\_k by step 3 at stage i. If k > i, then z\_i ∉ C\_k by step 1 at stage k.
- The z\_i are distinct, by step 3.
- Let q be a prime constrained by (S) at stage n ∈ {2j, 2j + 1}. Then pair j contains no prime of Λ\_(<2j), and by the case split q is not in Δ\_(<2j). Since j ≤ 2j, q is not in C\_(2j) or C\_(2j+1) by step 1, and q ≠ z\_(2j) by step 3. So q is not in C\_n, Δ\_(<n) or Λ\_(<n). The two primes of a pair are distinct.

So the Chinese remainder theorem gives a residue class, and it contains infinitely many f\_n > 1.

*Two facts.* (F1) of the first proof becomes (F1′): a prime of pair j that is in neither Δ\_(<2j) nor Λ\_(<2j) is never designated and never free, since C\_n and z\_n avoid pair j for n ≥ 2j. So a prime of pair j is designated exactly when it lies in Δ\_(<2j), and free exactly when it lies in Λ\_(<2j). No prime is both, because Δ\_(<n) and Λ\_(<n) are disjoint for every n. (F2) holds as in the first proof, since it uses only (A) and f\_n > 1: the f\_n are odd and distinct, none is 1, and D = {1, 2} ∪ {f\_n, 2f\_n, f\_n + 1 : n ≥ 1} ∪ {f\_l + f\_n : l < n}.

*What carries over from the first proof.* Two parts of it apply word for word.

- *E is pinned.* That argument uses Lemmas 1 and 3, 1 ∈ E, f\_n > 1 and (A), and none of these has changed. So G\_E is the product of Sym(K) over the profile classes K, by Lemma 5.
- *Each C\_k lies in one class.* For p ∈ C\_k, the case list of the first proof uses (F2), that p is odd and divides no element of D\_(<k) (step 1), (B) at stage k, and (C) at the stages n > k. Step 1 still gives this; it only excludes more primes. (L) and (S) concern other primes, since C\_k is disjoint from Λ and (S) constrains no designated prime. So every prime of C\_k has valuation 1 at f\_k and 2f\_k, and 0 elsewhere in D.

*Every free prime has the zero profile.* Let z = z\_i; it is odd. By step 3, z divides no element of D\_(<i+1). This set contains 1, 2, all f\_n, 2f\_n and f\_n + 1 with n ≤ i, and all f\_l + f\_n with l < n ≤ i. By (F2), the rest of D is as follows, mod z:

- f\_n, 2f\_n and f\_n + 1, n > i: ≡ 1, 2 and 2, by (L).
- f\_l + f\_n, l < n, n > i: if l ≤ i, ≡ f\_l + 1, and f\_l + 1 ∈ D\_(<i+1) because 1 ∈ E. If l > i, ≡ 2.

So z divides no element of D. The residue 1 in (L) is always allowed because 1 ∈ E: at stage n > i, a new sum a + f\_n with an earlier a ∈ E is ≡ a + 1, which already lies in D\_(<n), and z divides no element of D\_(<n).

*Every prime outside Λ is in reach.* This is the argument of the Proposition (covering does not force triviality) above, for the primes outside Λ.

- 2 = 1 + 1 ∈ D.
- p ∈ C\_k divides f\_k, by (B).
- Let p be odd, neither free nor designated. Pick a designated prime q, say q ∈ C\_k; one exists since c\_1 ≥ 1. Then q ≠ p, and {p, q} is pair j for some j. Step 1 at stage k excludes the pairs with index ≤ k, so k < j < 2j and q ∈ Δ\_(<2j). Neither p nor q is free, so pair j contains no prime of Λ\_(<2j). And p ∉ Δ\_(<2j), since p is not designated. So the exactly-one case of (S) applies, with p the other prime: f\_(2j) ≡ 1 and f\_(2j+1) ≡ −1 mod p, and p ∣ f\_(2j) + f\_(2j+1) ∈ D.

So P(E) = P ∖ Λ, and Λ is exactly the class of the zero profile. Without this step, one more prime could have the zero profile and join that class.

*Every other pair of primes is separated.* Take two distinct primes that are not both in one C\_k and not both in Λ.

- One is free and the other is not: the first has the zero profile, and the second does not.
- Neither is free, and one is 2: 2 ∈ D, and the other is odd.
- p ∈ C\_k and p′ ∈ C\_l with k ≠ l: p divides f\_k, and p′ does not.
- Neither is free, both are odd, and at most one is designated: they form pair j for some j. The pair contains no free prime, so (S) does not skip it. By (F1′), a prime of the pair is designated exactly when it lies in Δ\_(<2j), so at most one of them does. Let s = f\_(2j) + f\_(2j+1) ∈ D. If exactly one is designated, the other divides s by (S), while the designated one does not, by the case list for its C\_k. If neither is, r\_j ∣ s by (S), while s ≡ 2 mod r′\_j.

*Conclusion.* The profile classes are {2}, the sets C\_k, the set Λ, and singletons, and Lemma 5 gives G\_E = ∏\_k Sym(C\_k) × Sym(Λ). In Lemma 4, H\_E = ∏\_k Sym(C\_k), and the second factor is Sym(P ∖ P(E)) = Sym(Λ). Every stage adds a new prime to Λ, so Λ is infinite and Sym(Λ) ≅ Sym(ℕ). The sets C\_k and Λ are disjoint, so Sym(P) induces the product topology on G\_E, and G\_E ≅ ∏\_k S\_(c\_k) × Sym(ℕ) as topological groups. ∎

### C.8 Refinement isolates 2

This proves the Proposition (refinement isolates 2; C54) of Section 5.3.

*Proof.* Let n = |E| ≥ 1. For a ∈ E, 2a ∈ D, so 2 ∈ P(E). For a prime p and k ≥ 1, let A\_p(k) be the number of a ∈ E with p^k ∣ a. Let U\_p(k) be the number of unordered pairs {a, b} from E, with a = b allowed, such that p^k ∣ a + b. Suppose an odd prime q ∈ P(E) has the same stable colour as 2.

*Step 1: A and U can be read off the stable colour.* The stable colour of d ∈ D determines whether d ∈ E, since it refines the starting colour. By stability it also determines U(d), the number of unordered pairs {a, b} from E, a = b allowed, with a + b = d, because there is one triple for each such pair. By stability again, the stable colour of a prime p determines the multiset of pairs (colour of d, v\_p(d)) over the d ∈ D that p divides. For k ≥ 1, A\_p(k) is the number of d in this multiset with v\_p(d) ≥ k and d ∈ E, and U\_p(k) is the sum of U(d) over the d in it with v\_p(d) ≥ k. So A\_2(k) = A\_q(k) and U\_2(k) = U\_q(k) for every k ≥ 1.

*Step 2: a common minimum.* Put A\_p(0) = n. The minimum of v\_p over E, which exists because E is nonempty, is the largest k ≥ 0 with A\_p(k) = n. By Step 1 it is the same number m for p = 2 and for p = q. Put k = m + 1, s = A\_2(k) = A\_q(k) and t = n − s. By the choice of m, s < n, so t ≥ 1.

*Step 3: ordered pairs.* Let p be 2 or q, and write a = p^m · a′ for each a ∈ E; the a′ depend on p. Then p ∣ a′ for exactly s elements a, and p^k ∣ a + b exactly when p ∣ a′ + b′. This holds for the s² ordered pairs (a, b) in which p divides both a′ and b′, and fails when p divides exactly one of them. Let T\_p be the number of ordered pairs (a, b) such that p divides neither a′ nor b′ but p ∣ a′ + b′. Then exactly s² + T\_p ordered pairs (a, b) have p^k ∣ a + b. For p = 2, the sum of two odd numbers is even, so T\_2 = t². For p = q, let n\_r be the number of a ∈ E with a′ ≡ r mod q, for each nonzero residue r mod q. These numbers add up to t, and T\_q is the sum of n\_r · n\_(−r) over the nonzero r. Since q is odd, r ≢ −r mod q, so the nonzero residues split into two-element sets {r, −r}. Each of them contributes 2 · n\_r · n\_(−r) ≤ (n\_r + n\_(−r))²/2. The squares of nonnegative numbers with sum t add up to at most t², so T\_q ≤ t²/2.

*Step 4: unordered pairs.* The ordered pairs count each {a, b} with a ≠ b twice and each {a, a} once. So 2U\_p(k) is s² + T\_p plus the number of a ∈ E with p^k ∣ 2a. This last term counts the doubles a + a. For p = 2 it is n, because v\_2(2a) = v\_2(a) + 1 ≥ m + 1 for every a ∈ E. For p = q it is s, because q is odd, so q^k ∣ 2a exactly when q^k ∣ a. Hence

2U\_2(k) = s² + t² + n and 2U\_q(k) = s² + T\_q + s ≤ s² + t²/2 + s.

Since n − s = t, the difference 2U\_2(k) − 2U\_q(k) is at least t²/2 + t > 0. This contradicts Step 1. ∎

The proof uses that q is odd twice: for r ≢ −r in Step 3, and for the doubles in Step 4. It needs the doubles: without them the difference would be t² − T\_q − t, which the bound on T\_q does not make positive when t ≤ 2. It does not separate two odd primes. For these, both sides have only the upper bound of Step 3, and in the counterexample of Section 5.5 eight odd primes in two orbits share one class.

### C.9 Pinned sets with at most two elements

This proves the Proposition (refinement separates pinned sets with at most two elements; C76) of Section 5.3.

*Proof.* At the start, the elements of E have one colour, and all other vertices have other colours: the primes, and the elements of D outside E. Each round refines the one before. So an element of E can share its stable colour only with another element of E. If |E| = 1, there is no other element, and we are done.

Let E = {a, b} with a ≠ b, and suppose that a and b have the same stable colour c. We show that E is not pinned. No vertex other than a and b has colour c.

*Step 1: the colour of a prime gives its exponents in a and b, up to order.* By stability, the stable colour of a prime p ∈ P(E) determines the multiset of pairs (colour of d, v\_p(d)) over the d ∈ D that p divides. The pairs in it with first entry c come from a, if p ∣ a, and from b, if p ∣ b. So the colour of p determines the multiset of the positive numbers among v\_p(a) and v\_p(b). Any of the two that is not positive is 0. So the colour of p determines the unordered pair {v\_p(a), v\_p(b)}, in which the two numbers may be equal, and one or both may be 0.

*Step 2: the prime 2.* Let M\_a be the multiset of pairs (colour of p, v\_p(a)) over the primes p dividing a, and define M\_b in the same way from b. By stability, M\_a = M\_b, since a and b have the same stable colour. By the Proposition (refinement isolates 2), no other prime has the colour of 2. So for k ≥ 1, the pair (colour of 2, k) lies in M\_a exactly when v\_2(a) = k, and in M\_b exactly when v\_2(b) = k. Hence v\_2(a) = v\_2(b); if no such pair occurs, both are 0.

*Step 3: one class of odd primes.* For x ≠ y let T(x, y) be the set of odd primes p with (v\_p(a), v\_p(b)) = (x, y), as in the Proposition (when a pair is pinned). The stable classes of primes are finite, because P(E) is, and by the Proposition (refinement isolates 2) each of them except {2} consists of odd primes. Let K be a class of odd primes, and let x > y ≥ 0. Then |K ∩ T(x, y)| = |K ∩ T(y, x)|. By Step 1, all p ∈ K have the same unordered pair {v\_p(a), v\_p(b)}. If it is not {x, y}, both sides are 0. If it is {x, y}, then every p ∈ K lies in T(x, y) or in T(y, x), and in only one of them, since x ≠ y. We count with the larger number x, because y may be 0, and M\_a and M\_b contain nothing for exponent 0. Since x ≥ 1, a prime p ∈ K contributes the pair (colour of K, x) to M\_a exactly when v\_p(a) = x, that is, when p ∈ T(x, y). So this pair occurs exactly |K ∩ T(x, y)| times in M\_a. In the same way it occurs exactly |K ∩ T(y, x)| times in M\_b. As M\_a = M\_b, the two numbers are equal.

*Step 4: all classes.* Let x > y ≥ 0. Every prime in T(x, y) or T(y, x) divides a or b, because x ≥ 1. So it lies in P(E), and in exactly one class of odd primes. There are finitely many such classes, and summing Step 3 over them gives |T(x, y)| = |T(y, x)|. This is symmetric in x and y, so it holds for all x ≠ y. With v\_2(a) = v\_2(b) from Step 2, the Proposition (when a pair is pinned) says that E is not pinned. ∎

### C.10 The conditions make refinement separate E

*Lists read off a stable colour.* The next Lemma and the Proposition show that the conditions of Section 3.1 make refinement separate the elements of E. From here to the end of the paragraph after their proofs, *colour* means stable colour, and a class is a set of all vertices of one colour. A vertex is *alone in its class* if no other vertex has its colour. Every colour refines a starting colour, so a class consists of primes only, of elements of E only, or of elements of D outside E only. By stability, two vertices of the same colour have the same lists, in the following sense:

- for a prime p, the *divisibility list*: the multiset of pairs (colour of d, v\_p(d)) over the d ∈ D that p divides;
- for d ∈ D, the *prime list*: the multiset of pairs (colour of p, v\_p(d)) over the primes p dividing d;
- for a ∈ E, the *summand list*: the multiset that contains the pair (colour of b, colour of a + b) once for each b ∈ E with b ≠ a, and the pair (colour of a, colour of 2a) twice, because the triple (a, a, 2a) is listed twice for a;
- for d ∈ D, the *sum list*: the multiset of unordered pairs {colour of a, colour of b} over the unordered pairs {a, b} from E, a = b allowed, with a + b = d.

**Lemma (doubles).** Let E be finite and nonempty. If a, a′ ∈ E have the same colour, then 2a and 2a′ have the same colour. In particular, 2a ∈ E if and only if 2a′ ∈ E.

*Proof.* Let Y be the class of a, and Y′ the class of 2a. Then Y ⊆ E and Y′ ⊆ D. For a finite nonempty set V of positive integers, let J(V) be its geometric mean, so that J(V)^(|V|) is the product of the elements of V.

*Step 1: geometric means of classes.* Let V ⊆ D be a class, and let Z be a class of primes. For d ∈ V, let s\_Z(V) be the sum of v\_p(d) over p ∈ Z. It does not depend on the choice of d ∈ V, because the prime list does not. For p ∈ Z, let w\_Z(V) be the sum of v\_p(d) over d ∈ V. It does not depend on the choice of p ∈ Z, because the divisibility list does not. Adding up v\_p(d) over all p ∈ Z and d ∈ V in both orders gives |Z| · w\_Z(V) = |V| · s\_Z(V). Every prime dividing an element of V lies in P(E), so it lies in one of the classes Z. In the product of the elements of V, each p ∈ Z has exponent w\_Z(V), so the primes of Z contribute the factor J(Z)^(|Z| · w\_Z(V)) = J(Z)^(|V| · s\_Z(V)). Taking the root of order |V|, we see that J(V) is the product of J(Z)^(s\_Z(V)) over all classes Z of primes.

*Step 2: J(Y′) = 2 · J(Y).* By the Proposition (refinement isolates 2), {2} is a class. The numbers v\_p(2a) and v\_p(a) agree for p ≠ 2, and v\_2(2a) = v\_2(a) + 1. Since a ∈ Y and 2a ∈ Y′, this gives s\_Z(Y′) = s\_Z(Y) for every class Z of primes other than {2}. For Z = {2} it gives s\_Z(Y′) = s\_Z(Y) + 1. Now apply Step 1 to Y and to Y′.

*Step 3: a sum of two elements of Y that lies in Y′ is a double.* Let W be the set of unordered pairs {b, b′} with b, b′ ∈ Y, b = b′ allowed, and b + b′ ∈ Y′. It contains {a, a}, so it is not empty. We compute two products over W.

- *The sums.* By stability, the sum list of d contains the pair {colour of a, colour of a} equally often for every d ∈ Y′, say t times. So every d ∈ Y′ is the sum of exactly t pairs in W. Hence |W| = t · |Y′|, and the product of b + b′ over the pairs in W is J(Y′)^(t · |Y′|) = J(Y′)^(|W|).
- *The summands.* By stability, the summand list of b contains the pair (colour of a, colour of 2a) equally often for every b ∈ Y, say k times. A pair {b, b′} ∈ W with b ≠ b′ gives one such entry to b and one to b′. A pair {b, b} ∈ W gives two to b, because (b, b, 2b) is listed twice. So in the product of b · b′ over the pairs in W, every b ∈ Y occurs exactly k times as a factor. Counting factors gives 2 · |W| = k · |Y|, and the product is J(Y)^(k · |Y|) = J(Y)^(2 · |W|).

For positive numbers, (b + b′)² ≥ 4 · b · b′, with equality only if b = b′. Multiplying over W gives J(Y′)^(2 · |W|) ≥ 4^(|W|) · J(Y)^(2 · |W|). By Step 2 the two sides are equal. All factors are positive, so equality holds for each pair in W. So b = b′ for every pair in W.

*Step 4: conclusion.* The summand list of a contains the pair (colour of a, colour of 2a). So the summand list of a′ contains it too, and there is a b ∈ Y with a′ + b ∈ Y′. Since a′ ∈ Y, the pair {a′, b} lies in W, so b = a′ by Step 3, and 2a′ ∈ Y′. The last sentence of the Lemma holds because a class lies inside E or outside it. ∎

**Corollary.** If a, a′ ∈ E have the same colour, then the multiset of pairs (colour of b, colour of a + b) over all b ∈ E equals the multiset of pairs (colour of b, colour of a′ + b) over all b ∈ E. Here b = a on the left and b = a′ on the right are counted once.

*Proof.* These multisets are the summand lists of a and a′ with one copy of (colour of a, colour of 2a) and one copy of (colour of a′, colour of 2a′) removed. The two lists are equal by stability, and the two removed pairs are equal by the Lemma (doubles). ∎

**Proof of the Proposition (the conditions make refinement separate E).** The statement is in Section 5.3.

*Proof.* States, data, keys, rules and runs are those defined before the Proposition (iterated conditions for pinned E). A set that satisfies one of (1)–(5) passes S6, as shown after the proof of that Proposition. So it is enough to treat S6, S7 and S8. Fix one of these versions. We show by induction on the number of steps that in every state (M, F) of every run, every prime in M and every element of F is alone in its class. This proves the Proposition: if E passes, some run ends with F = E. Every marked prime lies in P(E), so it has a colour: 2 ∈ P(E), and R2 only marks primes that divide an element of D.

*Start.* The prime 2 is alone in its class by the Proposition (refinement isolates 2). If 1 ∈ E, then 1 is the only element of D with an empty prime list, so it is alone. If 2^k ∈ E with k ≥ 1, its prime list has the single entry (colour of the prime 2, k). An element d ∈ D of the same colour has the same prime list. Since the prime 2 is alone, it is the only prime dividing d, with exponent k, so d = 2^k.

*What a colour determines.* Assume the statement for the state (M, F).

- (a) *The data.* If n, n′ ∈ D have the same colour, then h\_M(n) = h\_M(n′), g\_M(n) = g\_M(n′) and ε\_M(n) = ε\_M(n′). Indeed, n and n′ have the same prime list. Each q ∈ M is alone, so v\_q(n) is the exponent in the entry of this list with the colour of q, and it is 0 if there is no such entry. The other entries are those of the unmarked primes dividing n, and their exponents form the multiset in h\_M(n). For p ∈ P(E), deg(p) is the number of entries in the divisibility list of p, so the colour of p determines it. Replacing the colour of p by deg(p) in these other entries gives g\_M(n). Whether n ∈ E is determined by the colour of n.
- (b) *Sums with a marked summand.* If a, a′ ∈ E are unmarked and have the same colour, and b ∈ F, then a + b and a′ + b have the same colour. Indeed, b ≠ a, and b is alone. So the summand list of a contains exactly one entry with the colour of b in first place, namely (colour of b, colour of a + b). The same holds for a′, and the two lists are equal.
- (c) *Sums of two marked elements.* If a, b ∈ F, a = b allowed, then d = a + b is alone. Indeed, let d′ ∈ D have the colour of d. The sum list of d contains {colour of a, colour of b}, so the sum list of d′ contains it too. Hence d′ is a sum of two elements of E with these colours. As a and b are alone, these elements are a and b, and d′ = d.

*Rule R1.* Let R1 permit marking a, and let a′ have the same colour as a. Then a′ ∈ E. If a′ were in F, it would be alone, so a = a′ would be marked, but a is unmarked. So a′ is unmarked and has a key. We show that it is the key of a.

- By (a), h\_M(a) = h\_M(a′) and g\_M(a) = g\_M(a′).
- For b ∈ F, a + b and a′ + b have the same colour by (b). So by (a) they have the same h\_M and the same ε\_M.
- For S7 and S8, the last entry of the key runs over all b ∈ E. By the Corollary, the multiset of the colours of a + b over all b ∈ E equals that of the colours of a′ + b. By (a), the colour of a sum determines its h\_M and its ε\_M. So the last entries of the two keys are equal.

No other unmarked element of E has the key of a, so a′ = a. Hence a is alone.

*Rule R2.* Let R2 permit marking p, with d as in the rule. Then d is alone: by the induction hypothesis if d ∈ F, and by (c) if d = a + b with a, b ∈ F. Let p′ have the same colour as p. Then p′ is a prime in P(E). It is unmarked, since otherwise it would be alone and equal to p, which is unmarked. The divisibility list of p contains (colour of d, v\_p(d)), so that of p′ contains it too. As d is alone, p′ divides d and v\_(p′)(d) = v\_p(d). By the condition in R2, p′ = p. Hence p is alone.

*Rule R3.* In the first case, a = b + c with b, c ∈ F, and a is alone by (c). In the second case, a + b = c with b, c ∈ F, and b ≠ a because a is unmarked. Let a′ have the same colour as a. The summand list of a contains (colour of b, colour of c), so that of a′ contains it too. As b and c are alone, a′ + b = c. So a′ = c − b = a, and a is alone.

*Several marks in one step.* A step may mark several things at once. Each argument above uses only the statement for the state (M, F) before the step, never that something else marked in the same step is alone. So everything marked in the step is alone in its class, and the statement holds for the next state. ∎

The proof uses the Proposition (refinement isolates 2) twice: at the start, and in Step 2 of the Lemma (doubles). The proof applies the Lemma, through the Corollary, to S7 and S8, but only S8 needs it, because its key records whether 2a ∈ E. The key of S6 does not involve 2a. In S7, h\_M(2a) is h\_M(a) with v\_2 raised by 1, since 2 ∈ M. So by (a) in the proof the colour of a already determines it, and one copy of it can be removed from the data given by the summand list. The proof does not use claim C57 (that passing S6, S7 or S8 pins E), Conjecture C50, or that E is pinned. No converse is claimed: refinement may separate the elements of a set that satisfies none of these conditions.

### C.11 Random finite sets

This proves the Theorem (random finite sets; C67) of Section 5.4.

*Proof.* The three consequences of condition (5) are the Proposition (sufficient conditions for pinned E), the Proposition (the conditions make refinement separate E) and the Proposition (separation is enough). It remains to bound the probability that (5) fails. Write ω(n) for the number of primes dividing n, and ω′(n) for the number of odd primes dividing n.

*Step 1: reduction to ω′.* Suppose that (5) fails. Then two different elements a, b of E have the same multiset of pairs (v\_p(a), deg(p)). This multiset has one entry for each odd prime dividing a, so ω′(a) = ω′(b).

*Step 2: pairs.* Let B\_m be the number of n ≤ N with ω′(n) = m, and let M be the largest B\_m. Each pair {x, y} from \[1, N\] lies in E with probability k(k − 1)/(N(N − 1)). The number of pairs with ω′(x) = ω′(y) is the sum of B\_m(B\_m − 1)/2 over m, which is at most N(M − 1)/2, because the B\_m add up to N. So (5) fails with probability at most (k(k − 1)/2)·(M − 1)/(N − 1), and (M − 1)/(N − 1) ≤ M/N.

*Step 3: from ω′ to ω.* Let A\_m be the number of n ≤ N with ω(n) = m. Since ω′(n) = ω(n) for odd n and ω′(n) = ω(n) − 1 for even n, B\_m ≤ A\_m + A\_(m+1). So M is at most twice the largest A\_m.

*Step 4: the largest A\_m.* Hardy and Ramanujan (1917, Lemma B) proved that there are absolute constants C₁ and C₂ such that, for all N ≥ 2 and m ≥ 1,

```latex
A_m \le C_1\, \frac{N}{\log N}\, \frac{(\log\log N + C_2)^{m-1}}{(m-1)!}
```

Their proof allows every sufficiently large C₂, so let C₂ ≥ 1. Put L = log log N + C₂, so L ≥ 1 for N ≥ 3, and let w\_j = e^(−L)·L^j/j! for j ≥ 0. Since e^L = e^(C₂)·log N, the bound says A\_m ≤ C₁·e^(C₂)·N·w\_(m−1). We show that w\_j ≤ 1/√(πL) for every j ≥ 0.

- *If j ≥ L/2.* Then j ≥ 1, and j! ≥ √(2πj)·(j/e)^j (Robbins 1955). So w\_j is at most 1/√(2πj) times the exponential of j·(log(L/j) + 1 − L/j). This exponent is at most 0, because log t ≤ t − 1 for t > 0. So w\_j ≤ 1/√(2πj) ≤ 1/√(πL).
- *If j < L/2.* Since L ≥ 1, there is an integer i ≥ 1 with L/2 ≤ i ≤ L. As w\_(j+1)/w\_j = L/(j + 1) ≥ 1 whenever j + 1 ≤ L, the numbers w\_0, …, w\_i do not decrease. So w\_j ≤ w\_i ≤ 1/√(πL), by the first case.

So A\_m ≤ C₁·e^(C₂)·N/√(πL) for every m ≥ 1. This also bounds A\_0, since A\_0 = 1 ≤ A\_1.

*Step 5: conclusion.* By Steps 2 to 4, (5) fails with probability at most k(k − 1)·C₁·e^(C₂)/√(πL). In general L ≥ log log N > 0, so it is at most C·k²/√(log log N) with C = C₁·e^(C₂)/√π. ∎

### C.12 Random finite sets, dense end

This proves the Theorem (random finite sets, dense end; C68) of Section 5.4.

The statement is in Section 5.4. Let N, k, E, κ and y be as there, and let r and p always denote primes. For r ≤ y let q\_r be the largest power of r that is at most y. The product of the q\_r is lcm(1, …, y) ≥ N. For q ≥ 2 and a residue j mod q, let X\_q(j) be the number of a ∈ E with a ≡ j mod q. For a prime p, let A\_p = X\_p(0) be the number of a ∈ E that p divides; this is A\_p(1) in the proof of the Proposition (refinement isolates 2). A colour is a stable colour, and \[S\] is 1 if the statement S holds and 0 otherwise. Steps 1 and 3 are about the random set E; Step 2 holds for every finite nonempty E.

**Lemma (least common multiples).** For 1 ≤ m ≤ n, m·C(n, m) divides lcm(1, …, n), where C(n, m) is the binomial coefficient. Hence lcm(1, …, 2m) ≥ 4^m/3 for m ≥ 1, and y ≤ log₂(3N) + 2. If N ≥ 112, then N ≥ 2y(y + 1).

*Proof.* The argument is credited to Nair (1982). Let I be the integral of x^(m−1)·(1 − x)^(n−m) over \[0, 1\]. Expanding the power of 1 − x shows that I is a sum of terms ±C(n − m, i)/(m + i) with 0 ≤ i ≤ n − m. Every m + i lies in \[m, n\], so lcm(1, …, n)·I is an integer. Also I is a beta integral, equal to (m − 1)!·(n − m)!/n! = 1/(m·C(n, m)). This proves the first claim. Now let n = 2m. The number C(2m, m) is the largest of the 2m + 1 binomial coefficients that add up to 4^m, so lcm(1, …, 2m) ≥ m·4^m/(2m + 1) ≥ 4^m/3. Take the least integer m with 4^m ≥ 3N. Then lcm(1, …, 2m) ≥ N, so y ≤ 2m ≤ log₂(3N) + 2.

For the last claim, lcm(1, …, n) is 60, 420, 840, 2520, 27720 and 360360 for n = 6, 7, 8, 9, 11 and 13, and it is 2520 for n = 10 and 27720 for n = 12. So for 112 ≤ N ≤ 360360, y and 2y(y + 1) are as follows: 7 and 112 up to N = 420; 8 and 144 up to 840; 9 and 180 up to 2520; 11 and 264 up to 27720; 13 and 364 up to 360360. In each case N ≥ 2y(y + 1). For N > 360360 put u = log₂(3N) > 20. Then 2y(y + 1) ≤ 2(u + 2)(u + 3), which is less than 2^u/3 = N: at u = 20 the two sides are 1012 and more than 349,000, and the ratio of the left side to the right decreases as u grows. ∎

*Counts in a random subset.* Let V be a set of M elements of \[1, N\], and let X be the number of elements of E in V. One given number lies in E with probability k/N, and two given numbers both do with probability k(k − 1)/(N(N − 1)) ≤ (k/N)². So X has mean kM/N, and its variance is at most kM/N, because the covariances are not positive. For an integer s ≥ 1, the mean number of s-element subsets of V that lie in E is at most C(M, s)·(k/N)^s ≤ (ekM/(sN))^s, since s! ≥ (s/e)^s. So X ≥ s with probability at most (ekM/(sN))^s.

*Step 1: the primes up to y are alone in their classes.* We show that, with probability at least 1 − ε₁,

- (∗) A\_r > A\_p for every r ≤ y and every prime p > r.

Suppose that (∗) holds, and let r ≤ y. Then A\_r > 0, so r ∈ P(E). No other prime p has A\_p = A\_r: if p > r this is (∗), and if p < r it is (∗) with the two primes exchanged. The colour of a prime p ∈ P(E) determines A\_p, by Step 1 of the proof of the Proposition (refinement isolates 2). Elements of D have other colours than primes. So r is alone in its class.

To prove (∗), let μ\_p be the mean of A\_p, which is k/N times the number of multiples of p up to N. So k/p − k/N ≤ μ\_p ≤ k/p. Put γ = k/(4y(y + 1)). By the Lemma, k/N ≤ k/(2y(y + 1)) = 2γ. For r ≤ y and p > r, 1/r − 1/p ≥ 1/(r(r + 1)) ≥ 1/(y(y + 1)), so

- μ\_r − μ\_p ≥ k/(y(y + 1)) − k/N ≥ 2γ, and
- μ\_r − γ ≥ k/y − k/N − γ ≥ k/y − k/(4y) − k/(8y) ≥ k/(2y), because y + 1 ≥ 2.

Consider three events.

- (i) |A\_r − μ\_r| < γ for every r ≤ y. By Chebyshev’s inequality it fails with probability at most the sum of (k/r)/γ² over r ≤ y. The sum of 1/r is at most 1/2 + … + 1/y ≤ log y, so this is at most 16 log y · y²(y + 1)²/k.
- (ii) A\_p < μ\_p + γ for every prime p with y < p ≤ 2e²y. There are at most 2e²y such primes, and each fails with probability at most (k/y)/γ². So (ii) fails with probability at most 32e²·y²(y + 1)²/k.
- (iii) A\_p < k/(2y) for every prime p with 2e²y < p ≤ N. Let s be the least integer with s ≥ k/(2y). At most N/p multiples of p are up to N, so A\_p ≥ s with probability at most (ek/(ps))^s ≤ (2ey/p)^s < e^(−s) ≤ e^(−k/(2y)). There are at most N such primes, so (iii) fails with probability at most N·e^(−k/(2y)).

The three bounds add up to ε₁. Suppose that (i), (ii) and (iii) hold, and let r ≤ y and p > r. If p ≤ 2e²y, then A\_p < μ\_p + γ ≤ μ\_r − γ < A\_r, by (i) or (ii) for p and (i) for r. If 2e²y < p ≤ N, then A\_p < k/(2y) ≤ μ\_r − γ < A\_r. If p > N, then A\_p = 0, while A\_r > μ\_r − γ > 0. So (∗) holds.

*Step 2: the colour of a reads a residue count.* Let r be a prime that is alone in its class, and let q = r^ℓ with ℓ ≥ 1. We show that the colour of a ∈ E determines X\_q(−a mod q).

For d ∈ D, the colour of d determines v\_r(d). By stability it determines the multiset of pairs (colour of p, v\_p(d)) over the primes p dividing d. Since r is alone, v\_r(d) is the exponent in the pair with the colour of r, and it is 0 if there is no such pair.

Now use the rule for summands (Section 5.1). There is one triple (a, b, a + b) for each unordered pair {a, b} from E, a = b allowed, and the triple (a, a, 2a) is listed twice for a. So the list of a has one entry (colour of b, colour of a + b) for each b ∈ E with b ≠ a, and two entries (colour of a, colour of 2a). By stability, the colour of a determines this list. The colour of a sum determines whether q divides it. So the colour of a determines the number S\_q(a) of entries whose sum is divisible by q, and

S\_q(a) = #{b ∈ E : b ≠ a, q ∣ a + b} + 2·\[q ∣ 2a\] = X\_q(−a mod q) + \[q ∣ 2a\].

The correction \[q ∣ 2a\] is determined as well: q divides 2a exactly when v\_r(a) ≥ ℓ if r is odd, and exactly when v\_2(a) ≥ ℓ − 1 if r = 2. So the colour of a determines X\_q(−a mod q). It does not matter whether two sums a + b and a′ + b′ coincide, because the entries of the list of a are indexed by b.

*Step 3: the residue counts are different.* We show that, with probability at least 1 − ε₃, for every r ≤ y the numbers X\_q(0), …, X\_q(q − 1) with q = q\_r are pairwise different. Fix such a q and two residues i ≢ j mod q. We first show that

- (∗∗) X\_q(i) = X\_q(j) with probability at most √(2q/κ) + 16q/κ.

Let n be the smaller of the numbers of integers in \[1, N\] that are ≡ i and ≡ j mod q. Since N ≥ 2y ≥ q, n is at least the integer part of N/q, so n ≥ N/(2q). Pair the t-th smallest integer ≡ i with the t-th smallest integer ≡ j, for t = 1, …, n. These n pairs are disjoint, so n ≤ N/2. Let h be the number of pairs that contain exactly one element of E.

*Random signs.* Suppose we know which elements of E lie outside the pairs, and how many elements of E each pair contains. Exchanging the two members of one pair maps k-element subsets to k-element subsets and changes none of this information. So, given the information, all choices of one element from each of the h pairs with exactly one element of E are equally likely. A pair with no element or two elements of E contributes 0 to X\_q(i) − X\_q(j), and each of the h pairs contributes 1 or −1. So X\_q(i) − X\_q(j) is a constant plus a sum of h independent fair signs. It is 0 with probability at most the largest of the numbers C(h, s)/2^h, and this is at most 1/√(h + 1). To see this, let c\_m = C(2m, m)/4^m. Then c\_0 = 1 and c\_(m+1) = c\_m·(2m + 1)/(2m + 2). Since (2m + 1)(2m + 3) ≤ (2m + 2)², it follows that c\_(m+1)²·(2m + 3) ≤ c\_m²·(2m + 1), and so c\_m ≤ 1/√(2m + 1) for all m ≥ 0. For h = 2m the largest number is c\_m ≤ 1/√(h + 1). For h = 2m + 1 it is C(2m + 1, m)/2^(2m+1) = c\_(m+1) ≤ 1/√(2m + 3) ≤ 1/√(h + 1).

*h is rarely small.* A given pair contains exactly one element of E with probability ϱ = 2k(N − k)/(N(N − 1)) ≥ 2κ/N. So h has mean nϱ ≥ κ/q, which is positive because k < N. Two given pairs both contain exactly one with probability

4k(k − 1)(N − k)(N − k − 1)/(N(N − 1)(N − 2)(N − 3)) ≤ ϱ²·N(N − 1)/((N − 2)(N − 3)) ≤ ϱ²(1 + 8/N).

The last inequality says that 2N² − 17N + 24 ≥ 0, which holds for N ≥ 7. So the variance of h is at most nϱ + (nϱ)²·8/N = nϱ·(1 + 8nϱ/N). Here n ≤ N/2, and ϱ ≤ N/(2(N − 1)) because k(N − k) ≤ N²/4. So 8nϱ/N ≤ 2N/(N − 1) ≤ 3, and the variance is at most 4nϱ. By Chebyshev’s inequality, h ≤ nϱ/2 with probability at most 16/(nϱ) ≤ 16q/κ. Otherwise 1/√(h + 1) ≤ √(2/(nϱ)) ≤ √(2q/κ). This proves (∗∗).

There are π(y) moduli q\_r, each at most y, and each has at most q²/2 pairs of residues. So the probability that two of the counts agree for some modulus is at most π(y) times the largest value of (q²/2)·(√(2q/κ) + 16q/κ) for q ≤ y, which is ε₃.

*Step 4: conclusion.* With probability at least 1 − ε₁ − ε₃, both (∗) and the statement of Step 3 hold. Then let a, a′ ∈ E have the same colour. Let r ≤ y and q = q\_r. By Step 1, r is alone in its class. By Step 2, X\_q(−a mod q) = X\_q(−a′ mod q). By Step 3, −a ≡ −a′ mod q. By the Chinese remainder theorem, a ≡ a′ modulo the product of the q\_r, which is lcm(1, …, y) ≥ N. Since |a − a′| < N, a = a′. So refinement separates the elements of E. The remaining claims are the Proposition (separation is enough). ∎

The hypothesis k < N is used only in Step 3, where κ > 0. The proof does not use that refinement isolates 2, only Step 1 of the proof of that Proposition; the prime 2 is treated like the others, except for the correction in Step 2. An element 1 ∈ E needs no special treatment. The draft `drafts/2026-12-28-T1-strong.md` in the repository compares this route with two others, one that uses deg(p) in Step 1 and one that uses powers of 2 as moduli, and it describes sanity checks on small N, which are not evidence for the asymptotic statement.

### C.13 Uniform graph sets

This proves the Proposition (uniform graph sets; C62) of Section 5.5.

*Proof.* Two adjacent edges uv and vw give the sum p\_v (p\_u + p\_w) = 2^e · p\_v · q. So each element of E + E is a double 2 · p\_u · p\_v, an adjacent sum 2^e · p\_v · q or a disjoint sum 2^f · q′. By unique factorization, different pairs {a, b} give different sums. All sums are even, so none lies in E.

*At most eight classes.* It is enough that any two vertices in the same one of the eight classes have the same neighbours, counted by class and edge label. An element of E is divisible by two labels, each once. As a summand it is paired with itself, with 2(d − 1) adjacent elements and with |E| − 2d + 1 disjoint ones, and it is not itself a sum. Each sum comes from one pair in E, and its primes are as displayed. The prime 2 is alone in its class. A label divides d elements of E, d doubles and d(d − 1)/2 adjacent sums, each exactly once, and no other element of D. Each q divides one adjacent sum, once, and nothing else, and each q′ divides one disjoint sum, once, and nothing else. The starting colours (E, the rest of D, primes) are unions of the eight classes, so by induction every round has colours that are unions of them.

*At least eight.* In the stable colouring E, the rest of D and the primes have different colours. Labels divide elements of E, and other primes do not. The prime 2 divides several elements of D ∖ E, and each q and q′ divides only one. So 2, the labels and the new primes q, q′ have different colours. Doubles are divisible by two labels, adjacent sums by one and disjoint sums by none, so these three have different colours, and hence so do the q and the q′. No class is empty, since d ≥ 2 and X has two disjoint edges.

*The group.* As in the counterexample of Section 5.5, each φ ∈ H\_E permutes the labels and induces an automorphism of X. If it fixes every label, it fixes E and E + E pointwise. It fixes 2 (Lemma 3), so it fixes every q and q′, and it is the identity. So H\_E embeds in Aut(X). Conversely, let τ ∈ Aut(X). Send p\_v to p\_τ(v), send the q or q′ of a pair of edges to that of its image under τ, and fix all other primes. This is a permutation of P, because the new primes are distinct, odd and not labels. It maps E onto E, and it is additive on E by the displayed forms of the sums, so it lies in G\_E (Lemma 1), and in H\_E because it fixes every prime outside P(E). ∎

### C.14 A pinned counterexample under Hypothesis H

This proves the Theorem (a pinned counterexample; C66) of Section 5.5.

*The polynomials.* Let X be one of the five graphs of claim C65, and let M = 4 · ∏ r, the product over the odd primes r ≤ 392. Give each vertex v a linear polynomial p\_v(t) = a\_v t + b\_v with positive integers a\_v ≡ 0 and b\_v ≡ 1 mod M. Consider these 224 polynomials:

- the 14 vertex polynomials p\_v;
- the 42 polynomials (p\_w + p\_x)/2, one for each vertex v and each pair {w, x} of its neighbours;
- the 168 polynomials (p\_u p\_w + p\_x p\_y)/2, one for each pair of disjoint edges uw and xy.

The 42 pairs {w, x} are all different, because X has no 4-cycle. There are 42 + 168 = 210 pairs of edges, and the degrees add up to 14 + 42 + 2 · 168 = 392.

*The certificate.* For each of the five graphs, numbers a\_v and b\_v were drawn at random with a fixed seed, and these properties were checked in exact integer arithmetic (claim C66, computation):

- (a) every polynomial has integer coefficients with greatest common divisor 1, and a positive leading coefficient;
- (b) every polynomial is irreducible over the rationals;
- (c) for every prime r ≤ 392, including 2, every polynomial is ≡ 1 in 𝔽\_r\[t\]: its constant term is ≡ 1 mod r, and its other coefficients are ≡ 0 mod r;
- (d) the 224 polynomials are pairwise distinct;
- (e) for every t ≥ 1, all values are greater than 2, and the vertex values are odd and distinct.

*Hypothesis H applies.* Let F be the product of the 224 polynomials, and let r be a prime. If r ≤ 392, then F(t) ≡ 1 mod r for every t, by (c). If r > 392, each factor is nonzero in 𝔽\_r\[t\] by (a), so F is nonzero there. Its degree there is at most 392, so it has at most 392 < r roots in 𝔽\_r, and some t has F(t) ≢ 0 mod r. So no prime divides F(t) for every t. With (a) and (b), H gives infinitely many positive integers t for which all 224 values are prime.

*A uniform labelling.* By (d), two of the polynomials differ by a nonzero polynomial of degree at most 2, so they agree for at most two values of t. Leave out these finitely many t. Take any other t ≥ 1 for which all 224 values are prime, and label each vertex v by the prime p\_v(t). The labels are odd and distinct by (e). For adjacent edges wv and vx, p\_w(t) + p\_x(t) = 2q, and for disjoint edges uw and xy, p\_u(t) p\_w(t) + p\_x(t) p\_y(t) = 2q′. Here q and q′ are among the 224 values, so they are prime, and by (e) they are greater than 2, so they are odd. By the choice of t, the 210 primes q and q′ are all distinct, and none is a label. So the labelling is uniform, with e = f = 1.

*Conclusion.* X is a finite simple 3-regular graph with two disjoint edges, no two of its vertices have two common neighbours, and Aut(X) is trivial. Let E be the set of the 21 products of labels over the edges of X. By the Proposition (uniform graph sets), H\_E ≅ Aut(X) is trivial, and all 21 elements of E have one colour. By Lemma 4, every φ ∈ G\_E then only permutes primes outside P(E), so it fixes E pointwise, and E is pinned. So, assuming H, C50 is false. By the Lemma (refinement on pinned sets, C58), C46 fails for this pinned E too: the 14 labels form one class, but each is an orbit by itself. The argument also gives C63 for these five graphs, assuming H, and says nothing about other graphs.

## Appendix D: Reach for sparse sets

### D.1 Notation and primitive divisors

How fast does the reach of E ∩ \[1, N\] grow with N when E is sparse? This appendix proves elementary bounds for the powers of 2 and the Fibonacci numbers (claim C72) and gives computed values (claims C73 and C74). For a set E′ of positive integers, P(E′) is its reach (Lemma 4), ρ\_E(N) is the number of primes fixed by all of G\_(E ∩ \[1, N\]), ω(d) is the number of distinct prime factors of d, and log is the natural logarithm. Besides Lemmas 3, 4 and 5 and lifting the exponent as in Section 3.3 (Powers of 2), the proofs use two theorems on primitive divisors from the literature.

For the powers of 2, the reach of the whole set is P ∖ Q′, of density 17/24 among the primes (Section 3.3, Powers of 2; C70). Every prime is in reach of the Fibonacci numbers.

**Truncations.** *Powers of 2.* Let E = {2^k : k ≥ 0}, with 1 = 2⁰ included, as in the computations. For K ≥ 0 and 2^K ≤ N < 2^(K+1), E ∩ \[1, N\] is E\_K = {1, 2, 4, …, 2^K}. Write r₂(K) = |P(E\_K)| and ρ₂(K) = ρ\_E(2^K), and for m ≥ 1 let ν\_m be the number of primes p with ord\_p(2) = 2m. *Fibonacci numbers.* Let E = {F\_n : n ≥ 1} = {1, 2, 3, 5, 8, …}. For n ≥ 2 and F\_n ≤ N < F\_(n+1), E ∩ \[1, N\] is E\_n = {F\_2, …, F\_n}, which has n − 1 elements. Write r\_F(n) = |P(E\_n)| and ρ\_F(n) = ρ\_E(F\_n). The index K always belongs to the powers of 2, and the index n to the Fibonacci numbers.

**Theorem (primitive divisors; via Bang 1886, Zsigmondy 1892 and Carmichael 1913; C71).** A prime p is a primitive divisor of the n-th term of a sequence u\_1, u\_2, … if p divides u\_n but no u\_m with 0 < m < n.

- (a) For every n ≥ 3 with n ≠ 6, 2^n − 1 has a primitive divisor (Bang 1886; Zsigmondy 1892).
- (b) For every n ≥ 3 with n ≠ 6, 12, the Fibonacci number F\_n has a primitive divisor (Carmichael 1913).

We have not read these three papers. Both statements are cases of Carmichael's theorem as stated by Yabuta (2001, Theorem 1): if A > 0 and B ≠ 0 are coprime integers and the roots θ, η of t² − At + B are real and distinct, then u\_n = (θ^n − η^n)/(θ − η) has a primitive divisor for every n ≠ 1, 2, 6, except for n = 12 when A = 1 and B = −1. For (a) take t² − 3t + 2, with roots 2 and 1, so that u\_n = 2^n − 1, and for (b) take t² − t − 1, with roots (1 ± √5)/2, so that u\_n = F\_n.

Since ord\_p(2) is the least m ≥ 1 with p ∣ 2^m − 1, a primitive divisor of 2^n − 1 is exactly a prime p with ord\_p(2) = n. Likewise, let z(p), the rank of apparition (Appendix C.3), be the least k ≥ 1 with p ∣ F\_k. Then a primitive divisor of F\_k is exactly a prime p with z(p) = k. In both cases primitive divisors of different terms are different primes.

**Fibonacci and Lucas numbers.** Let α = (1 + √5)/2 and β = (1 − √5)/2, so that αβ = −1, F\_n = (α^n − β^n)/√5, and the Lucas numbers are L\_n = α^n + β^n, for n ≥ 0. For m ≥ k ≥ 0,

- (I) F\_(m+k) + F\_(m−k) is F\_m L\_k if k is even, and L\_m F\_k if k is odd.

Indeed α^(−k) = (−1)^k β^k and β^(−k) = (−1)^k α^k, so √5 (F\_(m+k) + F\_(m−k)) = α^m (α^k + (−1)^k β^k) − β^m (β^k + (−1)^k α^k). This is (α^m − β^m)(α^k + β^k) for even k, and (α^m + β^m)(α^k − β^k) for odd k. Two cases are used in the proofs: k = 1 gives L\_m = F\_(m+1) + F\_(m−1), and k = m gives F\_(2m) = F\_m L\_m, since F\_0 = 0.

*Sorting the sums.* Let 2 ≤ j ≤ i. In every case but one, the sum F\_i + F\_j is a product of Fibonacci and Lucas numbers, or twice a Fibonacci number:

- i − j even: (I) with m = (i + j)/2 and k = (i − j)/2;
- j = 2: F\_2 = 1 = F\_1, so F\_i + 1 is F\_i + F\_2 or F\_i + F\_1, whichever has an even difference of indices, and (I) applies;
- i − j = 1: F\_(j+1) + F\_j = F\_(j+2);
- i − j = 3: F\_(j+3) + F\_j = 2F\_(j+2), since F\_(j+3) = F\_(j+2) + F\_(j+1) and F\_(j+1) + F\_j = F\_(j+2).

The other sums, with i − j odd and at least 5 and j ≥ 3, we call *generic*. No product formula for them is known to us, and none is used. The sorting serves only to describe the computations (Appendix D.3). The proofs below use only (I).

### D.2 Bounds

**Proposition (reach for sparse sets; parts (2) and (3) via Bang, Zsigmondy and Carmichael; C72).**

1. P(E\_K) = {2} ∪ {p : ord\_p(2) = 2c for some 1 ≤ c ≤ K}. Hence r₂(K) = 1 + ν\_1 + … + ν\_K.
2. Let B(K) be the sum of log(2^m + 1)/log(2m + 1) over 1 ≤ m ≤ K. Then r₂(K) = K + 1 for K = 1, 2, and K ≤ r₂(K) ≤ 1 + B(K) for K ≥ 3. Moreover B(K) = (log 2/2 + o(1)) K²/log K as K → ∞. In terms of N = 2^K, log₂ N ≤ r₂(K) ≤ (1 + o(1)) (log N)²/(2 log 2 · log log N).
3. For n ≥ 12, r\_F(n) ≥ (n − 4) + h(n), where h(n) is the number of integers m with n/2 < m < n. Of these primes, n − 4 divide elements of E\_n. In particular r\_F(n) ≥ 3n/2 − 5.
4. Let W(X) be the largest w such that the product of the first w primes is at most X. Then r\_F(n) ≤ |D(E\_n)| · W(2F\_n) ≤ ((n − 1)(n + 2)/2) · W(2F\_n), and the right side is at most (log α/2 + o(1)) n³/log n as n → ∞. In terms of N = F\_n, this is O((log N)³/log log N).
5. E\_K is pinned. The profile class of 2 is {2}, and two odd primes p ≠ q in P(E\_K) are in one class exactly when ord\_p(2) = ord\_q(2) = 2c, v\_p(2^c + 1) = v\_q(2^c + 1) and c · min(p, q) > K. Hence ρ₂(K) is 1 plus the number of odd primes in P(E\_K) that share their class with no other prime.
6. For every set E of positive integers and every N ≥ 1, ρ\_E(N) ≤ |P(E ∩ \[1, N\])|.

*Proof of (1).* An element of E\_K + E\_K is 2^a + 2^b with 0 ≤ a ≤ b ≤ K. It is 2^(a+1) if a = b, and 2^a(2^m + 1) with m = b − a ≥ 1 and a + m ≤ K if a < b. Taking a = 0 shows that 2^m + 1 = 1 + 2^m lies in D for every 1 ≤ m ≤ K; this uses 1 ∈ E\_K. The elements of E\_K are powers of 2, so the odd primes in reach are those that divide 2^m + 1 for some 1 ≤ m ≤ K. If an odd prime p divides 2^m + 1, then 2^(2m) ≡ 1 and 2^m ≡ −1 ≢ 1 mod p, so ord\_p(2) divides 2m but not m. An odd divisor of 2m divides m, so ord\_p(2) is even, say 2c, and c divides m, so c ≤ K. Conversely, if ord\_p(2) = 2c with c ≤ K, then (2^c)² ≡ 1 and 2^c ≢ 1 mod p, so 2^c ≡ −1 and p divides 2^c + 1. Finally, 2 = 1 + 1 lies in D. ∎

*Proof of (2).* Lower bound. The prime 3 has order 2, so ν\_1 ≥ 1. For m ≥ 2 with m ≠ 3, 2m ≥ 4 and 2m ≠ 6, so 2^(2m) − 1 has a primitive divisor by (a), and that is a prime of order 2m; so ν\_m ≥ 1. (For m = 3 there is none: 2⁶ − 1 = 3²·7, and 3 and 7 have orders 2 and 3.) So for K ≥ 3, (1) gives r₂(K) ≥ 1 + (K − 1) = K. For K = 1, 2: the primes of order 2 divide 2² − 1 = 3, and those of order 4 divide 2⁴ − 1 = 15, so ν\_1 = ν\_2 = 1, with the primes 3 and 5, and r₂(K) = K + 1.

Upper bound. If ord\_p(2) = 2m, then 2m divides p − 1 by Fermat's little theorem, so p ≥ 2m + 1, and p divides 2^m + 1, as in the proof of (1). So the product of the ν\_m primes of order 2m divides 2^m + 1, and (2m + 1)^(ν\_m) ≤ 2^m + 1. Hence ν\_m ≤ log(2^m + 1)/log(2m + 1), and (1) gives r₂(K) ≤ 1 + B(K).

Asymptotics. Since 0 < log(2^m + 1) − m log 2 ≤ 2^(−m) and log(2m + 1) > 1, B(K) differs from log 2 · B₁(K) by less than 1, where B₁(K) is the sum of m/log(2m + 1) over 1 ≤ m ≤ K. Put K₀ = K/(log K)². The terms with m ≤ K₀ are each at most K₀, so they add up to at most K₀² = K²/(log K)⁴. For K₀ < m ≤ K, log(2m + 1) lies between log K − 2 log log K and log(3K), so it is (1 + o(1)) log K, and these m add up to (1 + o(1)) K²/2. So B₁(K) = (1 + o(1)) K²/(2 log K), and B(K) = (log 2/2 + o(1)) K²/log K. With K = log N/log 2, log K = (1 + o(1)) log log N, which gives the form in terms of N. ∎

*Proof of (3).* For 3 ≤ k ≤ n with k ≠ 6, 12, F\_k has a primitive divisor by (b), a prime of rank k that divides F\_k ∈ E\_n. For n ≥ 12 this gives n − 4 primes, different because their ranks are. Now let n/2 < m < n. Then m − 1 ≥ 6 and m + 1 ≤ n, so F\_(m−1) and F\_(m+1) lie in E\_n, and L\_m = F\_(m+1) + F\_(m−1) lies in D(E\_n). Since 2m > n ≥ 12, F\_(2m) has a primitive divisor p, of rank 2m. Since F\_(2m) = F\_m L\_m and p does not divide F\_m, p divides L\_m. Its rank 2m exceeds n, so p is none of the first n − 4 primes, and different m give different ranks. This gives h(n) further primes. Finally h(n) is n/2 − 1 for even n and (n − 1)/2 for odd n, so (n − 4) + h(n) ≥ 3n/2 − 5. ∎

*Proof of (4).* E\_n has n − 1 elements, so D(E\_n), which consists of the elements of E\_n and the sums a + b with a ≤ b, has at most (n − 1) + (n − 1)n/2 = (n − 1)(n + 2)/2 elements. Each of them is at most 2F\_n. A number with w distinct prime factors is at least the product of the first w primes, so ω(d) ≤ W(2F\_n) for every d ∈ D(E\_n). Every prime in reach divides some d, so r\_F(n) is at most the sum of ω(d) over D(E\_n), which gives the first two inequalities. The product of the first w primes is at least w! ≥ (w/e)^w, so w = W(X) satisfies w(log w − 1) ≤ log X, and hence W(X) ≤ (1 + o(1)) log X/log log X as X → ∞. Since |β| < 1, log(2F\_n) = (1 + o(1)) n log α and log log(2F\_n) = (1 + o(1)) log n. With (n − 1)(n + 2)/2 = (1 + o(1)) n²/2, this gives the bound (log α/2 + o(1)) n³/log n. With N = F\_n, n = (1 + o(1)) log N/log α, which gives the form in terms of N. ∎

*Proof of (5).* Every φ ∈ G\_(E\_K) fixes 1, and it fixes 2 by Lemma 3, so it fixes every 2^k: E\_K is pinned. By Lemma 5, G\_(E\_K) is the product of Sym(C) over the profile classes C, so a prime is fixed by all of G\_(E\_K) exactly when its class has only one element. The primes outside reach have the zero profile, and there are infinitely many of them; a prime in reach has a nonzero profile. So ρ₂(K) is the number of primes in P(E\_K) that are alone in their class, and it remains to find the classes in P(E\_K).

The prime 2 is alone in its class, since 2 ∈ D and every odd prime has valuation 0 at 2. By the proof of (1), every element of D is 2^j or 2^a(2^m + 1) with 1 ≤ m ≤ K, and every 2^m + 1 with 1 ≤ m ≤ K lies in D. For an odd prime p, v\_p(2^j) = 0 and v\_p(2^a(2^m + 1)) = v\_p(2^m + 1). So two odd primes have the same profile exactly when they have the same valuation at 2^m + 1 for every 1 ≤ m ≤ K. Let p be an odd prime in reach, with ord\_p(2) = 2c, so that c ≤ K by (1). Then v\_p(2^m + 1) > 0 exactly when m is an odd multiple of c (Section 3.3, Powers of 2). So c is the least m ≤ K with v\_p(2^m + 1) > 0, and two odd primes with the same profile have the same order. Now let p and q both have order 2c. For m = ck with k odd, lifting the exponent (Section 3.3, Powers of 2) gives v\_p(2^(ck) + 1) = v\_p(2^c + 1) + v\_p(k), and the same for q. So p and q have the same profile exactly when v\_p(2^c + 1) = v\_q(2^c + 1) and v\_p(k) = v\_q(k) for every odd k ≤ K/c. If p ≤ K/c, the odd number k = p gives v\_p(p) = 1 ≠ 0 = v\_q(p), and likewise if q ≤ K/c. If both exceed K/c, then v\_p(k) = v\_q(k) = 0 for every k ≤ K/c. ∎

*Proof of (6).* E ∩ \[1, N\] is finite, so its reach is finite. By Lemma 4, G\_(E ∩ \[1, N\]) contains Sym(P ∖ P(E ∩ \[1, N\])), and P ∖ P(E ∩ \[1, N\]) is infinite, so each of its primes is moved by some transposition. So every prime fixed by all of G\_(E ∩ \[1, N\]) is in reach. ∎

*Remarks.* Let p < q be primes of order 2c with v\_p(2^c + 1) = v\_q(2^c + 1). By (1), both enter reach at K = c, that is, at N = 2^c. By (5), they share a class for c ≤ K < cp, and they are separated from K = cp on, at N = 2^(cp). The pair 29, 113 is an example. Since 2¹⁴ + 1 = 5·29·113, 2¹⁴ ≡ −1 modulo 29 and modulo 113, so the order of 2 modulo each divides 28 but not 14. It is therefore 4 or 28, and 2⁴ = 16 is ≢ 1 modulo both, so it is 28. Both valuations are 1, so 29 and 113 share a class from N = 2¹⁴ on, and are separated at N = 2⁴⁰⁶. By (5), a prime p of order 2c is alone in its class once K ≥ cp, in line with G\_E = Sym(Q′) for the whole set (Section 3.3, Powers of 2), which fixes every prime in reach.

Equality in (6) holds at every N for the primes and the squares, where every prime in reach is fixed (Section 3.2). For the two sets here it fails in the computed range (Appendix D.3). The bound (4) uses only the size of the elements of D(E\_n), and nothing about how the sums factor.

### D.3 Computed values

**Computation (reach for K, n ≤ 60; C74), with evidence for the rate (C73).** `scripts/reach.py` computes the reach and the fixed primes of E\_K = {1, 2, …, 2^K} for K ≤ 60 and of E\_n = {F\_2, …, F\_n} for n ≤ 60, in the notation above, and writes `results/reach.json` with the commit hash. Both truncations are pinned: E\_K by (5) of the Proposition (reach for sparse sets), and E\_n by the induction for the Fibonacci numbers in Appendix C.3, which uses only F\_2, …, F\_n. So the fixed primes are those alone in their profile class (Lemma 5). `pinned.pinned_primes`, which finds moving symmetries directly and does not use Lemma 5, gives the same counts on all 118 truncations with K ≥ 1 and n ≥ 3. The values of claim C74 are these: r₂(60) = 99 and ρ₂(60) = 29; r₂(40) = 58 and ρ₂(40) = 25, where F\_60 ≈ 1.55 · 10¹² lies between 2⁴⁰ and 2⁴¹; r\_F(60) = 906, of which 784 primes divide only generic sums, and ρ\_F(60) = 609. For 20 ≤ K ≤ 60, r₂(K)/(K log K) lies between 0.359 and 0.408. Within the range, ρ₂(K) < r₂(K) exactly for K ≥ 14, and ρ\_F(n) < r\_F(n) exactly for n = 20 and n ≥ 23. The bounds of the Proposition (reach for sparse sets) hold on the whole range; that is a sanity check, not part of their proofs. As evidence about the rate (claim C73) the range is short: r₂(60) = 99 lies much closer to the lower bound 60 than to the upper bound, about 301, but a range this short says nothing certain about the true order.

At K = 14, the primes 29 and 113, from 2¹⁴ + 1 = 5·29·113, are in reach but not fixed. For the Fibonacci numbers up to 10⁵ there are four such primes.

We found no source that settles which end of the bounds is the truth. The search was limited: four web searches found no result on the order of the number of primes p with ord\_p(2) ≤ x.

## References

- Abrahão, F. S., Hernández-Orozco, S., Kiani, N. A., Tegnér, J., Zenil, H. (2024). [Assembly theory is an approximation to algorithmic complexity based on LZ compression that does not explain selection or evolution](https://arxiv.org/abs/2403.06629). arXiv:2403.06629.
- Babai, L., Erdős, P., Selkow, S. M. (1980). [Random graph isomorphism](https://old.renyi.hu/~p_erdos/1980-35.pdf). *SIAM J. Comput.* 9(3), 628–635.
- Balog, A. (1992). Linear equations in primes. *Mathematika* 39(2), 367–378. https://doi.org/10.1112/S0025579300015096
- Banakh, T., Spirito, D., Turek, S. (2021). The Golomb space is topologically rigid. *Comment. Math. Univ. Carolin.* 62(3). https://doi.org/10.14712/1213-7243.2021.023
- Banakh, T., Stelmakh, Ya., Turek, S. (2021). The Kirch space is topologically rigid. *Topology Appl.* 304, 107782. https://doi.org/10.1016/j.topol.2021.107782
- Bang, A. S. (1886). Taltheoretiske undersøgelser. *Tidsskrift for Mat.* 4, 70–78, 130–137. (Not read; the statement used, for 2^n − 1, was checked as a case of Yabuta 2001, Theorem 1.)
- Banks, W. D., Freiberg, T., Turnage-Butterbaugh, C. L. (2015). Consecutive primes in tuples. *Acta Arith.* 167(3), 261–266. https://doi.org/10.4064/aa167-3-4
- Bateman, P. T., Jockusch, C. G., Woods, A. R. (1993). [Decidability and undecidability of theories with a predicate for the primes](https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/decidability-and-undecidability-of-theories-with-a-predicate-for-the-primes/58C09C04699689A1CFA6FB750600F298). *J. Symbolic Logic* 58, 672–687.
- Beck, J. (1969). Distributive laws. In *Seminar on Triples and Categorical Homology Theory*, Lecture Notes in Mathematics 80, Springer. See [nLab: distributive law](https://ncatlab.org/nlab/show/distributive+law).
- Bès, A., Richard, D. (1998). [Undecidable extensions of Skolem arithmetic](https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/undecidable-extensions-of-skolem-arithmetic/652C70229877D78E1ABE445B4491D912). *J. Symbolic Logic* 63(2), 379–401.
- Bost, J.-B., Connes, A. (1995). [Hecke algebras, type III factors and phase transitions with spontaneous symmetry breaking in number theory](https://portal.mardi4nfdi.de/wiki/Publication:1906920). *Selecta Mathematica (N.S.)* 1, 411–457.
- Carmichael, R. D. (1913). On the numerical factors of the arithmetic forms α^n ± β^n. *Ann. of Math.* (2) 15, 30–70. (Not read; the statement used, for the Fibonacci numbers, was checked as a case of Yabuta 2001, Theorem 1.)
- Cegielski, P., Richard, D. (2013). [Notes on Alan Woods's results on successor and coprimality](https://www.lacl.fr/cegielski/papers/Cegielski_R_2013.pdf) (PDF).
- Chen, K.-K., Chen, Y.-G. (2010). [On f(p) + f(q) = f(p + q) for all odd primes p and q](https://publi.math.unideb.hu/paper/1460/download/10_5486_PMD_2010_4417.pdf). *Publ. Math. Debrecen* 76(4), 425–430.
- Chung, P. V. (1996). Multiplicative functions satisfying the equation f(m² + n²) = f(m²) + f(n²). *Math. Slovaca* 46, 165–171.
- Chung, P. V., Phong, B. M. (1999). Additive uniqueness sets for multiplicative functions. *Publ. Math. Debrecen* 55, 237–243.
- Connes, A., Consani, C. (2014). [The arithmetic site](https://arxiv.org/abs/1405.4527). *C. R. Math. Acad. Sci. Paris* 352, 971–975.
- Doignon, J.-P. (2016). [Any finite group is the group of some binary, convex polytope](https://arxiv.org/abs/1602.02987). arXiv:1602.02987.
- Durkan, B. (2026). [On the Hardy–Ramanujan theorem](https://arxiv.org/abs/2310.14760v2). arXiv:2310.14760v2 (preprint).
- Engler, M., Zayton, B. (2026). [Rigid theories](https://arxiv.org/abs/2611.16067). arXiv:2611.16067.
- Frucht, R. (1939). Herstellung von Graphen mit vorgegebener abstrakter Gruppe. *Compositio Math.* 6, 239–250.
- Goralčík, P., Koubek, V. (1985). Minimal group-universal varieties of semigroups. *Algebra Universalis* 21. https://doi.org/10.1007/BF01187561
- Green, B., Tao, T. (2008). The primes contain arbitrarily long arithmetic progressions. *Ann. of Math.* 167(2), 481–547. https://doi.org/10.4007/annals.2008.167.481
- Green, B., Tao, T. (2010). Linear equations in primes. *Ann. of Math.* 171(3), 1753–1850. https://doi.org/10.4007/annals.2010.171.1753
- Green, B., Tao, T. (2012). The Möbius function is strongly orthogonal to nilsequences. *Ann. of Math.* 175(2), 541–566. https://doi.org/10.4007/annals.2012.175.2.3
- Green, B., Tao, T., Ziegler, T. (2012). An inverse theorem for the Gowers U^(s+1)\[N\]-norm. *Ann. of Math.* 176(2), 1231–1372. https://doi.org/10.4007/annals.2012.176.2.11
- Grohe, M., Kersting, K., Mladenov, M., Selman, E. (2014). [Dimension reduction via colour refinement](https://arxiv.org/abs/1307.5697). In *Algorithms – ESA 2014*, Lecture Notes in Computer Science, Springer, 505–516. https://doi.org/10.1007/978-3-662-44777-2_42. (Theorem 4.1 is numbered as in arXiv:1307.5697v2.)
- Hardy, G. H., Ramanujan, S. (1917). [The normal number of prime factors of a number n](https://ramanujan.sirinudi.org/Volumes/published/ram35.pdf). *Quart. J. Math.* 48, 76–92. (Read in a retyped copy of Ramanujan's *Collected Papers*, no. 35; not compared with a scan.)
- Hasse, H. (1966). Über die Dichte der Primzahlen p, für die eine vorgegebene ganzrationale Zahl a ≠ 0 von gerader bzw. ungerader Ordnung mod p ist. *Math. Ann.* 166(1), 19–23. https://doi.org/10.1007/BF01361432 (Not read; cited through Moree's survey, §9.2 and §9.4.3, and Pappalardi 2015, p. 385.)
- Kátai, I. (2000). [Continuous homomorphisms as arithmetical functions, and sets of uniqueness](https://rd.springer.com/chapter/10.1007/978-3-0348-7023-8_11). In *Number Theory*, Birkhäuser.
- Lengyel, T. (1995). The order of the Fibonacci and Lucas numbers. *Fibonacci Quarterly* 33, 234–239. (The valuation formula used above.)
- Letelier, J.-C., Soto-Andrade, J., Guíñez Abarzúa, F., Cornish-Bowden, A., Cárdenas, M. L. (2006). [Organizational invariance and metabolic closure: analysis in terms of (M,R) systems](https://pleiad.cl/_media/bic2007/papers/jtb_closurerosen.pdf). *J. Theoretical Biology* 238, 949–961.
- Maurin, F. (1997). [The theory of integer multiplication with order restricted to primes is decidable](https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/theory-of-integer-multiplication-with-order-restricted-to-primes-is-decidable/44FF4D5D1B5A054B18123DAB8EB06961). *J. Symbolic Logic* 62(1), 123–130. https://doi.org/10.2307/2275735
- Maynard, J. (2016). Dense clusters of primes in subsets. *Compositio Math.* 152(7), 1517–1554. https://doi.org/10.1112/S0010437X16007296
- Meng, Y. (2026). [Rigidity and homeomorphism groups of arithmetic progression topologies](https://arxiv.org/abs/2611.37289). arXiv:2611.37289.
- Moree, P. [Artin's primitive root conjecture – a survey](https://arxiv.org/abs/math/0412262). arXiv:math/0412262. (§9.2 and §9.4.3, for Hasse's densities 7/24 and 17/24.)
- Moree, P., Sury, B. (2007). [Primes in a prescribed arithmetic progression dividing the sequence a^k + b^k](https://arxiv.org/abs/math/0703925). *Int. J. Number Theory* 5 (2009), 641–665; arXiv:math/0703925.
- Nair, M. (1982). On Chebyshev-type inequalities for primes. *Amer. Math. Monthly* 89(2), 126–129. (Not read; the argument credited to it is given in full in Appendix C.)
- Nieuwveld, J. (2026). [On Presburger arithmetic expanded with prime numbers](https://arxiv.org/abs/2611.32977). arXiv:2611.32977 (preprint).
- Pappalardi, F. (2015). [Divisibility of reduction in groups of rational numbers](https://www.ams.org/mcom/2015-84-291/S0025-5718-2014-02872-X/). *Math. Comp.* 84, 385–407.
- Park, P.-S. (2016). [k-additive uniqueness of the set of squares for multiplicative functions](https://arxiv.org/abs/1612.00897). arXiv:1612.00897.
- Park, P.-S. (2017). [Multiplicative functions which are additive on triangular numbers](https://ar5iv.labs.arxiv.org/html/1710.04798). arXiv:1710.04798.
- Park, P.-S. (2020). [Additive uniqueness of PRIMES − 1 for multiplicative functions](https://arxiv.org/abs/1708.03037). *Int. J. Number Theory*.
- Park, P.-S. (2026). [The Fibonacci numbers are not an additive uniqueness set for multiplicative functions](https://arxiv.org/abs/2609.08137). arXiv:2609.08137 (preprint).
- Perucca, A. (2010). On the problem of detecting linear dependence for products of abelian varieties and tori. *Acta Arith.* 142(2), 119–128. https://doi.org/10.4064/aa142-2-2; [arXiv:0811.1495](https://arxiv.org/abs/0811.1495).
- Ramana, M. V., Scheinerman, E. R., Ullman, D. (1994). Fractional isomorphism of graphs. *Discrete Math.* 132, 247–265. https://doi.org/10.1016/0012-365X(94)90241-0
- Robbins, H. (1955). A remark on Stirling's formula. *Amer. Math. Monthly* 62(1), 26–29.
- Robinson, J. (1949). Definability and decision problems in arithmetic. *J. Symbolic Logic* 14, 98–114.
- Schinzel, A., Sierpiński, W. (1958). [Sur certaines hypothèses concernant les nombres premiers](https://eudml.org/doc/206115). *Acta Arith.* 4(3), 185–208. https://doi.org/10.4064/aa-4-3-185-208. Correction: [*Acta Arith.* 5 (1959), 259](https://eudml.org/doc/206406).
- Sharma, A., Czégel, D., Lachmann, M., Kempes, C. P., Walker, S. I., Cronin, L. (2023). [Assembly theory explains and quantifies selection and evolution](https://pmc.ncbi.nlm.nih.gov/articles/PMC10567559). *Nature*.
- Sichler, J., Trnková, V. (1992). Automorphisms of semirings and of their reducts. *Period. Math. Hungar.* 24. https://doi.org/10.1007/BF02330876
- Spiro, C. A. (1992). Additive uniqueness sets for arithmetic functions. *J. Number Theory* 42, 232–246.
- Tinhofer, G. (1986). Graph isomorphism and theorems of Birkhoff type. *Computing* 36, 285–300. https://doi.org/10.1007/BF02240204. (Cited through Ramana, Scheinerman and Ullman 1994; not read.)
- Waldschmidt, M. [Open Diophantine problems](https://arxiv.org/abs/math/0312440). arXiv:math/0312440.
- Yabuta, M. (2001). A simple proof of Carmichael's theorem on primitive divisors. *Fibonacci Quarterly* 39(5), 439–443. (Theorem 1, Carmichael's theorem for real Lucas sequences, is the statement used in Appendix D.)
- Zsigmondy, K. (1892). Zur Theorie der Potenzreste. *Monatsh. Math. Phys.* 3, 265–284. (Not read; only the case 2^n − 1 is used, checked as a case of Yabuta 2001, Theorem 1.)
