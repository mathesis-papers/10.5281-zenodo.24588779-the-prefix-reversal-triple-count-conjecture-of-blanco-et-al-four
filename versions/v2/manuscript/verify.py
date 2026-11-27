import json
from fractions import Fraction
from math import factorial, gcd, prod


PRIMES = (3, 5, 7, 11, 13, 17, 19)
FOUR_PAIRS = {(0, 3), (1, 2), (2, 1), (2, 3), (3, 0), (3, 2)}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def prefix_reversal(degree, length):
    return tuple(length - 1 - position if position < length else position for position in range(degree))


def subgroup_order(degree, larger, smaller):
    generators = [prefix_reversal(degree, length) for length in (degree, larger, smaller)]
    identity = tuple(range(degree))
    elements = [identity]
    seen = {identity}
    for permutation in elements:
        for generator in generators:
            image = tuple(permutation[position] for position in generator)
            if image not in seen:
                seen.add(image)
                elements.append(image)
    return len(elements)


def check_constants():
    four_pairs = {(larger, smaller) for larger in range(4) for smaller in range(4)
                  if larger % 2 != smaller % 2 and ({larger, smaller} & {2, 3})}
    require(four_pairs == FOUR_PAIRS, "Residues modulo four")
    modulus = 4 * prod(PRIMES)
    residues = 6 * prod(prime * prime - 1 for prime in PRIMES)
    coefficient = Fraction(residues, 4 * modulus * modulus)
    deficit = Fraction(1, 13) - coefficient
    require(modulus == 19399380, "Seven-prime modulus")
    require(residues == 115579079884800, "Seven-prime residue count")
    require(coefficient == Fraction(1146617856, 14933966047), "Seven-prime coefficient")
    require(deficit == Fraction(2148763, 14933966047) and deficit > 0, "Positive deficit")
    for primes in [(), (3,), (3, 5), (3, 5, 7)]:
        small_modulus = 4 * prod(primes)
        for residue in range(3):
            actual = sum((larger % 4, smaller % 4) in FOUR_PAIRS
                         and all((larger % prime, smaller % prime) != (residue % prime, residue % prime)
                                 for prime in primes)
                         for larger in range(small_modulus) for smaller in range(small_modulus))
            require(actual == 6 * prod(prime * prime - 1 for prime in primes), "Small CRT count")
    return {"primes": PRIMES, "modulus": modulus, "admissible_residue_pairs": residues,
            "coefficient": str(coefficient), "deficit_from_one_thirteenth": str(deficit)}


def check_groups():
    rows = []
    tested = 0
    generating = 0
    for degree in range(4, 9):
        pairs = []
        for larger in range(3, degree):
            for smaller in range(2, larger):
                order = subgroup_order(degree, larger, smaller)
                tested += 1
                pairs.append({"m": larger, "k": smaller, "order": order})
                if order != factorial(degree):
                    continue
                generating += 1
                require(larger + smaller >= degree - degree % 2, "Triangle condition")
                if degree % 2 == 0:
                    require(larger % 2 != smaller % 2, "Opposite parities")
                if degree % 4 == 0:
                    require((larger % 4, smaller % 4) in FOUR_PAIRS, "Six residue pairs")
                for modulus in range(3, degree + 1):
                    require(not (larger % modulus == smaller % modulus == degree % modulus),
                            "Modular obstruction")
        rows.append({"degree": degree, "f": sum(pair["order"] == factorial(degree) for pair in pairs),
                     "subgroup_orders": pairs})
    require(rows[3]["f"] == 8 and rows[4]["f"] == 5, "Published small-degree counts")
    return {"degree_range": [4, 8], "pairs_tested": tested, "generating_pairs": generating, "rows": rows}


def check_invariant_sets():
    cases = 0
    for degree in range(4, 65):
        for modulus in range(3, degree + 1):
            selected = {position for position in range(degree)
                        if position % modulus in {0, (degree - 1) % modulus}}
            require(0 < len(selected) < degree, "Proper nonempty residue set")
            for length in range(1, degree + 1):
                if length % modulus == degree % modulus:
                    reversal = prefix_reversal(degree, length)
                    require({reversal[position] for position in selected} == selected, "Invariant residue set")
                    cases += 1
    return {"degree_range": [4, 64], "moduli": "3 through degree", "reversal_lengths": "1 through degree",
            "invariant_cases_tested": cases}


def check_lattice():
    tested = 0
    for degree in range(1, 65):
        for modulus in range(1, 17):
            counts = [[0] * modulus for unused in range(modulus)]
            for larger in range(degree):
                for smaller in range(larger):
                    if larger + smaller >= degree:
                        counts[larger % modulus][smaller % modulus] += 1
            for row in counts:
                for count in row:
                    require(4 * modulus * modulus * count <= (degree + 2 * modulus) ** 2, "Lattice estimate")
                    tested += 1
    return {"degree_range": [1, 64], "modulus_range": [1, 16], "residue_fibers_tested": tested}


def check_sieve():
    tested = 0
    for primes in [(), (3,), (3, 5), (3, 5, 7)]:
        modulus = 4 * prod(primes)
        residues = 6 * prod(prime * prime - 1 for prime in primes)
        for degree in range(4, 129, 4):
            if degree < max((4,) + primes):
                continue
            actual = sum((larger % 4, smaller % 4) in FOUR_PAIRS
                         and all(not (larger % prime == smaller % prime == degree % prime) for prime in primes)
                         for larger in range(degree) for smaller in range(larger)
                         if larger + smaller >= degree)
            require(4 * modulus * modulus * actual <= residues * (degree + 2 * modulus) ** 2,
                    "Finite-prime sieve bound")
            tested += 1
    return {"degree_range": [4, 128], "degree_step": 4,
            "prime_sets": [[], [3], [3, 5], [3, 5, 7]], "cases_tested": tested}


def main():
    result = {"schema_version": 1, "status": "checks_passed", "arithmetic": "exact integers and rational numbers",
              "constants": check_constants(), "groups": check_groups(),
              "invariant_sets": check_invariant_sets(), "lattice": check_lattice(), "sieve": check_sieve(),
              "permutation_identities": check_identities()}
    print(json.dumps(result, indent=2))


def check_identities():
    masks = [sum((left % 2 != right % 2 if residue % 2 == 0 else bool(left % 2 or right % 2))
                 and any((residue - gap) % 4 in (2, 3) for gap in (0, left, right))
                 for left in range(4) for right in range(4)) for residue in range(4)]
    require(masks == [6, 9, 8, 12], "Four residue masks")
    commutators = 0
    shifted_cycles = 0
    for degree in range(5, 48):
        for smaller in range(1, degree):
            for larger in range(smaller + 1, degree - smaller):
                span = smaller + larger
                tail = degree - span
                def step(gap, point):
                    return point + gap if point <= degree - gap else degree + 1 - point
                def back(gap, point):
                    return point - gap if point > gap else degree + 1 - point
                for point in range(1, degree + 1):
                    actual = step(smaller, step(larger, back(smaller, back(larger, point))))
                    expected = (point - 1 + 2 * smaller) % span + 1 if point <= span else point
                    require(actual == expected, "Gap commutator")
                commutators += 1
                if span % 2 or degree % 2 == 0 or gcd(smaller, larger) != 1:
                    continue
                shift = min(smaller, tail)
                def cycle(point):
                    return (point + 1) % span + 1 if point <= span else point
                def cycle_back(point):
                    return (point - 3) % span + 1 if point <= span else point
                def shifted(point):
                    return shift + cycle(point - shift) if shift < point <= shift + span else point
                for point in range(1, degree + 1):
                    actual = (step(smaller, cycle(back(smaller, point))) if smaller <= tail
                              else degree + 1 - cycle_back(degree + 1 - point))
                    require(actual == shifted(point), "Translated cycle")
                first = [1, *range(span + 1, span + shift + 1, 2), *range(shift + 2, 1, -2)]
                second = [2, *range(span + 2, span + shift, 2), *range(shift + 1, 2, -2)]
                mapping = {point: seq[(index + 1) % len(seq)] for seq in (first, second)
                           for index, point in enumerate(seq)}
                for point in range(1, degree + 1):
                    require(shifted(cycle_back(point)) == mapping.get(point, point), "Two cycle supports")
                shifted_cycles += 1
    return {"degree_range": [5, 47], "commutators": commutators,
            "shifted_cycles": shifted_cycles, "residue_masks": masks}


if __name__ == "__main__":
    main()
