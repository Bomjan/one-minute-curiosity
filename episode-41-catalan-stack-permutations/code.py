from math import comb

def count_outputs(n):
    # Push the next number or pop the current stack top.
    def visit(pushed, stack):
        if pushed == n and not stack:
            return 1
        total = 0
        if pushed < n:
            total += visit(pushed + 1, stack + 1)
        if stack:
            total += visit(pushed, stack - 1)
        return total
    return visit(0, 0)

for n in range(9):
    actual = count_outputs(n)
    expected = comb(2 * n, n) // (n + 1)
    assert actual == expected
    print(n, actual)
