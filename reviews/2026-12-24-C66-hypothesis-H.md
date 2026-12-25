# Review: C66, K1 is false under Hypothesis H (claim-reviewer, 2026-12-24)

Scope: claims.md row C66 (with C46, C50, C58, C61–C65); drafts/2026-12-24-hypothesis-H.md; `scripts/hypH.py`; `results/hypH.json`; `test_C66_hypothesis_H_certificate`; the note's Lemmas 4 and 5 and the uniform-graph-set part of Question 3. This is the reviewer's report, with only light formatting changes. The reviewer had no shell and ran nothing. The quotations are from the text before the fixes listed at the end.

## Verdict

C66 is sound as a conditional claim. I found no error and no gap in the argument from Hypothesis H to "C50 is false" and "C46 restricted to pinned E is false". The tier (CONJECTURE, held below PROOF) and the conditional wording are honest. The findings are three minor points: one about what the test is said to check, one about the draft's closing list, one about the negative controls. I ran nothing: my tools were read and search only. That the certificate's arithmetic passes rests on results/hypH.json and on my reading of the code.

## Findings

1. **minor** (the test is said to check slightly more than it does).
   - Row C66: "The test checks the hypotheses of H, not the argument from H to C50, which is in the draft." The same wording is in the test comment ("Checks the hypotheses of Hypothesis H ... exactly", tests/test_claims.py line 1377), the docstring of scripts/hypH.py ("checks the hypotheses of H for 224 explicit polynomials per graph"), and the scripts/README.md row ("exact checks that they satisfy the hypotheses").
   - Why: "no fixed prime divisor" covers all primes r. The code checks r ≤ 392 only. For r > 392 it checks the inputs (content 1, total degree 392), and the conclusion comes from the root-counting argument in the draft. The argument is correct, so only the description is off.
   - Fix, in the row: "The test checks irreducibility, positivity, content, total degree and ≡ 1 mod r for r ≤ 392. That no prime r > 392 is a fixed divisor follows from content and degree by the argument in the draft, as does the step from H to C50." A shorter version would do for the other three places.
2. **minor** (the draft's closing list leaves out primality of the labels).
   - Draft, last section: "The other hypotheses (finite, simple, 3-regular, two disjoint edges, distinct odd labels) are met directly."
   - Why: C62 needs distinct odd *prime* labels. Oddness and distinctness are direct, from check (e). Primality of the labels, like that of q and q′, comes only from H. The main argument says this ("For any remaining t with all 224 values prime"), so nothing is missing from the proof, only from the list.
   - Also, the argument says the labels are "distinct by (d) and the choice of t". Check (e) already gives distinct labels at every t ≥ 1, so the detour is unnecessary but not wrong.
   - Fix: add a bullet, "Labels, q and q′ prime: only from H, for the chosen t". Put it in the Results part, since the pre-registration is frozen.
3. **minor** (some branches of the checks have no negative control).
   - Test comment: "Negative controls: each check can fail." This is true for each of the functions `check_a` to `check_e` and `check_counts`, but not for every condition inside them:
     - `check_b` bundles the discriminant test and `factor_list`. The control p₀p₁ should trigger both, so the assertion would still pass if one of them stopped working.
     - No control reaches the mod 4 parts of `check_c`, the "value ≤ 2" and "even values" branches of `check_e`, or the "leading coefficient not positive" branch of `check_a`.
     - `graph_checks` has no control in this test. A broken 4-cycle check would still be caught independently, by the "42 different neighbour pairs" count and by check (d). The automorphism search has its Petersen control in the C65 test.
   - Fix (optional): assert on the failure messages, and add one control per uncovered branch. By reading, I found no fault in any of these branches.

## Checked by hand and found right

**1. Hypotheses of C62**, in both the row's and the note's wording.

- For the first graph, `M?AA@ASqAcF?BOGo?`, I decoded the graph6 string by hand:
  - It has 14 vertices and 21 edges and is simple and 3-regular.
  - All 42 neighbour pairs are different, so no two vertices have two common neighbours. Two disjoint edges exist, e.g. {0,5} and {1,6}.
  - Aut(X) = 1. The triangles are {0,5,8}, {1,6,10}, {2,7,13}. Vertex 4 is the only non-triangle vertex whose three neighbours are all off the triangles, so it is fixed. Then 11, 3, 9, 12, the three triangles, and all remaining vertices are fixed in turn.
  - One passing graph is enough for "C50 is false under H".
- Triangles in X cause no trouble: adjacent pairs are indexed by the common vertex and the pair of its neighbours.
- The counts are right: 14 + 42 + 168 = 224, 42 + 168 = C(21, 2) = 210, and 14 + 42 + 336 = 392.
- e = f = 1, because q and q′ are primes > 2.
- Distinct new primes, none of them a label, does need the extra step of leaving out finitely many t. The draft states that step, and it is correct: two different polynomials of degree ≤ 2 agree at most twice.

**2. No fixed prime divisor.**

- r = 2: M/2 is even, so the halved sums are ≡ 1 mod 2, coefficient by coefficient.
- Odd r ≤ 392: r divides M/2, so every polynomial is ≡ 1 mod r.
- r > 392: content 1 makes each factor nonzero mod r, so the product is nonzero in 𝔽_r[t]. Its degree may drop mod r but is at most 392 < r, so some residue is not a root.

**3. Hypothesis H.**

- The statement is the standard one, compared with my own knowledge of it and not with the 1958 paper.
- ℤ versus ℚ makes no difference here: the draft checks irreducibility over ℚ and content 1, which together give irreducibility in ℤ[t]. Constant polynomials cannot slip in.
- Positive leading coefficients, the fixed-divisor condition for the product, and "infinitely many positive integers t" are all stated and used correctly.

**4. The chain to C50 and C46.**

- I re-read the proof of the uniform graph sets Proposition for d = 3, including the counts: each edge has itself, 4 adjacent and 16 disjoint partners, 21 in all. `refine.refine` implements the structure that proof uses.
- H_E ≅ Aut(X) = 1. By Lemma 4 every φ ∈ G_E then only permutes primes outside P(E), so it fixes E pointwise and E is pinned.
- All 21 elements of E share one colour, so C46d fails and C50 is false.
- C58 applies because E is finite, nonempty and pinned, so C46's conclusion fails for it. The draft's direct argument (14 labels in one class, each its own orbit) is also right.

**5. Code, test and wording.**

- By reading, checks (a) to (e), the counts and the graph checks implement what the draft describes.
- The test rebuilds all 5 families from the seed, reruns every check, and compares α, β and the sha256 digest with the stored file. A changed or failing certificate would be caught.
- The stored file records a pass for every check on all 5 graphs, with no failed draws, from commit e10ec9f with `dirty: false`. Its graph list matches results/cubic.json.
- The sentence about C63 is correctly limited to these 5 graphs and to assuming H. Nothing in C66 uses C65's minimality.
- The row describes the sanity check correctly and says it is no evidence. It confirms the product identities at t = 1, 2, 3, and the test runs it for one graph only, as the row says.

## Not checked

- I did not run hypH.py, the test, or any arithmetic on the actual coefficients (content, discriminants, distinctness, digests).
- I did not decode the other 4 graphs by hand. For them I rely on the code and the stored results.
- I could not use git, so I did not confirm that the pre-registration section is unchanged since 6dfe15a. The draft shows as modified in the working tree. `git diff 6dfe15a -- drafts/2026-12-24-hypothesis-H.md` would settle it.
- I did not check the primary source for Hypothesis H. The row already says it is cited from memory.

## What was done (added by the session, not the reviewer)

- Finding 1: the row, the test comment, the docstring of `scripts/hypH.py` and the README row now say r ≤ 392, with r > 392 by the draft's argument. The docstring is the only change to the script since e10ec9f, the commit recorded in `results/hypH.json`.
- Finding 2: bullet added in the draft's Results part, with the remark that (e) alone gives distinct labels. The pre-registration is unchanged.
- Finding 3: controls added for each branch named, asserting on the failure messages, and one for `graph_checks` (a 4-cycle).
