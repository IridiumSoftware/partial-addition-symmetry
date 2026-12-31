# Residue classes and rigidity: C24 (discovery notes, 2026-12-31)

Status: pre-registration. Claims from C82 on (CONJECTURE). Discovery session: this draft adds rows to `claims.md`, a script and tests; it does not edit the note or raise any tier, C24's included.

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
