# Residue classes and rigidity: C24 (discovery notes, 2026-12-31)

Status: pre-registration. Claims from C82 on (CONJECTURE). Discovery session: this draft adds rows to `claims.md`, a script and tests; it does not edit the note or raise any tier, C24's included.

*Status update, added after the pre-registration section was committed (03e80f9; this paragraph is the only change above the notation):* the proofs, checks and extensions are below, as rows C82–C90, all CONJECTURE. A claim-reviewer review (reviews/2026-12-31-proof-C82-C90.md) derived Theorem 1 independently from the note's definitions and found Theorems 1–9 sound. Its nine findings concern one check without power and the text; all are fixed. The fixes have not been re-read by the reviewer. No human read yet.

*Update 2026-12-31 (integration):* Sections 1 to 9 are in the note: 3.2 (Theorems 1, 1′, 4 and 8), 3.3 and Appendix C.3 (Theorems 3 and 5), 3.5 (Theorems 6 and 7), 3.6 (Theorem 2), 4.3 and Appendix C.6 (Theorem 9). The note writes R′_m for R*_m. Added the same day, at the author's request: what the count gives for the squares, the powers of 2 and the Fibonacci numbers (Section 5) is a Remark in Appendix C.3 (C92); the first item of Section 10 is a Proposition in 6.2 (C91); its second item is in 6.4 as a question with a plan, not as a result. The exact values of ν_p for the triangular numbers in Section 5 are not in the note. Where this draft and the note differ, the note is current. Literature: reviews/2026-12-31-literature-C82-C90.md.

## Pre-registration

This section is not edited after its commit. Later sections may only add to it.

### What is and is not pre-registered

The candidate theorem and its proof were found **before** this session (2026-12-31, not independently read). They are not predictions. While reading the note for this session, and before writing this section, I also re-derived the proof by hand and worked out by hand most of the answers to the extension questions; those are listed below as "derived before". So only the following is pre-registered: the finite checks, their designs and pass conditions, and the way the extensions will be marked. No computation about this theorem had been run when this section was committed.

### Candidate theorem (given)

Let E ⊆ ℕ⁺ meet every residue class modulo every odd prime. Then S_E = {id}. So G_E is trivial, and G_F is trivial for every F ⊇ E.

Proof, as given. Let φ = φ_σ ∈ S_E. By Lemma 3, σ(2) = 2. For a prime p and a ∈ E put N_p(a) = {b ∈ E : p ∣ a + b}. (i) If p is odd, N_p(a) takes exactly p different values as a runs over E. (ii) With q = σ(p), p ∣ a + b iff q ∣ φ(a) + φ(b), so N_p(a) depends only on φ(a) mod q and takes at most q values; hence p ≤ σ(p). (iii) A permutation σ of the primes with σ(p) ≥ p for every p is the identity, by induction on p.

Candidate corollaries. A: C24 as now stated. B: primes, odd primes and primes − 1 are rigid by Dirichlet's theorem alone.

### Attempt to refute (Task 2)

- Re-derive (i)–(iii) from the definitions in Section 2.1. Points to settle: a = b; the class 0; p = 2; E empty; where infinitely many primes are used.
- For each set in the repo with nontrivial G_E (C10, C14, C19, C32, C37, C40, C42, C69), exhibit a class modulo some odd prime that it misses, from its construction and not from the theorem. **If one of them misses none, the theorem is refuted: stop and report.**

### Finite checks (sanity checks, not evidence for the proof)

ν_m(E) is the number of different sets N_m(a) = {b ∈ E : m ∣ a + b}, a ∈ E.

- **K1.** For every φ_σ ∈ H_E (`brute.H`, which does not use refinement) and every prime p ∈ P(E): ν_p(E) = ν_σ(p)(E). Also ν_m(E) = ν_φ(m)(E) for m = p², and for m = pr with p, r ∈ P(E). Sets: all 2- and 3-element subsets of [1, 24], and 60 seeded random 4-element subsets of [1, 60]. Pass: no failure. The number of nonidentity φ and of pairs with σ(p) ≠ p is reported, since the check is empty on the identity.
- **K2.** For every φ in the truncated S_E (`wide.search(E, bound, invariant=False)`): if E meets every class mod p, then σ(p) ≥ p; and ν_m(E) ≤ φ(m) for m = p, p². Sets: {11, 15, 49}, all 3-element subsets of [1, 20], and 60 seeded random 5-element subsets of [1, 40]; bound 60. Pass: no failure. The number of cases with σ(p) ≠ p although every class is hit is reported.
- **K3 (control: the check can fail).** In the same runs, count the cases σ(p) < p for a prime p with a missed class. If there is none, K2 has no power and this is reported.
- **K4.** {11, 15, 49} meets every class mod 3, and some φ ∈ S_E moves 3 to 5. So "σ(p) = p" is false for finite E, and no test asserts it.

Seed 2026123101. If a set makes a search too slow, it is dropped and named, not silently skipped. Output: `results/residue.json`, with commit hash and parameters.

### Extensions (Task 5)

Each is marked proved, open or false. Derived before (by hand, to be written out and attacked):

1. *The prime 3 is not needed*: σ(2) = 2 gives σ(3) ≥ 3. Every prime p ≥ 5 is needed: {n ≡ 1 mod 3p}.
2. *Counting modulo prime powers.* ν_m(E) ≤ φ(m) for every m, so σ(p)^k ≥ ν_(p^k)(E). A set that misses classes mod p can still give σ(p) ≥ p. Expected: this settles triangular numbers, primes p ≡ 1 mod 4 for the squares, and p ∉ Q′ for the powers of 2. For the Fibonacci numbers I expect no saving over C11.
3. *p_n.* Expected sufficient condition: Σ p_n = ∞ on every class mod every prime p ≥ 5. Without it: p_n = 1/n on n ≡ 1 mod 15 and 0 elsewhere.
4. *Thin sets.* Expected: simpler than C59, and S_E = {id} instead of G_E = {id}.
5. *Q4.* Expected answer: yes, with E = {n ≡ 3 mod 45}, for which S_E = {id, (3 5)} and φ(3) = 5 ∉ E.
6. *Section 6.* Expected: every prescribed finite family of disjoint finite sets of odd primes occurs as the nontrivial classes of a G_E, on the given primes (the strong form, for finite support).
7. *Density.* Expected: upper density above 1/2 forces S_E = {id}; nonrigid sets come arbitrarily close to density 1/4.

An expected item that does not survive writing out is reported as open or false, not dropped.

### Literature (Task 6)

Limited search, to be recorded with its queries: additive uniqueness sets and residue classes; completely multiplicative functions additive on a set. Nothing is called new on this basis.

### Rows

From C82 on, all CONJECTURE, "proof in draft, review pending", with tests named after their IDs. Row C24 gets a pointer in Status only.

---

*Everything below was added after the pre-registration was committed (03e80f9).*

## Notation

E ⊆ ℕ⁺ is nonempty, φ = φ_σ ∈ S_E, and D = E ∪ (E + E). S_E requires φ(a + b) = φ(a) + φ(b) for all a, b ∈ E, the case a = b included (Section 2.1). For m ≥ 1 and a ∈ E:

- N_m(a) = {b ∈ E : m ∣ a + b}, and ν_m(E) is the number of different sets N_m(a), a ∈ E;
- R_m(E) ⊆ Z/m is the set of classes that E meets, and R*_m(E) = {c ∈ R_m(E) : −c ∈ R_m(E)}.

## 1. The counting lemma

**Lemma R.** Let m ≥ 1.

- (a) ν_m(E) ≤ φ(m) for every φ ∈ S_E.
- (b) ν_φ(m)(E) = ν_m(E) for every φ ∈ G_E.
- (c) ν_m(E) = |R*_m(E)|, plus 1 if R*_m(E) ≠ R_m(E). So ν_m(E) = m if and only if E meets every class mod m.

*Proof.* For positive integers x, y: x ∣ y iff φ(x) ∣ φ(y), because φ and φ⁻¹ = φ_(σ⁻¹) are completely multiplicative bijections of ℕ⁺. So for a, b ∈ E,

  m ∣ a + b ⟺ φ(m) ∣ φ(a + b) = φ(a) + φ(b).  (1)

(a) By (1), N_m(a) = {b ∈ E : φ(b) ≡ −φ(a) mod φ(m)}. This depends only on the class of φ(a) mod φ(m), and there are φ(m) classes.

(b) If φ(E) = E, (1) says that φ maps N_m(a) onto N_φ(m)(φ(a)). As a runs over E, so does φ(a), and φ is injective, so the two families of sets have the same size.

(c) N_m(a) = {b ∈ E : b ≡ −a mod m} depends only on the class c of a. It is nonempty iff c ∈ R*_m. For different c ∈ R*_m the sets are nonempty and disjoint, so they are different; for c ∈ R_m ∖ R*_m they are all empty. If ν_m = m, then either |R*_m| = m, or |R*_m| = m − 1 and R*_m ≠ R_m. The second is impossible: then R_m would be all of Z/m, which gives R*_m = R_m. ∎

**Lemma I.** Let σ be a permutation of the primes and x ≥ 1 an integer with σ(p) ≥ p for every prime p > x. Then σ fixes every prime p > x, and maps {p ≤ x} onto itself. In particular (x = 1), if σ(p) ≥ p for every p, then σ = id.

*Proof.* Let y ≥ x. If σ(q) ≤ y, then q ≤ y: otherwise q > y ≥ x gives σ(q) ≥ q > y. So σ⁻¹ maps the finite set {p ≤ y} into itself, hence onto itself. For a prime p > x, take y = p and y = p − 1 ≥ x: σ preserves {≤ p} and {≤ p − 1}, so σ(p) = p. ∎

The lemma uses that σ is onto: a shift of the primes, σ(p) = the next prime, satisfies σ(p) ≥ p and is injective.

## 2. The theorem

**Theorem 1 (C82).** Let E ⊆ ℕ⁺ meet every residue class modulo every prime p ≥ 5. Then S_E = {id}. So G_F is trivial for every F ⊇ E.

*Proof.* E is nonempty, so σ(2) = 2 by Lemma 3 (this is the pair a = b). Since σ is injective, σ(3) ≥ 3. For a prime p ≥ 5, Lemma R (c) and (a) give p = ν_p(E) ≤ σ(p). So σ(p) ≥ p for every p, and σ = id by Lemma I. For F ⊇ E, G_F ⊆ S_F ⊆ S_E. ∎

This is the candidate theorem with "odd prime" weakened to "prime p ≥ 5".

**Theorem 1′ (C82).** If E ≠ ∅ meets every class modulo every prime p > x, for some integer x ≥ 1, then every φ_σ ∈ S_E fixes every prime p > x. So S_E is finite. (Lemma R and Lemma I.) ∎

**No prime p ≥ 5 can be left out (C82).** Let q ≥ 5 be prime and E = {n ≥ 1 : n ≡ 1 mod 3q}. For a prime p ∉ {3, q}, 3q is invertible mod p, so E meets every class mod p. Elements of D are ≡ 1 or 2 mod 3q, so 3 and q divide none of them, and (3 q) ∈ G_E by Lemma 4. So the hypothesis at q alone cannot be dropped.

### The attempt to refute it

- *a = b.* S_E includes the pair (a, a), and N_m(a) includes b = a exactly when m ∣ 2a. (1) covers it. Nothing is lost if E meets a class in one element only.
- *The class 0.* If a ≡ 0 mod p, N_p(a) is the set of multiples of p in E, nonempty because it contains a. It is one of the p sets.
- *p = 2.* Lemma R holds for p = 2, but the theorem uses Lemma 3 instead, so nothing is asked of E mod 2. E may consist of odd numbers.
- *p = 3.* Not needed, by injectivity.
- *E = ∅* meets no class, and S_∅ is everything.
- *φ(E) ≠ E.* Only Lemma R (b) uses φ(E) = E; the theorem does not use (b).
- *Infinitely many primes.* Lemma I uses the inequality at every prime. For finite E there are always primes with a missed class (every p > |E|), and a prime with no missed class can move: for E = {11, 15, 49}, which meets every class mod 3, (3 5) ∈ S_E. The inequality σ(3) ≥ 3 holds there and gives no more.

**The sets in the repo with nontrivial G_E.** For each of the sets named in the task, a class modulo a prime p ≥ 5 that it misses, read off from its construction, without Theorem 1:

| Claim | E | Missed class |
| --- | --- | --- |
| C10 | powers of 2 | 0 mod 5 (0 mod every odd p) |
| C14 | {1} ∪ {m_n}, m_n = p_n q_n | −1 mod r, for r ∈ {p_k, q_k}, r ≥ 5. By the case check, r divides no m_n + 1, and 1 + 1 = 2 ≢ 0 |
| C19 | E in the monoid generated by b_1, …, b_k | 0 mod p for every p ∤ b_1⋯b_k |
| C32 | {e_i} ∪ {f_n} | 0 mod r_(1,1). By the Claim there, r_(1,1) divides no f_n; and e_i is a prime different from it. By (e), r_(1,1) > 5 |
| C37 | even perfect numbers | 0 mod 5: the residues lie in {1, 3} |
| C40, C41, C42 | {1} ∪ {f_n} | −1 mod p, for p ∈ C_k, p ≥ 5. By the case list, p divides no f_n + 1, and 1 + 1 = 2 ≢ 0. If some c_k ≥ 2, such a p exists |
| C69 | {1} ∪ {f_n} | the same; also 0 mod z for z ∈ Λ |

Other sets with nontrivial G_E in the note are finite (C6, C8, C16–C18, C36, …) and miss a class mod every p > |E|. Two more infinite examples are in drafts/2026-12-22-thin-rigid-sets.md, {n ≡ 1 mod 15} and {1} ∪ {2^(k_n)}; both miss 0 mod 5. So none refutes the theorem. The table also shows that the theorem has no converse: the C40 set with every c_k = 1 is rigid and misses −1 mod p for every p ∈ ⋃C_k; the squares, the triangular numbers and the Fibonacci numbers are rigid and miss classes too (the squares and the triangular numbers meet (p + 1)/2 classes mod p, and the Fibonacci numbers miss 4 mod 11).

## 3. Corollary A: random sets (C83)

**Theorem 2.** Put each n ≥ 1 in E independently with probability p_n.

- (a) If Σ_(n ≡ c mod p) p_n = ∞ for every prime p ≥ 5 and every class c mod p, then almost surely S_E = {id}. So almost surely G_F is trivial for every F ⊇ E.
- (b) If p_n is nonincreasing and Σ p_n = ∞, the hypothesis of (a) holds. **This is Conjecture C24.**
- (c) It is enough in (b) that Σ p_n = ∞ and, for some κ > 0 and n₀, p_n ≥ κ p_n′ whenever n₀ ≤ n ≤ n′ ≤ 2n.

*Proof.* (a) The events n ∈ E are independent, so by the second Borel–Cantelli lemma each class c mod p contains almost surely infinitely many elements of E. There are countably many pairs (p, c), so almost surely E meets every class modulo every p ≥ 5. Theorem 1 applies.

(b) Let m ≥ 1 and 1 ≤ r ≤ m. Since p_n is nonincreasing, p_(r+im) ≥ (1/m) Σ_(j=0)^(m−1) p_(r+im+j). Summing over i ≥ 0, Σ_i p_(r+im) ≥ (1/m) Σ_(n≥r) p_n = ∞.

(c) The same, with κ/m in place of 1/m, for the i ≥ 1 with r + im ≥ n₀: there r + im + j ≤ 2(r + im), since j < m ≤ r + im. ∎

"Almost surely" means that the event contains one of probability 1, the event that E meets every class; no measurability of {G_E = 1} is needed.

**What fails without a condition.** Σ p_n = ∞ alone is not enough, as the note says (p_n = 1 on the powers of 2). Two more examples:

- *A smooth rate on one class.* p_n = 1/n for n ≡ 1 mod 15 and 0 otherwise. Σ p_n = ∞. Every E of this kind has (3 5) ∈ G_E, if it is nonempty, since 3 and 5 divide no element of D. By Borel–Cantelli it meets every class mod every p ≥ 7 almost surely, so by Theorem 1′ almost surely S_E = G_E = {id, (3 5)}.
- *p_n > 0 for every n is not enough.* p_n = 1 on the powers of 2 and 2^(−n) elsewhere. With probability ∏(1 − 2^(−n)) > 0, over the n that are not powers of 2, E is the set of powers of 2 and G_E = Sym(Q′).

**Open.** For which sequences p_n is G_E trivial almost surely? The hypothesis of (a) is not necessary: a rigid set such as the primes, with p_n ∈ {0, 1}, meets some classes in one element, and Section 5 allows missed classes.

## 4. Corollary B: primes (C84)

**Theorem 3 (via Dirichlet's theorem).** S_E = {id} for E the primes, the odd primes, and the primes minus 1. So G_E is trivial for each.

*Proof.* Let p ≥ 5 be prime and c a class mod p.

- *Primes, odd primes.* If c ≠ 0, Dirichlet's theorem gives infinitely many primes ℓ ≡ c. If c = 0, take ℓ = p.
- *Primes minus 1.* If c ≠ −1, Dirichlet's theorem gives a prime ℓ ≡ c + 1. If c = −1, take ℓ = p: p − 1 ≡ −1.

Theorem 1 applies. ∎

*What this replaces.* For G_E, Dirichlet's theorem is enough where the note uses Chen–Chen (C12), Spiro and Park (part of C13). It does not reprove their theorems, which are about all multiplicative functions, not only the bijections φ_σ; here injectivity does the work.

## 5. Missed classes: counting modulo prime powers

For a prime p ≥ 5 let p⁻ be the prime before p.

**Theorem 4 (C85).** Suppose that for every prime p ≥ 5 there is k ≥ 1 with

  ν_(p^k)(E) > (p⁻)^k.  (2)

Then S_E = {id}.

*Proof.* E is nonempty, since otherwise ν = 0. As before σ(2) = 2 and σ(3) ≥ 3. For p ≥ 5, Lemma R (a) with m = p^k gives σ(p)^k = φ(p^k) ≥ ν_(p^k)(E) > (p⁻)^k. So σ(p) > p⁻, and σ(p) is prime, so σ(p) ≥ p. Lemma I applies. ∎

Two ways to get (2) (also C85):

- *Few missed classes.* If E misses s classes mod p, then ν_p(E) ≥ p − 2s + 1 for s ≥ 1. So (2) holds with k = 1 if 2s ≤ p − p⁻. In particular one missed class mod p never matters. *Proof.* R*_p is the complement of M ∪ −M, where M is the set of missed classes. If |M ∪ −M| = 2s, then M ∩ −M = ∅ and s ≥ 1, so −c is met for c ∈ M while c is missed; hence R*_p ≠ R_p and ν_p = p − 2s + 1. Otherwise |R*_p| ≥ p − 2s + 1. ∎
- *Positive measure.* Let cl_p(E) be the closure of E in Z_p. If X = cl_p(E) ∩ −cl_p(E) has Haar measure μ(X) > 0, then (2) holds for large k. *Proof.* Every class mod p^k that X meets lies in R*_(p^k)(E). There are at least p^k μ(X) of them, and (p/p⁻)^k μ(X) → ∞. ∎

**Theorem 5 (C86).** Let f ∈ ℚ[x] map the integers n ≥ n₀ into ℕ⁺, and let E = {f(n) : n ≥ n₀}. If f has a simple root in Z_p for every prime p ≥ 5, then S_E = {id}. In particular, for every s ≥ 3 with s ≠ 4, the s-gonal numbers P_s(n) = ((s − 2)n² − (s − 4)n)/2, n ≥ 1, have S_E = {id}. s = 3 is the triangular numbers.

*Proof.* Let r ∈ Z_p be a simple root and v = v_p(f′(r)) < ∞. By Taylor's formula, for large j and all x, y ∈ p^j Z_p, f(r + x) − f(r + y) = (x − y)(f′(r) + ε) with v_p(ε) > v, so v_p(f(r + x) − f(r + y)) = v_p(x − y) + v. With y = 0, f maps r + p^j Z_p into p^(j+v) Z_p. This is onto: for K > j + v, x runs over p^(K−v−j) classes mod p^(K−v), whose values are different mod p^K and lie in p^(j+v) Z_p / p^K, which has p^(K−v−j) elements; and the image is compact. The integers n ≥ n₀ are dense in Z_p and f is continuous, so cl_p(E) ⊇ p^(j+v) Z_p. This set is symmetric and has positive measure. So (2) holds for every p ≥ 5, and Theorem 4 applies. For P_s take r = 0: P_s′(0) = −(s − 4)/2 ≠ 0 for s ≠ 4. And P_s(n) ≥ 1 for n ≥ 1. ∎

### The four families of the pre-registration

- **Triangular numbers: proved** (Theorem 5, s = 3). Counting mod p alone is not enough. For an odd prime p, E meets (p + 1)/2 classes, and ν_p(E) = 2j + 2 for p = 8j + 1, 8j + 3, 8j + 5 and 2j + 4 for p = 8j + 7 (checked for p < 200 in `test_C86_families`; not used). So this gives an elementary proof of the triangular part of C13, without Chung–Phong.
- **Squares: proved, with one more step.** If p ≡ 1 mod 4, −1 is a square in Z_p, so cl_p(E) = −cl_p(E). It has positive measure, and σ(p) ≥ p. If p ≡ 3 mod 4, −1 is not a square mod p, so p^k ∣ a² + b² iff p^k divides both squares. Then N_(p^k)(a²) is ∅ or the set of all squares divisible by p^k, so ν_(p^k) = 2, and the count says nothing. But p² + 1 is 2 times a product of primes q ≡ 1 mod 4 (−1 is a square mod every odd q ∣ p² + 1, and p² + 1 ≡ 2 mod 4), so φ(p² + 1) ≥ p² + 1 by the first case and φ(2) = 2. Since 1, p² ∈ E, φ(p² + 1) = σ(p)² + 1. So σ(p) ≥ p. By Lemma I, S_E = {id}. This is C31's statement for all squares, by another route; C31's proof is as short and also covers the squares up to N. No row.
- **Powers of 2: the count recovers C10.** Let p be odd, d = ord_p(2). If d is even, ord_(p^k)(2) is even for every k, so −1, the only element of order 2 in the cyclic group (Z/p^k)^×, is a power of 2 and R*_(p^k) = R_(p^k). So ν_(p^k)(E) = ord_(p^k)(2) = d·p^max(0, k − w), with w = v_p(2^d − 1), and (2) holds for large k: σ(p) ≥ p. If d is odd, −1 is no power of 2 mod p, and ν_p(E) = 1. For φ ∈ G_E, Lemma R (b) shows that σ preserves Q′ = {p : d odd}, so it permutes the odd primes outside Q′ with σ(p) ≥ p, and fixes them (Lemma I, applied to the permutation that equals σ off Q′ and the identity on Q′). So G_E ⊆ Sym(Q′), and equality is Lemma 4. It still uses the order of 2 mod p^k, which is lifting the exponent. No row.
- **Fibonacci numbers: the count works but saves nothing.** For n even, F_(−n) = −F_n, and F is periodic mod p^k, so F_n mod p^k ∈ R*_(p^k) for even n. Let z be the rank of apparition of p. From F_(m+h) − F_(m−h) = F_h L_m for even h, F_(4zs) − F_(4zt) = F_(2z(s−t)) L_(2z(s+t)), and p ∤ L_(2z(s+t)), because L_m² ≡ 4 mod p when p ∣ F_m, m even. Lengyel's formula gives v_p(F_(2zu)) = v_p(F_(2z)) + v_p(u). So the F_(4zs) take at least p^(k−e) values mod p^k, e = v_p(F_(2z)), and (2) holds for large k. This uses the same input as C11. No row.

## 6. Thin rigid sets (C89)

**Theorem 6.** Let h: ℕ⁺ → [1, ∞) be nondecreasing and unbounded. There is E with S_E = {id} and |E ∩ [1, N]| ≤ h(N) for every N ≥ 1.

*Proof.* List the pairs (p, c), p ≥ 5 prime and c a class mod p, as (p_n, c_n), n ≥ 1. Choose g_1 < g_2 < … with g_n ≡ c_n mod p_n and h(g_n) ≥ n. Let E = {g_n}. If g_n ≤ N < g_(n+1), then |E ∩ [1, N]| = n ≤ h(g_n) ≤ h(N); if N < g_1, the count is 0. Theorem 1 applies. ∎

Compared with C59: no pinning step, no pairs of primes, no valuations; and the conclusion is stronger, S_E = {id}, so every F ⊇ E is rigid as well. C59's set may lose rigidity when elements are added, as far as its proof shows. C59's second sentence (no finite E is rigid) is separate and unchanged.

## 7. Density (C88)

**Theorem 7.** If S_E ≠ {id}, the upper density of E is at most 1/2. So a set of upper density above 1/2 is rigid.

*Proof.* We may take E ≠ ∅. Let id ≠ φ_σ ∈ S_E. By Lemma I some prime p has q = σ(p) < p. By Lemma R, |R*_(p^k)(E)| ≤ ν_(p^k)(E) ≤ q^k for every k. Write R = R_(p^k)(E). Then 2|R| = |R ∪ −R| + |R ∩ −R| ≤ p^k + q^k. The upper density of E is at most |R|/p^k ≤ (1 + (q/p)^k)/2, and k → ∞ gives 1/2. ∎

**Sets close to 1/4.** For different odd primes p, q let E consist of the n with n mod p ∈ [1, (p − 1)/2] and n mod q ∈ [1, (q − 1)/2]. Sums of two elements have residues in [2, p − 1] and [2, q − 1], so p and q divide no element of D, and (p q) ∈ G_E. The density is (p − 1)(q − 1)/(4pq), which tends to 1/4.

**Open.** The supremum of the densities of the sets that are not rigid lies in [1/4, 1/2]. This bears on the question at the end of drafts/2026-12-22-thin-rigid-sets.md, where density 1 was shown to force rigidity.

## 8. Question Q4 (C87)

Q4 asks: is there an E with G_E trivial but S_E ≠ {id}?

**Theorem 8.** Yes. For E = {n ≥ 1 : n ≡ 3 mod 45}, S_E = {id, (3 5)} and G_E is trivial.

*Proof.* For a prime p ≥ 7, 45 is invertible mod p, so E meets every class mod p. By Theorem 1′ with x = 5, σ fixes every prime p ≥ 7 for φ_σ ∈ S_E. It fixes 2 by Lemma 3. So S_E ⊆ {id, φ} with φ = φ_(3 5).

φ ∈ S_E: let a = 3u, b = 3v with u ≡ v ≡ 1 mod 15. Then u, v and u + v ≡ 2 mod 15 are prime to 15, so φ fixes them, and φ(a + b) = 5(u + v) = φ(a) + φ(b).

φ ∉ G_E: 3 ∈ E, but φ(3) = 5 ∉ E. So G_E = {id}. ∎

*The mechanism.* For c ≥ 1, S_(cE) = S_E, since φ(ca + cb) = φ(c)φ(a + b) and φ(c) ≠ 0. But G_(cE) also asks that φ(c)φ(E) = cE. Here E = 3F with F = {n ≡ 1 mod 15}, for which G_F = S_F = {id, (3 5)}.

## 9. Section 6 of the note: prescribed classes with finite support (C90)

Section 6.4 asks for which partitions of P ∖ {2} some G_E is the product of the Sym(C) over the classes, on the given primes.

**Theorem 9.** Let C_1, …, C_K (K ≥ 0) be disjoint nonempty finite sets of odd primes. There is a set E, a finite union of residue classes, with G_E = Sym(C_1) × … × Sym(C_K), every other prime fixed.

*Construction.* Let B = ⋃C_i, m_i = ∏C_i and M = ∏B (M = 1 if K = 0). Let

- A_0 = {n ≥ 1 : n ≡ 1 mod M};
- A_i = {n ≥ 1 : n ≡ m_i mod m_i², n ≡ 1 mod M/m_i}, 1 ≤ i ≤ K (Chinese remainder theorem);

and E = A_0 ∪ A_1 ∪ … ∪ A_K.

*Proof.* **Valuations at p ∈ C_i.** v_p = 1 on A_i, and 0 on the other A_j. For sums: if a, b ∈ A_i, a + b ≡ 2m_i mod m_i², so v_p(a + b) = 1. If exactly one of a, b lies in A_i, a + b ≡ 1 mod p. If neither, a + b ≡ 2 mod p. So v_p is the same function on D for every p ∈ C_i. Hence every σ ∈ ∏Sym(C_i) fixes D pointwise, and ∏Sym(C_i) ⊆ G_E.

**The other inclusion.** Let φ_σ ∈ G_E. σ(2) = 2.

*σ fixes the primes outside B.* Let p be an odd prime. If p ∉ B, A_0 meets every class mod p, so ν_p(E) = p. If p ∈ C_i, N_p(a) = A_i for a ∈ A_i and ∅ otherwise, so ν_p(E) = 2. By Lemma R (b), ν_σ(p)(E) = ν_p(E). So for odd p ∉ B, σ(p) ∈ B would give p = 2; hence σ(p) ∉ B and σ(p) = ν_σ(p)(E) = p. So σ(B) = B.

*σ(C_i) = C_i.* Let p ∈ C_i and σ(p) ∈ C_j. Since φ(E) = E and p ∣ a iff σ(p) ∣ φ(a), φ maps A_i = {a ∈ E : p ∣ a} onto A_j. Write a ∈ A_i as m_i u, with u prime to M; σ fixes the primes of u, so φ(a) = φ(m_i)u, and its part made of primes in B is φ(m_i). For an element of A_j this part is m_j. So φ(m_i) = m_j, σ(C_i) = C_j, and m_j u ∈ A_j whenever m_i u ∈ A_i. Suppose i ≠ j. From m_i u ∈ A_i, u ≡ 1 mod m_i and m_i u ≡ 1 mod m_j. From m_j u ∈ A_j, u ≡ 1 mod m_j and m_j u ≡ 1 mod m_i. So m_i ≡ 1 mod m_j and m_j ≡ 1 mod m_i. But m_i and m_j are coprime and at least 3, so they are different, and the smaller one is not ≡ 1 modulo the larger. So i = j. ∎

This is the strong form of Section 2.6 for partitions with finitely many classes of more than one element, all finite. C41 has the same groups, on primes that its construction chooses.

**Open.** Partitions with infinitely many classes of more than one element, or with an infinite class. Finite groups of permutations of given primes that are not products of symmetric groups.

## 10. Found on the side: not from the counting lemma, no rows

The first answers a point of Section 6.4 by other means; the second is a plan, not a proof. They are recorded for a session of their own and are not claimed here.

- *Two infinite classes are impossible.* If Sym(C) ⊆ G_E for an infinite set C of primes, then no prime of C divides an element of D. *Sketch.* Suppose p ∈ C divides a ∈ E, a = p^e n, p ∤ n. The transpositions (p q), q ∈ C, q ∤ a, give q^e n ∈ E. Take two such q ≠ q′ and s = n(q^e + q′^e) ∈ D. Then q ∤ s. Choose q″ ∈ C dividing neither a nor s, q″ ≠ q, q′. The transposition (q q″) fixes s, but additivity asks for n(q″^e + q′^e) ≠ s. So C-primes divide no element of E, and a transposition with one prime dividing a + b then breaks additivity. So C ⊆ P ∖ P(E), and with Lemma 4 a G_E of the form ∏Sym(C_i) has at most one infinite class. Section 6.4 says that no partition is shown there to be impossible.
- *Sparse support.* Let a partition of the odd primes have at most one infinite class, and let B be the union of the classes with more than one element. If Σ_(p∈B) 1/p < ∞, a variant of the C40 construction seems to give a pinned E with G_E = ∏Sym(C): E = {1} ∪ {f_n} with v_2(f_n + 1) = n, each finite class dividing one f_n exactly once, f_n ≡ 1 mod the small primes of B, and the large primes of B kept out of the f_n and their sums by a sieve, for which Σ 1/p < ∞ is what is needed. Not written out.

## 11. Finite checks: results

`scripts/residue.py`, seed 2026123101, `results/residue.json` (commit 0ea76ca). Sanity checks of the finite consequences, not evidence for the proofs.

| Check | Sets | Result |
| --- | --- | --- |
| K1 | 2,360 sets, 324 of them with a nonidentity φ; 354 such φ, moving 1,018 primes | 9,604 comparisons ν_m = ν_φ(m), no failure |
| K2, bound 60 (pre-registered) | 1,201 sets, 3,198 solutions | 3,211 pairs (φ, p) with every class mod p met: σ(p) < p never, σ(p) > p 109 times. ν_m ≤ φ(m) never fails |
| K2, bound 100 | the same sets, 6,089 solutions | 5,789 pairs: σ(p) < p never, σ(p) > p 251 times. ν_m ≤ φ(m) never fails |
| K3 | the same runs | σ(p) < p with a missed class: 1,860 times (bound 60), 3,509 times (bound 100) |
| K4 | {11, 15, 49} | every class mod 3 is met, and (3 5) ∈ S_E |
| K5 (added after the review) | 60 permutations σ of the primes 3 to 19; for each, 20 random maximal sets E ⊆ [1, 150] on which φ_σ is additive | 3,500 cases σ(p) < p. In 685 of them |E| > σ(p), so that the size of E does not already give the bound: ν_p ≤ σ(p) and ν_(p²) ≤ σ(p)² never fail, and no E meets every class mod p. Control: a random set of the same size has ν_p > σ(p) in 210 of the 685 |

*What K2 is worth.* Little, for p ≥ 5 (review, finding 1). A set of three elements can meet every class only mod 2 and mod 3, and there σ(p) ≥ p follows from Lemma 3 and injectivity. Of the 1,201 sets only the 60 with five elements can test p = 5, and only 2 of the 3,211 pairs (bound 60) and 3 of the 5,789 (bound 100) have p ≥ 5. K3 does not repair this, since its cases have p ≥ 5 and the others have p ≤ 3. The pre-registration did not see this. K5 is the check with power: φ_σ is not the identity by design, and the control shows that the bound is not automatic. Its design was fixed after the review, and after one trial with 8 permutations and 5 sets each.

*Deviation from the pre-registration.* The bound 60 on images was too small: when a prime above 60 is in reach, the identity is not found, and on 13 of the 1,201 sets the search finds no solution at all, so that the check is empty on them. The run at bound 100, at least max D for every set, was added after the first smoke run. The pre-registered run is kept. K5 was not pre-registered.

## 12. Literature

*Searched, 2026-12-31:* seven web searches, with these queries:

1. additive uniqueness set multiplicative functions residue classes modulo primes completely multiplicative f(a+b)=f(a)+f(b) for a, b in E
2. "additive uniqueness" set "completely multiplicative" function identity "arithmetic progression" OR "residue class" Spiro theorem generalization arXiv
3. multiplicative functions additive on polygonal numbers "additive uniqueness" triangular pentagonal numbers identity function
4. multiplicative functions additive on random set of integers OR "positive density" set "f(a+b)=f(a)+f(b)" multiplicative identity function uniqueness
5. permutation of primes completely multiplicative bijection preserving addition on a subset of positive integers automorphism of multiplicative semigroup partial addition
6. Kim Kim Lee Park "Multiplicative functions additive on polygonal numbers" Aequationes Mathematicae 2021 abstract pentagonal hexagonal "additive uniqueness" m-gonal
7. Phong Indlekofer "Additive uniqueness sets for multiplicative functions" 2006 Annales Univ. Sci. Budapest completely multiplicative set theorem

Not searched: zbMATH, MathSciNet. This is a limited search, and **nothing here is called new on this basis**.

Found and read (the last two in their introductions and main statements only):

- C. Bujold, I. Taylor-Daoust, *Playing with additivity conditions in multiplicative functions*, arXiv:2607.22363 (Comb. Number Th. 15 (2026) 217–226); read in the arXiv HTML version by a reading agent, not in the PDF. Theorem 1: for d odd, a, d > 1, (a, d) = 1 and f multiplicative with f(a) ≠ 0, f is additive on the progression a mod d iff f(n) = nχ(n) for all n prime to d, χ a Dirichlet character mod d with χ(2) = 1. For φ_σ, whose values are positive, χ = 1 and φ_σ fixes every n prime to d. So for sets that are one progression to an odd modulus this already gives what Theorem 1′ gives: for {n ≡ 1 mod 15} (its elements from 16 on), S_E ⊆ {id, (3 5)}, and so, with the scaling remark, the upper bound in Theorem 8. (The paper writes its progressions with k ∈ Z; that only positive terms are meant is my reading.) The paper has no counting argument and no general, random or thin sets.
- M. Kim, P.-S. Park, *An additive uniqueness pair of sets for multiplicative functions*, Integers 26 (2026), A103. Its introduction lists what is known for sums of two: for all multiplicative functions, the triangular, pentagonal and hexagonal numbers are additive uniqueness sets and the squares are not. No result for all s-gonal numbers was found. Theorem 5 covers every s ≠ 4, but only for the bijections φ_σ.
- P.-S. Park, J. Integer Seq. 26 (2023), 23.5.7, and 28 (2025), 25.4.8: generalized pentagonal numbers; sums of two triangular numbers.

Not obtained: Kim, Kim, Lee, Park, *Multiplicative functions additive on polygonal numbers*, Aequationes Math. 95 (2021), 601–621 (abstract only: pentagonal and hexagonal numbers); Indlekofer and Phong 2006. Both should be read before any statement about novelty.

No source was found with the hypothesis "E meets every residue class modulo every prime".

## 13. Summary of the extensions

| Question (Task 5) | Answer | Status |
| --- | --- | --- |
| Missed classes: squares, triangular numbers | S_E = {id} for both, with prime powers and, for squares, one more step | proved (C86 for the triangular numbers) |
| Missed classes: powers of 2 | the count recovers G_E = Sym(Q′) | proved, no simpler than C10 |
| Missed classes: Fibonacci numbers | the count works, with Lengyel's formula | proved, no simpler than C11 |
| Sharper condition on p_n | divergence on every class mod every p ≥ 5; (c) for nearly monotone p_n | proved (C83). Exact condition: open |
| Σ p_n = ∞ alone, or with p_n > 0 | | false (examples in Section 3) |
| Thin rigid sets more simply than C59 | yes, and with S_E = {id} | proved (C89) |
| Q4 | yes, {n ≡ 3 mod 45} | proved (C87) |
| Section 6.4, finitely many finite classes | every such partition occurs, on the given primes | proved (C90). Infinite support: open here |
| Density | above 1/2 forces S_E = {id}; nonrigid sets near 1/4 | proved (C88). Between: open |
| Converse of Theorem 1 | rigid sets can miss classes | false |

"Proved" means: a proof is written in this draft. No row is above CONJECTURE.
