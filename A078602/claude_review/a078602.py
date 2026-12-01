from math import factorial
def a(n):
    w = [0]*(n+1)                      # coefficients of W(x) = -x^3/(1+x+x^2)
    for m in range(3, n+1): w[m] = (-1, 1, 0)[(m-3) % 3]
    e = w[:]; e[1] = 1                 # x + W
    o = [2*v for v in w]; o[1] = 1     # x + 2W
    p, c = e, []
    for i in range(n):                 # c[i] = [x^n] (x+W)(x+2W)^i
        c.append(p[n])
        p = [sum(p[k-j]*o[j] for j in range(1, k+1)) for k in range(n+1)]
    return sum(c[i]*c[j]*factorial(i+j) for i in range(n) for j in range(n))
print([a(n) for n in range(1, 13)])
