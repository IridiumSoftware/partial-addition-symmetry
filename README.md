# Partial addition and multiplicative symmetry

Which symmetries of (ℕ⁺, ·) survive when addition is allowed only on a set E? Research note, claim ledger, solvers and experiments.

## Layout

| Path | Contents |
| --- | --- |
| `note/` | The research note, `partial-addition-symmetry.md` (its source is this file) |
| `claims.md` | Every claim, its tier, and the check behind it |
| `scripts/` | Solvers and experiment scripts; see `scripts/README.md` |
| `tests/test_claims.py` | Checks for the COMPUTED claims, named by claim ID |
| `results/` | Experiment outputs (generated, never hand-edited) |
| `reviews/` | Claim review records, one file per review session |
| `.github/workflows/` | CI: full test suite, GAP included |
| `.claude/` | Claude Code settings: a Stop hook that runs the fast tests, and a read-only claim reviewer |

## Setup

```
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
```

The GAP cross-check (`test_C16_C17_gap_cross_check`) needs `gap` on PATH, with the smallgrp package for `IdGroup`. Without it the test is skipped, not failed. Install it with `brew install gap` on macOS or `sudo apt-get install gap` on Ubuntu. The C65 minimality test (`test_C65_minimality_nauty`) needs nauty (`geng`, `countg`, `pickg`) in the same way: `brew install nauty` or `sudo apt-get install nauty`. CI (`.github/workflows/tests.yml`) installs GAP and nauty and runs the full suite on every push and pull request.

## Before sharing with colleagues

1. Full test suite passes from a clean clone with the pinned requirements.
2. Every `TODO` in `claims.md` is closed or explicitly listed as open in the note.
3. Each PROOF row has had a fresh-context review (the `claim-reviewer` agent) and, ideally, one human read.
4. The group-structure claims (C16, C17) are recomputed in an independent system such as GAP, Sage or nauty.
5. LITERATURE rows are checked against primary sources, not summaries.
6. A MathSciNet / zbMATH search for prior art is done and recorded in the note.
7. Tag the shared state: `git tag -a v0.1-review -m "first colleague review"`.
