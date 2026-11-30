from math import factorial

def derangements(n):
    a, b = 1, 0
    for k in range(2, n + 1):
        a, b = b, (k - 1) * (a + b)
    return a if n == 0 else b

for n in (3, 5, 10, 20):
    print(n, derangements(n), f"{derangements(n)/factorial(n):.6%}")
