"""Exhaustively check the norm-one encoding in three small binary fields."""
from itertools import combinations
from math import comb


def verify(m, modulus):
    q = 2**m
    order = q*q - 1
    powers = []
    value = 1
    for _ in range(order):
        powers.append(value)
        value <<= 1
        if value >= q*q:
            value ^= modulus
    if value != 1 or set(powers) != set(range(1, q*q)):
        raise ValueError("Polynomial failed the full multiplicative cycle check")
    log = {value: i for i, value in enumerate(powers)}

    def conjugate(a):
        return powers[q * log[a] % order] if a else 0

    fixed = [a for a in range(q*q) if conjugate(a) == a]
    theta = next(a for a in powers if conjugate(a) != a)
    torus = {a for a in powers if (q+1)*log[a] % order == 0}
    image = {powers[(log[x ^ theta] - log[x ^ conjugate(theta)]) % order]
             for x in fixed}
    if len(fixed) != q or len(torus) != q+1 or image != torus - {1}:
        raise ValueError("Encoding image differs from the punctured norm-one group")
    pair_count = comb(q+1, 2)
    if len({a ^ b for a, b in combinations(torus, 2)}) != pair_count:
        raise ValueError("Repeated unordered pair sum")
    print(f"PASS q={q}: {len(image)} encoded values, {pair_count} distinct pair sums")


if __name__ == "__main__":
    for degree, polynomial in [(4, 0x11D), (6, 0x1053), (8, 0x1100B)]:
        verify(degree, polynomial)
