# Episode 41 — A Stack Cannot Produce Every Permutation

## The Hook
Feed ten distinct numbers into a stack in fixed order, and only 16,796 of the 3,628,800 possible output orders can be produced.

## The Logic
You may push the next input number or pop the top of the stack into the output. For input 1, 2, 3, five orders are possible: 123, 132, 213, 231, 321. The order 312 is impossible: after popping 3, the 2 blocks access to 1.

Every valid operation sequence contains n pushes and n pops, and no prefix can contain more pops than pushes. Each output uniquely determines its operation sequence: to emit the next desired value, push until it is on top, then pop; if it is already buried, that output is impossible.

There are binomial(2n, n) unrestricted operation sequences. By reflecting the prefix through the first excess pop, invalid sequences correspond bijectively to sequences with n+1 pushes and n-1 pops. Subtracting their count gives the Catalan number:

C(n) = binomial(2n, n) / (n+1).

The demonstration recursively counts legal operation sequences for n=0 through 8 and compares them with the formula. It enumerates paths, not all n! permutations; the formula avoids that enumeration entirely.

## The Result
A simple last-in-first-out restriction eliminates most possible arrangements. Catalan numbers also count balanced parentheses and many tree structures.

Run with Python 3.8 or later:

```bash
python3 code.py
```

The final line should be `8 1430`.
