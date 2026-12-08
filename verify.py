"""Check norm-one encoding properties and exact rank probabilities."""
from fractions import Fraction
from functools import reduce
from itertools import combinations
from math import comb, factorial, prod
from operator import xor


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
    encoded = [powers[(log[x ^ theta] - log[x ^ conjugate(theta)]) % order]
               for x in fixed]
    image = set(encoded)
    if len(fixed) != q or len(torus) != q+1 or image != torus - {1}:
        raise ValueError("Encoding image differs from the punctured norm-one group")
    pair_count = comb(q+1, 2)
    if len({a ^ b for a, b in combinations(torus, 2)}) != pair_count:
        raise ValueError("Repeated unordered pair sum")
    if reduce(xor, encoded) != 1:
        raise ValueError("Incorrect top-degree Boolean coefficient")
    print(f"PASS q={q}: {len(image)} encoded values, {pair_count} distinct pair sums, "
          f"Boolean degree {m}")

    if q <= 64:
        verify_character_bounds(q, m, fixed, encoded, powers, log)


def verify_character_bounds(q, m, fixed, encoded, powers, log):
    order = q*q - 1

    def base_trace(value):
        trace = 0
        for _ in range(m):
            trace ^= value
            value = powers[2 * log[value] % order] if value else 0
        return trace

    def character_bits(values):
        return sum(bit << i for i, bit in enumerate(values))

    def weight(bits):
        return bin(bits).count("1")

    input_characters = [
        character_bits(
            base_trace(powers[(log[b] + log[x]) % order]) if x else 0
            for x in fixed
        )
        for b in fixed if b
    ]
    univariate_max = 0
    bivariate_max = 0
    for mask in range(1, q*q):
        output_character = character_bits(weight(mask & y) % 2 for y in encoded)
        univariate_max = max(univariate_max, abs(q - 2 * weight(output_character)))
        for input_character in input_characters:
            combined_weight = weight(output_character ^ input_character)
            bivariate_max = max(bivariate_max, abs(q - 2 * combined_weight))
    if max(0, univariate_max - 1)**2 > 4 * q or bivariate_max**2 > 16 * q:
        raise ValueError("Linear character sum exceeded its bound")
    print(f"PASS q={q}: maximum absolute character sums {univariate_max}, "
          f"{bivariate_max} for zero and nonzero input mask")

def verify_rank_bounds():
    n = 256
    invertible_probability = prod(Fraction(2**i - 1, 2**i) for i in range(1, n + 1))
    N = 2**n
    acceptance = Fraction(0)
    for j in range(4):
        subspaces = prod((Fraction(N - 2**i, 2**j - 2**i) for i in range(j)), start=Fraction(1))
        acceptance += (-1)**j * 2**(j*(j-1)//2) * subspaces / N**j
    if acceptance != Fraction(2, 7) + Fraction(1, 3*N) + Fraction(8, 21*N**3):
        raise ValueError("Compact sampler acceptance bound failed")
    if 59649589127497217 * 5704689200685129054721 != 2**128 + 1:
        raise ValueError("Torus order factors do not match")
    print("PASS torus factor product and compact sampler acceptance bound")
    for rank, bits in [(212, 209), (213, 120), (214, 33)]:
        h = n - rank + 1
        subspaces = prod(Fraction(2**n - 2**i, 2**h - 2**i) for i in range(h))
        probability_bound = (
            Fraction(2**128 * factorial(n), 2**(n*h)) * subspaces / invertible_probability
        )
        if probability_bound >= Fraction(1, 2**bits):
            raise ValueError("Uniform-basis rank bound exceeded its stated probability")
        if 2*h > 90 or probability_bound * invertible_probability / acceptance >= Fraction(1, 2**bits):
            raise ValueError("Compact sampler rank bound failed")
        print(f"PASS dense and compact n={n}: probability of minimum rank below {rank} is less than 2^-{bits}")


if __name__ == "__main__":
    for degree, polynomial in [(3, 0x43), (4, 0x11D), (5, 0x409), (6, 0x1053), (8, 0x1100B)]:
        verify(degree, polynomial)
    nonconstant_weights = {bin(x).count("1") for x in range(1, 63)}
    if {w % 3 for w in nonconstant_weights if w % 2 == 0} != {1, 2}:
        raise ValueError("Six-point residue check failed")
    print("PASS even nonconstant six-bit weights have residues 1 and 2")
    verify_rank_bounds()
