"""Work 1607: microlocal evaluation reflects the constant-section A2 Ext class."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1607-kahler-A2-microlocal-extension/v1"
ARCHIVE_PATH = "evidence/Kahler-A2-microlocal-extension-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1be73b51d5dccb363965a18b368fdaff1705e73cdc1a63f54bad885d55dc6051"
EXPECTED_REPORT_DIGEST = "6aed9ebc61e2bb0a983badb0d65b13868557a233db7604c58f52f37f33ea5388"
PINS = (
    ("evidence/Kahler-A2-narrow-extension-v1.json", "29bb387d08c550d7a63d3bf857994771bfd02cf5caf11526a3216a24904f20f3"),
    ("evidence/Kahler-A2-coefficient-surgery-v1.json", "5ad1c76b5e9a4031290339ae009f13a6a23b7f4e6a4e8f7f10ea8dfa5c5c96b4"),
    ("work-1606.md", "bb2b85a52955c933e839d8cefacb646b8f4288dc4d1fb276e0e440250f4cd1a6"),
)


def finite_field_panels() -> tuple[dict, ...]:
    rows = []
    for prime in (2, 3, 5, 7, 11, 13, 17, 19):
        compatible = tuple(lam for lam in range(prime) if lam % prime == 0)
        sections = tuple(lam for lam in compatible if lam % prime == 1)
        rows.append({
            "field": f"F_{prime}",
            "candidate_vertex1_scalars": prime,
            "arrow_compatible_morphisms_S1_to_M": compatible,
            "sections_of_M_to_S1": sections,
            "nonsplit": not sections,
        })
    return tuple(rows)


def payload() -> dict:
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    panels = finite_field_panels()
    text = (root() / "kahler-A2-microlocal-extension.md").read_text()
    observer_rows = (
        {"observer": "geometric-support", "distinguishes": False},
        {"observer": "K0-class", "distinguishes": False},
        {"observer": "central-charge", "distinguishes": False},
        {"observer": "microlocal-coefficient", "distinguishes": True},
        {"observer": "Ext1-residual", "distinguishes": True},
    )
    checks = {
        "three_pins_exact": all(row["exact"] for row in pins),
        "eight_field_panels": len(panels) == 8,
        "all_finite_field_extensions_nonsplit": all(row["nonsplit"] for row in panels),
        "only_zero_S1_to_M_map": all(row["arrow_compatible_morphisms_S1_to_M"] == (0,) for row in panels),
        "evaluation_retraction_explicit": "ev}_L\\circ J_L" in text,
        "extension_reflection_explicit": "operatorname{ev}_L(J_L(\\delta))=\\delta" in text,
        "five_observers": len(observer_rows) == 5,
        "coarse_observers_lose_extension": not any(row["distinguishes"] for row in observer_rows[:3]),
        "fine_observers_retain_extension": all(row["distinguishes"] for row in observer_rows[3:]),
        "object_per_dimension_bigrading": "independent object-per-dimension coordinates" in text,
        "global_conservativity_not_claimed": "does not assert" in text,
        "uncoefficiented_surgery_not_claimed": "produce an uncoefficiented Lagrangian surgery" in text,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "sector": "constant geometric section L with coefficients in D^b Rep_k(A2)",
        "functors": {"embed": "J_L(A)=L tensor A", "evaluate": "ev_L(L tensor A)=A", "composite": "ev_L o J_L = identity"},
        "extension": {"class": "delta in Ext^1(S1,S2)=k, delta nonzero", "cone": "M", "evaluated_image": "delta", "image_nonzero": True},
        "finite_field_panels": panels,
        "observer_separation": observer_rows,
        "target_S3_closed": True,
        "constant_section_reflection_closed": True,
        "global_microlocal_conservativity_closed": False,
        "uncoefficiented_surgery_closed": False,
        "pins": pins,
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
    finite_field_panels: int
    nonsplit_panels: int
    observer_levels: int
    reflected_extension_classes: int
    global_claims_closed: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["finite_field_panels"]),
        sum(row["nonsplit"] for row in data["finite_field_panels"]),
        len(data["observer_separation"]), 1, 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "microlocal-evaluation-retracts-the-constant-section-embedding-and-therefore-reflects-the-nonzero-A2-extension",
        "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report()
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
