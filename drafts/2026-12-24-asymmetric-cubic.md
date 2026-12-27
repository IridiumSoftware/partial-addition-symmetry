# The smallest asymmetric cubic graph without 4-cycles (discovery notes, 2026-12-24)

Status: run on 2026-12-24; results below. Claim: C65 (EVIDENCE at discovery; COMPUTED since integration). **Integrated into the note 2026-12-25** (Question 3, first sub-item). Code: `scripts/cubic.py`. Output: `results/cubic.json`.

## Pre-registration (written before the script existed and before any enumeration)

This section is not edited after its commit. Later sections may only add to it.

### Question

What is the smallest number n of vertices of a connected cubic graph that has no 4-cycle (as a subgraph, not necessarily induced) and a trivial automorphism group? Triangles are allowed.

C63 leaves two facts unchecked: that asymmetric cubic graphs without 4-cycles exist, and that the smallest case has at least 12 vertices and 18 edges, so at least 153 sums. By C62, a labelling of such a graph as in C62 would give a pinned finite E that `refine.refine` does not separate.

Connected is enough. Each component of a graph with trivial automorphism group is a cubic graph without 4-cycles and with trivial automorphism group, so a smallest one is connected.

### Method

nauty 2.9.3 (Homebrew bottle; binaries `geng`, `countg`, `pickg`). For even n = 4, 6, 8, … (a cubic graph has an even number of vertices):

- `geng -q -c -f -d3 -D3 n`: one graph6 string for each isomorphism class of connected (`-c`) 4-cycle-free (`-f`) graphs with minimum degree at least 3 (`-d3`) and maximum degree at most 3 (`-D3`). `-q` only suppresses messages.
- `countg -q -1 --a`: the number of graphs for each group size (`--a` is the sort key "group size"; `-1` prints plain numbers, the count last).
- `pickg -q -a1`: the graphs with group size 1.

Recorded for each n: the number of graphs, the histogram of group sizes, m = 3n/2 and C(m, 2). C(m, 2) is the number of pairs of edges, and so the number of conditions on a labelling in C62. For the asymmetric graphs at the smallest n: the graph6 strings, and whether each graph has triangles.

### Stopping rule

Stop at the first n with a graph whose automorphism group is trivial, then run n + 2 for context only. The answer is the first n. If no such graph is found up to n = 20, stop and report that.

### Sanity checks (all before the 4-cycle filter is trusted)

1. Without `-f`, the numbers of connected cubic graphs for n = 4, 6, …, 14 are 1, 2, 5, 19, 85, 509 (OEIS A002851; from memory, to be compared with OEIS if it can be reached).
2. With `-t -f` (girth at least 5) the counts are 0 for n < 10 and 1 for n = 10, and that graph has group size 120 (the Petersen graph).
3. The filter against plain Python: for n = 4 to 14, the graphs of check 1 in which no two vertices have two common neighbours (tested in Python from the graph6 string) are as many as the graphs from `-f`.

If any of these fails: stop and report. The filter is not changed until the counts match.

### Independent check without nauty

From the graph6 string alone, in plain Python: each asymmetric graph at the smallest n is cubic, connected and 4-cycle-free, and a backtracking search (degree and neighbour pruning) finds only the identity as an automorphism. Control: the same search finds 120 automorphisms for the Petersen graph built from its definition (2-subsets of a 5-set, adjacent when disjoint).

The same search is run on every graph from `-f` up to the smallest n, and its histogram of group sizes must equal the one from `countg`. The completeness of the list still rests on `geng`.

### Predictions

- From memory: there is no asymmetric cubic graph below 12 vertices, and there are five on 12 vertices, among them the Frucht graph, which has 4-cycles. So n ≥ 12.
- Whether one of the other four has no 4-cycle, I do not know. The smallest n is 12 or 14, with no strong preference.

### What the answer means for C63

- n = 12: "at least 12 vertices and 18 edges, so at least 153 sums" is right and sharp.
- n > 12: it is a true lower bound, but too small.
- n < 12: it is wrong.

### Not run

No labelling search, no degree d ≥ 4, no change to C50, C62 or C63, no change to the note.

## Results (added after the run; the pre-registration above is unchanged)

From `results/cubic.json` (commit 0275841, nauty 2.9.3).

Sanity checks: all three passed. Check 1 was compared with OEIS A002851, which gives the same six values. Check 3 gives 0, 0, 0, 3, 8, 36 both ways. The Petersen control in Python gives 120.

| n | m | C(m, 2) | connected cubic, no 4-cycle | group sizes (size: number of graphs) |
| --- | --- | --- | --- | --- |
| 4, 6, 8 | 6, 9, 12 | 15, 36, 66 | 0 | |
| 10 | 15 | 105 | 3 | 6: 1, 12: 1, 120: 1 |
| 12 | 18 | 153 | 8 | 2: 1, 4: 1, 12: 2, 16: 1, 18: 1, 24: 1, 36: 1 |
| **14** | **21** | **210** | **36** | **1: 5**, 2: 10, 4: 10, 6: 2, 8: 4, 12: 3, 14: 1, 336: 1 |
| 16 (context) | 24 | 276 | 269 | 1: 111, 2: 100, 4: 33, 6: 8, 8: 6, 12: 6, 16: 2, 24: 2, 96: 1 |

The smallest n is 14, with five graphs:

| graph6 | triangles |
| --- | --- |
| `M?AA@ASqAcF?BOGo?` | 3 |
| `M?AAD?ooQWDOD_EG?` | 2 |
| `M?AAD?WoR_AoJ?Ag?` | 2 |
| `M?AAD?WKHWI_Aoo_?` | 2 |
| `M?AA@_gwCQAcE_P_?` | 1 |

The plain-Python check confirms each one: cubic, connected, no 4-cycle, only the identity automorphism. The Python group sizes equal those of `countg` for every graph up to n = 14.

Predictions against outcome: n ≥ 12 was right, and the answer is the larger of the two values left open.

For C63: its bound "at least 12 vertices and 18 edges, so at least 153 sums" is true but too small. The smallest cubic case has 14 vertices, 21 edges and 210 sums.

### Not pre-registered (checked after the run)

- The five graphs are pairwise not isomorphic, checked without nauty: the disjoint union of any two has only the identity automorphism.
- Without the 4-cycle filter, `geng -c -d3 -D3 n` with `pickg -a1` gives no asymmetric graph for n = 4 to 10, five for n = 12 and 103 for n = 14. So the note's "An asymmetric cubic graph has at least 12 vertices" is right and sharp for cubic graphs in general; by the table, all five on 12 vertices have 4-cycles. This is not in `results/cubic.json` and has no test.

### For integration

- C63 (row) and the note's doubt paragraph: replace the unchecked existence remark and the numbers 12, 18, 153 for the case without 4-cycles by C65's 14, 21, 210. In the note, the 12-vertex sentence is about all asymmetric cubic graphs and is true as it stands; the numbers that matter for C63 are the larger ones.
- Other degrees (from the review, finding 5; no computation): 21 edges and 210 sums are also the minimum over all d ≥ 2. For d = 2 the graph is a union of cycles, never asymmetric. For d ≥ 4, no 4-cycle gives n · C(d, 2) ≤ C(n, 2), so n ≥ d(d − 1) + 1 ≥ 13 and m = dn/2 ≥ 26. This does not show that 14 vertices are the minimum over all degrees.
- CI does not install nauty, so it skips `test_C65_minimality_nauty` (review, finding 1). To settle before C65 is raised to COMPUTED. *Settled 2026-12-27, after the raise of 2026-12-25:* CI installs nauty since commit 9b48cce, and the full run on that commit passed with no test skipped (151 passed, nauty 2.9.3).
