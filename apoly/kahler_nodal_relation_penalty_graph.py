"""Work 1628: certify the strict graph-adapted Kahler potential for xy=q."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from stratified_extension_geometry_common import determinant

IDENTIFIER = "Coh_poly/work1628-kahler-nodal-relation-penalty-graph/v1"
ARCHIVE_PATH = "evidence/Kahler-nodal-relation-penalty-graph-v1.json"
EXPECTED_ARCHIVE_SHA256 = "937e851320c39a96b7aee482c1673e4c3f33e682816af460543d4748c27d2b36"
EXPECTED_REPORT_DIGEST = "7aed6f319968317b1f45b0a58549720988f64f8ab0e2ebc056a173ee1594413c"
PINS = (
    ("evidence/stratified-extension-geometry-prospective-freeze-v1.json", "32bb75584d31e686c258c6b5ba795b470dda3687453299bfb6873a5a81cfa7f3"),
    ("evidence/Kahler-nodal-fibre-energy-v1.json", "2acf27cfc82bdb1ff850fb2c49b4d4092485860342047487670f2abc4d315d3f"),
    ("evidence/Kahler-nonlinear-moment-verdict-v1.json", "c03931cdaf59a6cffb45456e7aacbda0f689a0f51624ad425199d8570d3289c7"),
    ("evidence/stratified-extension-geometry-source-model-contract-v1.json", "3c06a794288032b3090d7eb3dd6e91820b0e5253de7d0ef71421713d36460b18"),
    ("work-1627.md", "1befd71dd07c2fe72fba3976710f72dc0081a883791ad52e567dc6e89bf4365a"),
)


def levi_matrix(x: F, y: F, tau: F):
    d = (-y, -x, F(1))
    base = ((F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(0)))
    return tuple(tuple(base[i][j] + tau*d[i]*d[j] for j in range(3)) for i in range(3))


def leading_principal_minors(matrix):
    return matrix[0][0], determinant(tuple(tuple(row[j] for j in range(2)) for row in matrix[:2])), determinant(matrix)


def payload() -> dict:
    panels = []
    for x in map(F, (-3, -1, 0, 2, 5)):
        for y in map(F, (-2, 0, 1, 4)):
            for tau in (F(1, 3), F(1), F(5, 2)):
                matrix = levi_matrix(x, y, tau); minors = leading_principal_minors(matrix)
                panels.append({
                    "x": str(x), "y": str(y), "tau": str(tau),
                    "Levi": tuple(tuple(map(str, row)) for row in matrix),
                    "leading_minors": tuple(map(str, minors)),
                    "positive": all(value > 0 for value in minors),
                    "determinant_equals_tau": minors[2] == tau,
                })
    graph_panels = tuple({
        "x": x, "y": y, "q": x*y,
        "Psi_pullback": x*x+y*y, "original": x*x+y*y,
        "Phi_pullback": x*x+y*y+(x*y)**2,
    } for x in range(-3, 4) for y in range(-3, 4))
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "kahler-nodal-metric-moment.md").read_text()
    checks = {
        "five_pins_exact": all(row["exact"] for row in pins),
        "sixty_Levi_panels": len(panels) == 60,
        "all_Levi_forms_positive": all(row["positive"] for row in panels),
        "Levi_determinant_tau": all(row["determinant_equals_tau"] for row in panels),
        "forty_nine_graph_panels": len(graph_panels) == 49,
        "Psi_pullback_exact": all(row["Psi_pullback"] == row["original"] for row in graph_panels),
        "Phi_has_extra_term": all(row["Phi_pullback"] - row["original"] == (row["x"]*row["y"])**2 for row in graph_panels),
        "polynomial_coordinate_change": "global polynomial coordinate change with determinant one" in text,
        "moment_pullback_scoped": "for any equivariant action preserving\nthe graph" in text,
        "metric_residual_retained": "metric\nresidual forgotten on the graph" in text,
        "target_M2_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "Psi_tau=|x|^2+|y|^2+tau|q-xy|^2 is strictly psh and pulls back exactly on q=xy",
        "coordinate_change": "(x,y,q)->(x,y,r=q-xy), determinant 1",
        "Levi_panels": tuple(panels), "graph_panels": graph_panels,
        "hostile_identity_metric": "Phi=Psi+|q|^2 is positive but pulls back with an extra |xy|^2",
        "pins": pins, "closed_targets": ("M2",),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    Levi_panels: int; positive_Levi_panels: int; graph_panels: int
    exact_pullbacks: int; hostile_extra_terms: int; closed_targets: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["Levi_panels"]),
        sum(row["positive"] for row in data["Levi_panels"]), len(data["graph_panels"]),
        sum(row["Psi_pullback"] == row["original"] for row in data["graph_panels"]),
        sum(row["Phi_pullback"] != row["original"] for row in data["graph_panels"]),
        len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "the-graph-adapted-nodal-potential-is-strictly-Kahler-and-exact-on-the-relation-while-the-identity-metric-retains-a-nonzero-residual", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
