from math import gcd

def phi(n):
    return sum(gcd(k, n) == 1 for k in range(1, n + 1))

def divisor_sum(n):
    return sum(phi(d) for d in range(1, n + 1) if n % d == 0)

n = 12
for d in range(1, n + 1):
    if n % d == 0:
        print(f"phi({d}) = {phi(d)}")
print("Total:", divisor_sum(n))

for n in range(1, 501):
    assert divisor_sum(n) == n
