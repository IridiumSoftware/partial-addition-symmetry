"""C65: the smallest connected cubic graph with no 4-cycle and trivial automorphism group.

Pre-registration: drafts/2026-12-24-asymmetric-cubic.md. The enumeration uses nauty
(geng, countg, pickg). The plain-Python part (parse_graph6, has_4_cycle, automorphisms)
does not, and is used to check what nauty returns.

Run from scripts/:  python cubic.py             (sanity checks, search, writes results/cubic.json)
                    python cubic.py --sanity    (sanity checks only, writes nothing)
"""
import json
import os
import shutil
import subprocess
import sys
from collections import Counter
from itertools import combinations
from math import comb

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, '..', 'results', 'cubic.json')
CUBIC = ['-d3', '-D3']
FILTERED = ['-c', '-f']                 # connected, 4-cycle-free
A002851 = {4: 1, 6: 2, 8: 5, 10: 19, 12: 85, 14: 509}     # connected cubic graphs
N_MAX = 20


# --- plain Python, no nauty -------------------------------------------------

def parse_graph6(s):
    """Adjacency sets of a graph6 string (n <= 62)."""
    data = [ord(c) - 63 for c in s.strip()]
    n, bits = data[0], [(x >> i) & 1 for x in data[1:] for i in range(5, -1, -1)]
    assert 0 <= n <= 62 and all(0 <= x < 64 for x in data)
    assert len(data) - 1 == (comb(n, 2) + 5) // 6 and not any(bits[comb(n, 2):])
    adj = [set() for _ in range(n)]
    for (u, v), b in zip(((u, v) for v in range(n) for u in range(v)), bits):
        if b:
            adj[u].add(v)
            adj[v].add(u)
    return adj


def is_cubic(adj):
    return all(len(a) == 3 for a in adj)


def is_connected(adj):
    seen, todo = {0}, [0]
    while todo:
        for w in adj[todo.pop()] - seen:
            seen.add(w)
            todo.append(w)
    return len(seen) == len(adj)


def has_4_cycle(adj):
    return any(len(adj[u] & adj[v]) >= 2 for u, v in combinations(range(len(adj)), 2))


def triangles(adj):
    return sum(v in adj[u] and w in adj[u] and w in adj[v]
               for u, v, w in combinations(range(len(adj)), 3))


def automorphisms(adj):
    """All automorphisms, by backtracking. Vertices are placed in breadth-first order, so
    the image of a vertex is a neighbour of the image of its parent; degrees and the
    adjacencies to all vertices already placed must agree."""
    n = len(adj)
    order, parent = [], {}
    for root in range(n):
        if root in parent:
            continue
        parent[root] = None
        queue = [root]
        for u in queue:
            order.append(u)
            for w in sorted(adj[u]):
                if w not in parent:
                    parent[w] = u
                    queue.append(w)
    found, image = [], {}

    def place(i):
        if i == n:
            found.append(tuple(image[v] for v in range(n)))
            return
        v = order[i]
        used = set(image.values())
        for x in (range(n) if parent[v] is None else sorted(adj[image[parent[v]]])):
            if x in used or len(adj[x]) != len(adj[v]):
                continue
            if all((u in adj[v]) == (image[u] in adj[x]) for u in order[:i]):
                image[v] = x
                place(i + 1)
                del image[v]

    place(0)
    return found


def petersen():
    pairs = list(combinations(range(5), 2))
    return [{j for j, b in enumerate(pairs) if not set(a) & set(b)} for a in pairs]


# --- nauty ------------------------------------------------------------------

def tool(name):
    """Path of a nauty program (Homebrew: geng; Debian: nauty-geng), or None."""
    return shutil.which(name) or shutil.which('nauty-' + name)


def run(name, *args, stdin=None):
    exe = tool(name)
    if exe is None:
        raise RuntimeError(f'{name} not found: install nauty')
    return subprocess.run([exe, *args], input=stdin, capture_output=True, text=True, check=True).stdout


def geng(n, *flags):
    return run('geng', '-q', *flags, *CUBIC, str(n)).split()


def group_sizes(graphs):
    """Histogram {group size: number of graphs} from countg."""
    if not graphs:
        return {}
    out = run('countg', '-q', '-1', '--a', stdin='\n'.join(graphs) + '\n')
    hist = {int(a): int(c) for a, c in (line.split() for line in out.splitlines() if line.strip())}
    assert sum(hist.values()) == len(graphs), out
    return hist


def asymmetric(graphs):
    return run('pickg', '-q', '-a1', stdin='\n'.join(graphs) + '\n').split() if graphs else []


def nauty_version():
    exe = os.path.realpath(tool('geng'))
    parts = exe.split(os.sep)
    if 'Cellar' in parts:
        return parts[parts.index('Cellar') + 2]
    return 'unknown (' + exe + ')'


def sanity():
    """The three pre-registered checks. Raises on any mismatch."""
    cubic = {n: geng(n, '-c') for n in A002851}
    counts = {n: len(g) for n, g in cubic.items()}
    if counts != A002851:
        raise RuntimeError(f'check 1 fails: {counts}')
    girth5 = {n: geng(n, '-c', '-t', '-f') for n in (4, 6, 8, 10)}
    g5 = {n: len(g) for n, g in girth5.items()}
    if g5 != {4: 0, 6: 0, 8: 0, 10: 1} or group_sizes(girth5[10]) != {120: 1}:
        raise RuntimeError(f'check 2 fails: {g5}, {group_sizes(girth5[10])}')
    flag = {n: len(geng(n, *FILTERED)) for n in cubic}
    python = {n: sum(not has_4_cycle(parse_graph6(s)) for s in g) for n, g in cubic.items()}
    if flag != python:
        raise RuntimeError(f'check 3 fails: -f gives {flag}, Python gives {python}')
    control = len(automorphisms(petersen()))
    if control != 120:
        raise RuntimeError(f'Petersen control fails: {control}')
    return {'connected cubic graphs': counts, 'girth at least 5': g5,
            'girth 5, n = 10, group size': 120, '4-cycle-free, by -f': flag,
            '4-cycle-free, by Python': python, 'Petersen automorphisms, by Python': control}


def python_check(s):
    adj = parse_graph6(s)
    return {'graph6': s, 'cubic': is_cubic(adj), 'connected': is_connected(adj),
            '4-cycle-free': not has_4_cycle(adj), 'automorphisms': len(automorphisms(adj)),
            'triangles': triangles(adj)}


def level(n):
    graphs = geng(n, *FILTERED)
    m = 3 * n // 2
    return graphs, {'n': n, 'm': m, 'C(m, 2)': comb(m, 2), 'graphs': len(graphs),
                    'group sizes': group_sizes(graphs)}


def search():
    levels, smallest = [], None
    for n in range(4, N_MAX + 1, 2):
        graphs, row = level(n)
        if smallest is None:            # group sizes again, without nauty
            row['group sizes, by Python'] = dict(sorted(
                Counter(len(automorphisms(parse_graph6(s))) for s in graphs).items()))
            if row['group sizes, by Python'] != row['group sizes']:
                raise RuntimeError(f'group sizes differ: {row}')
        print(row, flush=True)
        levels.append(row)
        if smallest is not None:        # this was n + 2, for context only
            break
        if row['group sizes'].get(1):
            smallest = row | {'asymmetric': [python_check(s) for s in asymmetric(graphs)]}
    if smallest is not None:
        rows = smallest['asymmetric']
        assert len(rows) == smallest['group sizes'][1]
        assert all(r['cubic'] and r['connected'] and r['4-cycle-free'] and r['automorphisms'] == 1
                   for r in rows), rows
    return levels, smallest


def git(*args):
    return subprocess.run(['git', *args], capture_output=True, text=True, cwd=HERE).stdout.strip()


if __name__ == '__main__':
    checks = sanity()
    print(json.dumps(checks, indent=1), flush=True)
    if '--sanity' not in sys.argv[1:]:
        levels, smallest = search()
        payload = {'commit': git('rev-parse', 'HEAD'),
                   'dirty': bool(git('status', '--porcelain', '--untracked-files=no')),
                   'script': 'scripts/cubic.py', 'nauty': nauty_version(),
                   'flags': {'geng': ['-q', *FILTERED, *CUBIC], 'countg': ['-q', '-1', '--a'],
                             'pickg': ['-q', '-a1']},
                   'parameters': {'n max': N_MAX}, 'sanity': checks,
                   'levels': levels, 'smallest': smallest}
        with open(RESULTS, 'w') as fh:
            json.dump(payload, fh, indent=1)
            fh.write('\n')
        print(json.dumps(smallest, indent=1))
