# u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) [![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/shangenb666/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) [![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/shangenb666/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Sum of all positive divisors for up to 128 integers, each between 2 and
2^62 - 1, one answer per line.

## How it works

Each number is factored, then sigma is the product over its prime powers
of (p^(e+1) - 1) / (p - 1). Factoring: one gcd against the primorial of
the primes up to 47 strips small factors; deterministic Miller-Rabin
(seven bases, exact below 2^64) settles primality; squares and cubes are
taken out by integer roots; Brent's Pollard rho (gcd batched over 256
steps, fixed seeds) splits the rest. Results are cached by value.

Reads the single `.in` file in `/input` (or `$MAKEFUN_INPUT_DIR`) and
writes the matching `.out` in `/output` (or `$MAKEFUN_OUTPUT_DIR`); with
no input file present it reads stdin and writes stdout.

## Sample

Input `3 / 12 / 999999937 / 1000000016000000063` (one per line) gives:

```text
28
999999938
1000000018000000080
```

## Parameters

Small-prime strip to 47; Miller-Rabin bases 2, 325, 9375, 28178, 450775,
9780504, 1795265022; Pollard-Brent batch 256, deterministic seeds.
Python 3.13, standard library only, single file `main.py`.
