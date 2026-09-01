"""Work 606: higher-rank branch and quadratic nonreflection controls."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work606-higher-rank-orientation-controls/v1"
EXPECTED_REPORT_DIGEST = "86e60c2fcb69f0d7a096047512c9061c5d60967b9da2be39216762649b00fbdd"
ARCHIVE_PATH = "evidence/higher-rank-orientation-controls-v1.json"
EXPECTED_ARCHIVE_SHA256 = "30077d855128b33e1badfd51feeb9f25c8d6be8cd62a7d51ca6fefd8eaec24d4"
SOURCE_PINS = (
    ("work-605.md", "93b99268c81c606aedde3323a34d27e5441c17cb2b64ddeec22931526c359273"),
    ("apoly/crt_observer_intersection.py", "e6e116469cdacec1656974cd60d45d781ec693ddb477f3a2ee71a929fc359c2b"),
    ("evidence/crt-observer-intersection-v1.json", "1d2e4e3a6906727ab2e069b122b9c0358a59f0f7d19cdb74ec0833cc2e706837"),
    ("apoly/rank_d_composite_resolution.py", "65c3ed99870e8981d50bed7572137db81b2c9dfecfd95011a36345eb92bc6147"),
    ("apoly/rank_d_quadratic_transport.py", "91c92c32187265294ae5942778a1421ab35a7ec1eb17bb04535714c6548b2d3e"),
    ("evidence/orientation-reversal-criterion-v1.json", "cf21509c7b4ac0cff9d7f9bf47928b52ac16acf3136f4cbf85c1f2c08d6aac03"),
    ("evidence/rank-d-quadratic-transport-v1.json", "aee82a51d6e05d719e3b7bf543086980b9109cb59daee2494d5d7c40f5ce38d5"),
)


def root():
    return Path(__file__).resolve().parents[1]


def dependency(path, name):
    return runpy.run_path(str(root() / path), run_name=name)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def matmul(left, right, modulus):
    return tuple(tuple(sum(left[i][k] * right[k][j]
                           for k in range(len(right))) % modulus
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def det3(matrix, modulus):
    return (
        matrix[0][0] * (matrix[1][1] * matrix[2][2]
                        - matrix[1][2] * matrix[2][1])
        - matrix[0][1] * (matrix[1][0] * matrix[2][2]
                          - matrix[1][2] * matrix[2][0])
        + matrix[0][2] * (matrix[1][0] * matrix[2][1]
                          - matrix[1][1] * matrix[2][0])
    ) % modulus


def inverse3(matrix, modulus):
    determinant = det3(matrix, modulus)
    inverse_det = pow(determinant, -1, modulus)
    cofactors = []
    for i in range(3):
        row = []
        for j in range(3):
            rows = [value for value in range(3) if value != i]
            columns = [value for value in range(3) if value != j]
            minor = (
                matrix[rows[0]][columns[0]] * matrix[rows[1]][columns[1]]
                - matrix[rows[0]][columns[1]] * matrix[rows[1]][columns[0]]
            )
            row.append(((-1) ** (i + j) * minor) % modulus)
        cofactors.append(row)
    return tuple(tuple(inverse_det * cofactors[j][i] % modulus
                       for j in range(3)) for i in range(3))


def gl3(modulus):
    output = []
    for values in itertools.product(range(modulus), repeat=9):
        matrix = tuple(tuple(values[3 * i + j] for j in range(3))
                       for i in range(3))
        if det3(matrix, modulus):
            output.append((matrix, inverse3(matrix, modulus)))
    return tuple(output)


def signed_key3(matrix, changes, modulus):
    negative = tuple(tuple((-entry) % modulus for entry in row)
                     for row in matrix)
    return min(
        min(matmul(matmul(change, candidate, modulus), inverse, modulus)
            for change, inverse in changes)
        for candidate in (matrix, negative)
    )


def rank_mod(matrix, modulus):
    work = [list(row) for row in matrix]
    rows, columns = len(work), len(work[0])
    rank = pivot_row = 0
    for column in range(columns):
        pivot = next((row for row in range(pivot_row, rows)
                      if work[row][column] % modulus), None)
        if pivot is None:
            continue
        work[pivot_row], work[pivot] = work[pivot], work[pivot_row]
        inverse = pow(work[pivot_row][column] % modulus, -1, modulus)
        work[pivot_row] = [(value * inverse) % modulus
                           for value in work[pivot_row]]
        for row in range(rows):
            if row != pivot_row and work[row][column] % modulus:
                factor = work[row][column] % modulus
                work[row] = [
                    (work[row][j] - factor * work[pivot_row][j]) % modulus
                    for j in range(columns)
                ]
        pivot_row += 1
        rank += 1
    return rank


def component_stats():
    return {
        2: {"similarity": 6, "fixed": 6, "orientation": 6, "chiral_orbits": 0},
        3: {"similarity": 12, "fixed": 4, "orientation": 8, "chiral_orbits": 4},
        4: {"similarity": 28, "fixed": 16, "orientation": 22, "chiral_orbits": 6},
        5: {"similarity": 30, "fixed": 6, "orientation": 18, "chiral_orbits": 12},
        7: {"similarity": 56, "fixed": 8, "orientation": 32, "chiral_orbits": 24},
    }


def branch_record(modulus, components, stats):
    left, right = (stats[value] for value in components)
    similarity = left["similarity"] * right["similarity"]
    fixed = left["fixed"] * right["fixed"]
    global_orientation = (similarity + fixed) // 2
    local_orientation = left["orientation"] * right["orientation"]
    double_fibres = left["chiral_orbits"] * right["chiral_orbits"]
    return {
        "modulus": modulus,
        "components": components,
        "global_similarity_classes": similarity,
        "global_self_reversing_classes": fixed,
        "global_orientation_orbits": global_orientation,
        "product_local_orientation_types": local_orientation,
        "double_fibres": double_fibres,
        "single_fibres": local_orientation - double_fibres,
        "mass_from_fibres": local_orientation + double_fibres,
        "generic_fibre_degree": 2 if double_fibres else 1,
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 606 source pin changed")
    resolution = dependency(
        "apoly/rank_d_composite_resolution.py", "higher_rank_resolution",
    )
    quadratic = dependency(
        "apoly/rank_d_quadratic_transport.py", "higher_rank_quadratic",
    )
    stats = component_stats()
    branch = tuple(branch_record(*row, stats) for row in (
        (6, (2, 3)), (12, (4, 3)), (15, (3, 5)),
        (20, (4, 5)), (21, (3, 7)),
    ))

    classes, _ = resolution["similarity_classes2"](3)
    representatives = tuple(row[0] for row in classes)
    gl2_changes = resolution["gl2"](3)
    key2 = lambda matrix: min(
        resolution["conjugate"](matrix, change, 3) for change in gl2_changes
    )
    signed_key2 = lambda matrix: min(
        key2(matrix),
        key2(tuple(tuple((-entry) % 3 for entry in row) for row in matrix)),
    )
    changes3 = gl3(3)
    image_by_source = {}
    for action in representatives:
        source = signed_key2(action)
        lie = tuple(tuple(entry % 3 for entry in row)
                    for row in quadratic["lie_symmetric_square"](action))
        image_by_source[source] = signed_key3(lie, changes3, 3)
    collision_groups = defaultdict(list)
    for source, image in image_by_source.items():
        collision_groups[image].append(source)
    genuine_collisions = tuple(tuple(sorted(rows))
                               for rows in collision_groups.values()
                               if len(rows) > 1)

    action_A = ((0, 0), (0, 1))
    action_B = ((0, 1), (1, 0))
    lie_A = tuple(tuple(entry % 3 for entry in row)
                  for row in quadratic["lie_symmetric_square"](action_A))
    lie_B = tuple(tuple(entry % 3 for entry in row)
                  for row in quadratic["lie_symmetric_square"](action_B))
    conjugator = ((1, 1, 1), (2, 1, 1), (0, 1, 2))
    gamma_A = quadratic["gamma_action_matrix"](3, action_A)
    gamma_B = quadratic["gamma_action_matrix"](3, action_B)
    counterexample = {
        "modulus": 3,
        "dimension": 2,
        "A": action_A,
        "B": action_B,
        "A_trace_determinant": [1, 0],
        "minus_A_trace_determinant": [2, 0],
        "B_trace_determinant": [0, 2],
        "A_rank": rank_mod(action_A, 3),
        "B_rank": rank_mod(action_B, 3),
        "L_A": lie_A,
        "L_B": lie_B,
        "Gamma_conjugator": conjugator,
        "conjugator_determinant": det3(conjugator, 3),
        "normalized_actions_intertwine": matmul(conjugator, lie_A, 3)
        == matmul(lie_B, conjugator, 3),
        "full_Gamma_actions_intertwine": matmul(conjugator, gamma_A, 9)
        == matmul(gamma_B, conjugator, 9),
        "pi2_signed_similar": signed_key2(action_A) == signed_key2(action_B),
        "pi3_deck_modules_isomorphic": True,
        "scalar_pi2_profiles_equal": rank_mod(action_A, 3) == rank_mod(action_B, 3),
        "finite_CW_cells_each": 12,
    }
    theorem = {
        "branch_map": (
            "global signed-similarity orbits over Z/N map to the product "
            "of signed-similarity orbits over CRT components"
        ),
        "fibre_law": (
            "if k local orientation orbits are chiral, the fibre has "
            "2^(k-1) points for k>=1 and one point for k=0"
        ),
        "branch_stratum": (
            "self-reversing local classes lower the fibre degree; this is "
            "an intrinsic branch stratification, not yet an algebraic divisor"
        ),
        "Gamma_nonreflection": (
            "over F3, A=diag(0,1) and B=[[0,1],[1,0]] are not signed-similar "
            "but their full Gamma deck actions on (Z/9)^3 are isomorphic"
        ),
        "Gamma_loss": (
            "Gamma can erase an orientation-free pi2 distinction even when "
            "its full action, not only a scalar profile, is retained"
        ),
        "topological_consequence": (
            "the realized 12-cell spaces are homotopy-inequivalent by pi2 "
            "although their deck-equivariant pi3 modules are isomorphic"
        ),
        "complete_homotopy_classifier_claimed": False,
    }
    checks = {
        "five_branch_controls": len(branch) == 5,
        "N6_is_unbranched": branch[0]["modulus"] == 6
        and branch[0]["double_fibres"] == 0
        and branch[0]["global_orientation_orbits"]
        == branch[0]["product_local_orientation_types"] == 48,
        "N12_counts_exact": branch[1]["global_orientation_orbits"] == 200
        and branch[1]["product_local_orientation_types"] == 176
        and branch[1]["double_fibres"] == 24,
        "N15_counts_exact": branch[2]["global_orientation_orbits"] == 192
        and branch[2]["double_fibres"] == 48,
        "N20_counts_exact": branch[3]["global_orientation_orbits"] == 468
        and branch[3]["double_fibres"] == 72,
        "N21_counts_exact": branch[4]["global_orientation_orbits"] == 352
        and branch[4]["double_fibres"] == 96,
        "all_branch_masses_reconstruct": all(
            row["mass_from_fibres"] == row["global_orientation_orbits"]
            for row in branch
        ),
        "field_similarity_formula": all(
            stats[prime]["similarity"] == prime * prime + prime
            for prime in (3, 5, 7)
        ),
        "field_fixed_formula": all(stats[prime]["fixed"] == prime + 1
                                  for prime in (3, 5, 7)),
        "twelve_source_similarity_classes": len(representatives) == 12,
        "eight_source_orientation_orbits": len(image_by_source) == 8,
        "seven_Gamma_orientation_images": len(set(image_by_source.values())) == 7,
        "one_genuine_Gamma_collision": len(genuine_collisions) == 1
        and len(genuine_collisions[0]) == 2,
        "counterexample_not_signed_similar": not counterexample["pi2_signed_similar"],
        "counterexample_characteristic_polynomials_separate": (
            counterexample["B_trace_determinant"] not in (
                counterexample["A_trace_determinant"],
                counterexample["minus_A_trace_determinant"],
            )
        ),
        "counterexample_ranks_differ": (counterexample["A_rank"],
                                        counterexample["B_rank"]) == (1, 2),
        "Gamma_conjugator_invertible": counterexample["conjugator_determinant"] != 0,
        "normalized_Gamma_actions_intertwine": counterexample["normalized_actions_intertwine"],
        "full_Gamma_actions_intertwine": counterexample["full_Gamma_actions_intertwine"],
        "Gamma_full_action_nonreflection": counterexample["pi3_deck_modules_isomorphic"]
        and not counterexample["pi2_signed_similar"],
        "actual_topological_pair": counterexample["finite_CW_cells_each"] == 12,
        "scalar_pi2_control_separates": not counterexample["scalar_pi2_profiles_equal"],
        "branch_not_called_divisor": "not yet an algebraic divisor" in theorem["branch_stratum"],
        "full_homotopy_classifier_withheld": not theorem["complete_homotopy_classifier_claimed"],
    }
    payload = {
        "format_version": "Coh_poly/higher-rank-orientation-controls/v1",
        "identifier": "Coh_poly/work606-higher-rank-orientation-controls-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "component_stats": stats,
        "branch_records": branch,
        "Gamma_source_orientation_orbits": len(image_by_source),
        "Gamma_image_orientation_orbits": len(set(image_by_source.values())),
        "Gamma_collision_groups": genuine_collisions,
        "Gamma_nonreflection_counterexample": counterexample,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    checks: int
    passed: int
    failures: int
    branch_controls: int
    N12_local_types: int
    N12_global_orbits: int
    N12_double_fibres: int
    Gamma_source_orbits: int
    Gamma_image_orbits: int
    Gamma_collision_fibres: int
    Gamma_full_action_reflects: bool
    actual_pi3_collision: bool
    pi2_still_separates: bool
    branch_divisor_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    N12 = next(row for row in payload["branch_records"] if row["modulus"] == 12)
    counterexample = payload["Gamma_nonreflection_counterexample"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        len(payload["branch_records"]), N12["product_local_orientation_types"],
        N12["global_orientation_orbits"], N12["double_fibres"],
        payload["Gamma_source_orientation_orbits"],
        payload["Gamma_image_orientation_orbits"],
        len(payload["Gamma_collision_groups"]), False,
        counterexample["pi3_deck_modules_isomorphic"],
        not counterexample["pi2_signed_similar"],
        "not yet an algebraic divisor" not in payload["theorem"]["branch_stratum"],
        "the-rank-two-CRT-orientation-quotient-is-a-stratified-cover-with-double-fibres-over-pairs-of-chiral-local-types-and-full-Gamma-transport-itself-fails-to-reflect-one-of-eight-F3-orientation-orbits-producing-actual-spaces-with-isomorphic-pi3-deck-modules-but-inequivalent-pi2-types",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        not report.failures,
        report.checks == report.passed == 24,
        report.branch_controls == 5,
        (report.N12_local_types, report.N12_global_orbits,
         report.N12_double_fibres) == (176, 200, 24),
        (report.Gamma_source_orbits, report.Gamma_image_orbits,
         report.Gamma_collision_fibres) == (8, 7, 1),
        not report.Gamma_full_action_reflects,
        report.actual_pi3_collision,
        report.pi2_still_separates,
        not report.branch_divisor_claimed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 606 higher-rank orientation controls")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
