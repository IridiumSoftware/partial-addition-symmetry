# Partial addition and multiplicative symmetry

Research code and claim ledger for G_E = Aut(ℕ⁺, ·, R_E) ⊆ Sym(P): which prime permutations survive when addition is allowed only on a set E. Definitions and proofs are in `note/`; what is claimed, and how firmly, is in `claims.md`.

## Commands

- Fast checks: `python -m pytest -q -m "not slow"`
- Full checks: `python -m pytest -q`
- Scripts live in `scripts/` and import each other by name: run them from that folder, without `python -I`.

## Conventions

- `claims.md` is the ground truth for claims. Every claim has a tier (PROOF, COMPUTED, EVIDENCE, LITERATURE, CONJECTURE, ANALOGY) and a check. Do not raise a tier without new evidence, and say why in the commit message.
- Computations are about finite sets or truncations E ∩ [1, N]. A computed result about a truncation is EVIDENCE for a statement about an infinite set, never a proof of it.
- Every new COMPUTED claim gets a test in `tests/test_claims.py` named after its claim ID.
- Experiments use fixed seeds and write to `results/` with the git commit hash and parameters. Never edit files in `results/` by hand.
- The refinement-based solvers (`refine.py`, `pinned.py`) are cross-checked against the brute-force reference `brute.py`; keep that test passing when changing them.

## Sessions

- One task per session. Discovery sessions add CONJECTURE or EVIDENCE rows; integration sessions update the note and tiers. Don't do both in one session.
