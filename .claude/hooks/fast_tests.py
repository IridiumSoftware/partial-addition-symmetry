"""Stop hook: run the fast tests, unless nothing they use has changed since they last passed.

What they use: the files in INPUTS, the Python version and the installed packages.
The note, claims.md and the README are not read by any test. The state of the last
passing run is kept in .pytest_cache/ (git-ignored); delete that file to force a run.
Exit code 2 sends Claude back to fix a failure.
"""
import hashlib
import importlib.metadata
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
INPUTS = ['scripts', 'tests', 'results', 'drafts/q1-scratch', 'requirements.txt', '.claude/hooks/fast_tests.py']
STAMP = os.path.join(ROOT, '.pytest_cache', 'fast-tests-passed')


def files():
    for name in INPUTS:
        path = os.path.join(ROOT, name)
        if os.path.isfile(path):
            yield path
        for folder, dirs, names in os.walk(path):
            dirs[:] = [d for d in dirs if d not in ('__pycache__', '.pytest_cache')]
            yield from (os.path.join(folder, n) for n in names if n != '.DS_Store')


def state():
    h = hashlib.sha256(sys.version.encode())
    for package in sorted(f"{d.metadata['Name']}=={d.version}" for d in importlib.metadata.distributions()):
        h.update(package.encode() + b'\0')
    for path in sorted(files()):
        with open(path, 'rb') as fh:
            h.update(os.path.relpath(path, ROOT).encode() + b'\0' + hashlib.sha256(fh.read()).digest())
    return h.hexdigest()


def last_passed():
    try:
        with open(STAMP) as fh:
            return fh.read().strip()
    except OSError:
        return None


before = state()
if before == last_passed():
    sys.exit(0)
run = subprocess.run([sys.executable, '-m', 'pytest', '-q', '-x', '-m', 'not slow', os.path.join(ROOT, 'tests')],
                     stdout=sys.stderr)
if run.returncode:
    sys.exit(2)
os.makedirs(os.path.dirname(STAMP), exist_ok=True)
with open(STAMP, 'w') as fh:   # the state before the run: a file changed during it is tested next time
    fh.write(before + '\n')
