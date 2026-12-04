# Merge the Smallest Files First

## The Hook
The order in which you merge files can nearly double the amount of work, even when the final file is identical.

## The Logic
Assume merging files of sizes a and b costs a + b units, and the resulting file has that size. For files of sizes 1, 2, 10 and 20, merging the two smallest each time costs 3 + 13 + 33 = 49. Merging the largest first costs 30 + 32 + 33 = 95.

A min-heap repeatedly extracts the two smallest sizes and inserts their sum. This is the optimal merge pattern, also used in Huffman coding. To see why, represent merges as a full binary tree: each original size contributes its weight once per ancestor. Two deepest sibling leaves can be assigned the two smallest weights without increasing cost. Contract those siblings into one leaf and repeat the argument on the smaller problem.

For n nonnegative sizes, the algorithm uses O(n log n) heap operations time (under constant-cost arithmetic) and O(n) auxiliary space.

## The Result
The greedy order minimizes total merge cost under this additive model. Actual file I/O can have additional costs.

Run: `python3 code.py`

Expected output: `49`.
