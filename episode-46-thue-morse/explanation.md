# Episode 46 — A Sequence That Knows Your Binary Digits

## The Hook
Start with zero and repeatedly append its bitwise complement: the resulting sequence tells you whether each index has an odd number of binary ones.

## The Logic
The Thue–Morse sequence starts with 0, then grows to 01, 0110, and 01101001. Each step doubles its length by appending a copy with every bit flipped.

Why does this work? For indices 0 through 2^k - 1, adding 2^k sets one new binary digit without changing the lower digits. This flips the parity of the number of ones. Starting with index zero, whose parity is zero, induction proves that the value at index n is n.bit_count() % 2.

For example, index 13 is 1101 in binary, with three ones, so its value is 1.

## The Result
Run `python3 code.py` with Python 3. The output is:

```
0110100110010110
```

Generating 2^k entries takes O(2^k) time and space. If you need only one entry, compute its binary digit parity directly instead of generating the entire prefix (Python 3.10+ supports int.bit_count()).

The same sequence connects recursive construction and binary arithmetic, with no random choices involved.
