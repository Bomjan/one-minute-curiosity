def bit_reverse_order(n):
    if n < 1 or n & (n - 1):
        raise ValueError('n must be a positive power of two')
    order = [0]
    while len(order) < n:
        # Append a new low bit to every reversed index.
        order = [2 * x for x in order] + [2 * x + 1 for x in order]
    return order


if __name__ == '__main__':
    print(bit_reverse_order(8))
    for k in range(11):
        n = 1 << k
        order = bit_reverse_order(n)
        expected = [int(format(i, f'0{k}b')[::-1], 2) for i in range(n)]
        assert order == expected
        assert all(order[order[i]] == i for i in range(n))
    print('All checks passed.')
