# The Hidden Sum Inside Every Integer

## The Hook
Count the numbers coprime to each divisor of any positive integer, add those counts, and you get the original integer back.

## The Logic
Euler's totient function phi(d) counts integers k from 1 through d with gcd(k, d) = 1. In particular, phi(1) = 1.

For 12, the divisors are 1, 2, 3, 4, 6 and 12. Their totients are 1, 1, 2, 2, 2 and 4. The sum is exactly 12.

Why? Group the integers 1 through n by their greatest common divisor with n. For each divisor d of n, the group with gcd(k, n) = n/d contains exactly phi(d) integers: write k = (n/d) * j, where 1 <= j <= d and gcd(j, d) = 1. Every integer belongs to exactly one group.

Therefore the sum of phi(d) over all positive divisors d of n equals n.

## The Result
A seemingly unrelated collection of coprime counts reconstructs the original integer exactly. The demonstration uses direct enumeration for clarity, not an optimized totient algorithm.

Run with Python 3:

```bash
python3 code.py
```

Expected total: 12. The program also checks the identity for every integer from 1 through 500.
