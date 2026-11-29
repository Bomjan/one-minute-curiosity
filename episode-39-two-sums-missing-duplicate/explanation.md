# Two Sums Reveal Two Hidden Numbers

## The Hook
Two sums can reveal both a missing number and its replacement without sorting the array.

## The Logic
Suppose an array of length n contains the integers 1 through n, except one missing value m is replaced by a second copy of another value d.

The difference between the actual sum and the expected sum n(n+1)/2 is D = d - m.

The difference between the actual sum of squares and the expected sum of squares n(n+1)(2n+1)/6 is Q = d² - m².

Factor the difference of squares: Q = (d-m)(d+m). Since d and m are distinct, D is nonzero and Q/D = d+m.

Adding the two equations gives d = (Q/D + D)/2. Then m = d-D. All divisions are exact under the stated assumptions.

## The Result
For [1, 2, 2, 4, 5], D = -1 and Q = -5, revealing duplicate 2 and missing 3.

The algorithm uses O(n) arithmetic operations and a constant number of accumulators. Python integers avoid fixed-width overflow, although their storage and arithmetic costs grow with their bit length. The algorithm assumes exactly one missing and one duplicated value; it does not validate arbitrary inputs.

Run with `python3 code.py`. Expected output: `(2, 3)`.
