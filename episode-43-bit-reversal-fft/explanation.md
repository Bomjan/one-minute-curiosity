# Bit Reversal: The Strange Order Behind the FFT

## The Hook

A fast Fourier transform can begin by reversing the binary digits of every array index, rather than sorting the data.

## The Logic

For eight elements, write each index using exactly three bits:

| Index | Binary | Reversed | New index |
| --- | --- | --- | --- |
| 0 | 000 | 000 | 0 |
| 1 | 001 | 100 | 4 |
| 2 | 010 | 010 | 2 |
| 3 | 011 | 110 | 6 |
| 4 | 100 | 001 | 1 |
| 5 | 101 | 101 | 5 |
| 6 | 110 | 011 | 3 |
| 7 | 111 | 111 | 7 |

The resulting order is 0, 4, 2, 6, 1, 5, 3, 7.

Start with [0]. To double the length, concatenate the old order multiplied by two with the old order multiplied by two plus one. The first half of the new indices has a leading zero; the second half has a leading one. Reversing moves that leading bit to the end.

This generates the permutation in O(n) arithmetic operations and O(n) space under the usual word-sized integer model. It does not require sorting or reversing each binary string separately.

In a common iterative radix-2 decimation-in-time FFT, this permutation arranges the input so that the butterfly stages can combine adjacent groups and produce frequency bins in natural order. Other FFT implementations need not perform this explicit permutation.

## The Result

Reversing the same fixed number of bits twice restores the original index. The permutation is its own inverse.

Run:

```bash
python3 code.py
```

Expected output:

```
[0, 4, 2, 6, 1, 5, 3, 7]
All checks passed.
```

The checks compare the generated order with direct binary reversal and verify the inverse property for powers of two from 1 through 1024. The demonstration generates the permutation, not the FFT itself.
