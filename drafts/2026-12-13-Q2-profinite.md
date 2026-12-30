# Question 2: an E with G_E ≅ (Z/2)^ℕ exactly (discovery notes, 2026-12-13)

Claim C40 (PROOF; integrated into the note, First observations, A profinite factor). Finite-stage check: `scripts/profinite.py`, `test_C40_finite_stages`. Reviewed: reviews/2026-12-13-proof-C40.md (gaps 1–10 fixed below).

## Claim

There is an infinite set E with G_E = ∏_{k≥1} Sym{p_k, q_k} ≅ (Z/2)^ℕ, for suitable distinct odd primes p_k, q_k. More generally, for any sizes c_1, c_2, … ≥ 1 there is an E with G_E ≅ ∏_k S_{c_k} (as a closed subgroup of Sym(P), the product of Sym(C_k) over disjoint finite sets of primes C_k with |C_k| = c_k). In particular G_E can be infinite and profinite, which answers Question 2.

The proof is elementary: Chinese remainder theorem plus the infinitude of primes. Unlike the whole-group theorem (C32), G_E here fixes E pointwise, so the elements f_n can be arbitrary integers in residue classes; nothing needs to be prime.

## Idea

Combine the profinite-factor construction (C14) with the separation step (d) of the whole-group theorem (C32). E = {1} ∪ {f_n}. The 2-adic tag v_2(f_n + 1) = n pins E (as in C14), so Lemma 5 reduces G_E to profile classes. Each f_n carries a fresh set C_n of primes, all to the first power, and those primes are kept out of every other element of D. Interleaved stages separate every other pair of primes by a sum f_{2j} + f_{2j+1}.

## Construction

Fix an enumeration {r_j, r′_j}, j ≥ 1, of all unordered pairs of distinct odd primes (e.g. by max, then min). Write D_{<n} = D({1, f_1, …, f_{n−1}}) and Δ_{<n} = C_1 ∪ … ∪ C_{n−1} (the *designated* primes so far).

At stage n ≥ 1:

1. *Fresh primes.* Choose C_n, a set of c_n odd primes, none dividing an element of D_{<n}, none in Δ_{<n}, none in any pair {r_j, r′_j} with j ≤ n. Possible: each excluded set is finite.
2. *The element f_n.* Choose an integer f_n > 1 with
   - (A) f_n ≡ 2^n − 1 mod 2^{n+1};
   - (B) f_n ≡ ∏C_n mod (∏C_n)²;
   - (C) f_n ≡ 1 mod p, for every p ∈ Δ_{<n};
   - (S) if n ∈ {2j, 2j + 1} with j ≥ 1, the separation condition for the pair {r, r′} = {r_j, r′_j}, decided by which of r, r′ lie in Δ_{<2j}:
     - both: no condition;
     - exactly one, say r′ ∈ Δ_{<2j}: f_{2j} ≡ 1 and f_{2j+1} ≡ −1 mod r;
     - neither: f_{2j} ≡ 1, f_{2j+1} ≡ −1 mod r, and f_{2j} ≡ f_{2j+1} ≡ 1 mod r′.

The moduli in (A)–(S) are pairwise coprime: 2^{n+1} is the only even one; C_n, Δ_{<n} are disjoint by step 1; the primes in (S) belong to pair j ≤ n, so they are not in C_n (step 1) and, by the case split, a prime constrained in (S) is not in Δ_{<2j}; it is not in C_{2j} or C_{2j+1} either, since those avoid pairs with index ≤ 2j. So CRT gives a residue class of integers, which contains infinitely many f_n > 1.

Two facts used below:

- (F1) A prime in pair j that is not in Δ_{<2j} is never designated: C_n for n ≥ 2j avoids pair j, and C_n for n < 2j lies in Δ_{<2j}.
- (F2) The f_n are distinct (by (A)), odd (by (A)), and none equals 1 (f_n > 1 by step 2). So E = {1} ∪ {f_n} and

  D = {1, 2} ∪ {f_n, 2f_n, f_n + 1 : n ≥ 1} ∪ {f_l + f_n : l < n}.

## Proof

**E is pinned.** Let φ ∈ G_E. φ(1) = 1, and φ maps E onto E (Lemma 1). Since φ is injective and φ(1) = 1, φ(f_n) ≠ 1, so φ(f_n) = f_j for some j. φ fixes 2 (Lemma 3, as E is nonempty), and the prime permutation behind φ maps odd primes to odd primes, so φ(2^a·m) = 2^a·φ(m) with φ(m) odd: φ preserves v_2. By additivity on E, φ(f_n + 1) = φ(f_n) + φ(1) = f_j + 1. Then j = v_2(f_j + 1) = v_2(φ(f_n + 1)) = v_2(f_n + 1) = n. So by Lemma 5, G_E = ∏ Sym(K) over the profile classes K.

**Each C_k lies in one class: valuation 1 at f_k and 2f_k, and 0 elsewhere.** Let p ∈ C_k. Then p is odd. Go through D:

- 1, 2: p odd.
- f_n, 2f_n: for n < k, these lie in D_{<k}, which p avoids. For n = k, valuation 1 by (B). For n > k, f_n ≡ 1 mod p by (C).
- f_n + 1: for n < k, in D_{<k}. For n = k, ≡ 1. For n > k, ≡ 2.
- f_l + f_n, l < n: if n < k, in D_{<k}. If n = k, ≡ f_l mod p, and p ∤ f_l ∈ D_{<k}. If l < k < n, ≡ f_l + 1, and f_l + 1 ∈ D_{<k}. If l = k < n, ≡ 1. If k < l, ≡ 2.

**Every other pair of primes is separated.** 

- 2 versus an odd prime: 2 ∈ D, divisible by 2 only.
- p ∈ C_k versus p′ ∈ C_l with k ≠ l: by the previous paragraph p divides f_k and p′ does not.
- Any other pair of odd primes is {r_j, r′_j} for some j. By (F1) and step 1, a prime of pair j is designated if and only if it lies in Δ_{<2j}: C_n for n ≥ 2j avoids pair j. So "in Δ_{<2j}" and "designated" agree for both primes of the pair. At most one of them is designated: if both were, they would lie in one C_k (already treated as a class) or in C_k, C_l with k ≠ l (the previous bullet). Let s = f_{2j} + f_{2j+1} ∈ D.
  - Exactly one designated, r′ ∈ C_k: r ∣ s by (S). r′ has valuation 0 at s: s = f_l + f_n with l < n, and the case list above shows, by congruences, that no prime of C_k divides such a sum.
  - Neither designated: r ∣ s, while s ≡ 2 mod r′ and r′ is odd.

So the profile classes are {2}, the sets C_k, and singletons. (At most one prime can have the zero profile, by the separation; that is consistent with Lemma 4.) Lemma 5 gives G_E = ∏_k Sym(C_k). The C_k are finite and disjoint, so the topology Sym(P) induces on this subgroup is the product topology, and G_E ≅ ∏_k S_{c_k} as topological groups: compact and totally disconnected, hence profinite (the trichotomy after Lemma 5). It is infinite exactly when infinitely many c_k ≥ 2. With c_k = 2 for all k this is (Z/2)^ℕ. ∎

## Remarks

- **Finite products (corollary; claims row C41, PROOF; reviewed in reviews/2026-12-13-proof-C41.md; in the note as the Corollary after the Theorem, A profinite factor).** Take c_k = 1 for every k > K. Then each C_k with k > K is a singleton class, and the theorem gives G_E = ∏_{k≤K} Sym(C_k) with E infinite, by the same proof. So every finite product of symmetric groups is a whole G_E by an elementary proof. (Every finite group is a whole G_E by C32, which needs Maynard and Green–Tao; for products of symmetric groups (Young subgroups of Sym(C_1 ∪ … ∪ C_K)) this route avoids both.)
- **Adding a Sym(ℕ) factor** (open). Can the construction also leave an infinite set of free primes, giving ∏ Sym(C_k) × Sym(ℕ)? The free primes would have to divide no element of D, which the CRT choices above do not control. *Update 2026-12-29:* answered yes by C69, with a variant of this construction (the note, Appendix C, Profinite products: proofs and the answer to Question 2; first proof in drafts/2026-12-29-Q2-free-primes.md).
- **Question 3.** The construction realizes a specific closed subgroup of Sym(P), not only an abstract topological group: the product of the groups Sym(C_k) on chosen disjoint pairs C_k, fixing every other prime. What stays open is prescribing the pairs: here the C_k are chosen freshly. Can a prescribed partition of P ∖ {2} into finite classes be realized? The obstruction is step 1: a prescribed class may divide an earlier element of D. Ordering stages so each prescribed class is handled before any element it divides is the natural attempt.
- **Relation to C14.** C14 used p_n q_n = m_n as the whole element, which needs Dirichlet's theorem and leaves the classes of other primes in m_i + m_j uncontrolled. Here f_n has extra prime factors, but every pair of them is separated later.

## Computation

`scripts/profinite.py` builds stages 1…N and checks, on the truncation E_N = {1, f_1, …, f_N}: v_2(f_n + 1) = n; each p ∈ C_k has valuation 1 at f_k and 2f_k and 0 at every other element of D(E_N); each processed pair has distinct profiles if it does not lie in one C_k, and equal profiles if it does. Only pairs j ≤ (N − 1)/2 are processed: the first 20 pairs for N = 41, all among primes ≤ 19. Undesignated prime factors of the f_k, which are large, are not separated within any computed truncation. Passes for N = 41 (c = 2) and N = 31 (c = 1, 2, 3 cycling), with all three cases of (S) exercised. A control that breaks (C) is caught. This tests the case analysis, not the infinite statement.
