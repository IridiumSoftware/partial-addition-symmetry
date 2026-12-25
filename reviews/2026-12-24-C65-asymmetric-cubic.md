# Review: C65, the smallest asymmetric cubic graph without 4-cycles (claim-reviewer, 2026-12-24)

Scope: claims.md row C65 (with C61–C63); drafts/2026-12-24-asymmetric-cubic.md; `scripts/cubic.py`; `results/cubic.json`; `test_C65_*`; the note's doubt paragraph in Question 3. This is the reviewer's report, with only light formatting changes. The reviewer had no shell and ran nothing. The quotations are from the text before the fixes listed at the end.

## Verdict

**C65 is right as stated, and its tier is honest. No errors.** There are two gaps, both about reproducibility, and four minor points.

- **Checked by hand:** all five graph6 strings were decoded. Each graph is connected, cubic, 4-cycle-free and asymmetric, and the five are pairwise non-isomorphic. So "an asymmetric example exists at n = 14" and "there are at least 5" do not depend on nauty or on `cubic.py`.
- **Still resting on the enumeration:** that nothing smaller exists, that there are no more than 5 on 14 vertices, and the counts 0, 0, 0, 3, 8, 36.
- **Not run:** no test, script, nauty program or git command. "Passes" and the recorded output are taken from `results/cubic.json` and the row.

## Findings

1. **gap** (CI does not test minimality). `.github/workflows/tests.yml` line 10 installs only `gap`. `test_C65_minimality_nauty` calls `pytest.skip('nauty not installed')`, so unless the runner image already has nauty, CI is green without checking minimality or "exactly 5".
   - The row does say "skipped without nauty", so this is not dishonest. It matters at integration, because COMPUTED means "Reproduced by the named test".
   - Fix: add `nauty` to the `apt-get install` line. `cubic.tool` already looks for the Debian `nauty-` names. Confirm in the CI log that the test ran.
2. **gap** (the fast test needs a file that is not yet in git). At fault: `with open(cubic.RESULTS) as fh:` in `test_C65_asymmetric_cubic_graph`; `results/cubic.json` was untracked at the time of the review.
   - If the row and tests are committed without it, the test fails in a fresh clone, and the row cites a missing file.
   - Fix: commit `results/cubic.json` together with the row and tests.
3. **minor** (check 3 compares counts, not graphs). At fault, in the row: "`-f` agrees with a Python 4-cycle filter for n = 4 to 14". `sanity()` compares only the two numbers for each n. Python tests 4-cycle-freeness only on the unfiltered list and on the five final graphs, not on the rest of the `-f` output.
   - Fix: write "gives the same number of graphs as". Better, run the Python automorphism search on the Python-filtered unfiltered list and compare that histogram. The result then no longer depends on `-f`.
4. **minor** (the dependence on `geng` is stated honestly, but could be more precise, and could be removed). At fault: "That the lists are complete rests on `geng`".
   - The counts 3, 8 and 36 also need the lists to have no isomorphic repeats, which is checked without nauty only for the five graphs. In the other direction, the unfiltered counts match OEIS, which is some outside support for completeness.
   - Suggested wording: "That the lists are complete and free of repeats rests on `geng`, supported by the OEIS counts of the unfiltered lists."
   - Optional stronger check: for each n, the sum of n!/|Aut(X)| over the unfiltered list must equal the number of labelled connected cubic graphs. That number can be computed by a recurrence without nauty. For n = 6 it is 720/72 + 720/12 = 70. If the listed graphs are pairwise non-isomorphic, equality proves the list complete.
5. **minor** ("the smallest case" for C63 is shown only among cubic graphs). At fault, in the draft: "The smallest case has 14 vertices, 21 edges and 210 sums." C63 covers every degree d ≥ 2, and neither the draft nor the row says why another degree cannot do better. The statement is true, with a short proof:
   - For d = 2 the graph is a union of cycles, which is never asymmetric.
   - For d ≥ 4, having no 4-cycle means each pair of vertices has at most one common neighbour. So n · C(d, 2) ≤ C(n, 2), that is, n ≥ d(d − 1) + 1 ≥ 13, and m = dn/2 ≥ 26 > 21.
   - Fix: add this argument, or write "the smallest cubic case". At integration it would let the note say 210 is the minimum over all degrees. Vertices alone need care: this bound gives only n ≥ 13 for d = 4, so claim minimality over all degrees for edges and sums, not for vertices.
6. **minor** (the reason given for dropping "connected" is incomplete in the row). At fault: "since each component of an asymmetric graph is asymmetric".
   - The argument also needs each component to be cubic and 4-cycle-free. The draft says so.
   - Fix: "since each component is again cubic, 4-cycle-free and asymmetric". The same argument shows that the count of 5 at n = 14 is unchanged without "connected".

## Decoding by hand

The bits are read in the order (0,1), (0,2), (1,2), (0,3), …, which the nauty guide gives. Each string gives 21 edges. Neighbours of vertices 0 to 13, in order:

| graph6 | neighbours of 0, 1, …, 13 | triangles |
| --- | --- | --- |
| `M?AA@ASqAcF?BOGo?` | 5,8,9; 6,9,10; 7,11,13; 8,10,11; 9,11,12; 0,8,12; 1,10,13; 2,12,13; 0,3,5; 0,1,4; 1,3,6; 2,3,4; 4,5,7; 2,6,7 | 0-5-8, 1-6-10, 2-7-13 |
| `M?AAD?ooQWDOD_EG?` | 5,7,9; 6,9,10; 7,8,11; 8,12,13; 10,11,13; 0,10,12; 1,11,12; 0,2,9; 2,3,13; 0,1,7; 1,4,5; 2,4,6; 3,5,6; 3,4,8 | 0-7-9, 3-8-13 |
| `M?AAD?WoR_AoJ?Ag?` | 5,7,9; 6,9,10; 7,10,12; 8,10,11; 8,12,13; 0,11,12; 1,11,13; 0,2,9; 3,4,13; 0,1,7; 1,2,3; 3,5,6; 2,4,5; 4,6,8 | 0-7-9, 4-8-13 |
| `M?AAD?WKHWI_Aoo_?` | 5,7,13; 6,11,13; 7,9,10; 8,9,11; 8,10,12; 0,10,11; 1,12,13; 0,2,12; 3,4,9; 2,3,8; 2,4,5; 1,3,5; 4,6,7; 0,1,6 | 1-6-13, 3-8-9 |
| `M?AA@_gwCQAcE_P_?` | 5,9,10; 6,9,13; 7,8,9; 7,11,12; 8,10,12; 0,11,13; 1,12,13; 2,3,10; 2,4,11; 0,1,2; 0,4,7; 3,5,8; 3,4,6; 1,5,6 | 1-6-13 |

- **Cubic and 4-cycle-free:** every vertex has three neighbours. In each graph the 14 · 3 = 42 pairs of vertices with a common neighbour are all different, so no pair has two.
- **Asymmetric:** an automorphism permutes the triangles. In each graph, following which vertices touch which triangles fixes every vertex. For the first graph:
  - 4 is the only vertex with no neighbour in a triangle, so it is fixed.
  - 3 is the only other non-triangle vertex not adjacent to 4, so it is fixed, and so is 11, its only neighbour outside the triangles.
  - 11 is adjacent to 2, which fixes the triangle 2-7-13. The edge 6-13 joins it to 1-6-10, so all three triangles are fixed.
  - The remaining vertices follow one at a time.
- **Pairwise non-isomorphic:** the triangle counts 3, 2, 2, 2, 1 leave only the middle three to compare.
  - In the third graph no vertex outside the triangles is adjacent to both. In the second (vertex 2) and the fourth (vertex 11) there is one.
  - An isomorphism from the second to the fourth is forced to send 2, 11, 4, 6, 10, 1, 12 to 11, 5, 0, 10, 7, 2, 4. In the second graph 4 and 12 are attached to the same triangle, but their images 0 and 4 are attached to different ones, so there is none.

Not checked by hand: the 3 graphs on 10 vertices, the 8 on 12, the other 31 on 14, and any group size other than 1.

## Checked and found right

**Statement**
- "No 4-cycle" is meant as a subgraph. This is what `has_4_cycle` tests (two vertices with two common neighbours), and it is C62's condition.
- Cubic graphs have an even number of vertices, at least 4, so n = 4, 6, …, 14 covers every case up to 14.

**`scripts/cubic.py`**
- `parse_graph6` uses the right bit order and checks length and padding.
- `automorphisms` is sound: a complete assignment is injective and preserves both adjacency and non-adjacency with every placed vertex. It is complete: it restricts an image only by conditions every automorphism satisfies. On disconnected graphs, each new component's root may go to any unused vertex, so it is right there too.
- The flags match the help texts in the installed nauty 2.9.3 guide: `geng -c -f -t -d# -D#`, `countg --a` with `-1` (count last, no total), `pickg -a1`. The `countg` parsing fits that format, and an assertion checks the total.

**Tests**
- The disjoint-union argument is right for connected asymmetric graphs: the union has 2 automorphisms if they are isomorphic, otherwise 1. The test checks connectedness first and includes a positive control.
- The fast test shows existence and at least 5, and its comment says "Existence at n = 14 only". The slow test covers minimality, exactly 5, the six counts and both smallest group sizes. Together they test the whole claim when nauty is present.

**Tier and comparisons**
- EVIDENCE is right under the discovery-session rule, and the row explains why. The statement is finite, so COMPUTED would fit at integration, once findings 1 and 2 are dealt with.
- "True but too small" is right for C63's bound. The note's doubt sentence concerns all asymmetric cubic graphs and is also true, though not sharp for the case without 4-cycles.
- 210 is right: 14 · 3 = 42 adjacent pairs and 168 disjoint pairs, each giving its own sum under C62.
- The row claims no labelling, and says so in its last sentence.

**Numbers**
- The row, the draft, `results/cubic.json` and the tests agree on every number they share, and the histograms add up to 3, 8, 36 and 269.
- The draft's figures without the filter (five asymmetric graphs on 12 vertices, 103 on 14) are in neither the results file nor a test, as the draft says. They could not be checked.
- It could not be confirmed from git history that the pre-registration text is unchanged since its commit.

## What was done (added by the session, not the reviewer)

- Finding 1: open, for the integration session. CI was not changed.
- Finding 2: `results/cubic.json` is committed together with the row and the tests.
- Findings 3, 4, 6: wording fixed in the row. The optional stronger checks were not made.
- Finding 5: the draft now says "the smallest cubic case"; the argument for other degrees is noted there for integration.
