"""Independent recomputation of H_E in GAP (C16, C17; also C8, C15 as controls).

gap/cross_check.g computes H_E from the definition alone, sharing no code with
the Python solvers. This runner calls it and parses its output; run as a script
it also writes results/gap_cross_check.json with the commit and GAP version.

Requires `gap` on PATH (GAP 4.16.1 with the smallgrp package was used).
"""
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
GAP_SCRIPT = os.path.join(HERE, 'gap', 'cross_check.g')
RESULTS = os.path.join(HERE, '..', 'results', 'gap_cross_check.json')


def gap_available():
    return shutil.which('gap') is not None


def run_gap(timeout=600):
    """Return {E (sorted tuple): record} from the GAP script."""
    out = subprocess.run(['gap', '-q', '-A', GAP_SCRIPT], stdin=subprocess.DEVNULL,
                         capture_output=True, text=True, timeout=timeout, cwd=os.path.dirname(GAP_SCRIPT))
    if out.returncode != 0:
        raise RuntimeError(f'gap exited {out.returncode}:\n{out.stdout}\n{out.stderr}')
    records = {}
    for line in out.stdout.splitlines():
        if line.strip():
            r = json.loads(line)
            records[tuple(sorted(r['E']))] = r
    return records


def as_moved(elements):
    """Group elements as a set of frozensets of moved (p, image) pairs."""
    return {frozenset(map(tuple, g)) for g in elements}


def main():
    records = run_gap()
    commit = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True, cwd=HERE).stdout.strip()
    dirty = bool(subprocess.run(['git', 'status', '--porcelain', '--untracked-files=no'], capture_output=True, text=True, cwd=HERE).stdout.strip())
    payload = {
        'commit': commit,
        'dirty': dirty,
        'gap_version': next(iter(records.values()))['gap_version'],
        'script': 'scripts/gap/cross_check.g',
        'results': list(records.values()),
    }
    with open(RESULTS, 'w') as f:
        json.dump(payload, f, indent=1)
        f.write('\n')
    for r in records.values():
        print(r['E'], r['order'], r['id'], r['structure'], r['orbit_actions'])


if __name__ == '__main__':
    sys.exit(main())
