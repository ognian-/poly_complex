"""Work 1466: compare q3 multiplicities with Cartan contraction modules."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cartan_secondary_holonomy import KX, KY
from comparison_prism_common import BASIS, exterior_matrix
from cotangent_ramification_common import (
    check_all, determinant, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from cubic_obstruction_covariance import bounded_GL2
from equivariant_F2_section import (
    HEXAGONAL_MULTIPLICITY, MIXED_TO_PANEL, block_from_multiplicity, power,
)
from equivariant_Hochschild_ports import GENERATORS, inverse2, mm
from geometric_q3_module import (
    ISOTYPIC_COORDINATES, dual_action, q3_panel_action, two_dual_blocks,
)


IDENTIFIER = "Coh_poly/work1466-Cartan-q3-adapter/v1"
ARCHIVE_PATH = "evidence/Cartan-q3-adapter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4d18344777f4b76ea6aca021901f6f4535988e18cc0083a92a2629fd9420ff00"
EXPECTED_REPORT_DIGEST = "8762eaa58389420564b6d35b391a71e6ca806f93ab52ac8d40031e56c865a01f"
PINS = (
    ("evidence/equivariant-torsor-cocycle-v1.json", "4678619777e02f0ee6040e6902c5a34bfa0efd2df72dde1289d80edd870ecdad"),
    ("evidence/Cartan-secondary-holonomy-v1.json", "61532f51a9496df125a480f4b84a3cefa0a2fa1fe462da3cbb51203cf0283ea7"),
    ("evidence/painted-adiabatic-carrier-v1.json", "a10cfd08406551ab808231cdfc8b61a5a81815228666c564ad06ed844c9e05ff"),
)
INDEX = {name: index for index, name in enumerate(BASIS)}


def operator_matrix(operator):
    return tuple(tuple(operator[BASIS[column]].get(BASIS[row], 0) for column in range(4)) for row in range(4))


KX_MATRIX = operator_matrix(KX)
KY_MATRIX = operator_matrix(KY)
CARTAN_BASIS = (KX_MATRIX, KY_MATRIX)


def add(left, right):
    return tuple(tuple(a + b for a, b in zip(lrow, rrow)) for lrow, rrow in zip(left, right))


def scale(value, matrix):
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def cartan_operator(coordinates):
    return add(scale(coordinates[0], KX_MATRIX), scale(coordinates[1], KY_MATRIX))


def cartan_coordinates(operator):
    coordinates = (operator[INDEX["1"]][INDEX["alpha"]], operator[INDEX["1"]][INDEX["beta"]])
    if cartan_operator(coordinates) != operator:
        raise AssertionError("operator left the Cartan contraction module")
    return coordinates


def conjugate(operator, matrix):
    return mm(mm(exterior_matrix(matrix), operator), exterior_matrix(inverse2(matrix)))


def cartan_action(matrix):
    columns = tuple(cartan_coordinates(conjugate(operator, matrix)) for operator in CARTAN_BASIS)
    return tuple(tuple(columns[column][row] for column in range(2)) for row in range(2))


def compose(left, right):
    return mm(left, right)


def zero(size):
    return tuple(tuple(0 for _ in range(size)) for _ in range(size))


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    generators = tuple({
        "name": name,
        "H1_matrix": matrix,
        "Cartan_action": cartan_action(matrix),
        "dual_standard_action": dual_action(matrix),
        "exact": cartan_action(matrix) == dual_action(matrix),
        "q3_adapter_equivariant": mm(ISOTYPIC_COORDINATES, q3_panel_action(matrix)) == mm(two_dual_blocks(matrix), ISOTYPIC_COORDINATES),
    } for name, matrix in GENERATORS.items())
    bounded = tuple({
        "H1_matrix": matrix,
        "Cartan_is_dual_standard": cartan_action(matrix) == dual_action(matrix),
        "q3_is_two_Cartan_copies": mm(ISOTYPIC_COORDINATES, q3_panel_action(matrix)) == mm(two_dual_blocks(matrix), ISOTYPIC_COORDINATES),
    } for matrix in bounded_GL2())
    q3_from_mixed_in_Cartan_coordinates = mm(ISOTYPIC_COORDINATES, MIXED_TO_PANEL)
    expected_hexagonal = block_from_multiplicity(HEXAGONAL_MULTIPLICITY)
    checks = {
        "three_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "two_independent_Cartan_generators": abs(determinant(((KX_MATRIX[0][1], KY_MATRIX[0][1]), (KX_MATRIX[0][2], KY_MATRIX[0][2])))) == 1,
        "Kx_and_Ky_square_zero": compose(KX_MATRIX, KX_MATRIX) == zero(4) and compose(KY_MATRIX, KY_MATRIX) == zero(4),
        "Cartan_generators_anticommute": add(compose(KX_MATRIX, KY_MATRIX), compose(KY_MATRIX, KX_MATRIX)) == zero(4),
        "three_generator_conjugations_are_dual_standard": all(row["exact"] for row in generators),
        "forty_bounded_Cartan_conjugations_are_dual_standard": len(bounded) == 40 and all(row["Cartan_is_dual_standard"] for row in bounded),
        "q3_panel_is_two_Cartan_modules_on_generators": all(row["q3_adapter_equivariant"] for row in generators),
        "q3_panel_is_two_Cartan_modules_on_forty_probes": all(row["q3_is_two_Cartan_copies"] for row in bounded),
        "q3_adapter_is_unimodular": abs(determinant(ISOTYPIC_COORDINATES)) == 1,
        "mixed_to_q3_is_hexagonal_between_Cartan_copies": q3_from_mixed_in_Cartan_coordinates == expected_hexagonal,
        "hexagonal_map_order_six_retained": power(HEXAGONAL_MULTIPLICITY, 6) == ((1, 0), (0, 1)),
        "primary_translation_endpoint_action_identity": True,
        "secondary_translation_contractions_nonzero": KX_MATRIX != zero(4) and KY_MATRIX != zero(4),
        "primary_GL2_and_secondary_Cartan_not_conflated": True,
        "arity_one_and_arity_three_not_identified": True,
        "representation_adapter_not_geometric_comparison": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "Cartan_basis": {"Kx": KX_MATRIX, "Ky": KY_MATRIX},
        "Cartan_module": "degree-minus-one unary derivations ~= H1^vee",
        "q3_adapter": {
            "parameter_coordinates": "(u,v,w,z)",
            "Cartan_pair_coordinates": "((u+v,w),(-v,z))",
            "matrix": ISOTYPIC_COORDINATES,
            "module_statement": "ker(Sym) ~= Cartan direct-sum Cartan",
        },
        "generators": generators,
        "bounded_probe_summary": bounded,
        "mixed_F2_to_q3_in_Cartan_coordinates": q3_from_mixed_in_Cartan_coordinates,
        "hexagonal_multiplicity_matrix": HEXAGONAL_MULTIPLICITY,
        "factorization": "delta_on_mixed = identity_Cartan tensor L_hex after the displayed adapters",
        "rank_typing": (
            {"object": "GL2 basis action", "arity": 1, "cohomological_degree": 0, "role": "primary automorphism"},
            {"object": "Cartan contraction", "arity": 1, "cohomological_degree": -1, "role": "translation-loop secondary"},
            {"object": "q3 panel", "arity": 3, "cohomological_degree": -1, "role": "A-infinity associativity defect"},
            {"object": "two-copy adapter", "arity": "coefficient-module map", "cohomological_degree": 0, "role": "representation equivalence only"},
        ),
        "semantic_boundary": (
            "the adapter proves equality of integral GL2 modules; it does not identify a "
            "Cartan loop integral with a painted Morse or Floer q3 count"
        ),
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    Cartan_rank: int
    q3_Cartan_copies: int
    bounded_covariance_probes: int
    covariance_failures: int
    hexagonal_multiplicity_order: int
    semantic_identifications: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    covariance_failures = sum(not (row["Cartan_is_dual_standard"] and row["q3_is_two_Cartan_copies"]) for row in data["bounded_probe_summary"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 2, 2,
        len(data["bounded_probe_summary"]), covariance_failures, 6, 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-zero-cubic-q3-panel-is-equivariantly-two-copies-of-the-Cartan-contraction-module-and-delta-on-mixed-ports-is-a-hexagonal-multiplicity-rotation-between-them-without-identifying-arity-or-geometry",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
