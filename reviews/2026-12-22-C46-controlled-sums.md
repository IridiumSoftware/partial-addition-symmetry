# Review: C60–C63 and the C46 controlled-sums draft (claim-reviewer, 2026-12-22)

Scope: rows C60–C63 and the pointer in C46's Status (claims.md); drafts/2026-12-22-C46-controlled-sums.md; scripts/controlled.py; `test_C60_*`, `test_C61_*`, `test_C62_*`; results/controlled.json (from 2a5cf70). The reviewer had no shell. Two points it could not run were checked in the session afterwards: `git diff ed3c4e9 -- drafts/2026-12-22-C46-controlled-sums.md` shows only additions, all after the pre-registration (one hunk at line 53, which is "## Results" onward); and the Frucht graph, built from LCF [−5,−2,−4,2,5,−2,2,5,−2,−5,4,2], is cubic with vertex pairs (1, 10) and (2, 11) each having two common neighbours.

## Verdict

C60 is a real counterexample to C46 as stated. It does not depend on how `refine.refine` is implemented: the 8-class partition is equitable, so any correct 1-WL run keeps the vertex primes together. `fastH.H_elements` and `brute.H` read no colours. `verify_shape` is independent of the sieve and misses no condition: sums cannot collide with E (parity), with doubles, or with each other, and the relaxed rule allows only coincidences that are identical by construction. The C61 impossibility argument and pre-registration item 4 (e = f = 1 forced for C3+C3 and C3+C5) are right. The Results table, E, |P(E)| = 37, the counts 8/20, the orbit sizes 3, 5, 3, 5, 5, 15 and the order 60 match the JSON. The predictions-against-outcome statements match the pre-registration.

## Findings

1. **error.** The Frucht graph has 4-cycles, so the strict shape is impossible for it (C61's obstruction), not merely out of reach. The draft's "Not run", the Doubt paragraph and C63's check cell said otherwise. The pre-registration's "Not run" makes the same mistake; it cannot be edited, so it is corrected in Results.
2. **error.** "No cap was hit, so every run is exhaustive" is wrong for C3+C3 and relaxed C3+C4: both stopped at the 3-set limit, which is a cap.
3. **gap.** The C62 sketch does not need Whitney's theorem. φ permutes the vertex primes, and p_u p_v ∈ E iff uv is an edge, so φ induces an automorphism of X. The kernel is trivial, since fixing the vertex primes fixes every sum and hence every q, q′. So H_E ≅ Aut(X).
4. **gap.** "Exactly 8 classes" needs a separation argument (the sketch gave only "at most 8"), and it is false for X = C3 (6 classes).
5. **gap.** The "mod 3 constraints in the pre-registration" do not exist. Also, there is no local obstruction at all: vertex primes ≡ 1 mod 4·∏r make every half-sum odd and ≡ 1 mod each small prime r.
6. **gap.** C63 needs d ≥ 2. "|X| choose 2 conditions" should count pairs of edges. The standard facts behind "asymmetric cubic graphs without 4-cycles exist" should be named.
7. **minor.** C60 is COMPUTED in substance. EVIDENCE is acceptable under the session rule, but the tier cell should say why.
8. **minor.** C61's impossibility half is an unreviewed proof over all labellings; the 3 sets are evidence only for themselves.
9. **minor.** Pre-registration item 4 says "f = 1 only" restricts relaxed C3+C4, but f = 1 is forced there too.
10. **minor.** C60's "only such set" should say "up to automorphisms of X".
11. **minor.** Downstream rows that cite C46 as live (C27, C44, C54, C50's doubt, C46's Check column, the note's Question 3) should be listed for integration.
12. **minor.** The reasons for the search rejections are not in the JSON, so they cannot be checked from it.
13. **minor.** `test_C62` checks |H_E| = |Aut(X)|, not the action. `test_C61` uses `fastH` only (brute agreement is in the JSON).
14. **minor.** "A relaxed prism + K_{3,3} would be separated" is an untested expectation stated as fact.

## Fixes made

| # | Fix | Where |
| --- | --- | --- |
| 1 | Frucht excluded by the 4-cycle obstruction (checked from its LCF notation); the candidates are asymmetric regular graphs without 4-cycles; the pre-registration's wording is corrected in Results | draft (general section, Doubt; Not run); C61, C63 rows |
| 2 | Exhaustive only for the C3+C5 runs; C3+C3 and C3+C4 ended at the 3-set limit, so their rejection counts are partial | draft Results, first paragraph |
| 3 | Whitney step replaced by the direct argument, which gives H_E ≅ Aut(X); C60's hand argument shortened the same way | draft; C60, C62 rows |
| 4 | Separation argument added; hypothesis "two disjoint edges" (excludes only C3) added | draft; C62 row |
| 5 | "mod 3" removed; no local obstruction, with the reason | draft; C63 row |
| 6 | d ≥ 2; the count is per pair of edges; random-cubic-graph facts named, marked from memory and uncited | draft; C63 row |
| 7 | Tier cell says "COMPUTED in substance, recorded as EVIDENCE because discovery sessions may not add COMPUTED" (tier unchanged) | C60 row |
| 8 | Tier cell separates the 3 computed sets from the unreviewed impossibility argument (tier unchanged) | C61 row; draft |
| 9 | Correction to item 4 added in Results | draft |
| 10 | "up to automorphisms of X" | C60 row; draft |
| 11 | Rows for integration listed in C60. C46's Check column is left as it is (only the Status pointer was asked for) | C60 row |
| 12 | Sentence now says the two C3+C5 rejections were inspected in the session, with their reasons, and that the JSON does not record them | draft |
| 13 | C62 row says the test checks the order, not the action; C61 row says brute agreement comes from the JSON | C61, C62 rows |
| 14 | "expected to be … (not tested)" | draft, Not run |

No tier was changed.
