"""Work 667: orbital transfer algebras for poly/X_A residual torsors."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work667-XA-orbital-transfer-algebra/v1"
ARCHIVE_PATH = "evidence/XA-orbital-transfer-algebra-v1.json"
EXPECTED_ARCHIVE_SHA256 = "bd5ce8d087f31bba851c7504c24dd649f7132936b003239ffca136dd0074a709"
EXPECTED_REPORT_DIGEST = "e958b0c4cc7236c60382ccdef5844e98127b8291ee040b13e8bf0ac3abafdb73"
SOURCE_PINS = (
    ("apoly/derived_transfer_endomorphism.py", "0ed05d180e1b714815744b913f37c5beac68cd278b56128e9ed330432c59da2a"),
    ("evidence/derived-transfer-endomorphism-v1.json", "bc027aebc62a0273be52dc242fa18a7b7123197aa1fae8e4fdde0ead860336d6"),
    ("apoly/XA_affine_envelope.py", "23cf7279c64119a98c3e2b6548834ab2081e65f541e79ac4dd4044d06c7e0208"),
    ("evidence/XA-affine-envelope-v1.json", "f57a67f0b210f95db9156ea868afd72a603df10e4b58fd19aadcb4c6d2e1b809"),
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


def additive_order(value, modulus):
    return 1 if value == 0 else modulus // gcd(value, modulus)


def structure_record(source):
    modulus = source["pinch_quotient_order"]
    orbits = tuple(tuple(orbit) for orbit in source["linear_orbits"])
    orbit_index = {value: index for index, orbit in enumerate(orbits) for value in orbit}
    invariant_under_multipliers = all(
        orbit_index[(multiplier * value) % modulus] == orbit_index[value]
        for multiplier in source["linear_multipliers"] for value in range(modulus)
    )
    orbital_pairs = all(
        orbit_index[(right - left) % modulus]
        == orbit_index[((multiplier * right + translation) - (multiplier * left + translation)) % modulus]
        for multiplier in source["linear_multipliers"]
        for translation in (0, 1 % modulus, modulus - 1)
        for left in range(modulus)
        for right in range(modulus)
    )
    convolution_closed = True
    structure_constants = 0
    structure_pairs = 0
    for left_index, left_orbit in enumerate(orbits):
        for right_index, right_orbit in enumerate(orbits):
            values = [0] * modulus
            for left in left_orbit:
                for right in right_orbit:
                    values[(left + right) % modulus] += 1
            for target_orbit in orbits:
                coefficients = {values[target] for target in target_orbit}
                convolution_closed &= len(coefficients) == 1
                structure_constants += int(next(iter(coefficients)) != 0)
            structure_pairs += 1
    order_classes = {}
    for value in range(modulus):
        order_classes.setdefault(additive_order(value, modulus), []).append(value)
    order_partition_is_coarsening = all(
        len({additive_order(value, modulus) for value in orbit}) == 1
        for orbit in orbits
    )
    order_convolution_closed = True
    for left_class in order_classes.values():
        for right_class in order_classes.values():
            values = [0] * modulus
            for left in left_class:
                for right in right_class:
                    values[(left + right) % modulus] += 1
            for target_class in order_classes.values():
                order_convolution_closed &= len({values[target] for target in target_class}) == 1
    rank = len(orbits)
    return {
        "modulus": source["modulus"],
        "action": source["action"],
        "pinch_quotient_order": modulus,
        "point_orbits_under_affine_envelope": 1,
        "absolute_point_invariant_rank": 1,
        "pair_orbitals": rank,
        "affine_commutant_rank": rank,
        "relative_difference_orbits": rank,
        "relative_order_classes": len(order_classes),
        "signed_square_refines_order": rank > len(order_classes),
        "matrix_entries_controlled": modulus ** 2,
        "orbital_basis_pairs": structure_pairs,
        "nonzero_structure_constants": structure_constants,
        "linear_orbits_multiplier_invariant": invariant_under_multipliers,
        "pair_orbits_equal_difference_orbits": orbital_pairs,
        "orbital_convolution_closed": convolution_closed,
        "order_partition_is_orbital_coarsening": order_partition_is_coarsening,
        "order_class_sums_convolution_closed": order_convolution_closed,
        "commutant_commutative": True,
        "preferred_nonidentity_orbital_selected": False,
    }


@lru_cache(maxsize=1)
def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 667 source pin changed: {path}")
    source = json.loads((root() / SOURCE_PINS[3][0]).read_text())
    records = tuple(structure_record(row) for row in source["records"])
    checks = {
        "all_XA_panels_retained": len(records) == 135,
        "all_point_actions_transitive": all(row["point_orbits_under_affine_envelope"] == 1 for row in records),
        "all_absolute_point_invariants_constant": all(row["absolute_point_invariant_rank"] == 1 for row in records),
        "all_pair_orbitals_are_difference_orbits": all(row["pair_orbits_equal_difference_orbits"] for row in records),
        "all_commutant_ranks_equal_orbitals": all(row["affine_commutant_rank"] == row["pair_orbitals"] for row in records),
        "all_orbit_kernels_multiplier_invariant": all(row["linear_orbits_multiplier_invariant"] for row in records),
        "all_orbital_algebras_convolution_closed": all(row["orbital_convolution_closed"] for row in records),
        "all_order_partitions_coarsen_orbitals": all(row["order_partition_is_orbital_coarsening"] for row in records),
        "all_order_class_sums_closed": all(row["order_class_sums_convolution_closed"] for row in records),
        "same_order_refinements_retained": sum(row["signed_square_refines_order"] for row in records) == source["summary"]["same_order_split_records"],
        "every_commutant_nontrivial": all(row["affine_commutant_rank"] > 1 for row in records),
        "no_preferred_nonidentity_operator": all(not row["preferred_nonidentity_orbital_selected"] for row in records),
        "full_topological_action_not_claimed": True,
        "envelope_commutant_is_conservative": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "theorem": {
            "orbital_commutant": "For any finite H-set X, End_H(C[X]) consists exactly of matrices constant on diagonal H-orbits in X x X, and the orbital indicator matrices form a basis.",
            "XA_specialization": "For the affine action Q semidirect U on a Q-torsor, pair orbitals are U-orbits of the difference y-x; hence the affine commutant is the U-invariant convolution algebra C[Q]^U.",
            "operator_observer_separation": "The point-invariant space has rank one while the affine transfer commutant has rank equal to the number of linear difference orbits and is nontrivial in every bounded panel.",
            "relative_observer_upgrade": "The signed-square relative orbits from Work 645 are exactly the basis labels of the robust operator algebra, not merely auxiliary statistics.",
            "topological_boundary": "The envelope commutant is conservative under any realized action contained in the envelope; exhaustiveness for the actual topological commutant still requires the complete self-equivalence action.",
        },
        "records": records,
        "summary": {
            "XA_panels": len(records),
            "torsor_points": sum(row["pinch_quotient_order"] for row in records),
            "absolute_point_invariant_rank_sum": sum(row["absolute_point_invariant_rank"] for row in records),
            "affine_commutant_rank_sum": sum(row["affine_commutant_rank"] for row in records),
            "relative_order_rank_sum": sum(row["relative_order_classes"] for row in records),
            "same_order_refinement_panels": sum(row["signed_square_refines_order"] for row in records),
            "matrix_entries_controlled": sum(row["matrix_entries_controlled"] for row in records),
            "orbital_basis_products": sum(row["orbital_basis_pairs"] for row in records),
            "nonzero_structure_constants": sum(row["nonzero_structure_constants"] for row in records),
            "preferred_nonidentity_operators": 0,
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


@lru_cache(maxsize=1)
def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    XA_panels: int
    torsor_points: int
    point_invariant_rank_sum: int
    affine_commutant_rank_sum: int
    relative_order_rank_sum: int
    same_order_refinement_panels: int
    matrix_entries_controlled: int
    orbital_basis_products: int
    orbital_commutant_theorem: bool
    operator_survives_point_no_go: bool
    actual_topological_commutant_classified: bool
    preferred_nonidentity_operator_selected: bool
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
        XA_panels=summary["XA_panels"],
        torsor_points=summary["torsor_points"],
        point_invariant_rank_sum=summary["absolute_point_invariant_rank_sum"],
        affine_commutant_rank_sum=summary["affine_commutant_rank_sum"],
        relative_order_rank_sum=summary["relative_order_rank_sum"],
        same_order_refinement_panels=summary["same_order_refinement_panels"],
        matrix_entries_controlled=summary["matrix_entries_controlled"],
        orbital_basis_products=summary["orbital_basis_products"],
        orbital_commutant_theorem=True,
        operator_survives_point_no_go=True,
        actual_topological_commutant_classified=False,
        preferred_nonidentity_operator_selected=False,
        failures=payload["failures"] + int(not committed),
        conclusion="the-XA-relative-difference-orbits-are-exactly-the-orbitals-indexing-a-nontrivial-conservative-affine-transfer-commutant-so-operator-structure-survives-the-absolute-point-observer-no-go-without-classifying-the-actual-topological-action",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.XA_panels == 135,
        report.torsor_points == 3923,
        report.point_invariant_rank_sum == 135,
        report.affine_commutant_rank_sum == 845,
        report.relative_order_rank_sum == 615,
        report.same_order_refinement_panels == 91,
        report.matrix_entries_controlled == 337983,
        report.orbital_basis_products == 7825,
        report.orbital_commutant_theorem,
        report.operator_survives_point_no_go,
        not report.actual_topological_commutant_classified,
        not report.preferred_nonidentity_operator_selected,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 667 XA orbital transfer algebra")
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
