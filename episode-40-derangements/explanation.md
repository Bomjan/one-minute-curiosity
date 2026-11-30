# Episode 40 — Why Random Shuffles Miss Every Original Position 37% of the Time

## The Hook
Shuffle a deck of distinct cards uniformly at random, and the probability that no card stays in its original position is almost 37%, even for a huge deck.

## The Logic
A permutation with no fixed points is called a derangement. Let D(n) count them. D(0)=1 and D(1)=0.

Choose where the first item goes: there are n-1 choices. If the item originally there moves back to the first position, the remaining n-2 items must form a derangement. Otherwise, removing the first item from its permutation cycle leaves a derangement of n-1 items. Therefore:

D(n) = (n-1)(D(n-1)+D(n-2)).

Dividing by n! gives the probability. Inclusion-exclusion also gives the exact probability as the alternating sum of (-1)^k/k! for k from 0 through n. This converges to 1/e.

## The Result
For 20 items, the probability is approximately 36.787944%. The recurrence needs O(n) arithmetic operations and two running counts; the integers grow with n, so bit complexity is not constant per operation.

Run from this folder:

```bash
python3 code.py
```
