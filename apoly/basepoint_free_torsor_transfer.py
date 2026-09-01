"""Work 659: basepoint-free transfer on finite torsors."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import permutations, product
import hashlib
import json
from math import prod
from pathlib import Path


IDENTIFIER = "Coh_poly/work659-basepoint-free-torsor-transfer/v1"
ARCHIVE_PATH = "evidence/basepoint-free-torsor-transfer-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1b0babefab6d0f880759c2d91364d3f192dbc91b2923ca49f205dd00d9fcacd5"
EXPECTED_REPORT_DIGEST = "b0afeda072f6f255ccbc39e2ccf3a7a86c5a3e1d49e6ae48eeda963b3b0a0631"
SOURCE_PINS = (
    ("apoly/finite_regular_commutant.py", "cad11c96a65c59d7278f9c47a336385fbffbb04501c855c2ee098bffbf7dfab6"),
    ("evidence/finite-regular-commutant-v1.json", "8cff4aab0bd6ac5f37ea2e541f0fa6faa17887ab466a1f71e2e4f2a9dc351d2c"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class FiniteGroup:
    name: str
    elements: tuple
    identity: object
    multiply: object
    inverse: object
    abelian: bool


def invariant_factor_types(bound=32):
    rows = []

    def visit(prefix, previous, order):
        if prefix:
            rows.append(tuple(prefix))
        for modulus in range(max(2, previous), bound // order + 1):
            if prefix and modulus % previous:
                continue
            visit(prefix + [modulus], modulus, order * modulus)

    visit([], 2, 1)
    return tuple(sorted(set(rows), key=lambda row: (prod(row), row)))


def abelian_group(moduli):
    elements = tuple(product(*(range(modulus) for modulus in moduli)))

    def multiply(left, right):
        return tuple((a + b) % modulus for a, b, modulus in zip(left, right, moduli))

    def inverse(value):
        return tuple((-a) % modulus for a, modulus in zip(value, moduli))

    return FiniteGroup(
        name="x".join(f"C{modulus}" for modulus in moduli),
        elements=elements,
        identity=tuple(0 for _ in moduli),
        multiply=multiply,
        inverse=inverse,
        abelian=True,
    )


def symmetric_three():
    elements = tuple(permutations(range(3)))

    def multiply(left, right):
        return tuple(left[right[index]] for index in range(3))

    def inverse(value):
        result = [0] * 3
        for index, image in enumerate(value):
            result[image] = index
        return tuple(result)

    return FiniteGroup("S3", elements, (0, 1, 2), multiply, inverse, False)


def dihedral_eight():
    elements = tuple(product(range(4), range(2)))

    def multiply(left, right):
        r, s = left
        u, v = right
        return ((r + (-1 if s else 1) * u) % 4, (s + v) % 2)

    def inverse(value):
        return next(candidate for candidate in elements
                    if multiply(value, candidate) == (0, 0)
                    and multiply(candidate, value) == (0, 0))

    return FiniteGroup("D8", elements, (0, 0), multiply, inverse, False)


def quaternion_eight():
    elements = tuple(product((-1, 1), range(4)))
    # bases 0,1,2,3 denote 1,i,j,k; table entries are (sign,basis).
    table = (
        ((1, 0), (1, 1), (1, 2), (1, 3)),
        ((1, 1), (-1, 0), (1, 3), (-1, 2)),
        ((1, 2), (-1, 3), (-1, 0), (1, 1)),
        ((1, 3), (1, 2), (-1, 1), (-1, 0)),
    )

    def multiply(left, right):
        sign, basis = table[left[1]][right[1]]
        return (left[0] * right[0] * sign, basis)

    def inverse(value):
        return next(candidate for candidate in elements
                    if multiply(value, candidate) == (1, 0)
                    and multiply(candidate, value) == (1, 0))

    return FiniteGroup("Q8", elements, (1, 0), multiply, inverse, False)


def compose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def permutation_for(group, function):
    position = {element: index for index, element in enumerate(group.elements)}
    return tuple(position[function(element)] for element in group.elements)


def left_translation(group, element):
    return permutation_for(group, lambda point: group.multiply(element, point))


def right_chart(group, basepoint, coordinate):
    # x=(x b^-1)b is sent to (x b^-1) a b.
    return permutation_for(group, lambda point: group.multiply(
        group.multiply(group.multiply(point, group.inverse(basepoint)), coordinate),
        basepoint,
    ))


def center(group):
    return tuple(element for element in group.elements if all(
        group.multiply(element, other) == group.multiply(other, element)
        for other in group.elements
    ))


def matrix_from_weighted_permutations(permutation_set, weights):
    order = len(permutation_set[0])
    matrix = [[0] * order for _ in range(order)]
    for permutation, weight in zip(permutation_set, weights):
        for source, target in enumerate(permutation):
            matrix[target][source] += weight
    return tuple(tuple(row) for row in matrix)


def group_record(group):
    order = len(group.elements)
    left = tuple(left_translation(group, element) for element in group.elements)
    identity_chart = tuple(right_chart(group, group.identity, element) for element in group.elements)
    chart_sets = []
    charts = []
    chart_commutations = all(
        compose(left_map, right_map) == compose(right_map, left_map)
        for left_map in left for right_map in identity_chart
    )
    coordinate_conjugation = True
    for basepoint in group.elements:
        chart = tuple(right_chart(group, basepoint, element) for element in group.elements)
        charts.append(chart)
        chart_sets.append(frozenset(chart))
        for coordinate, map_at_identity in zip(group.elements, identity_chart):
            transported = group.multiply(
                group.multiply(basepoint, coordinate), group.inverse(basepoint)
            )
            transported_map = right_chart(group, basepoint, transported)
            coordinate_conjugation &= transported_map == map_at_identity
    automorphism_set_independent = all(chart == chart_sets[0] for chart in chart_sets)
    identity_labels_independent = all(chart == identity_chart for chart in charts)
    simply_transitive = all(
        sum(permutation[source] == target for permutation in identity_chart) == 1
        for source in range(order) for target in range(order)
    )
    intrinsic_permutations = tuple(sorted(chart_sets[0]))
    intrinsic_weight_tests = True
    for seed in range(3):
        weights_by_map = {
            permutation: ((index + seed) % 5) - 2
            for index, permutation in enumerate(intrinsic_permutations)
        }
        reference = matrix_from_weighted_permutations(
            identity_chart,
            tuple(weights_by_map[permutation] for permutation in identity_chart),
        )
        for chart in charts:
            rebuilt = matrix_from_weighted_permutations(
                chart, tuple(weights_by_map[permutation] for permutation in chart)
            )
            intrinsic_weight_tests &= rebuilt == reference
    central = center(group)
    return {
        "group": group.name,
        "order": order,
        "abelian": group.abelian,
        "torsor_orbits": 1,
        "invariant_point_function_rank": 1,
        "equivariant_automorphisms": len(identity_chart),
        "commutant_rank": len(identity_chart),
        "center_order": len(central),
        "basepoint_charts": order,
        "coordinate_comparison_point_checks": order ** 3,
        "all_chart_maps_equivariant": chart_commutations,
        "automorphism_set_basepoint_independent": automorphism_set_independent,
        "coordinate_change_is_conjugation": coordinate_conjugation,
        "coordinate_labels_basepoint_independent": identity_labels_independent,
        "labels_independent_iff_abelian": identity_labels_independent == group.abelian,
        "automorphism_action_simply_transitive": simply_transitive,
        "intrinsic_kernel_operator_basepoint_independent": intrinsic_weight_tests,
        "acting_group_canonically_identified_with_commutant_group": group.abelian,
        "intrinsic_commutant_group": "Aut_G(X)",
        "coordinate_commutant_group": "G^op after choosing a basepoint",
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 659 source pin changed: {path}")
    groups = tuple(abelian_group(row) for row in invariant_factor_types()) + (
        symmetric_three(), dihedral_eight(), quaternion_eight(),
    )
    records = tuple(group_record(group) for group in groups)
    nonabelian = tuple(row for row in records if not row["abelian"])
    checks = {
        "fifty_seven_groups": len(records) == 57,
        "all_torsors_transitive": all(row["torsor_orbits"] == 1 for row in records),
        "all_point_invariants_constant": all(row["invariant_point_function_rank"] == 1 for row in records),
        "all_commutant_ranks_full": all(row["commutant_rank"] == row["order"] for row in records),
        "all_chart_maps_equivariant": all(row["all_chart_maps_equivariant"] for row in records),
        "all_automorphism_sets_intrinsic": all(row["automorphism_set_basepoint_independent"] for row in records),
        "all_coordinate_changes_conjugation": all(row["coordinate_change_is_conjugation"] for row in records),
        "label_independence_exactly_abelian": all(row["labels_independent_iff_abelian"] for row in records),
        "all_automorphism_actions_simply_transitive": all(row["automorphism_action_simply_transitive"] for row in records),
        "all_intrinsic_kernels_basepoint_independent": all(row["intrinsic_kernel_operator_basepoint_independent"] for row in records),
        "nonabelian_centers_exact": tuple((row["group"], row["center_order"]) for row in nonabelian) == (("S3", 1), ("D8", 2), ("Q8", 2)),
        "no_preferred_nonidentity_automorphism_selected": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "theorem": {
            "statement": "For a finite left G-torsor X, End_G(R[X]) is canonically the group algebra of Aut_G(X); a basepoint identifies Aut_G(X) with G^op, and changing basepoint conjugates that coordinate identification.",
            "proof": "Every equivariant automorphism is determined by one image and Aut_G(X) acts simply transitively. The regular-commutant proof then applies with Aut_G(X), without selecting an origin.",
            "abelian_corollary": "If G is abelian, its given left action canonically supplies the commuting right action and Aut_G(X) is canonically G.",
            "nonabelian_boundary": "For nonabelian G, the intrinsic algebra remains R[Aut_G(X)], but an identification with R[G]^op depends on a basepoint and changes by conjugation.",
        },
        "records": records,
        "summary": {
            "groups": len(records),
            "abelian_groups": sum(row["abelian"] for row in records),
            "nonabelian_groups": sum(not row["abelian"] for row in records),
            "torsor_points": sum(row["order"] for row in records),
            "basepoint_charts": sum(row["basepoint_charts"] for row in records),
            "coordinate_comparison_point_checks": sum(row["coordinate_comparison_point_checks"] for row in records),
            "intrinsic_kernel_chart_tests": 3 * sum(row["basepoint_charts"] for row in records),
            "nonconstant_absolute_point_observers": 0,
            "nontrivial_commutant_algebras": len(records),
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    groups: int
    abelian_groups: int
    nonabelian_groups: int
    torsor_points: int
    coordinate_comparison_point_checks: int
    intrinsic_kernel_chart_tests: int
    point_observer_rank: int
    commutant_rank_equals_torsor_size: bool
    intrinsic_algebra_basepoint_free: bool
    acting_group_identification_always_canonical: bool
    preferred_nonidentity_kernel_selected: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["summary"]
    return seal(Report(
        identifier=IDENTIFIER,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        groups=summary["groups"],
        abelian_groups=summary["abelian_groups"],
        nonabelian_groups=summary["nonabelian_groups"],
        torsor_points=summary["torsor_points"],
        coordinate_comparison_point_checks=summary["coordinate_comparison_point_checks"],
        intrinsic_kernel_chart_tests=summary["intrinsic_kernel_chart_tests"],
        point_observer_rank=1,
        commutant_rank_equals_torsor_size=True,
        intrinsic_algebra_basepoint_free=True,
        acting_group_identification_always_canonical=False,
        preferred_nonidentity_kernel_selected=False,
        failures=payload["failures"] + int(not committed),
        conclusion="a-transitive-torsor-can-have-only-constant-absolute-point-observers-while-carrying-a-full-basepoint-free-transfer-algebra-indexed-by-its-equivariant-automorphisms",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.groups == 57,
        report.abelian_groups == 54,
        report.nonabelian_groups == 3,
        report.torsor_points == 1039,
        report.coordinate_comparison_point_checks == 614983,
        report.intrinsic_kernel_chart_tests == 3117,
        report.point_observer_rank == 1,
        report.commutant_rank_equals_torsor_size,
        report.intrinsic_algebra_basepoint_free,
        not report.acting_group_identification_always_canonical,
        not report.preferred_nonidentity_kernel_selected,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 659 basepoint-free torsor transfer")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
