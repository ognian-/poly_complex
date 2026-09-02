"""Work 860: curvature-aware idempotent compression as a fold receipt."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import json
from pathlib import Path

from lozenge_curvature_adapter import (
    add, basis, canonical, digest, even_ad, eye, mul, nonzero, seal, sub, zero,
)


IDENTIFIER = "Coh_poly/work860-lozenge-idempotent-compression/v1"
ARCHIVE_PATH = "evidence/lozenge-idempotent-compression-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b6d71514040b4589907051d1ec0962731e789173c5563f64c4adc2c3debb142a"
EXPECTED_REPORT_DIGEST = "1a47b83645064e016d5802800bb152ab7deb9ac7a9a38bd7ff4d9aeb5acad033"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def inner_d(D, degree, value):
    right = mul(value, D)
    if degree % 2:
        return add(mul(D, value), right)
    return sub(mul(D, value), right)


def sandwich(p, value):
    return mul(mul(p, value), p)


def compressed_d(D, p, degree, value):
    return sandwich(p, inner_d(D, degree, value))


def diagonal_idempotent(vertices):
    return tuple(tuple(1 if i == j and i in vertices else 0
                       for j in range(3)) for i in range(3))


def path_basis():
    # e0,e1,e2 have degree 0; x:0->1 and y:1->2 degree 1; z=yx degree 2.
    return (
        ("e0", 0, basis(3, 0, 0)),
        ("e1", 0, basis(3, 1, 1)),
        ("e2", 0, basis(3, 2, 2)),
        ("x", 1, basis(3, 1, 0)),
        ("y", 1, basis(3, 2, 1)),
        ("z", 2, basis(3, 2, 0)),
    )


def compression_panel(vertices):
    p = diagonal_idempotent(vertices)
    x = basis(3, 1, 0)
    y = basis(3, 2, 1)
    D = add(x, y)
    F = mul(D, D)
    r = inner_d(D, 0, p)
    correction = mul(r, r)
    Fp = sandwich(p, add(F, correction))
    naive = sandwich(p, F)
    corner_rows = []
    for name, degree, value in path_basis():
        if sandwich(p, value) != value:
            continue
        once = compressed_d(D, p, degree, value)
        twice = compressed_d(D, p, degree + 1, once)
        target = even_ad(Fp, value)
        corner_rows.append({"name": name, "degree": degree,
                            "d2_equals_adFp": twice == target})
    bianchi_left = compressed_d(D, p, 2, Fp)
    bianchi_right = sandwich(p, inner_d(D, 2, F))
    return {
        "vertices": tuple(vertices),
        "p": p,
        "idempotent": mul(p, p) == p,
        "dp": r,
        "dp_off_diagonal": sandwich(p, r) == zero(3),
        "F": F,
        "correction": correction,
        "compressed_curvature": Fp,
        "naive_curvature": naive,
        "corner_basis": tuple(row["name"] for row in corner_rows),
        "corner_panels": len(corner_rows),
        "curvature_law_exact": all(row["d2_equals_adFp"] for row in corner_rows),
        "Bianchi_compresses": bianchi_left == bianchi_right,
        "horizontal": not nonzero(r),
        "correction_zero": not nonzero(correction),
    }


def sharp_failure():
    panel = compression_panel((0, 2))
    e0 = basis(3, 0, 0)
    x = basis(3, 1, 0)
    y = basis(3, 2, 1)
    D = add(x, y)
    twice = compressed_d(D, panel["p"], 1,
                          compressed_d(D, panel["p"], 0, e0))
    naive_ad = even_ad(panel["naive_curvature"], e0)
    corrected_ad = even_ad(panel["compressed_curvature"], e0)
    return {
        "vertices": (0, 2),
        "dp_equals_x_minus_y": panel["dp"] == sub(x, y),
        "correction_equals_minus_z": panel["correction"] == sub(zero(3), basis(3, 2, 0)),
        "F_equals_z": panel["F"] == basis(3, 2, 0),
        "corrected_curvature_zero": not nonzero(panel["compressed_curvature"]),
        "compressed_d2_e0_zero": not nonzero(twice),
        "corrected_ad_matches": corrected_ad == twice,
        "naive_ad_nonzero": nonzero(naive_ad),
        "naive_compression_fails": naive_ad != twice,
    }


def evidence_payload():
    panels = tuple(
        compression_panel(tuple(i for i in range(3) if mask & (1 << i)))
        for mask in range(8)
    )
    failure = sharp_failure()
    full = next(row for row in panels if row["vertices"] == (0, 1, 2))
    invalid = tuple(tuple(2 * value for value in row)
                    for row in diagonal_idempotent((0, 2)))
    checks = {
        "eight_diagonal_idempotents": len(panels) == 8,
        "all_are_idempotent": all(row["idempotent"] for row in panels),
        "all_dp_are_off_diagonal": all(row["dp_off_diagonal"] for row in panels),
        "all_compression_laws_exact": all(row["curvature_law_exact"] for row in panels),
        "all_Bianchi_compressions_exact": all(row["Bianchi_compresses"] for row in panels),
        "corner_basis_panels_nonempty": sum(row["corner_panels"] for row in panels) == 18,
        "sharp_dp_formula": failure["dp_equals_x_minus_y"],
        "sharp_correction_formula": failure["correction_equals_minus_z"],
        "sharp_curvature_cancels": failure["F_equals_z"] and failure["corrected_curvature_zero"],
        "sharp_corrected_law": failure["corrected_ad_matches"],
        "naive_PFP_failure_caught": failure["naive_compression_fails"] and failure["naive_ad_nonzero"],
        "horizontal_full_corner": full["horizontal"] and full["correction_zero"],
        "nonidempotent_guard_active": mul(invalid, invalid) != invalid,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_status": "derived exact finite realization of the paper's idempotent Lozenge compression formula",
        "law": {
            "corner_differential": "d_p(a)=p d(a) p",
            "corner_curvature": "F_p=p(F+(dp)^2)p",
            "corner_Bianchi": "d_p(F_p)=p(dF)p",
            "horizontal_specialization": "dp=0 implies F_p=pFp",
        },
        "path_fixture": "graded upper-triangular path algebra 0->1->2 with D=x+y and F=yx",
        "idempotent_panels": panels,
        "sharp_failure": failure,
        "guards": {
            "algebraic": ("degree-zero", "idempotent"),
            "full_Lozenge": ("self-adjoint for star/positivity", "commutes with Lefschetz element"),
            "not_tested_here": "full trace, positivity, and Lefschetz corner axioms",
        },
        "scope_warning": "this is an exact curved-algebra corner theorem and fold receipt; it does not make every geometric fold an idempotent Lozenge compression",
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
    idempotent_panels: int
    corner_basis_panels: int
    compression_laws: int
    naive_failure_caught: bool
    correction_nonzero: bool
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
    panels = payload["idempotent_panels"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(panels), sum(row["corner_panels"] for row in panels),
        sum(row["curvature_law_exact"] for row in panels),
        payload["sharp_failure"]["naive_compression_fails"],
        payload["sharp_failure"]["correction_equals_minus_z"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "idempotent-folds-retain-the-exact-dp-squared-curvature-receipt-lost-by-naive-corner-restriction",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.idempotent_panels, report.corner_basis_panels,
         report.compression_laws) == (8, 18, 8),
        report.naive_failure_caught and report.correction_nonzero,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 860 Lozenge idempotent compression", checks, report))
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
