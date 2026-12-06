# Claim ledger

Every statement the note makes, with its tier and the check behind it. This file is the ground truth for what is claimed; the note only presents it.

Tiers:

- **PROOF**: short proof written in the note. Still needs an independent read before sharing.
- **COMPUTED**: exact computation about a finite set or a finite range. Reproduced by the named test.
- **EVIDENCE**: numerics that support a statement about infinite sets. Never stronger than that.
- **LITERATURE**: imported from a cited source. Check the primary source, not a summary.
- **CONJECTURE**: open.
- **ANALOGY**: interpretive; no claim of mathematical correspondence beyond what is stated.

Status: `ok` = check exists and passes; `TODO` = check still to do before sharing.

| ID | Claim | Tier | Where / depends on | Check | Status |
| --- | --- | --- | --- | --- | --- |
| C1 | Aut(ℕ⁺, ·) ≅ Sym(P) | PROOF | Setup | Reviewer read | reviewed (claim-reviewer, 2026-12-05); human read pending |
| C2 | Lemma 1: G_E = {φ ∈ S_E : φ(E) = E} for every E; G_∅ = Sym(P) | PROOF | Setup | Reviewer read | reviewed (claim-reviewer, 2026-12-04); human read pending |
| C3 | Lemma 2: G_E is closed in Sym(P) | PROOF | Setup | Reviewer read | reviewed (claim-reviewer, 2026-12-04); human read pending |
| C4 | Lemma 3: every φ ∈ S_E fixes 2 (E nonempty) | PROOF | First observations | `test_C4_two_always_fixed` (G_E); `test_C4_two_fixed_in_S_E_truncated` (S_E, images up to 2·max D) | ok; reviewed (claim-reviewer, 2026-12-04); human read pending |
| C5 | Lemma 4: G_E = H_E × Sym(P ∖ P(E)) | PROOF | First observations | Reviewer read; `test_C5_free_primes_split_off_exhaustive` (finite E, images not restricted to P(E)) | ok; reviewed (claim-reviewer, 2026-12-04); human read pending |
| C6 | G_{1..N} = Sym(primes > 2N) | PROOF | Lemma 4 | `test_C6_initial_segments` | ok |
| C7 | Lemma 5: pinned E gives ∏ Sym(profile classes) | PROOF | First observations | Reviewer read; `test_C7_pinned_sets_give_young_subgroups` (finite E) | ok; reviewed (claim-reviewer, 2026-12-04); human read pending |
| C8 | Non-monotone: (3 5) ∈ G_{3,5} ∖ G_{3} | PROOF + COMPUTED | First observations | `test_C8_C15_C16_C17_group_orders` | ok |
| C9 | Transfer: AU set E for a class containing every φ_σ ⇒ G_F trivial for F ⊇ E | PROOF | First observations | Reviewer read | reviewed (claim-reviewer 2026-12-04 found gaps; fixes re-read 2026-12-05); human read pending |
| C10 | Powers of 2: G_E = Sym(Q′), Q′ = odd p with ord_p(2) odd | PROOF (uses LTE) | Examples | `test_C10_free_iff_odd_order_and_profile_support`, `test_C10_lte_separates_primes_of_equal_order` (p < 3000 / 5000); `test_C10_primes_7_mod_8_never_divide_2c_plus_1` | ok; reviewed (claim-reviewer 2026-12-04 found gaps; fixes re-read 2026-12-05); human read pending |
| C11 | Fibonacci numbers: G_E trivial | PROOF (uses Lengyel's valuation formula) | Examples | `test_C11_rank_separation` (p < 3000); `test_C11_F31_example`; reviewer read of the proof | ok: Lengyel §3 Theorem (p. 236) confirmed in primary source (text extraction, plus the author's check of the scanned page on 2026-12-05); reviewed (claim-reviewer 2026-12-05 found gaps; fixes integrated, see reviews/2026-12-05-proof-C11-C12.md); human read pending |
| C12 | Odd primes: G_E trivial | PROOF from LITERATURE (Chen–Chen) | Examples | Re-read Chen–Chen Theorem 1 class conditions; reviewer read of the proof | ok: Theorem 1 confirmed in primary source (see reviews/2026-12-05-literature.md); reviewed (claim-reviewer 2026-12-05 found gaps; fixes integrated, see reviews/2026-12-05-proof-C11-C12.md); human read pending |
| C13 | Primes, triangular numbers, primes − 1, squares: G_E trivial | LITERATURE via transfer | Examples | Squares rests on Park's statement for completely multiplicative nonnegative functions: confirm in primary source (Chung) | ok: all four sources confirmed in primary (Spiro 1992 Thm 1; Chung–Phong 1999 Thm 1; Chung 1996 Corollary; Park 2020), see reviews/2026-12-05-literature.md; removed from the note's Open checks |
| C14 | {1} ∪ {p_k q_k} construction: G_E has factor (Z/2)^ℕ | PROOF (case check written out) | Profinite factor | Case check in the note; `pairs.py` (4 terms) | reviewed (claim-reviewer 2026-12-04 found gaps; fixes re-read 2026-12-05); human read pending |
| C15 | E = {5, 6, 7}: H_E = {id, (5 7)(11 13)} | COMPUTED + hand proof | Diagonal symmetry | `test_C15_diagonal_swap_567` | ok |
| C16 | {21, 55} gives D4; {3, 7, 19} gives S3 acting on two triples | COMPUTED | Diagonal symmetry | `test_C16_isomorphism_types`; independent GAP recomputation `test_C16_C17_gap_cross_check` (slow; `scripts/gap/cross_check.g`) | ok (GAP 4.16.1: IdGroup [8,3] on {3,5,7,11}; [6,1] faithful on {3,7,19} and {5,11,13}) |
| C17 | Z/3, Z/4, Z/5 occur exactly (directed 3-, 4-, 5-cycles) | COMPUTED | Chiral sets | `test_C17_cyclic`; independent GAP recomputation `test_C16_C17_gap_cross_check` (slow; `scripts/gap/cross_check.g`) | ok (GAP 4.16.1: IdGroup [3,1], [4,1], [5,1]; same elements as the Python solver) |
| C18 | Frucht-type: every finite group occurs as H_E | CONJECTURE | Q3 | — | open |
| C19 | Bases theorem: E in a f.g. monoid ⇒ infinitely many free primes | PROOF (Chebotarev) | Finitely generated sets | `test_C19_bases_prediction` (p < 3000, the note's eight base sets); reviewer read of the density argument | ok; reviewed (claim-reviewer, 2026-12-04); human read pending |
| C20 | Corollary: G_E trivial ⇒ infinitely many primes divide elements of E | PROOF | C19 | Reviewer read | reviewed (claim-reviewer 2026-12-04 found gaps; fixes re-read 2026-12-05); human read pending |
| C21 | Free shares below 10⁶: 0.292 (base 2), ≈1/3 (3, 5, 6, 10), 0.130, 0.063, 0.031 | COMPUTED; compare LITERATURE (Hasse 7/24; Pappalardi) | Finitely generated sets | `test_C21_density_base2_near_hasse` (slow); `test_C21_field_degree_count_matches_pappalardi` | ok: field-degree count equals Pappalardi's formula (his §8 PARI code, ported) for prime bases, r ≤ 7, and his intro values and §8 table; bases 2 and 10 also match Moree's survey; bases 6 and 10 by the field-degree count and Pappalardi Remark 4 (see reviews/2026-12-05-literature.md) |
| C22 | Fibonacci and Lucas numbers reach every prime below 20,000 (now proved for all primes: Fibonacci in C11, Lucas in C30) | COMPUTED | Q1 | `test_C22_fibonacci_lucas_reach_every_prime_below_20000` (slow); `test_C22_fibonacci_lucas_reach_small` (p < 2000); `exp_bases.py` | ok |
| C23 | Collapse within reach is immediate: squares (N ≤ 10⁵); primes now proved, see C29 | COMPUTED (finite) / CONJECTURE (general) | Q5 | `test_C23_primes_every_prime_in_reach_is_pinned` (N ≤ 1000), `test_C23_squares_every_prime_in_reach_is_pinned` (N ≤ 10⁴); `exp_rate.py`, `exp_chart.py` for the larger N | ok (regression at small N; larger N from the scripts) |
| C24 | Random sets: Σ p_n = ∞ ⇒ G_E trivial a.s. | CONJECTURE; EVIDENCE (30 samples per rate) | Q8 | `exp_rate.py` (seed 12345) | open |
| C25 | Rigidity does not imply defining + (Maurin's structure) | PROOF from LITERATURE | Logic thread | Re-read Maurin abstract and theorem | ok: abstract confirmed on the publisher page (ℕ⁺, ·, order restricted to primes; decidable), and it covers everything the note uses; rigidity and non-definability of + are the note's own arguments (see reviews/2026-12-05-literature.md); theorem text not seen (paywalled); closed in the note on the abstract (author's decision, 2026-12-05) |
| C26 | Bases theorem's divisibility step is classical (Moree–Sury, Pappalardi) | LITERATURE | Prior work | Check the cited statements | ok: Moree–Sury §2 p. 4 (the iff) and Theorem 3 (density); Pappalardi Theorem 1 (any finitely generated Γ ⊂ Q*, any m); see reviews/2026-12-05-literature.md |
| C27 | Physics, chemistry, sampling and closure connections | ANALOGY (tiers as labelled in the note) | Implications | — | n/a |
| C28 | Novelty of G_E and of the bases-theorem consequence | LITERATURE search (focused, not exhaustive) | Related work | MathSciNet / zbMATH search | zbMATH searched 2026-12-06 (reviews/2026-12-06-c28-prior-art.md): no prior study of G_E found; nearest work is arithmetic-topology rigidity (Golomb, Kirch, Meng 2026); Frucht-type results known for general semigroups and semirings, not for G_E. Support-problem lead checked 2026-12-06: Corrales-Rodrigáñez–Schoof does not anticipate the bases theorem; Perucca 2010 (arXiv v1 Theorem 9, Schinzel's case) implies the qualitative consequence (infinitely many free primes), so the note should cite it; the G_E consequence is still not found stated. TODO: MathSciNet not searched; listed open in the note (Open checks) |
| C29 | Primes up to N: every prime in reach is pinned (G_E, all N; S_E, N ≥ 5) | PROOF | Examples (Primes up to N); Q5 | `test_C29_primes_collapse_in_S_E` (N ≤ 13, truncated S_E); `test_C29_bound_N_ge_5_needed_for_S_E`; `test_C23_primes_every_prime_in_reach_is_pinned` (G_E, N ≤ 1000) | TODO review |
| C30 | Lucas numbers: G_E trivial | PROOF (uses Lengyel via the Fibonacci argument) | Examples (Lucas numbers) | `test_C30_lucas_identity_and_pinning` | TODO review |
