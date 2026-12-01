"""Independent count: enumerate noncrossing cross-edge sets directly (a chain in
the product order, built edge by edge), split into connected components with
union-find, then count Hamiltonian completions by same-side connectors with a
bitmask DP over labeled components. No shape series and no slot formula."""
import sys
from functools import lru_cache
sys.setrecursionlimit(10000)

def count(n):
    total = 0
    # vertices: ('L',h) / ('R',h), heights 1..n, terminals L1,R1
    def finish(edges):
        nonlocal total
        deg = {}
        for i, j in edges:
            deg[('L', i)] = deg.get(('L', i), 0) + 1
            deg[('R', j)] = deg.get(('R', j), 0) + 1
        for s in 'LR':
            for h in range(1, n + 1):
                d = deg.get((s, h), 0)
                if h == 1 and d > 1: return
                if h > 1 and not (1 <= d <= 2): return
        par = {}
        def f(x):
            par.setdefault(x, x)
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        verts = [(s, h) for s in 'LR' for h in range(1, n + 1)]
        for v in verts: f(v)
        for i, j in edges: par[f(('L', i))] = f(('R', j))
        comps = {}
        for v in verts: comps.setdefault(f(v), []).append(v)
        # stubs: vertices whose total degree must be raised by a same-side edge
        stubs = {}
        for r, vs in comps.items():
            st = [v for v in vs if (v[1] > 1 and deg.get(v, 0) == 1) or (v[1] == 1 and deg.get(v, 0) == 0)]
            ne = sum(1 for i, j in edges if f(('L', i)) == r)
            if ne != len(vs) - 1: return  # cycle: impossible for a path
            stubs[r] = st
        roots = list(comps)
        S = f(('L', 1)); T = f(('R', 1))
        if S == T: return  # terminals joined by cross edges -> only n=1
        idx = {r: b for b, r in enumerate(roots)}
        def other(r, v):
            st = stubs[r]
            # open end after entering r at v
            if r == S or r == T: return None
            assert len(st) == 2, (st, edges)
            return st[1] if st[0] == v else st[0]
        # start: open end of S
        sS = stubs[S]
        assert len(sS) == 1
        full = (1 << len(roots)) - 1
        @lru_cache(None)
        def go(mask, v):  # v: current open stub vertex
            if mask == full: return 0
            res = 0
            for r in roots:
                b = 1 << idx[r]
                if mask & b: continue
                for w in stubs[r]:
                    if w[0] != v[0]: continue
                    if r == T:
                        if mask | b == full: res += 1
                    else:
                        res += go(mask | b, other(r, w))
            return res
        total += go(1 << idx[S], sS[0])
    # enumerate chains of cross edges (i,j) strictly increasing in product order
    def rec(edges, li, rj, covL, covR):
        # covL/covR: highest heights that can no longer be covered must be covered
        finish(edges)
        for i in range(max(li, 1), n + 1):
            for j in range(max(rj, 1), n + 1):
                if edges and (i, j) == edges[-1]: continue
                # every internal left height < i not yet covered is lost forever
                if any(h > 1 and h not in covL for h in range(2, i)): break
                if any(h > 1 and h not in covR for h in range(2, j)): break
                dl = sum(1 for a, _ in edges if a == i) + 1
                dr = sum(1 for _, b in edges if b == j) + 1
                if dl > (1 if i == 1 else 2) or dr > (1 if j == 1 else 2): continue
                rec(edges + [(i, j)], i, j, covL | {i}, covR | {j})
    rec([], 1, 1, frozenset(), frozenset())
    return total

for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    P = count(n); fixed = 1 if n <= 2 else 0
    print(n, (P + fixed) // 2, P, flush=True)
