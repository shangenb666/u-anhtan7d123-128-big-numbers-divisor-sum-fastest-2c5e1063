"""Sum of divisors for up to 128 integers below 2^62.

Reads the single case file in /input (or $MAKEFUN_INPUT_DIR), writes the
matching .out in /output (or $MAKEFUN_OUTPUT_DIR); with no input file it
uses stdin/stdout for local checks. Each number is factored (primorial
gcd strip to 47, deterministic Miller-Rabin below 2^64, square/cube
roots, Brent Pollard rho) and sigma is the product over prime powers of
(p^(e+1)-1)/(p-1). Results are cached by value. Deterministic: rho
seeds are fixed (start 2, x^2 + c for c = 1, 2, ...), never random.
"""

import os
import sys
from math import gcd, isqrt

SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
PRIMORIAL = 1
for _p in SMALL:
    PRIMORIAL *= _p
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    # Exact below 2^64; callers pass n with no prime factor up to 47.
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                take = 256 if 256 < r - k else r - k
                for i in range(take):
                    y = (y * y + c) % n
                    q *= x - y
                    if i & 15 == 15:
                        q %= n
                q %= n
                g = gcd(q, n)
                k += 256
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def split(n, exp):
    if n == 1:
        return
    if is_prime(n):
        exp[n] = exp.get(n, 0) + 1
        return
    root = isqrt(n)
    if root * root == n:
        sub = {}
        split(root, sub)
        for p, e in sub.items():
            exp[p] = exp.get(p, 0) + 2 * e
        return
    r = round(n ** (1.0 / 3.0))
    for cand in (r - 2, r - 1, r, r + 1, r + 2):
        if cand > 1 and cand * cand * cand == n:
            sub = {}
            split(cand, sub)
            for p, e in sub.items():
                exp[p] = exp.get(p, 0) + 3 * e
            return
    d = pollard(n)
    split(d, exp)
    split(n // d, exp)


def sigma(n, cache):
    got = cache.get(n)
    if got is not None:
        return got
    exp = {}
    rest = n
    while gcd(rest, PRIMORIAL) > 1:
        for p in SMALL:
            while rest % p == 0:
                exp[p] = exp.get(p, 0) + 1
                rest //= p
        if rest == 1:
            break
    if rest > 1:
        split(rest, exp)
    total = 1
    for p, e in exp.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    cache[n] = total
    return total


def solve(data):
    nums = data.split()
    if not nums:
        return ""
    cache = {}
    lines = [str(sigma(int(tok), cache)) for tok in nums[1:1 + int(nums[0])]]
    return "\n".join(lines) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = sorted(name for name in os.listdir(in_dir) if name.endswith(".in"))
    except OSError:
        names = []
    if names:
        with open(os.path.join(in_dir, names[0]), "rb") as fh:
            data = fh.read()
        try:
            os.makedirs(out_dir, exist_ok=True)
        except OSError:
            pass
        with open(os.path.join(out_dir, names[0][:-3] + ".out"), "w",
                  encoding="utf-8", newline="\n") as fh:
            fh.write(solve(data))
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
