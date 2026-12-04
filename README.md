# Partial addition and multiplicative symmetry

Which symmetries of (ℕ⁺, ·) survive when addition is allowed only on a set E? Research note, claim ledger, solvers and experiments.

## Layout

| Path | Contents |
| --- | --- |
| `note/` | The research note (export the Claude doc as Markdown into this folder) |
| `claims.md` | Every claim, its tier, and the check behind it |
| `scripts/` | Solvers and experiment scripts; see `scripts/README.md` |
| `tests/test_claims.py` | Checks for the COMPUTED claims, named by claim ID |
| `results/` | Experiment outputs (generated, never hand-edited) |
| `.claude/` | Claude Code settings: a Stop hook that runs the fast tests, and a read-only claim reviewer |

## Setup

```
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
```

## Before sharing with colleagues

1. Full test suite passes from a clean clone with the pinned requirements.
2. Every `TODO` in `claims.md` is closed or explicitly listed as open in the note.
3. Each PROOF row has had a fresh-context review (the `claim-reviewer` agent) and, ideally, one human read.
4. The group-structure claims (C16, C17) are recomputed in an independent system such as GAP, Sage or nauty.
5. LITERATURE rows are checked against primary sources, not summaries.
6. A MathSciNet / zbMATH search for prior art is done and recorded in the note.
7. Tag the shared state: `git tag -a v0.1-review -m "first colleague review"`.
