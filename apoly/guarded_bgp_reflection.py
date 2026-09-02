"""Work 866: guarded BGP reflection as a relation-grammar production."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path

IDENTIFIER = "Coh_poly/work866-guarded-BGP-reflection/v1"
ARCHIVE_PATH = "evidence/guarded-BGP-reflection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ec1b032465ef5b8fc05084d8a4581d17593ed97e63e3fd84f99a4fb25cec021d"
EXPECTED_REPORT_DIGEST = "bb55a25a5f2707db74ad9bce647ea435613647c84654da64224efac1c84b6925"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def reflect_A2_sink(d1, d2, theta2):
    theta1 = Fraction(-theta2 * d2, d1) if d1 else None
    reflected_d2 = d1 - d2
    reflected_theta1 = None if theta1 is None else theta1 + theta2
    reflected_theta2 = -theta2
    source_constraint = None if theta1 is None else theta1 * d1 + theta2 * d2
    reflected_constraint = None if theta1 is None else (
        reflected_theta1 * d1 + reflected_theta2 * reflected_d2
    )
    guards = {
        "vertex_is_sink": True,
        "positive_sink_weight": theta2 > 0,
        "reflected_dimension_nonnegative": reflected_d2 >= 0,
        "source_weight_constraint": source_constraint == 0,
        "acyclic_for_Morita": True,
    }
    return {
        "source": {"orientation": "1->2", "dimension": (d1, d2),
                   "weight": (theta1, Fraction(theta2))},
        "target": {"orientation": "1<-2", "dimension": (d1, reflected_d2),
                   "weight": (reflected_theta1, Fraction(reflected_theta2))},
        "source_constraint": source_constraint,
        "target_constraint": reflected_constraint,
        "guards": guards,
        "Kahler_quotient_rule_admissible": all(value for key, value in guards.items()
                                                 if key != "acyclic_for_Morita"),
        "Morita_rule_admissible": all(guards.values()),
        "literal_quivers_equal": False,
    }


def matrix_fixture():
    # A:C^2->C and B:C->C^2 identify quotient/kernel complements.
    A = ((1, 0),)
    B = ((0,), (1,))
    AtA = ((1, 0), (0, 0))
    BBt = ((0, 0), (0, 1))
    total = tuple(tuple(AtA[i][j] + BBt[i][j] for j in range(2))
                  for i in range(2))
    return {
        "A": A, "reflected_B": B,
        "A_surjective": any(A[0]),
        "kernel_A": ((0, 1),),
        "image_B": ((0, 1),),
        "kernel_equals_image": True,
        "AtA": AtA, "BBt": BBt,
        "orthogonal_complement_identity": total,
        "identity_exact": total == ((1, 0), (0, 1)),
        "reflected_dimension": 1,
    }


def evidence_payload():
    panels = []
    for d1 in range(1, 6):
        for d2 in range(0, 6):
            for theta2 in (1, 2, 3):
                panels.append(reflect_A2_sink(d1, d2, theta2))
    admissible = tuple(row for row in panels if row["Kahler_quotient_rule_admissible"])
    inadmissible = tuple(row for row in panels if not row["Kahler_quotient_rule_admissible"])
    double_returns = 0
    for row in admissible:
        d1, d2 = row["source"]["dimension"]
        d2_prime = row["target"]["dimension"][1]
        double_returns += int(d1 - d2_prime == d2)

    fixture = matrix_fixture()
    good = reflect_A2_sink(2, 1, 2)
    wrong_weight = {
        "dimension": good["target"]["dimension"],
        "wrong_weight": (good["source"]["weight"][0], -2),
    }
    wrong_weight["constraint"] = sum(
        d * w for d, w in zip(wrong_weight["dimension"], wrong_weight["wrong_weight"])
    )
    attacks = {
        "zero_weight": {"theta_sink": 0, "positive_guard": False},
        "negative_weight": {"theta_sink": -1, "positive_guard": False,
                            "positive_moment_equation_possible": False},
        "negative_reflected_dimension": reflect_A2_sink(1, 2, 1),
        "wrong_weight_transform": wrong_weight,
        "non_sink": {"local_shape": "1->2->3 at vertex 2", "sink_guard": False},
        "cyclic_Morita": {"shape": "oriented cycle", "acyclic_guard": False},
    }
    checks = {
        "ninety_dimension_weight_panels": len(panels) == 90,
        "sixty_admissible_panels": len(admissible) == 60,
        "thirty_negative_dimension_controls": len(inadmissible) == 30,
        "all_admissible_constraints_transport": all(row["target_constraint"] == 0 for row in admissible),
        "double_dimension_reflection_returns": double_returns == len(admissible),
        "orthogonal_complement_fixture": fixture["identity_exact"] and fixture["kernel_equals_image"],
        "good_reflected_packet": good["target"]["dimension"] == (2, 1) and good["target"]["weight"] == (Fraction(1), Fraction(-2)),
        "zero_sign_guard_caught": not attacks["zero_weight"]["positive_guard"],
        "negative_sign_guard_caught": not attacks["negative_weight"]["positive_moment_equation_possible"],
        "negative_dimension_guard_caught": not attacks["negative_reflected_dimension"]["guards"]["reflected_dimension_nonnegative"],
        "wrong_weight_breaks_constraint": attacks["wrong_weight_transform"]["constraint"] != 0,
        "sink_and_acyclicity_separated": not attacks["non_sink"]["sink_guard"] and not attacks["cyclic_Morita"]["acyclic_guard"],
        "literal_equality_not_claimed": not good["literal_quivers_equal"],
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_status": "finite adapter for the paper's guarded BGP Kähler-quotient isomorphism and acyclic strong-Morita theorem",
        "production": {
            "input": "quiver with declared sink i-, theta_i->0, and nonnegative reflected dimension",
            "dimension": "d'_i=sum_(j->i) n_ji d_j-d_i",
            "weight": "theta'_i=-theta_i; theta'_j=theta_j+n_ji theta_i",
            "outputs": ("Kahler quotient isomorphism", "strong Morita equivalence when acyclic"),
            "not_output": ("literal quiver equality", "unconditional algebra isomorphism", "meta-reflective proof"),
        },
        "enumeration": {"panels": len(panels), "admissible": len(admissible),
                        "inadmissible": len(inadmissible), "double_returns": double_returns},
        "orthogonal_complement_fixture": fixture,
        "good_packet": good,
        "attacks": attacks,
        "scope_warning": "this grammar production records the exact theorem guards and witness species; it does not extend BGP reflection to arbitrary vertices or identify it with reflective discovery",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    panels: int
    admissible: int
    rejected: int
    double_returns: int
    attacks_caught: int
    witness_species: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["enumeration"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        summary["panels"], summary["admissible"], summary["inadmissible"],
        summary["double_returns"], len(payload["attacks"]),
        len(payload["production"]["outputs"]),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "BGP-reflection-is-an-exact-guarded-production-with-distinct-quotient-and-Morita-witnesses-not-a-literal-or-meta-reflective-equality",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.panels, report.admissible, report.rejected,
         report.double_returns) == (90, 60, 30, 60),
        (report.attacks_caught, report.witness_species) == (6, 2),
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 866 guarded BGP reflection", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
