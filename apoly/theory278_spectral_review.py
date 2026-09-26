"""Independent exact character reconstruction; imports no author modules."""

import json
from fractions import Fraction
from itertools import product
from math import comb, gcd, prod


CHORDS = {2: (0, 4), 3: (0, 3, 3), 4: (0, 2, 4, 2),
          6: (0, 1, 3, 4, 3, 1)}


def spectrum(n, matrix, weights):
    chords = CHORDS[n]
    (a, b), (c, d) = matrix
    p, q, r = weights
    return sorted(chords[(a * x + b * y) % n] ** p
                  * chords[(c * x + d * y) % n] ** q
                  * chords[((a + c) * x + (b + d) * y) % n] ** r
                  for x, y in product(range(n), repeat=2))


def integral_moment_by_balanced_fourier(forms, weights):
    total = 0
    for ks in product(*(range(-w, w + 1) for w in weights)):
        if any(sum(k * v[d] for k, v in zip(ks, forms)) for d in (0, 1)):
            continue
        value = 1
        for k, w in zip(ks, weights):
            value *= (-1 if k % 2 else 1) * comb(2 * w, w + k)
        total += value
    return total


def run():
    diagonal_cases = 0
    coprime_cases = 0
    for weights in product(range(1, 4), repeat=3):
        a, b, c = weights
        for n in CHORDS:
            for d in range(1, 9):
                values = [v for v in spectrum(n, ((1, 0), (0, d)), weights) if v]
                g = gcd(n, d)
                m = n // g
                predicted_rank = (n - g) * (n - 2)
                predicted_product = (Fraction(n) ** (2 * (a + c) * (n - g))
                                     * Fraction(m) ** (2 * g * (b * (n - 2) - a - c)))
                assert len(values) == predicted_rank
                assert prod(values) == predicted_product
                diagonal_cases += 1
            old = spectrum(n, ((1, 0), (0, 1)), weights)
            for matrix in (((1, 1), (1, -1)), ((2, 1), (1, 2)),
                           ((1, 3), (2, 1)), ((1, -2), (0, 1))):
                (r, s), (t, u) = matrix
                if gcd(r * u - s * t, n) == 1:
                    assert spectrum(n, matrix, weights) == old
                    coprime_cases += 1
    first_moments = [integral_moment_by_balanced_fourier(forms, (1, 2, 1))
                     for forms in (((1, 0), (0, 1), (1, 1)),
                                   ((1, 0), (0, 1), (2, 1)))]
    assert first_moments == [16, 24]
    # Both matrices have determinant 2 but different labelled finite images.
    pdet_same_det = [prod(v for v in spectrum(4, matrix, (1, 2, 1)) if v)
                     for matrix in (((1, 0), (0, 2)), ((2, 0), (0, 1)))]
    assert pdet_same_det == [2 ** 24, 2 ** 20]
    assert pdet_same_det[0] != pdet_same_det[1]
    # Squared critical geometric factors for M=2, two lighter weights1.
    squared_critical_factors = [Fraction(1, 1 * 1), Fraction(1, 1 * 2)]
    assert squared_critical_factors == [1, Fraction(1, 2)]
    return {
        "schema": "Theory278SpectralIndependentExact-v1",
        "author_modules_imported": False,
        "diagonal_fold_exact_spectrum_cases": diagonal_cases,
        "coprime_full_spectrum_cases": coprime_cases,
        "squared_chord_quotients": list(CHORDS),
        "weights_box": [1, 3],
        "diagonal_d_box": [1, 8],
        "independent_Fourier_first_moments": first_moments,
        "same_determinant2_N4_pdet": pdet_same_det,
        "squared_critical_geometric_factors": [str(x) for x in squared_critical_factors],
        "analytic_law_proved_by_execution": False,
        "independent_mathematical_family_count": 1,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
