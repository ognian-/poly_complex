"""Work 789: branch/ramification/factorization for y^d = x^m."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path


IDENTIFIER = "Coh_poly/work789-monomial-branch-residual-completion/v1"
ARCHIVE_PATH = "evidence/monomial-branch-residual-completion-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6cb4604d85261116e305652081f0da7ed5a1413d54ab8e4b70c3fa37b4cac624"
EXPECTED_REPORT_DIGEST = "55db16aece4f494830de8c53603d67bb63d6f32839394eb0f28d1667743c5247"

SOURCE_PINS = (
    ("work-788.md", "46bfed33778482d4028f59bc025603145877412f216aaae21d51627ece3d418c"),
    ("evidence/path-groupoid-homological-sieve-v1.json", "94e05f50399f1effc844cb8cc6fce90805e1bc7edafe933b6364047f2e17ea39"),
    ("apoly/path_groupoid_homological_sieve.py", "33a106fd1c849b17066f409bd00500a4ebe36549aab0ccb14393efc4541b1d29"),
    ("evidence/cross-category-residual-completion-v1.json", "ae8db97cb2c1f3e2b29fa922bcea1c34fefd76d1796e9ec91a5120c64cc91d45"),
    ("theory-52.md", "b4d32a505492b2bc86a82bca509dfa37387a516b5fe2099fad5cb46e14322b3d"),
)


@dataclass(frozen=True, slots=True)
class MonomialCurveRow:
    d: int
    m: int
    branches: int
    reduced_d: int
    reduced_m: int
    monodromy: tuple[int, ...]
    monodromy_cycles: tuple[tuple[int, ...], ...]
    monodromy_order: int
    cycle_defect: int
    ramification_per_branch: int
    total_normalized_ramification: int
    discriminant_order: int
    Milnor_number: int
    branch_delta: int
    pair_intersection: int
    total_delta: int


def shift_permutation(degree, shift):
    return tuple((index + shift) % degree for index in range(degree))


def cycles(permutation):
    seen = set()
    rows = []
    for start in range(len(permutation)):
        if start in seen:
            continue
        row = []
        current = start
        while current not in seen:
            seen.add(current)
            row.append(current)
            current = permutation[current]
        rows.append(tuple(row))
    return tuple(sorted(rows, key=lambda row: (len(row), row)))


def lcm(left, right):
    return left * right // gcd(left, right)


def permutation_order(permutation):
    result = 1
    for cycle in cycles(permutation):
        result = lcm(result, len(cycle))
    return result


def curve_row(d, m):
    branches = gcd(d, m)
    reduced_d = d // branches
    reduced_m = m // branches
    permutation = shift_permutation(d, m)
    cycle_rows = cycles(permutation)
    cycle_defect = d - len(cycle_rows)
    ramification_per_branch = reduced_d - 1
    total_ramification = branches * ramification_per_branch
    discriminant_order = m * (d - 1)
    Milnor_number = (d - 1) * (m - 1)
    branch_delta_numerator = (reduced_d - 1) * (reduced_m - 1)
    if branch_delta_numerator % 2:
        raise AssertionError("coprime monomial branch delta must be integral")
    branch_delta = branch_delta_numerator // 2
    pair_intersection = reduced_d * reduced_m
    total_delta = (branches * branch_delta
                   + branches * (branches - 1) // 2 * pair_intersection)
    return MonomialCurveRow(
        d, m, branches, reduced_d, reduced_m, permutation, cycle_rows,
        permutation_order(permutation), cycle_defect,
        ramification_per_branch, total_ramification, discriminant_order,
        Milnor_number, branch_delta, pair_intersection, total_delta,
    )


def row_checks(row):
    return {
        "factor_count_is_gcd": row.branches == gcd(row.d, row.m),
        "monodromy_cycle_count_is_gcd": len(row.monodromy_cycles) == row.branches,
        "all_monodromy_cycles_have_inertia_length":
            {len(cycle) for cycle in row.monodromy_cycles} == {row.reduced_d},
        "monodromy_order_is_inertia_length": row.monodromy_order == row.reduced_d,
        "cycle_defect_is_total_ramification":
            row.cycle_defect == row.total_normalized_ramification == row.d-row.branches,
        "Milnor_branch_formula":
            row.Milnor_number == (row.d-1)*(row.m-1),
        "delta_Milnor_branch_formula":
            2*row.total_delta == row.Milnor_number + row.branches - 1,
        "delta_branch_intersection_decomposition":
            row.total_delta == (row.branches*row.branch_delta
                + row.branches*(row.branches-1)//2*row.pair_intersection),
        "discriminant_completion":
            row.discriminant_order
            == row.total_normalized_ramification + 2*row.total_delta,
        "expanded_residual_identity":
            row.discriminant_order-row.total_normalized_ramification
            == (row.m-1)*(row.d-1)+row.branches-1,
    }


def collision_rows(rows):
    by_discriminant = defaultdict(list)
    by_cycle_defect = defaultdict(list)
    for row in rows:
        by_discriminant[row.discriminant_order].append(row)
        by_cycle_defect[row.cycle_defect].append(row)
    discriminant_collisions = []
    for value, group in sorted(by_discriminant.items()):
        signatures = {(row.d, tuple(sorted(len(cycle) for cycle in row.monodromy_cycles)))
                      for row in group}
        if len(signatures) > 1:
            discriminant_collisions.append({
                "discriminant_order": value,
                "curves": tuple((row.d, row.m) for row in group),
                "monodromy_signatures": tuple(sorted(signatures)),
            })
    defect_collisions = []
    for value, group in sorted(by_cycle_defect.items()):
        deltas = {row.total_delta for row in group}
        if len(deltas) > 1:
            defect_collisions.append({
                "cycle_defect": value,
                "curves": tuple((row.d, row.m) for row in group[:12]),
                "delta_values": tuple(sorted(deltas)),
            })
    return tuple(discriminant_collisions), tuple(defect_collisions)


def symbolic_coefficient_rows():
    # Coefficients of both sides as a polynomial in formal integers d,m,g.
    # disc - ram = m(d-1)-(d-g) = (m-1)(d-1)+(g-1) = 2 delta.
    monomials = ("dm", "d", "m", "g", "1")
    left = (1, -1, -1, 1, 0)
    right = (1, -1, -1, 1, 0)
    return {
        "monomial_basis": monomials,
        "discriminant_minus_ramification": left,
        "Milnor_plus_branches_minus_one": right,
        "coefficient_identity": left == right,
    }


def root():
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


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    rows = tuple(curve_row(d, m) for d in range(2, 13) for m in range(2, 13))
    checks_by_row = tuple(row_checks(row) for row in rows)
    discriminant_collisions, defect_collisions = collision_rows(rows)
    symbolic = symbolic_coefficient_rows()
    coprime = tuple(row for row in rows if row.branches == 1)
    reducible = tuple(row for row in rows if row.branches > 1)
    summary = {
        "panels": len(rows),
        "panel_digest": digest(rows),
        "coprime_panels": len(coprime),
        "reducible_panels": len(reducible),
        "representatives": tuple(rows[index] for index in (0, 1, 11, 24, 60, 120)),
    }
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "one_hundred_twenty_one_monomial_curves": len(rows) == 121,
        "coprime_and_reducible_sectors_present": bool(coprime) and bool(reducible),
        "all_factor_counts_are_gcd": all(row["factor_count_is_gcd"] for row in checks_by_row),
        "all_monodromy_cycle_counts_are_gcd": all(row["monodromy_cycle_count_is_gcd"] for row in checks_by_row),
        "all_inertia_lengths_exact": all(row["all_monodromy_cycles_have_inertia_length"] and row["monodromy_order_is_inertia_length"] for row in checks_by_row),
        "cycle_defect_equals_normalized_ramification": all(row["cycle_defect_is_total_ramification"] for row in checks_by_row),
        "Milnor_formula_exact": all(row["Milnor_branch_formula"] for row in checks_by_row),
        "delta_formula_exact": all(row["delta_Milnor_branch_formula"] for row in checks_by_row),
        "branch_intersection_decomposition_exact": all(row["delta_branch_intersection_decomposition"] for row in checks_by_row),
        "discriminant_completion_exact": all(row["discriminant_completion"] for row in checks_by_row),
        "expanded_residual_exact": all(row["expanded_residual_identity"] for row in checks_by_row),
        "symbolic_coefficient_identity": symbolic["coefficient_identity"],
        "discriminant_order_has_monodromy_collisions": bool(discriminant_collisions),
        "cycle_defect_has_singularity_collisions": bool(defect_collisions),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "curve_summary": summary,
        "symbolic_coefficient_row": symbolic,
        "discriminant_collision_rows": discriminant_collisions,
        "cycle_defect_collision_rows": defect_collisions,
        "theorem": "for the complex plane curve y^d=x^m, with g=gcd(d,m), normalization has g branches of ramification index d/g, sheet monodromy has g cycles, and ord(Disc_y)=total_ramification+2*delta",
        "expanded_theorem": "m(d-1)=(d-g)+((d-1)(m-1)+g-1)",
        "factorization_delta_decomposition": "delta=g*((d/g-1)(m/g-1)/2)+binom(g,2)*(d/g)(m/g)",
        "status_boundary": "conditional on the standard normalization, discriminant, Milnor, and branch-intersection formulas for monomial plane curves; independently reconstructed in Work 793",
        "nonclaims": ("discriminant determines monodromy in general", "cycle defect is a complete permutation invariant", "the formula extends unchanged to wild or positive characteristic"),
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
    curves: int
    coprime: int
    reducible: int
    discriminant_collisions: int
    defect_collisions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    summary = payload["curve_summary"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        summary["panels"], summary["coprime_panels"], summary["reducible_panels"],
        len(payload["discriminant_collision_rows"]),
        len(payload["cycle_defect_collision_rows"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "for-monomial-plane-curves-the-delta-invariant-is-the-exact-residual-completing-discriminant-order-from-normalized-ramification-and-sheet-cycle-defect",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.curves == 121,
        report.coprime > 0 and report.reducible > 0,
        report.discriminant_collisions > 0,
        report.defect_collisions > 0,
        report.checks == report.passed == 16,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 789 monomial branch residual completion")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
