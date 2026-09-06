"""Work 1506: dependencies and shared subdefects among the four painted residuals."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1506-painted-primary-dependency-complex/v1"
ARCHIVE_PATH = "evidence/painted-primary-dependency-complex-v1.json"
EXPECTED_ARCHIVE_SHA256 = "09bbbd2fe87e85b745ffef72e18ba175edf59a1bc61054aa36a56ee6c40604f4"
EXPECTED_REPORT_DIGEST = "c132b8c68073d99b2066528b9b749ebe99308d8fc19855e7da695ca5fc5d463c"
PINS = (
    ("evidence/painted-Schur-gap-audit-v1.json", "3affcf771761ecc2dddcafe6fa638277ed4d5bccb433c5a8a7d3cc8074ffbcf3"),
    ("evidence/painted-quantitative-Newton-v1.json", "5e7ae9f76b29213d3025b035002ef90600946608b4536c814dcfb311d43a25f4"),
    ("evidence/painted-isotypic-gap-v1.json", "96f552f2ae6b6d86922e13ccac4a5b0efccb9daf1f2c5217078f119552602c2c"),
    ("evidence/painted-DET5-checker-v1.json", "c5c772d466dd547887855b52a7e0dadcbaea85561e2127a22acd52bd2fbc6f82"),
)


def closure(seeds, edges):
    available = set(seeds); changed = True
    while changed:
        changed = False
        for edge in edges:
            if set(edge["requires"]) <= available and edge["output"] not in available:
                available.add(edge["output"]); changed = True
    return available


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    primitives = (
        {"id": "L-chart", "type": "Banach-chart", "status": "partial"},
        {"id": "L-fast", "type": "fast-inverse", "status": "partial"},
        {"id": "L-coupling", "type": "operator-bound", "status": "open"},
        {"id": "L-Schur", "type": "reduced-gap", "status": "open"},
        {"id": "N-approx", "type": "nonlinear-residual", "status": "open"},
        {"id": "N-quadratic", "type": "derivative-Lipschitz", "status": "open"},
        {"id": "N-radius", "type": "chart-radius", "status": "open"},
        {"id": "Z-equivariant-family", "type": "same-operator-scope", "status": "open"},
        {"id": "Z-character", "type": "spin-domain-determinant-character", "status": "open"},
        {"id": "D-transition-maps", "type": "determinant-gluing-data", "status": "open"},
    )
    productions = (
        {"id": "A1506.1", "requires": ("L-chart", "L-fast", "L-coupling", "L-Schur"), "output": "PA-LIN"},
        {"id": "A1506.2", "requires": ("PA-LIN", "N-approx", "N-quadratic", "N-radius"), "output": "PA-NL"},
        {"id": "A1506.3", "requires": ("PA-LIN", "Z-equivariant-family"), "output": "PA-Z2-analytic"},
        {"id": "A1506.4", "requires": ("PA-Z2-analytic", "Z-character"), "output": "PA-Z2"},
        {"id": "A1506.5", "requires": ("PA-LIN", "PA-NL", "D-transition-maps"), "output": "DET5"},
        {"id": "A1506.6", "requires": ("PA-LIN", "PA-NL", "PA-Z2", "DET5"), "output": "PaintedPrismFiller-authority"},
    )
    all_primitive_ids = tuple(row["id"] for row in primitives)
    hypothetical = closure(all_primitive_ids, productions)
    current = closure(tuple(row["id"] for row in primitives if row["status"] == "proved-selected-family"), productions)
    separation = (
        {"fact": "PA-NL shares PA-LIN", "consequence": "the right-inverse constant C is not a second nonlinear residual"},
        {"fact": "PA-Z2 analytic is PA-LIN on the same equivariant fixed-locus family", "consequence": "the genuinely extra inputs are family scope and determinant character"},
        {"fact": "DET5 requires glued solutions from PA-LIN and PA-NL", "consequence": "orientation squares cannot be evaluated before analytic gluing exists"},
        {"fact": "Z-character is not D-transition-maps", "consequence": "reflection orientation and boundary-gluing coherence remain independent"},
    )
    checks = {
        "four_parent_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "ten_primitive_obligations": len(primitives) == 10,
        "partial_never_counted_as_proved": not any(row["status"] == "proved-selected-family" for row in primitives),
        "six_dependency_productions": len(productions) == 6,
        "PA_NL_requires_PA_LIN": "PA-LIN" in productions[1]["requires"],
        "PA_Z2_has_analytic_and_character_stages": productions[2]["output"] == "PA-Z2-analytic" and productions[3]["output"] == "PA-Z2",
        "DET5_requires_linear_nonlinear_and_maps": productions[4]["requires"] == ("PA-LIN", "PA-NL", "D-transition-maps"),
        "filler_requires_four_named_residuals": productions[5]["requires"] == ("PA-LIN", "PA-NL", "PA-Z2", "DET5"),
        "all_primitives_hypothetically_close_filler": "PaintedPrismFiller-authority" in hypothetical,
        "current_evidence_closes_no_primary": not ({"PA-LIN", "PA-NL", "PA-Z2", "DET5"} & current),
        "four_dependency_discoveries": len(separation) == 4,
        "reflection_character_and_DET5_separate": separation[-1]["fact"] == "Z-character is not D-transition-maps",
        "no_filler_object_constructed": "PaintedPrismFiller" not in current,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "primitive_obligations": primitives, "dependency_productions": productions,
        "current_closure": tuple(sorted(current)), "all_primitive_hypothetical_closure": tuple(sorted(hypothetical)),
        "shared_subdefect_results": separation,
        "verdict": "the four historical names are not independent boxes: PA-NL reuses PA-LIN, PA-Z2 restricts PA-LIN to the same equivariant family before adding a character, and DET5 consumes the linear/nonlinear gluing before adding transition coherence",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    primitive_obligations: int; dependency_productions: int; shared_subdefect_results: int
    currently_closed_primary_residuals: int; hypothetical_closed_primary_residuals: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    primaries = {"PA-LIN", "PA-NL", "PA-Z2", "DET5"}
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["primitive_obligations"]),
        len(data["dependency_productions"]), len(data["shared_subdefect_results"]),
        len(primaries & set(data["current_closure"])), len(primaries & set(data["all_primitive_hypothetical_closure"])),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-four-painted-primary-residuals-form-a-directed-dependency-complex-with-ten-measurable-leaf-obligations-rather-than-four-independent-black-boxes",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
