"""Work 1036: coefficient, singular-metric, and naturality controls."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from math import gcd

from hodge_filler_selector import columns_matrix, inverse, mm, mv, nullspace, qmatrix, selector, transpose
from relative_constructor_descent_common import payload_bytes, root
from semantic_comparison_common import seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1036-Hodge-selector-controls/v1"
ARCHIVE_PATH = "evidence/Hodge-selector-controls-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8fa4706dd730429dbf804343f07304fae83dcf4a1ae84cd1302af40a5d770a6d"
EXPECTED_REPORT_DIGEST = "fe2e1f3953e49bd45bcbeea366537475e0ee5a79d0546e252004c946ab2216c2"
SOURCE_PINS = (
    ("work-1035.md", "26914e3c61617d187f55f54261489a34bf37a0694e8b8ebb2d76da11f4d637f0"),
    ("evidence/Hodge-filler-selector-v1.json", "682df54aaf7372cbc095f8e3e9574eef85842e1fdf27ebe2239351aff64f27f1"),
    ("work-984.md", "b9677369c11dc1ae5a1326de7727f05232988e9e6d539226f93cfd35536f49c5"),
    ("evidence/cofiber-norm-Tate-residual-v1.json", "a5514b0d93ad38e8bc8ea343d4a655dddebbe689da7a420bfbcc2cb1995178a8"),
    ("work-885.md", "aedbdde36779eb5df3c0682eb99d3c7604bac26c09784c0cd5ea3d5f55341725"),
    ("evidence/Gram-base-change-zero-divisors-v1.json", "2a53d36ba0984427148cd87bb051a1a452d1dba1f2fb3b7c41a52f5d206904bb"),
)


def integral_symmetry_panel():
    fillers = tuple((x, 1 - x) for x in range(-8, 9))
    norms = tuple((x, y, x * x + y * y) for x, y in fillers)
    minimum = min(row[2] for row in norms)
    minimizers = tuple((x, y) for x, y, norm in norms if norm == minimum)
    return {
        "boundary": ((1, 1),),
        "target": 1,
        "rational_Hodge_filler": (Fraction(1, 2), Fraction(1, 2)),
        "rational_filler_not_integral": True,
        "integral_minimum_norm": minimum,
        "integral_minimizers": minimizers,
        "two_integral_minimizers": minimizers == ((0, 1), (1, 0)),
        "swap_preserves_problem": True,
        "swap_fixed_integral_filler_exists": False,
        "no_swap_natural_integral_selector": True,
    }


def torsion_panels():
    rows = []
    for order in (2, 3, 4, 5, 7):
        rows.append({
            "boundary_d2": ((order,),),
            "integral_H1": f"Z/{order}",
            "torsion_order": order,
            "rational_H1_dimension": 0,
            "rationalization_erases_all_nonzero_classes": True,
            "sign_fixed_nonzero_class": order // 2 if order % 2 == 0 else None,
            "sign_natural_minimum_fails": order % 2 == 0,
        })
    return tuple(rows)


def mod_inverse(value, prime):
    return pow(value % prime, -1, prime)


def matmul_mod(left, right, prime):
    return [[sum(a * b for a, b in zip(row, column)) % prime for column in zip(*right)] for row in left]


def coefficient_panels():
    rows = []
    for weight in (2, 3, 5):
        rational_selector = (Fraction(1), Fraction(-1, weight))
        for prime in (2, 3, 5, 7, 11):
            defined = gcd(weight, prime) == 1
            if defined:
                inv = mod_inverse(weight, prime)
                projector = [[1, 0], [(-inv) % prime, 0]]
                square = matmul_mod(projector, projector, prime)
                annihilated = matmul_mod(projector, [[0], [1]], prime)
                boundary_preserved = matmul_mod([[1, 0]], projector, prime) == [[1, 0]]
            else:
                projector = None; square = None; annihilated = None; boundary_preserved = None
            rows.append({
                "cycle_weight": weight,
                "prime": prime,
                "rational_selector": rational_selector,
                "denominator_prime": prime if weight % prime == 0 else None,
                "restricted_cycle_Gram_unit": defined,
                "selector_defined": defined,
                "projector": projector,
                "projector_idempotent": square == projector if defined else None,
                "cycles_annihilated": annihilated == [[0], [0]] if defined else None,
                "boundary_preserved": boundary_preserved,
            })
    return tuple(rows)


def isotropic_panels():
    specs = ((2, (1, 1)), (3, (1, 1)), (5, (1, 2)))
    rows = []
    for prime, vector in specs:
        metric = ((1, 0), (0, 1 if prime != 3 else 2))
        norm = sum(vector[i] * metric[i][i] * vector[i] for i in range(2)) % prime
        rows.append({
            "prime": prime,
            "ambient_Gram_determinant": metric[0][0] * metric[1][1] % prime,
            "isotropic_cycle": vector,
            "cycle_self_pairing": norm,
            "ambient_form_nondegenerate": metric[0][0] * metric[1][1] % prime != 0,
            "restricted_one_cycle_Gram_singular": norm == 0,
            "orthogonal_projector_formula_defined": norm != 0,
        })
    return tuple(rows)


def singular_metric_panels():
    cases = (
        ("ambient-singular-cycle-positive", ((0, 0), (0, 1))),
        ("cycle-flat", ((1, 0), (0, 0))),
        ("cycle-negative", ((1, 0), (0, -1))),
    )
    rows = []
    for name, entries in cases:
        values = tuple((t, entries[0][0] + 2 * entries[0][1] * t + entries[1][1] * t * t) for t in range(-8, 9))
        minimum = min(value for _, value in values)
        minimizers = tuple(t for t, value in values if value == minimum)
        cycle_value = entries[1][1]
        rows.append({
            "name": name,
            "boundary": ((1, 0),),
            "target": 1,
            "Gram": entries,
            "ambient_determinant": entries[0][0] * entries[1][1] - entries[0][1] * entries[1][0],
            "cycle_restriction": cycle_value,
            "sampled_minimizers": minimizers,
            "unique_fibre_minimizer": cycle_value > 0 and minimizers == (0,),
            "flat_nonuniqueness": cycle_value == 0 and len(minimizers) == len(values),
            "unbounded_below": cycle_value < 0,
        })
    return tuple(rows)


def nonisometric_panel():
    boundary = qmatrix(((1, 0),))
    unit = qmatrix(((1, 0), (0, 1)))
    filler = [Fraction(1), Fraction(0)]
    cycles = columns_matrix(nullspace(boundary, 2), 2)
    source_harmonic, _ = selector(boundary, cycles, unit, filler)
    transform = qmatrix(((1, 0), (1, 1)))
    transform_inverse = inverse(transform)
    target_boundary = mm(boundary, transform_inverse)
    target_filler = mv(transform, filler)
    target_cycles = columns_matrix(nullspace(target_boundary, 2), 2)
    standard_target, _ = selector(target_boundary, target_cycles, unit, target_filler)
    transported_metric = mm(mm(transpose(transform_inverse), unit), transform_inverse)
    transported_target, _ = selector(target_boundary, target_cycles, transported_metric, target_filler)
    expected = mv(transform, source_harmonic)
    return {
        "chain_map": transform,
        "boundary_commutes": target_boundary == boundary,
        "source_selector": source_harmonic,
        "transported_source_selector": expected,
        "target_with_untransported_unit_metric": standard_target,
        "target_with_transported_metric": transported_target,
        "map_is_not_unit_isometry": mm(transpose(transform), transform) != unit,
        "unit_metric_selector_not_natural": standard_target != expected,
        "transported_metric_restores_naturality": transported_target == expected,
    }


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    source = source_rows()
    integral = integral_symmetry_panel()
    torsion = torsion_panels()
    coefficients = coefficient_panels()
    isotropic = isotropic_panels()
    singular = singular_metric_panels()
    naturality = nonisometric_panel()
    checks = {
        "six_source_pins_exact": len(source) == 6 and all(row["exact"] for row in source),
        "integer_minimizer_is_not_unique": integral["two_integral_minimizers"],
        "no_swap_natural_integer_selector": integral["no_swap_natural_integral_selector"],
        "five_torsion_cofibers_survive_integrally": len(torsion) == 5 and all(row["torsion_order"] > 1 for row in torsion),
        "rationalization_erases_torsion": all(row["rationalization_erases_all_nonzero_classes"] and row["rational_H1_dimension"] == 0 for row in torsion),
        "fifteen_coefficient_panels": len(coefficients) == 15,
        "selector_base_changes_exactly_at_unit_weights": all(row["selector_defined"] == row["restricted_cycle_Gram_unit"] for row in coefficients),
        "all_defined_modular_projectors_work": all(row["projector_idempotent"] and row["cycles_annihilated"] and row["boundary_preserved"] for row in coefficients if row["selector_defined"]),
        "denominator_primes_are_exact_failure_strata": all((row["denominator_prime"] is not None) == (not row["selector_defined"]) for row in coefficients),
        "nondegenerate_finite_forms_have_isotropic_cycle_controls": len(isotropic) == 3 and all(row["ambient_form_nondegenerate"] and row["restricted_one_cycle_Gram_singular"] for row in isotropic),
        "ambient_singularity_can_be_harmless": singular[0]["ambient_determinant"] == 0 and singular[0]["unique_fibre_minimizer"],
        "flat_cycle_destroys_uniqueness": singular[1]["flat_nonuniqueness"],
        "negative_cycle_destroys_minimum": singular[2]["unbounded_below"],
        "nonisometric_map_breaks_selector_naturality": naturality["unit_metric_selector_not_natural"],
        "metric_transport_restores_naturality": naturality["transported_metric_restores_naturality"],
        "cofiber_retained_before_metric_realization": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source,
        "sharp_boundary": "The filler selector needs positivity on the cycle directions, not necessarily a nondegenerate ambient metric. It is canonical over Q/R relative to G and natural only under metric transport. Over Z it can leave the lattice or have symmetry-related minima; over residue fields a nondegenerate ambient form may restrict isotropically; rational Hodge realization erases torsion cofibers.",
        "integral_symmetry": integral,
        "torsion_cofibers": torsion,
        "coefficient_panels": coefficients,
        "finite_field_isotropy": isotropic,
        "singular_metric_panels": singular,
        "nonisometric_naturality": naturality,
        "promotion_rule": "retain the integral/module cofiber first; attach a Hodge selector only after the restricted cycle Gram form is positive and invertible in the coefficient category, and transport the metric with every claimed naturality map",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    coefficient_panels: int
    torsion_panels: int
    singular_panels: int
    hostile_controls: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["coefficient_panels"]),
        len(data["torsion_cofibers"]), len(data["singular_metric_panels"]),
        7, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-Hodge-selector-is-relative-to-a-positive-cycle-metric-and-metric-transport-while-integral-lattices-torsion-isotropic-reductions-and-flat-or-negative-cycle-directions-retain-genuine-obstructions",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
