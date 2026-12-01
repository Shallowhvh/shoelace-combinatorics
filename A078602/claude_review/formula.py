"""Independent implementation of the cluster formula (written from my own derivation)."""
import sys
from math import factorial
N = int(sys.argv[1])
# W(x) = -x^3/(1+x+x^2) = -x^3 (1-x)/(1-x^3): coefficients w_m
w = [0]*(N+1)
for m in range(3, N+1):
    r = (m-3) % 3
    w[m] = -1 if r == 0 else (1 if r == 1 else 0)
E = w[:]; E[1] = 1                       # x + W
O = [2*v for v in w]; O[1] = 1           # x + 2W
def mul(a, b):
    c = [0]*(N+1)
    for i, ai in enumerate(a):
        if ai:
            for j in range(1, N+1-i):
                if b[j]: c[i+j] += ai*b[j]
    return c
P = [E]                                  # P[i-1] = (x+W)(x+2W)^(i-1)
for i in range(2, N+1): P.append(mul(P[-1], O))
F = [factorial(k) for k in range(2*N)]
for n in range(1, N+1):
    c = [P[i][n] for i in range(n)]      # c[i-1] = c(n,i)
    print(n, sum(c[i]*c[j]*F[i+j] for i in range(n) for j in range(n)))
