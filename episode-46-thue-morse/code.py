def sequence(k):
    bits = [0]
    for _ in range(k):
        # Append the mirror in bit values, not in order.
        bits += [1 - b for b in bits]
    return bits

if __name__ == '__main__':
    print(''.join(map(str, sequence(4))))
