# Question 2, open part: a pinned E with G_E = ∏_k Sym(C_k) × Sym(R), R infinite (discovery notes, 2026-12-29)

Status: pre-registration. Claim: C69 (CONJECTURE). Discovery session: this draft adds a row to `claims.md`, a script extension and tests; it does not edit the note or raise any tier.

## Pre-registration (written before the proof is written out or any computation is run)

This section is not edited after its commit. Later sections may only add to it.

### Background, checked against the repo on 2026-12-29

- C40 (PROOF; the note, Part B, Profinite products, Theorem "G_E can be infinite and profinite"; first proof in drafts/2026-12-13-Q2-profinite.md): for any sizes c_k ≥ 1 there is an infinite E = {1} ∪ {f_n} with G_E = ∏_k Sym(C_k) exactly. Stage n chooses C_n (step 1: c_n odd primes, none dividing an element of D_(<n), none in Δ_(<n) = C_1 ∪ … ∪ C_(n−1), none in a pair {r_j, r′_j} with j ≤ n), then f_n > 1 with (A) f_n ≡ 2^n − 1 mod 2^(n+1), (B) f_n ≡ ∏C_n mod (∏C_n)², (C) f_n ≡ 1 mod every p ∈ Δ_(<n), and (S) at stages 2j, 2j + 1 a condition for the pair j that depends on which of its primes lie in Δ_(<2j). The enumeration of pairs is fixed before the construction starts.
- C42 (PROOF; the note, Proposition "covering does not force triviality"): the C40 set is covering. An undesignated odd p is reached through a pair {p, q} with q designated.
- Lemma 4: G_E = H_E × Sym(P ∖ P(E)). Lemma 5: for pinned E, G_E is the product of Sym(C) over all profile classes, the class of the zero profile, P ∖ P(E), included.
- The note, Q2, asks whether such an E can also leave infinitely many primes free, and says that the congruence choices of C40 do not control this.
- Next free claim ID: C69 (C70 appears only inside a URL).

### Claim (C69, as pre-registered)

For any sizes c_1, c_2, … ≥ 1 there are an infinite pinned set E, disjoint sets C_k of c_k odd primes, and an infinite set R of odd primes disjoint from every C_k, with

  G_E = ∏_k Sym(C_k) × Sym(R) exactly, every prime outside R ∪ ⋃_k C_k fixed.

With every c_k = 2, G_E ≅ (Z/2)^ℕ × Sym(ℕ). So Q2 would be answered yes, for any prescribed sizes. The C_k and R are chosen by the construction; nothing is claimed about prescribed classes (Q3).

### Construction, as sketched in the task

After f_n is fixed, choose a prime r_n > 2·max(E so far) that is not designated, not yet processed by (S), and larger than every prime processed so far. R = {r_1, r_2, …}. At every later stage m, for each r_i already chosen, require f_m ≢ 0 and f_m ≢ −a (mod r_i) for every earlier a ∈ E, 1 included. Then r_i should divide no element of D. (S) pairs only primes outside R.

### Points noticed on reading, to be settled in the proof

1. **The count of forbidden residues.** The sketch asks that r_i exceed the number of forbidden residues, |E so far| + 1. But r_i is fixed at stage i while E grows, so this fails for every r_i from some stage on. Another reason is needed why an allowed residue always exists. Candidate: residue 1 is always allowed, because 1 ≡ −a mod r_i would mean r_i ∣ a + 1 ∈ D for an earlier a ∈ E. Then f_m ≡ 1 mod r_i can be imposed outright, in the same form as (C).
2. **C_m must avoid the earlier free primes.** The sketch says r_n is not designated when it is chosen, but not that later sets C_m avoid R. C40's step 1 does not give this: r_i divides no element of D_(<m), so it passes the freshness test. Without the exclusion, (B) and the condition mod r_i can clash.
3. **The enumeration.** If (S) enumerates the pairs of primes outside R, the enumeration depends on later choices, and "pair j with j ≤ n" in step 1 may not be determined at stage n. Candidate: keep C40's fixed enumeration of all pairs and let (S) impose nothing on a pair that already contains a free prime.
4. **The zero class must be exactly R.** C40's separation argument allows one prime with the zero profile. Here such a prime outside R would join the class R, and the group would be ∏ Sym(C_k) × Sym(R ∪ {p}). So it must be shown that every prime outside R divides an element of D. This is C42's covering argument, restricted to P ∖ R; it becomes part of the proof.

### Checks planned

- Every CRT system has pairwise coprime moduli and admissible residues, at every stage.
- Pinning, the case list for C_k, and (S) with its exactly-one case, redone with the new conditions in place.
- P(E) = P ∖ R, both inclusions.
- Where the failure of covering (C42) matters.
- Edge cases: the element 1, doubles, c_k = 1, the first stage, small r_i.

The claim fails, or is weakened in the row, if any of these fails: a stage with incompatible conditions, a prime outside R with the zero profile, or a pair outside R that no element of D separates and that does not lie in one C_k.

### Planned computation (truncations only; not evidence for the infinite statement beyond the case analysis)

Extend `scripts/profinite.py` to build E_N with free primes; tests `test_C69_*` in `tests/test_claims.py`:

- every r_i chosen divides no element of D(E_N);
- `profinite.check` passes, and the processed pairs are separated;
- control: the congruences mod r_i dropped; some r_i then divides an element of D(E_N).

Expected difficulty: with r_n > 2·max(E so far) at every stage, log f_n at least doubles from stage to stage, so only short truncations can be built this way. Longer ones need free primes at few stages, or a weaker size condition on r_n, if the proof allows one. The control relies on accidental divisibility, which is likely only for a small r_i.

### Out of scope

Prescribed classes (Q3), infinite classes among the C_k, non-pinned E, any edit of the note.
