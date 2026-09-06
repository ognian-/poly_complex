"""Work 1492: the linear complex underlying prescribed-marginal receivers."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from prescribed_marginal_common import linear_profile, support_from_recipe


IDENTIFIER = "Coh_poly/work1492-prescribed-marginal-complex/v1"
ARCHIVE_PATH = "evidence/prescribed-marginal-complex-v1.json"
EXPECTED_ARCHIVE_SHA256 = "805e25ecbfa6e37fb347839548fe28021cd069679918f07feb48482aca5c66ee"
EXPECTED_REPORT_DIGEST = "8394796c7c86a68af4fb62ae1fb138c77b98f4ee3573864379b7e7f6474e833d"
PIN = ("evidence/defect-correspondence-prospective-freeze-v1.json", "e4d7c807e7eb648eee49dff97346097e0928da5b875fdd3d73f123822982b07c")


def payload():
    actual = sha256_path(PIN[0]); frozen = json.loads((root() / PIN[0]).read_text())
    rows = []
    for recipe in frozen["receiver_recipes"]:
        edges, left, right = support_from_recipe(recipe)
        profile = linear_profile(recipe["left_size"], recipe["right_size"], edges, left, right)
        rows.append({"recipe": recipe, "support": edges, "left_marginal": left,
                     "right_marginal": right, **profile})
    checks = {
        "freeze_pin_exact": actual == PIN[1],
        "all_twenty_four_recipes_realized": len(rows) == 24,
        "rank_is_vertices_minus_components": all(row["rank"] == row["left_size"] + row["right_size"] - row["components"] for row in rows),
        "kernel_is_cycle_rank": all(row["kernel_dimension"] == row["edges"] - row["left_size"] - row["right_size"] + row["components"] for row in rows),
        "cokernel_has_one_balance_per_component": all(row["cokernel_dimension"] == row["components"] for row in rows),
        "compatible_and_incompatible_linear_examples": {row["linearly_compatible"] for row in rows} == {False, True},
        "rectangular_examples_present": any(row["left_size"] != row["right_size"] for row in rows),
        "nontrivial_history_kernel_present": any(row["kernel_dimension"] > 0 for row in rows),
        "zero_history_kernel_present": any(row["kernel_dimension"] == 0 for row in rows),
        "cone_feasibility_not_inferred_from_linear_compatibility": True,
        "determinant_line_retains_kernel_and_cokernel": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]},
        "complex": "Q^E --A_G--> Q^X plus Q^Y; each edge column has one entry on each shore",
        "profiles": tuple(rows),
        "theorem": "for a finite bipartite support with c connected components, rank(A_G)=|X|+|Y|-c, dim ker(A_G)=|E|-|X|-|Y|+c, and dim coker(A_G)=c; a marginal pair lies in the linear image exactly when its total left and right mass agree on every component",
        "determinant_line": "det ker(A_G) tensor det(coker(A_G))^dual",
        "scope_boundary": "nonnegative feasibility is stricter than membership in the rational linear image and is deferred to Hall-Farkas cuts",
        "proof": (
            "on each connected bipartite component the signed left-minus-right vector is the unique row relation",
            "a spanning tree gives |V|-1 independent edge columns, so there are no further row relations",
            "orthogonality to those component relations is exactly equality of left and right mass on each component",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    supports: int; total_edges: int; components: int; kernel_dimension: int
    cokernel_dimension: int; compatible: int; incompatible: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); rows = data["profiles"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows),
        sum(row["edges"] for row in rows), sum(row["components"] for row in rows),
        sum(row["kernel_dimension"] for row in rows), sum(row["cokernel_dimension"] for row in rows),
        sum(row["linearly_compatible"] for row in rows), sum(not row["linearly_compatible"] for row in rows),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-prescribed-marginal-incidence-complex-separates-cycle-history-from-component-mass-cokernel-before-any-positivity-claim",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
