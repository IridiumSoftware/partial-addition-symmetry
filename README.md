# Partial addition and multiplicative symmetry

Which symmetries of multiplication survive when addition is allowed only on a set E of positive integers? This repository holds a research note with the proofs, a ledger of every claim, and the solvers and experiments behind them.

## Summary

Under multiplication, the positive integers have a very large symmetry group: every permutation of the primes gives a symmetry. Swapping 2 and 3, for example, sends 12 = 2² · 3 to 3² · 2 = 18. Under addition they have no symmetry at all. This project studies what lies between: keep all of multiplication, but allow addition only on a chosen set E.

Let P be the set of primes, and let R_E be the table of all sums a + b = c with a and b in E. The group G_E consists of the permutations of P that preserve this table. If E is empty, G_E is the group Sym(P) of all permutations. If E contains every positive integer, only the identity is left.

**Example.** For E = {5, 6, 7} the sums are 10, 11, 12, 13 and 14. The primes that divide an element of E or one of the sums are 2, 3, 5, 7, 11 and 13. On these, the only nontrivial symmetry swaps 5 with 7 and, at the same time, 11 with 13, since 5 + 6 = 11 and 7 + 6 = 13. All other primes, such as 17 and 19, can be permuted freely.

**Main results**

- **Structure.** G_E is the direct product of a constrained part, on the primes that divide an element of E or a sum in the table, and the group of all permutations of the other primes. The constrained part is a semidirect product: a product of finite symmetric groups, and a group that permutes their blocks.
- **Rigidity.** G_E is trivial for the primes, the squares, the triangular numbers and the Fibonacci numbers. It is almost surely trivial for a random set that contains each n independently with probability p_n, if p_n is nonincreasing and Σ p_n diverges. It is never trivial for a finite set, or for the powers of 2. For the numbers n ≡ a mod m with a and m coprime, it is the group of all permutations of the odd primes dividing m.
- **Realisation.** Every finite group is isomorphic to G_E for some E, and so is every countable product of finite symmetric groups. But some groups of prime permutations never occur: for two disjoint infinite sets of primes C and C′, the group Sym(C) × Sym(C′), fixing every other prime, is not a G_E.
- **Computation.** Colour refinement, a standard method for finding symmetries of graphs, provably finds G_E for large families of finite sets, and for a random set of k numbers up to N with probability tending to 1 (k fixed, N → ∞). It does not work for every finite set: an explicit set of eight numbers is a counterexample.

**The main open question** is which closed subgroups of Sym(P) occur as G_E. Section 6 of the note collects what is known.

**Status.** This is work in progress. The basic lemmas (Lemmas 1–5 of the note) and the main rigidity theorem of Section 3.2, on sets that meet every residue class, are machine-checked in Lean. Most of the other proofs have been reviewed by an AI agent, with the reports in `reviews/`, but no human read of them is recorded yet. The literature search so far is limited. `claims.md` says for each claim whether it is proved, computed, supported by numerical evidence, taken from the literature, or conjectured.

## Layout

| Path | Contents |
| --- | --- |
| `note/` | The research note, `partial-addition-symmetry.md` (its source is this file) |
| `claims.md` | Every claim, its tier (how firmly it is known), and the check behind it |
| `lean/` | Lean formalisation of Lemmas 1–5 and the counting theorems of Section 3.2; see `lean/README.md` |
| `scripts/` | Solvers and experiment scripts; see `scripts/README.md` |
| `tests/test_claims.py` | Checks for the COMPUTED claims, named by claim ID |
| `results/` | Experiment outputs (generated, never hand-edited) |
| `drafts/` | Working drafts and plans, kept as a record; the note is the current version |
| `reviews/` | Claim review records, one file per review session |
| `.github/workflows/` | CI: the full test suite, with GAP and nauty, and the Lean build |
| `.claude/` | Claude Code settings: a Stop hook that runs the fast tests when the code, the tests or the results have changed, and a read-only claim reviewer |

## Setup

```
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q -m "not slow"   # fast tests, about 2 minutes
python -m pytest -q                 # full suite, about half an hour
```

To typeset the note as a PDF, run `python scripts/note_to_latex.py`. It needs pandoc and tectonic, and writes the PDF to `note/`.

The GAP cross-check (`test_C16_C17_gap_cross_check`) needs `gap` on PATH, with the smallgrp package for `IdGroup`. Without it the test is skipped, not failed. Install it with `brew install gap` on macOS or `sudo apt-get install gap` on Ubuntu. The C65 minimality test (`test_C65_minimality_nauty`) needs nauty (`geng`, `countg`, `pickg`) in the same way: `brew install nauty` or `sudo apt-get install nauty`. CI (`.github/workflows/tests.yml`) installs GAP and nauty and runs the full suite on every push and pull request.
