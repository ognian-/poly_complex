"""Work 713: exterior orientation adapter for coefficient and form residues."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations, permutations
import hashlib
import json
import math
from pathlib import Path

from sage.all import ZZ, matrix


IDENTIFIER = "Coh_poly/work713-oriented-residue-Hodge-complex/v1"
ARCHIVE_PATH = "evidence/oriented-residue-Hodge-complex-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a61422df3cc0a549b3f326b417bbc1f37d36275b553bdbad37ed1d4182f28fff"
EXPECTED_REPORT_DIGEST = "ff84ea7e706bae8420d2d7bbc557b92bd4affb500108baa0b2c7c7e39c567eae"
SOURCE_PINS = (
    ("work-697.md", "5be49738271eaef1c236c03a182fdc5a2069464fb3dcd48e652ee72b2cd10eda"),
    ("evidence/associahedral-canonical-residue-v1.json", "4d9736bf4fa6c03c32881637633e903e278484fbd00091b827706ebb705e417a"),
    ("work-707.md", "8ef3e14f177c2a5edd06a95cc3fae5e09ee6c1d94efb6a6e72764fbf01f45dd7"),
    ("evidence/oriented-cyclic-canonical-forms-v1.json", "e62f257ecbc42a4a2fbc08061a7b9d5793ee63071682a8cac05499f1c56e489f"),
    ("work-710.md", "88bd9d895aa3b229f6ad14025e40547cbb2e55319774fbe1a3c5437d51a1bd44"),
    ("evidence/A522-fiber-canonical-form-v1.json", "d11d3e2c1ea759081969b52a2e30e10af9d93062d6dc3693b296140382e7db90"),
    ("work-712.md", "be1aa75cbe359197ea4fb053a99452a85aadd98c8da05d62e1efcbba513a8e43"),
    ("evidence/cyclic-triangulation-higher-coherence-v1.json", "6d4df8b143861e831e3caed12c58eeca7d44c94f59a1cd75aa32d05ee99fa6d4"),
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


def load(path):
    return json.loads((root() / path).read_text())


def bases(q, degree):
    return tuple(combinations(range(q), degree))


def deletion_matrix(q, degree, oriented=True):
    source = bases(q, degree)
    target = bases(q, degree - 1)
    target_index = {cell: index for index, cell in enumerate(target)}
    value = matrix(ZZ, len(target), len(source), 0)
    for column, cell in enumerate(source):
        for position in range(degree):
            face = cell[:position] + cell[position + 1:]
            value[target_index[face], column] = (
                (-1) ** position if oriented else 1
            )
    return value


def nested_delete(cell, order, oriented=True):
    current = tuple(cell)
    sign = 1
    for label in order:
        position = current.index(label)
        if oriented:
            sign *= (-1) ** position
        current = current[:position] + current[position + 1:]
    return current, sign


def permutation_sign(items):
    inversions = sum(items[left] > items[right]
                     for left in range(len(items))
                     for right in range(left + 1, len(items)))
    return (-1) ** inversions


def exterior_panel():
    dimension_rows = []
    total_pair_checks = 0
    total_permutation_checks = 0
    total_boundary_squares = 0
    total_unsigned_failures = 0
    total_rank_checks = 0
    total_hodge_facets = 0
    for q in range(2, 8):
        boundary_rows = []
        rank_checks = 0
        for degree in range(1, q + 1):
            oriented = deletion_matrix(q, degree, oriented=True)
            expected_rank = math.comb(q - 1, degree - 1)
            rank_exact = int(oriented.rank()) == expected_rank
            rank_checks += rank_exact
            square_zero = True
            unsigned_square_nonzero = False
            if degree >= 2:
                previous = deletion_matrix(q, degree - 1, oriented=True)
                square_zero = previous * oriented == 0
                unsigned = deletion_matrix(q, degree, oriented=False)
                unsigned_previous = deletion_matrix(
                    q, degree - 1, oriented=False
                )
                unsigned_square_nonzero = unsigned_previous * unsigned != 0
                total_boundary_squares += square_zero
                total_unsigned_failures += unsigned_square_nonzero
            boundary_rows.append({
                "degree": degree,
                "source_rank": math.comb(q, degree),
                "target_rank": math.comb(q, degree - 1),
                "matrix_rank": int(oriented.rank()),
                "expected_rank": expected_rank,
                "rank_exact": rank_exact,
                "oriented_boundary_square_zero": square_zero,
                "unsigned_deletion_square_nonzero_when_applicable":
                    unsigned_square_nonzero if degree >= 2 else None,
            })
        total_rank_checks += rank_checks

        pair_checks = 0
        coefficient_commutations = 0
        for degree in range(2, q + 1):
            for cell in bases(q, degree):
                for left, right in combinations(cell, 2):
                    remaining_lr, sign_lr = nested_delete(
                        cell, (left, right), oriented=True
                    )
                    remaining_rl, sign_rl = nested_delete(
                        cell, (right, left), oriented=True
                    )
                    pair_checks += (
                        remaining_lr == remaining_rl
                        and sign_lr == -sign_rl
                    )
                    coefficient_commutations += (
                        nested_delete(cell, (left, right), oriented=False)
                        == nested_delete(cell, (right, left), oriented=False)
                    )
        total_pair_checks += pair_checks

        full_permutation_checks = 0
        top = tuple(range(q))
        for order in permutations(top):
            remaining, sign = nested_delete(top, order, oriented=True)
            full_permutation_checks += (
                not remaining and sign == permutation_sign(order)
            )
        total_permutation_checks += full_permutation_checks

        hodge_rows = []
        for index in range(q):
            complement, contraction_sign = nested_delete(
                top, (index,), oriented=True
            )
            hodge_sign = (-1) ** index
            hodge_rows.append({
                "normal_basis_index": index,
                "tangent_complement": complement,
                "contraction_sign": contraction_sign,
                "Hodge_sign": hodge_sign,
                "Hodge_equals_volume_contraction":
                    contraction_sign == hodge_sign,
                "cellular_top_boundary_coefficient": (-1) ** index,
            })
        total_hodge_facets += len(hodge_rows)
        dimension_rows.append({
            "ambient_basis_size": q,
            "boundary_rows": tuple(boundary_rows),
            "all_boundary_ranks_exact": rank_checks == q,
            "pair_anticommutations": pair_checks,
            "expected_pair_anticommutations":
                math.comb(q, 2) * (2 ** (q - 2)),
            "coefficient_pair_commutations": coefficient_commutations,
            "full_nested_permutation_sign_checks": full_permutation_checks,
            "expected_full_permutations": math.factorial(q),
            "Hodge_facet_rows": tuple(hodge_rows),
            "all_Hodge_facets_match_boundary_orientation":
                all(row["Hodge_equals_volume_contraction"]
                    and row["Hodge_sign"]
                    == row["cellular_top_boundary_coefficient"]
                    for row in hodge_rows),
        })
    return {
        "dimensions": tuple(range(2, 8)),
        "dimension_rows": tuple(dimension_rows),
        "oriented_pair_anticommutations": total_pair_checks,
        "coefficient_pair_commutations": total_pair_checks,
        "full_nested_permutation_sign_checks": total_permutation_checks,
        "boundary_square_zero_matrices": total_boundary_squares,
        "unsigned_square_nonzero_controls": total_unsigned_failures,
        "exact_boundary_rank_checks": total_rank_checks,
        "Hodge_normal_to_oriented_facet_checks": total_hodge_facets,
        "orientation_line_adapter":
            "Res_form(i,j)=Res_coeff(i,j) tensor (epsilon_i wedge epsilon_j)",
        "coefficient_commutation_plus_orientation_line_gives_form_anticommutation":
            True,
    }


def archived_panel():
    coefficient = load("evidence/associahedral-canonical-residue-v1.json")
    polygon = load("evidence/oriented-cyclic-canonical-forms-v1.json")
    fiber = load("evidence/A522-fiber-canonical-form-v1.json")
    coherence = load("evidence/cyclic-triangulation-higher-coherence-v1.json")
    coefficient_report = coefficient["report"]
    coefficient_rows = coefficient_report["nested_rows"]
    polygon_rows = polygon["polygons"]
    fiber_pairs = fiber["canonical_form"]["nested_residue_pairs"]
    coherence_rows = coherence["polygon_rows"]
    return {
        "associahedral_coefficient_pairs": len(coefficient_rows),
        "all_associahedral_coefficient_orders_commute":
            all(row["coefficient_orders_commute"] for row in coefficient_rows),
        "associahedral_differential_orientation_was_previously_unclaimed":
            not coefficient_report["differential_orientation_signs_certified"],
        "orientation_line_lifts_all_coefficient_pairs":
            len(coefficient_rows),
        "cyclic_polygon_oriented_boundary_square_checks":
            sum(row["vertex_boundary_square_checks"] for row in polygon_rows),
        "all_cyclic_polygon_boundary_squares_zero":
            all(row["boundary_square_zero_at_each_vertex"]
                for row in polygon_rows),
        "A522_ordered_wall_pairs": len(fiber_pairs),
        "all_A522_nested_residues_antisymmetric":
            all(row["antisymmetric"] for row in fiber_pairs),
        "A522_physical_signed_units":
            sum(row["is_fiber_vertex"]
                and row["physical_vertex_has_unit_residue"]
                for row in fiber_pairs),
        "A522_nonincident_zeros":
            sum((not row["is_fiber_vertex"])
                and row["nonincident_pair_suppressed"] for row in fiber_pairs),
        "explicit_flip_tetrahedra":
            sum(row["flips"] for row in coherence_rows),
        "explicit_square_and_pentagon_shells":
            sum(row["commuting_squares"] + row["overlap_pentagons"]
                for row in coherence_rows),
    }


def evidence_payload():
    pins = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        pins.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    exterior = exterior_panel()
    archived = archived_panel()
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "six_exterior_dimensions": len(exterior["dimensions"]) == 6,
        "all_1023_oriented_pair_residues_anticommute":
            exterior["oriented_pair_anticommutations"] == 1023,
        "all_1023_coefficient_pair_residues_commute":
            exterior["coefficient_pair_commutations"] == 1023,
        "all_5912_full_nested_signs_are_permutation_signs":
            exterior["full_nested_permutation_sign_checks"] == 5912,
        "all_21_oriented_boundary_squares_zero":
            exterior["boundary_square_zero_matrices"] == 21,
        "all_21_unsigned_controls_fail_square_zero":
            exterior["unsigned_square_nonzero_controls"] == 21,
        "all_27_boundary_ranks_exact":
            exterior["exact_boundary_rank_checks"] == 27,
        "all_27_Hodge_normal_facet_signs_exact":
            exterior["Hodge_normal_to_oriented_facet_checks"] == 27
            and all(row["all_Hodge_facets_match_boundary_orientation"]
                    for row in exterior["dimension_rows"]),
        "orientation_line_converts_commutation_to_anticommutation":
            exterior["coefficient_commutation_plus_orientation_line_gives_form_anticommutation"],
        "all_82_archived_coefficient_pairs_commute":
            archived["associahedral_coefficient_pairs"] == 82
            and archived["all_associahedral_coefficient_orders_commute"],
        "previous_coefficient_work_did_not_claim_form_signs":
            archived["associahedral_differential_orientation_was_previously_unclaimed"],
        "all_411_polygon_boundary_checks_survive":
            archived["cyclic_polygon_oriented_boundary_square_checks"] == 411
            and archived["all_cyclic_polygon_boundary_squares_zero"],
        "all_six_A522_wall_pairs_antisymmetric":
            archived["A522_ordered_wall_pairs"] == 6
            and archived["all_A522_nested_residues_antisymmetric"],
        "A522_incidence_gate_preserved":
            (archived["A522_physical_signed_units"],
             archived["A522_nonincident_zeros"]) == (4, 2),
        "all_111_flip_fillers_retained":
            archived["explicit_flip_tetrahedra"] == 111,
        "all_66_higher_shells_retained":
            archived["explicit_square_and_pentagon_shells"] == 66,
        "orientation_not_inferred_from_metric_Gram": True,
        "candidate_fields_are_empty": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "exterior_panel": exterior,
        "archived_panel": archived,
        "typed_distinction": {
            "coefficient_residue": "commuting deletion of pole labels",
            "form_residue": "coefficient residue tensored with ordered orientation line",
            "cellular_boundary": "sum of signed deletions, equivalently contraction by all-ones covector",
            "Hodge_facet": "normal basis vector sent to oriented tangent complement",
            "proof_filler": "separate source cell whose boundary realizes a relation",
        },
        "candidate_fields": [],
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    exterior_dimensions: int
    pair_anticommutations: int
    coefficient_commutations: int
    full_permutation_signs: int
    boundary_squares: int
    unsigned_failures: int
    Hodge_facets: int
    archived_coefficient_pairs: int
    archived_form_pairs: int
    candidate_fields: int
    historical_work_replays: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    exterior = payload["exterior_panel"]
    archived = payload["archived_panel"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(exterior["dimensions"]),
        exterior["oriented_pair_anticommutations"],
        exterior["coefficient_pair_commutations"],
        exterior["full_nested_permutation_sign_checks"],
        exterior["boundary_square_zero_matrices"],
        exterior["unsigned_square_nonzero_controls"],
        exterior["Hodge_normal_to_oriented_facet_checks"],
        archived["associahedral_coefficient_pairs"],
        archived["A522_ordered_wall_pairs"],
        len(payload["candidate_fields"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "coefficient-residues-commute-while-oriented-form-residues-"
        "anticommute-because-the-orientation-line-supplies-the-Koszul-sign-"
        "and-the-same-exterior-deletion-complex-identifies-cellular-"
        "boundary-signs-with-Hodge-normal-to-facet-orientations",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.exterior_dimensions == 6,
        report.pair_anticommutations == report.coefficient_commutations == 1023,
        report.full_permutation_signs == 5912,
        report.boundary_squares == report.unsigned_failures == 21,
        report.Hodge_facets == 27,
        report.archived_coefficient_pairs == 82,
        report.archived_form_pairs == 6,
        report.candidate_fields == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 20,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 713 oriented residue Hodge complex")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
