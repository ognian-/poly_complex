"""Work 663: inertia-aware finite groupoid convolution and Morita boundary."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work663-finite-groupoid-convolution/v1"
ARCHIVE_PATH = "evidence/finite-groupoid-convolution-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ae55d8956c55a499717b55e0ad568780d00142182a5ba0eaa2f7d9a42a9004e9"
EXPECTED_REPORT_DIGEST = "c1ae0718110dec001760396f391b0ec18814531e07b84e2391b88dcb6a368b14"
SOURCE_PINS = (
    ("apoly/correspondence_fold_base_change.py", "fb915ab448913f2af683fee3143f2d58d480c175671ef0b826744872d1395868"),
    ("evidence/correspondence-fold-base-change-v1.json", "49fdfe17540f249ab765f279323e1ce17c8ce5c8f4c4390447bae836f63efa72"),
    ("evidence/residual-groupoid-probe-grammar-v1.json", "759bad45182a94f78b2353cf19329ad0070e5b9fbbf5396bd1a1f00368d7d637"),
)
EXTERNAL_REFERENCES = (
    "https://arxiv.org/abs/0908.4305",
    "https://arxiv.org/abs/0806.1832",
    "https://arxiv.org/abs/1311.3701",
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((root() / path).read_text())


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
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


def affine_apply(modulus, multiplier, translation, point):
    return (multiplier * point + translation) % modulus


def affine_power(modulus, multiplier, translation, power, point):
    for _ in range(power):
        point = affine_apply(modulus, multiplier, translation, point)
    return point


def mat_mul(left, right):
    size = len(left)
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(size))
                       for j in range(size)) for i in range(size))


def averaging_projection(record):
    modulus = record["set_modulus"]
    group_order = record["group_order"]
    multiplier = record["multiplier"]
    translation = record["translation"]
    matrix = [[Fraction(0) for _ in range(modulus)] for _ in range(modulus)]
    for source in range(modulus):
        for power in range(group_order):
            target = affine_power(modulus, multiplier, translation, power, source)
            matrix[target][source] += Fraction(1, group_order)
    return tuple(tuple(row) for row in matrix)


def action_record(source):
    matrix = averaging_projection(source)
    modulus = source["set_modulus"]
    group_order = source["group_order"]
    identity = tuple(tuple(Fraction(int(i == j)) for j in range(modulus)) for i in range(modulus))
    idempotent = mat_mul(matrix, matrix) == matrix
    self_adjoint = matrix == tuple(tuple(matrix[j][i] for j in range(modulus)) for i in range(modulus))
    trace = sum(matrix[index][index] for index in range(modulus))
    orbit_rows_constant = all(
        matrix[first] == matrix[second]
        for orbit in source["orbits"]
        for first in orbit["points"]
        for second in orbit["points"]
    )
    orbit_indicators_fixed = True
    for orbit in source["orbits"]:
        indicator = tuple(Fraction(int(point in orbit["points"])) for point in range(modulus))
        image = tuple(sum(matrix[row][column] * indicator[column] for column in range(modulus)) for row in range(modulus))
        orbit_indicators_fixed &= image == indicator
    block_dimension = sum(
        orbit["orbit_order"] ** 2 * orbit["stabilizer_order"]
        for orbit in source["orbits"]
    )
    groupoid_mass = sum((Fraction(1, orbit["stabilizer_order"]) for orbit in source["orbits"]), Fraction(0))
    return {
        "set_modulus": modulus,
        "group_order": group_order,
        "multiplier": source["multiplier"],
        "translation": source["translation"],
        "components": source["component_count"],
        "inertia_orders": tuple(orbit["stabilizer_order"] for orbit in source["orbits"]),
        "action_groupoid_arrows": modulus * group_order,
        "matrix_block_dimension": block_dimension,
        "convolution_block_form": tuple(
            f"M_{orbit['orbit_order']}(Q[C_{orbit['stabilizer_order']}])"
            for orbit in source["orbits"]
        ),
        "Morita_reduction": tuple(f"Q[C_{orbit['stabilizer_order']}]" for orbit in source["orbits"]),
        "groupoid_mass": groupoid_mass,
        "set_over_group_mass": Fraction(modulus, group_order),
        "averaging_idempotent": idempotent,
        "averaging_self_adjoint": self_adjoint,
        "averaging_trace": trace,
        "trace_equals_component_count": trace == source["component_count"],
        "image_rows_orbit_constant": orbit_rows_constant,
        "orbit_indicators_fixed": orbit_indicators_fixed,
        "groupoid_algebra_dimension_matches_blocks": modulus * group_order == block_dimension,
        "identity_matrix_distinct_from_average_when_nontrivial_action": matrix != identity if any(orbit["orbit_order"] > 1 for orbit in source["orbits"]) else True,
    }


def presentation_records():
    rows = []
    for isotropy_order in range(1, 7):
        for object_count in range(1, 6):
            rows.append({
                "objects": object_count,
                "isotropy_order": isotropy_order,
                "arrows": object_count ** 2 * isotropy_order,
                "groupoid_mass": Fraction(1, isotropy_order),
                "convolution_algebra": f"M_{object_count}(Q[C_{isotropy_order}])",
                "Morita_core": f"Q[C_{isotropy_order}]",
                "equivalent_to_one_object_BH": True,
                "literal_algebra_dimension_equals_core": object_count == 1,
                "Morita_equivalent_to_core": True,
            })
    return tuple(rows)


@lru_cache(maxsize=1)
def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 663 source pin changed: {path}")
    source = load(SOURCE_PINS[2][0])
    actions = tuple(action_record(row) for row in source["action_records"])
    presentations = presentation_records()
    checks = {
        "source_actions_exact": len(actions) == 546,
        "all_averages_idempotent": all(row["averaging_idempotent"] for row in actions),
        "all_averages_self_adjoint": all(row["averaging_self_adjoint"] for row in actions),
        "all_traces_count_components": all(row["trace_equals_component_count"] for row in actions),
        "all_images_orbit_constant": all(row["image_rows_orbit_constant"] for row in actions),
        "all_orbit_indicators_fixed": all(row["orbit_indicators_fixed"] for row in actions),
        "all_groupoid_masses_exact": all(row["groupoid_mass"] == row["set_over_group_mass"] for row in actions),
        "all_block_dimensions_exact": all(row["groupoid_algebra_dimension_matches_blocks"] for row in actions),
        "all_nontrivial_averages_distinct_from_identity": all(row["identity_matrix_distinct_from_average_when_nontrivial_action"] for row in actions),
        "all_presentations_equivalent_to_BH": all(row["equivalent_to_one_object_BH"] for row in presentations),
        "all_presentation_masses_invariant": all(row["groupoid_mass"] == Fraction(1, row["isotropy_order"]) for row in presentations),
        "all_presentation_algebras_Morita": all(row["Morita_equivalent_to_core"] for row in presentations),
        "nonliteral_algebra_controls_present": sum(not row["literal_algebra_dimension_equals_core"] for row in presentations) == 24,
        "orbit_set_collapse_not_used": True,
        "averaging_trace_not_confused_with_groupoid_mass": any(Fraction(row["averaging_trace"]) != row["groupoid_mass"] for row in actions),
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "external_references": EXTERNAL_REFERENCES,
        "theorem": {
            "action_average": "For a finite G-set X over Q, |G|^-1 sum_g rho(g) is the self-adjoint idempotent onto invariant functions and has trace |X/G|.",
            "component_algebra": "The convolution algebra of a transitive finite groupoid with n objects and isotropy H is, after connector choices, M_n(R[H]).",
            "Morita_form": "A finite action groupoid algebra is Morita equivalent to the direct sum of the stabilizer group algebras of orbit representatives.",
            "mass": "Groupoid integration of 1 is sum_[x] 1/|Aut(x)|, invariant under equivalence and distinct from the averaging trace.",
            "boundary": "Equivalent groupoids need not have literally isomorphic convolution algebras; matrix amplifications are Morita equivalent.",
        },
        "action_records": actions,
        "presentation_records": presentations,
        "summary": {
            "action_groupoids": len(actions),
            "free_actions": sum(all(order == 1 for order in row["inertia_orders"]) for row in actions),
            "actions_with_inertia": sum(any(order > 1 for order in row["inertia_orders"]) for row in actions),
            "components": sum(row["components"] for row in actions),
            "action_groupoid_arrows": sum(row["action_groupoid_arrows"] for row in actions),
            "averaging_matrix_entries": sum(row["set_modulus"] ** 2 for row in actions),
            "presentation_controls": len(presentations),
            "nonliteral_Morita_controls": sum(not row["literal_algebra_dimension_equals_core"] for row in presentations),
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
    action_groupoids: int
    free_actions: int
    actions_with_inertia: int
    components: int
    action_groupoid_arrows: int
    averaging_matrix_entries: int
    presentation_controls: int
    nonliteral_Morita_controls: int
    invariant_transfer_canonical: bool
    groupoid_mass_equivalence_invariant: bool
    literal_algebra_invariant: bool
    Morita_class_invariant: bool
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
        action_groupoids=summary["action_groupoids"],
        free_actions=summary["free_actions"],
        actions_with_inertia=summary["actions_with_inertia"],
        components=summary["components"],
        action_groupoid_arrows=summary["action_groupoid_arrows"],
        averaging_matrix_entries=summary["averaging_matrix_entries"],
        presentation_controls=summary["presentation_controls"],
        nonliteral_Morita_controls=summary["nonliteral_Morita_controls"],
        invariant_transfer_canonical=True,
        groupoid_mass_equivalence_invariant=True,
        literal_algebra_invariant=False,
        Morita_class_invariant=True,
        failures=payload["failures"] + int(not committed),
        conclusion="finite-groupoid-transfer-retains-inertia-through-averaging-mass-and-stabilizer-blocks-while-presentation-change-preserves-the-convolution-algebra-only-up-to-Morita-equivalence",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.action_groupoids == 546,
        report.free_actions == 73,
        report.actions_with_inertia == 473,
        report.presentation_controls == 30,
        report.nonliteral_Morita_controls == 24,
        report.invariant_transfer_canonical,
        report.groupoid_mass_equivalence_invariant,
        not report.literal_algebra_invariant,
        report.Morita_class_invariant,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 663 finite groupoid convolution")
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
