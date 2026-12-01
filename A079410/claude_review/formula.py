"""Reimplementation of the PROOF.md formula with a precomputed Pascal table,
counting inner-loop iterations to check the O(n^3) arithmetic claim."""
import sys, importlib.util, time
def run(N):
    M = 3 * N + 5
    C = [[0] * (M + 1) for _ in range(M + 1)]
    for a in range(M + 1):
        C[a][0] = 1
        for b in range(1, a + 1): C[a][b] = C[a-1][b-1] + C[a-1][b]
    fact = [1] * (M + 1)
    for a in range(1, M + 1): fact[a] = fact[a-1] * a
    def bin(a, b): return C[a][b] if 0 <= b <= a else 0
    def W(j, t): return bin(j + t - 1, j) if t > 0 else int(j == 0)
    out = {}; ops = {}
    for n in range(3, N + 1):
        P = 0; it = 0
        for d, s, bL, wt in ((0, 0, 1, 1), (1, 1, 0, 2), (0, 1, 1, 2)):
            for q in range(n):
                p = q + d
                for m in range(n):
                    if m % 2 != bL: continue
                    k = p + q + m; e = n - 1 - q - k - s
                    if e < 0: break
                    if k + s == 0: coef = int(e == 0)
                    else:
                        coef = 0
                        for j in range(min(m, e) + 1):
                            coef += C[m][j] * C[k + s + e - j - 1][e - j]; it += 1
                    B = C[k][p] * C[k - p][q] * coef
                    l = (m + 1 + bL) // 2; r = m + 1 - l
                    Cc = fact[m] * fact[p] * fact[q] * 2 ** (p + q) * W(p, l) * W(q, r)
                    P += wt * B * Cc
        assert P % 2 == 0
        out[n] = P // 2; ops[n] = it
    return out, ops
t = time.time(); out, ops = run(100); el = time.time() - t
spec = importlib.util.spec_from_file_location("v", sys.argv[1]); v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
t2 = time.time(); theirs = {n: v.count(n)[0] for n in range(3, 101)}; el2 = time.time() - t2
assert theirs == out, [n for n in out if out[n] != theirs[n]]
with open("b079410_n3_100.txt", "w") as f:
    for n in range(3, 101): f.write(f"{n} {out[n]}\n")
print("agree 3..100; mine %.2fs, verify.py %.2fs" % (el, el2))
for n in (10, 20, 40, 80, 100): print("n", n, "inner iters", ops[n], "ratio/n^3 %.4f" % (ops[n] / n**3))
print("a(100) digits", len(str(out[100])))
for n in range(3, 17): print(n, out[n])
