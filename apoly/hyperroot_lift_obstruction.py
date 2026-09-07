"""Work 1794: a quotient-hyperfield root need not lift to a fixed polynomial root."""
from __future__ import annotations

import argparse

from finite_quotient_hyperfield import PrimeQuotientHyperfield
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1794-hyperroot-lift-obstruction/v1"
ARCHIVE_PATH = "evidence/hyperroot-lift-obstruction-v1.json"


def hyper_sum(field, values):
    result = frozenset({0})
    for value in values:
        result = field.add_sets(result, frozenset({value}))
    return result


def power(field, value, exponent):
    answer = 1
    for _ in range(exponent):
        answer = field.mul(answer, value)
    return answer


def hyper_evaluate(field, coefficients, value):
    return hyper_sum(field, tuple(field.mul(c, power(field, value, i))
                                  for i, c in enumerate(coefficients)))


def build(write=False):
    field = PrimeQuotientHyperfield(7, (1, 6))
    # f(T)=1+T^2 has no root in F_7 because -1 is not a square.
    upstairs_coefficients = (1, 0, 1)
    quotient_coefficients = tuple(field.class_of(c) for c in upstairs_coefficients)
    upstairs_values = tuple(sum(c * pow(x, i, 7) for i, c in enumerate(upstairs_coefficients)) % 7
                            for x in range(7))
    quotient_values = tuple(tuple(sorted(hyper_evaluate(field, quotient_coefficients, x)))
                            for x in range(len(field.classes)))
    hyperroots = tuple(x for x, outputs in enumerate(quotient_values) if 0 in outputs)
    root_class = field.class_of(1)
    witnesses = field.witnesses(field.class_of(1), field.class_of(1), 0)
    actual_roots_map_to_hyperroots = all(
        0 in hyper_evaluate(field, quotient_coefficients, field.class_of(x))
        for x, value in enumerate(upstairs_values) if value == 0)
    checks = {
        "F7_mod_pm1_has_four_classes": len(field.classes) == 4,
        "minus_one_is_not_square_mod_7": all((x * x) % 7 != 6 for x in range(7)),
        "fixed_polynomial_has_no_F7_root": all(value != 0 for value in upstairs_values),
        "class_of_one_is_hyperroot": root_class in hyperroots,
        "zero_witness_uses_opposite_representatives": (1, 6) in witnesses and (6, 1) in witnesses,
        "hyperroot_has_no_root_lift": not any(upstairs_values[x] == 0 for x in field.classes[root_class]),
        "forward_root_transport_holds": actual_roots_map_to_hyperroots,
        "converse_is_strict": bool(hyperroots) and not any(value == 0 for value in upstairs_values),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "an upstairs root maps to a quotient-hyperfield root, but the converse fails for the fixed polynomial 1+T^2 over F7",
        "field": "F7", "subgroup": field.subgroup, "classes": field.classes,
        "polynomial_low_to_high": upstairs_coefficients,
        "upstairs_values_x_0_to_6": upstairs_values,
        "quotient_coefficients": quotient_coefficients,
        "quotient_evaluation_by_class": quotient_values,
        "hyperroot_classes": hyperroots,
        "separating_mechanism": "hyperaddition may choose a representative of each coefficient class independently; those choices need not equal the fixed upstairs coefficients",
        "factorization_boundary": "zero membership is a relational certificate, not a selected root lift or a factorization of the fixed source polynomial",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
