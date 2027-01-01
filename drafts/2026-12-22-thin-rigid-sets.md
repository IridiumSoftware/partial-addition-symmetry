# Rigid sets can be arbitrarily thin (discovery notes, 2026-12-22)

Claim C59 (PROOF: in the note since 2026-12-22, as the Proposition (rigid sets can be arbitrarily thin) in First observations, with the proposed Remark below; the density facts are not in the note). Reviewed: reviews/2026-12-22-proof-C59.md (proof sound; six gaps in the surrounding text and the row, all fixed). Finite-stage checks: `test_C59_finite_stages`, `test_C59_truncation_separates_processed_primes`.

*Update 2026-12-31 (integration of C82–C90):* the note now proves the first sentence of the claim by the shorter construction of C89, with S_E = {id}. The construction below is no longer in the note. The question at the end of this draft has a partial answer, C88.

## Claim

Let h: ℕ⁺ → [1, ∞) be nondecreasing and unbounded. Then there is a set E ⊆ ℕ⁺ with G_E trivial and |E ∩ [1, N]| ≤ h(N) for every N ≥ 1. No finite E has G_E trivial. So rigidity requires E to be infinite, and no growth rate beyond that.

## Proof

List the unordered pairs of distinct odd primes as {p_n, q_n}, n ≥ 1. Choose integers 1 < f_1 < f_2 < … inductively so that

- (a) f_n ≡ 2^n − 1 mod 2^(n+1);
- (b) f_n ≡ 0 mod p_n and f_n ≡ 1 mod q_n;
- (c) h(f_n) ≥ n + 1.

The moduli 2^(n+1), p_n, q_n are pairwise coprime, so the Chinese remainder theorem gives a residue class satisfying (a) and (b). It contains arbitrarily large integers, so (c) and f_n > f_(n−1) can also be met, since h is nondecreasing and unbounded. Let E = {1} ∪ {f_n : n ≥ 1}, and D = E ∪ (E + E) as in Lemma 4.

*E is thin.* If N < f_1, then |E ∩ [1, N]| = 1 ≤ h(N). If f_n ≤ N < f_(n+1), then |E ∩ [1, N]| = n + 1 ≤ h(f_n) ≤ h(N).

*E is pinned.* By (a), f_n + 1 ≡ 2^n mod 2^(n+1), so v_2(f_n + 1) = n. Each f_n is odd and greater than 1, so F₀ = {1}, and a ↦ v_2(a + 1) is injective on E ∖ F₀. This is condition (3) of the Proposition (sufficient conditions for pinned E).

*Profiles separate all primes.* E is pinned, so by Lemma 5 G_E is the product of Sym(C) over the classes C of primes with equal profiles. It is enough that no two primes share a profile. Two distinct odd primes are {p_n, q_n} for some n. By (b), p_n divides f_n ∈ D and q_n does not, so their profiles differ. The prime 2 divides 2 = 1 + 1 ∈ D, and no odd prime does. So every class is a singleton and G_E is trivial.

*Finite sets.* If E is finite, so is D, and infinitely many primes divide no element of D. By Lemma 4, G_E contains a copy of Sym(ℕ). ∎

## Relation to C40

The existence statement also follows from the construction of C40 with every c_k = 1, though not from its statement alone. There G_E = ∏ Sym(C_k) is trivial, and at stage n any large enough f_n in its residue class is allowed, so (c) can be added. The f_n need not increase: if m is the largest index with f_m ≤ N, then |E ∩ [1, N]| ≤ m + 1 ≤ h(f_m) ≤ h(N). In the same way, for any sizes c_1, c_2, … ≥ 1 and any h as above there are a set E with |E ∩ [1, N]| ≤ h(N) for every N and disjoint sets C_k of c_k odd primes with G_E = ∏_k Sym(C_k). So every isomorphism type ∏_k S_(c_k) of C40 occurs for arbitrarily thin E. The classes C_k may depend on h, because C_n must avoid the primes dividing elements of D_(<n), which contains the earlier f's. Whether given classes C_k occur for arbitrarily thin E is not claimed (compare Question 3). The proof above is shorter: with no classes to keep together, one element per pair separates the primes directly, and the sums f_l + f_n are never looked at.

## Remark, corrected

The first version of the remark said that size gives no criterion beyond finite versus infinite. That is too strong. C59 is about thin sets only, and at the thick end size does decide:

- *Density 1 forces rigidity.* Let E have natural density 1. Then G_E is trivial. *Proof.* Let φ ∈ G_E and x, y ≥ 1. The number of m ≤ M with mx ∉ E is at most |[1, Mx] ∖ E| = o(M), and likewise for y. So some m has mx, my ∈ E. Then φ(m)φ(x + y) = φ(mx + my) = φ(mx) + φ(my) = φ(m)(φ(x) + φ(y)), so φ(x + y) = φ(x) + φ(y). This holds for all x, y, and φ(1) = 1, so φ is the identity. ∎
- *Positive density does not.* Let E = {n : n ≡ 1 mod 15}, of density 1/15. Every element of D is ≡ 1 or 2 mod 15, so 3 and 5 divide no element of D, and (3 5) ∈ G_E by Lemma 4.

What is true at the thin end is that size decides nothing among infinite sets. For the same h there is also an infinite E with |E ∩ [1, N]| ≤ h(N) and G_E nontrivial: take E = {1} ∪ {2^(k_n) : n ≥ 1} with k_1 < k_2 < … and h(2^(k_n)) ≥ n + 1. The order of 2 is 3 mod 7 and 11 mod 23, both odd, so by "Finitely generated sets never become rigid" 7 and 23 divide no element of D, and (7 23) ∈ G_E by Lemma 4.

Proposed wording:

> *Remark.* The powers of 2 and the Fibonacci numbers have the same order of growth, but only the second set is rigid. By the proposition, no lower bound on the growth of E is necessary for rigidity, beyond E being infinite. Thinness does not decide it either way: infinite sets of powers of 2 can be equally thin, and are never rigid. What decides it, for every E, is whether E is pinned and whether the profiles in D separate the primes: G_E is trivial exactly when both hold.

The last sentence is an equivalence. If both hold, Lemma 5 gives G_E = 1. If G_E = 1, E is trivially pinned, and Lemma 5 then makes every profile class a singleton. This is the corollary recorded in row C45. For E = ∅ both sides fail: E is vacuously pinned, but D is empty, so all primes share one profile, and G_∅ = Sym(P).

## Relation to C24 (random sets)

C59 does not bear on C24. It builds one thin rigid set for each h, by choice; C24 is about almost every set at a given rate.

## Checks

These test the truncation {1, f_1, …, f_10} built by `scripts/thin.py`, not the infinite statement.

- `test_C59_finite_stages`: for h of order log N and of order log log N, the count bound, v_2(f_n + 1) = n, p_n ∣ f_n and f_n ≡ 1 mod q_n.
- `test_C59_truncation_separates_processed_primes`: the first 10 pairs are all pairs among 3, 5, 7, 11, 13. No symmetry of the truncation maps one of these to another. 13 divides no element of D, and G_E preserves P(E) (Lemma 4). The primes 2, 3, 5, 7, 11 have distinct colours under `refine.refine`, and symmetries preserve these colours (the proved half of C46). The truncation need not fix the processed primes. Here 13 is free, so it can be swapped with other free primes. Only later pairs {13, q} separate it from those.

## Not done

- No human read, and no literature search for the statement or for the density-1 fact.
- The density-1 and density-1/15 facts are not claims in the ledger and were left out of the note at integration; they need their own discovery session. Between them there is a question: how large can the density of a set that is not rigid be?
