import os
from math import gcd, isqrt

small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
bases = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def prime(n):
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    c = 1
    while True:
        y, r, d = 2, 1, 1
        while d == 1 and r <= 1 << 18:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
                d = gcd(x - y, n)
                if d != 1:
                    break
            r *= 2
        if 1 < d < n:
            return d
        c += 1


def factor(n, f):
    for p in small:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        if n == 1:
            return
    if prime(n):
        f[n] = f.get(n, 0) + 1
        return
    r = isqrt(n)
    if r * r == n:
        sub = {}
        factor(r, sub)
        for p, e in sub.items():
            f[p] = f.get(p, 0) + 2 * e
        return
    d = rho(n)
    factor(d, f)
    factor(n // d, f)


def sigma(x):
    f = {}
    factor(x, f)
    out = 1
    for p, e in f.items():
        out *= (p ** (e + 1) - 1) // (p - 1)
    return out


inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
cache = {}
for name in sorted(os.listdir(inp)):
    if not name.endswith(".in"):
        continue
    with open(os.path.join(inp, name)) as fh:
        data = list(map(int, fh.read().split()))
    lines = []
    for x in data[1:(data[0] if data else 0) + 1]:
        if x not in cache:
            cache[x] = sigma(x)
        lines.append(str(cache[x]))
    with open(os.path.join(out, name[:-3] + ".out"), "w") as fh:
        if lines:
            fh.write("\n".join(lines) + "\n")
