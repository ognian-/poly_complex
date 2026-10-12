"""Prospective exact hostile for direct analytic lowering of dyadic rounding.

This checks the primitive, not discontinuity of the entire Gamma normalizer.
No native lowering or mathematical promotion is performed.
"""
from fractions import Fraction
import json


def lower(x, bits):
    scale = 2 ** bits
    return Fraction((x * scale).__floor__(), scale)


def run():
    bits = 64
    center = Fraction(1, 2)
    unit = Fraction(1, 2 ** bits)
    rows = []
    for k in (2, 4, 8, 16, 32):
        epsilon = unit / (2 ** k)
        left, right = center - epsilon, center + epsilon
        assert 0 < left < center < right
        assert lower(left, bits) == center - unit
        assert lower(center, bits) == lower(right, bits) == center
        rows.append(dict(k=k, left=str(left), center=str(center), right=str(right),
                         rounded_left=str(lower(left, bits)),
                         rounded_center=str(lower(center, bits)),
                         rounded_right=str(lower(right, bits))))
    return dict(schema="Theory388BlindDyadicRoundingHostile-v1", bits=bits,
                boundary=str(center), fixed_jump=str(unit), rows=rows,
                checked="Exact rational dyadic floor values on both sides of a positive interior boundary",
                mathematical_inference="For every k>=1 the same algebra gives the fixed left jump; hence no locally analytic real function agrees with this rounding primitive on all rational inputs in a neighborhood of 1/2.",
                non_claims=["No assertion that the full Gamma normalizer output has this particular discontinuity", "No claim excluding a typed discrete branch/certificate layer", "No claim excluding fixed literal input compilation"],
                automatic_promotions=0)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
