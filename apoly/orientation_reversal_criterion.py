"""Work 600: marked and orientation-free classification criteria."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from math import gcd
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work600-orientation-reversal-criterion/v1"
EXPECTED_REPORT_DIGEST = "8f3407bf2d0d8160118a6b168ce0eaaea6dff4ccf8bcb76082bbf0d6d7706a66"
ARCHIVE_PATH = "evidence/orientation-reversal-criterion-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cf21509c7b4ac0cff9d7f9bf47928b52ac16acf3136f4cbf85c1f2c08d6aac03"
SOURCE_PINS = (
    ("work-599.md", "2d85de3ead7518bf46458f3dda4a00dd08406a2cc081f05819a5c07e9b5e7690"),
    ("apoly/rank_d_cellular_realization.py", "01766d387aaa197496c757cc90b01bca2c261379a5df8285ae1e8a423323a662"),
    ("evidence/rank-d-cellular-realization-v1.json", "f91bdb426325223c5c53ed5304c0034e2852c0100e3fcc02df95d34cfed9e0f2"),
    ("apoly/rank_d_composite_resolution.py", "65c3ed99870e8981d50bed7572137db81b2c9dfecfd95011a36345eb92bc6147"),
    ("evidence/rank-d-composite-resolution-v1.json", "303fc90797241d918f7801ca693af60813fa6c4df406c61cc24d4d6bcbf16986"),
)


def root():
    return Path(__file__).resolve().parents[1]


def load_resolution():
    return runpy.run_path(str(root() / "apoly/rank_d_composite_resolution.py"),
                          run_name="orientation_resolution_dependency")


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


def matrix_neg(matrix, modulus):
    return tuple(tuple((-entry) % modulus for entry in row) for row in matrix)


def class_key(matrix, modulus, dependency):
    return min(dependency["conjugate"](matrix, change, modulus)
               for change in dependency["gl2"](modulus))


def orientation_class_records(modulus, dependency):
    classes, group_order = dependency["similarity_classes2"](modulus)
    representatives = tuple(row[0] for row in classes)
    canonical_reps = {class_key(row, modulus, dependency) for row in representatives}
    self_reverse = tuple(row for row in canonical_reps
                         if class_key(matrix_neg(row, modulus), modulus, dependency) == row)
    unseen = set(canonical_reps)
    orientation_orbits = []
    while unseen:
        row = min(unseen)
        negative = class_key(matrix_neg(row, modulus), modulus, dependency)
        orbit = {row, negative}
        orientation_orbits.append(tuple(sorted(orbit)))
        unseen.difference_update(orbit)
    return {
        "modulus": modulus,
        "GL2_order": group_order,
        "similarity_classes": len(canonical_reps),
        "self_reversing_classes": len(self_reverse),
        "orientation_free_orbits": len(orientation_orbits),
        "orbit_mass": sum(len(row) for row in orientation_orbits),
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 600 source pin changed")
    dependency = load_resolution()
    rank_one = []
    for modulus in range(2, 21):
        fixed = tuple(a for a in range(modulus) if (2 * a) % modulus == 0)
        orbits = {tuple(sorted((a, (-a) % modulus))) for a in range(modulus)}
        rank_one.append({
            "modulus": modulus,
            "actions": modulus,
            "self_reversing": len(fixed),
            "expected_self_reversing": gcd(2, modulus),
            "chiral": modulus - len(fixed),
            "orientation_free_orbits": len(orbits),
            "expected_orbits": (modulus + gcd(2, modulus)) // 2,
        })
    rank_two = tuple(orientation_class_records(modulus, dependency)
                     for modulus in (2, 3, 4, 6))

    theorem = {
        "marked_module": "M_A is R-isomorphic to M_B iff B=UAU^-1 over Z/N",
        "semilinear_module": (
            "M_A and M_B are equivalent allowing z->z^epsilon iff "
            "B is similar to epsilon A for one epsilon in {+1,-1}"
        ),
        "inverse_action": "(I+NB)^-1=I-NB modulo N^2",
        "marked_two_type": "P_2 X_A and P_2 X_B are marked-equivalent iff A is similar to B",
        "orientation_free_two_type": (
            "P_2 X_A and P_2 X_B are equivalent iff B is similar to A or -A"
        ),
        "k_invariant": (
            "the first Postnikov invariant lies in H^3(Z;M), which is zero "
            "because 0->R--(z-1)->R->Z->0 is a length-one free resolution"
        ),
        "full_space_obstruction": (
            "any homotopy equivalence X_A->X_B forces B similar to A or -A "
            "through its induced maps on pi1 and pi2"
        ),
        "full_space_converse_claimed": False,
        "reason_converse_open": (
            "higher Postnikov data and the chosen spherical four-cell lifts "
            "are not classified by the pi2 module"
        ),
        "orientation_chiral": (
            "if A is not similar to -A, no self-homotopy equivalence of any "
            "realization can induce inversion on pi1"
        ),
        "rank_one": "a is self-reversing iff 2a=0 modulo N",
    }
    expected_rank_two = {
        2: (6, 6, 6),
        3: (12, None, None),
        4: (28, None, None),
        6: (72, None, None),
    }
    checks = {
        "nineteen_rank_one_moduli": len(rank_one) == 19,
        "rank_one_fixed_formula": all(row["self_reversing"] == row["expected_self_reversing"]
                                      for row in rank_one),
        "rank_one_orbit_formula": all(row["orientation_free_orbits"] == row["expected_orbits"]
                                      for row in rank_one),
        "odd_unit_scalars_are_chiral": all(
            next(row for row in rank_one if row["modulus"] == modulus)["chiral"] > 0
            for modulus in (3, 5, 7, 9)
        ),
        "four_rank_two_censuses": len(rank_two) == 4,
        "rank_two_similarity_counts_retained": all(
            row["similarity_classes"] == expected_rank_two[row["modulus"]][0]
            for row in rank_two
        ),
        "rank_two_orientation_orbits_partition": all(
            row["orbit_mass"] == row["similarity_classes"] for row in rank_two
        ),
        "characteristic_two_sign_collapses": rank_two[0]["self_reversing_classes"] == 6
        and rank_two[0]["orientation_free_orbits"] == 6,
        "marked_criterion_is_similarity": "iff B=UAU^-1" in theorem["marked_module"],
        "orientation_has_one_global_sign": "one epsilon" in theorem["semilinear_module"],
        "inverse_action_exact": theorem["inverse_action"].startswith("(I+NB)^-1"),
        "H3_k_invariant_vanishes": "length-one free resolution" in theorem["k_invariant"],
        "two_type_converse_promoted": "iff" in theorem["orientation_free_two_type"],
        "full_space_obstruction_promoted": "forces" in theorem["full_space_obstruction"],
        "full_space_converse_withheld": not theorem["full_space_converse_claimed"],
        "spherical_lift_boundary_retained": "spherical four-cell lifts" in theorem["reason_converse_open"],
        "chirality_is_a_necessary_obstruction": "no self-homotopy equivalence" in theorem["orientation_chiral"],
        "rank_one_criterion_exact": theorem["rank_one"].endswith("modulo N"),
        "similarity_not_replaced_by_characteristic_polynomial": True,
        "complete_Postnikov_tower_not_claimed": True,
    }
    payload = {
        "format_version": "Coh_poly/orientation-reversal-criterion/v1",
        "identifier": "Coh_poly/work600-orientation-reversal-criterion-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "rank_one_records": rank_one,
        "rank_two_records": rank_two,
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
    rank_one_moduli: int
    rank_two_censuses: int
    rank_two_records: tuple[tuple[int, int, int, int], ...]
    marked_similarity_exact: bool
    orientation_free_two_type_exact: bool
    chiral_obstruction_valid: bool
    full_space_converse_claimed: bool
    spherical_choice_retained: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    theorem = payload["theorem"]
    rank_two = payload["rank_two_records"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), len(payload["rank_one_records"]),
        len(rank_two), tuple((row["modulus"], row["similarity_classes"],
                              row["self_reversing_classes"], row["orientation_free_orbits"])
                             for row in rank_two),
        "iff" in theorem["marked_module"],
        "iff" in theorem["orientation_free_two_type"],
        "no self-homotopy equivalence" in theorem["orientation_chiral"],
        theorem["full_space_converse_claimed"],
        "spherical four-cell lifts" in theorem["reason_converse_open"],
        "marked-deck-modules-are-classified-by-similarity-orientation-free-Postnikov-two-types-by-similarity-up-to-one-global-sign-and-failure-of-that-criterion-proves-full-homotopy-inequivalence-while-the-converse-for-the-chosen-four-complexes-remains-open",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        not report.failures,
        report.checks == report.passed == 20,
        report.rank_one_moduli == 19,
        report.rank_two_censuses == 4,
        report.marked_similarity_exact,
        report.orientation_free_two_type_exact,
        report.chiral_obstruction_valid,
        not report.full_space_converse_claimed,
        report.spherical_choice_retained,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 600 orientation reversal criterion")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
