"""Exhaustive examples of the algebra used in the hybrid argument."""
from itertools import product


def multiply(a, b):
    # GF(16) with modulus X^4 + X + 1.
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a & 16:
            a ^= 19
    return result


def conjugate(x):
    square = multiply(x, x)
    return multiply(square, square)


def mix(x):
    # Nonidentity invertible triangular map on four bits.
    return x ^ ((x << 1) & 15)


def check_protocol():
    field = range(16)
    fixed = [x for x in field if conjugate(x) == x]
    if len(fixed) != 4:
        raise ValueError("Incorrect subfield")
    cases = 0
    for theta in set(field) - set(fixed):
        for x in fixed:
            denominator = x ^ conjugate(theta)
            solutions = [y for y in field if multiply(y, denominator) == x ^ theta]
            if not denominator or len(solutions) != 1:
                raise ValueError("Encoding relation lacks a unique solution")
            cases += 1
    for k, d, y, share in product(field, repeat=4):
        tag = share ^ multiply(k, y)
        if tag ^ multiply(k ^ d, y) != share ^ multiply(d, y):
            raise ValueError("Tag conversion changed the authenticated value")
    inverse = {mix(x): x for x in field}
    for u in field:
        openings = set()
        for mask in field:
            opening = u ^ inverse[mask]
            openings.add(opening)
            mixed = mix(opening)
            expected = mix(u)
            for i in range(4):
                t = (mixed >> i) & 1
                r = (mask >> i) & 1
                if (t + (1 - 2*t)*r) % 3 != (expected >> i) & 1:
                    raise ValueError("Ternary unmasking failed")
        if openings != set(field):
            raise ValueError("Mask does not produce a uniform opening")
    print(f"PASS {cases} encoding relations, 65536 tag conversions, "
          "256 masked openings with ternary unmasking")


if __name__ == "__main__":
    check_protocol()
