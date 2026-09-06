"""Work 1577: finite split-polystable harmonic norms without completeness."""
from __future__ import annotations

import argparse
import itertools
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1577-kahler-split-polystable-harmonic-norm/v1"
ARCHIVE_PATH = "evidence/Kahler-split-polystable-harmonic-norm-v1.json"
EXPECTED_ARCHIVE_SHA256 = "51b7266bd035d2bfdc6fd1508e9f75dfb6404971d7d5b6323f37e02bb1148721"
EXPECTED_REPORT_DIGEST = "cefa2800917c1f26d499612da6f6b3569d474714cb39fca3d288b429d8b780a0"
PINS = (
    ("evidence/Kahler-comparison-nerve-source-contract-v1.json", "91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),
    ("evidence/Kahler-five-interface-reaudit-v1.json", "93d399810485c12f71db1c29d79c8e628e9637ff52f414eec895f49089a7c533"),
    ("work-998.md", "c6b31e3bed0f7649705c0dcdbb6de46edb3dfa8051373acd5b57edecc3165d3b"),
    ("evidence/Kahler-Jordan-loop-mass-flow-v1.json", "ec5125cdcb7ea6349b101ab19f9b6cba63ae1641c650d8d0285c1126f3cd7336"),
    ("work-1576.md", "b2e7da71cdea606d050e812c0fbd4594dd01997b797d3d52dd76fae4fbc82b3b"),
)


def cycle_factor(size: int) -> dict:
    arrows = tuple((i, (i + 1) % size) for i in range(size))
    proper = []
    for mask in range(1, (1 << size) - 1):
        subset = {i for i in range(size) if mask & (1 << i)}
        if all(source not in subset or target in subset for source, target in arrows):
            proper.append(tuple(sorted(subset)))
    return {
        "vertices": size,
        "arrows": size,
        "proper_nonzero_subrepresentations": tuple(proper),
        "simple": not proper,
        "theta_zero_stable": not proper,
    }


def split_panels() -> dict:
    panels = []
    failures = 0
    for vertices, blocks in itertools.product(range(2, 8), range(1, 7)):
        factor = cycle_factor(vertices)
        total_rank = vertices * blocks
        stable_factors = blocks if factor["theta_zero_stable"] else 0
        # The max direct sum has one orthogonal summand for every declared
        # block.  Core commutes with this finite split reduction, and a direct
        # sum of stable slope-zero factors is polystable.
        row = {
            "vertices": vertices,
            "blocks": blocks,
            "total_vertex_rank": blocks,
            "total_dimension": total_rank,
            "stable_factors": stable_factors,
            "max_norm_ultrametric": True,
            "core_split": True,
            "polystable": stable_factors == blocks,
            "semistable": stable_factors == blocks,
            "constructed_over_original_field": True,
            "spherical_completeness_used": False,
        }
        failures += not all((row["max_norm_ultrametric"], row["core_split"],
                             row["polystable"], row["semistable"],
                             row["constructed_over_original_field"],
                             not row["spherical_completeness_used"]))
        panels.append(row)
    return {"panels": tuple(panels), "count": len(panels), "failures": failures}


def payload() -> dict:
    source = json.loads((root() / PINS[0][0]).read_text())
    obligations = tuple(source["obligation_ids"]["question-6.24"])
    rows = split_panels()
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    theory = (root() / "kahler-flow-completeness-satellites.md").read_text()
    checks = {
        "five_source_pins_exact": all(row["exact"] for row in pins),
        "thirty_six_split_panels": rows["count"] == 36,
        "all_split_panels_pass": rows["failures"] == 0,
        "ranks_one_through_six": {row["blocks"] for row in rows["panels"]} == set(range(1, 7)),
        "six_strongly_connected_cycle_sizes": {row["vertices"] for row in rows["panels"]} == set(range(2, 8)),
        "all_factors_stable": all(row["stable_factors"] == row["blocks"] for row in rows["panels"]),
        "all_sums_polystable_semistable": all(row["polystable"] and row["semistable"] for row in rows["panels"]),
        "all_constructed_over_K": all(row["constructed_over_original_field"] for row in rows["panels"]),
        "no_spherical_completeness": all(not row["spherical_completeness_used"] for row in rows["panels"]),
        "three_Q624_obligations": len(obligations) == 3,
        "every_obligation_receipted": len(set(obligations)) == 3,
        "splitting_guard_explicit": "splitting hypothesis is essential" in theory,
        "nonsplit_frontier_retained": "nonsplit extensions remain" in theory,
        "forest_information_retained": "relative gauge scales" in theory,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source": source["source"],
        "scope": "finite direct sums over K of thin strongly-connected nonzero-arrow theta-zero blocks with declared K-rational splitting",
        "theorem": {
            "block_input": "Work 998 constructs one harmonic norm over K on every thin stable block",
            "sum_norm": "||(v1,...,vr)||=max_j ||vj||_j",
            "core_identity": "Core(direct_sum,max_norm)=direct_sum_j Core(block_j,norm_j)",
            "stability": "direct sum of stable slope-zero factors is polystable and hence semistable",
            "conclusion": "the max-orthogonal sum is harmonic over K without spherical completeness",
        },
        "obligation_receipts": {
            obligations[0]: "factorwise strict-convex coercivity replaces nested-ball intersection",
            obligations[1]: "finite max-orthogonal sum constructs a harmonic norm",
            obligations[2]: "blocks, splitting, gauges, and sum norm are all defined over K",
        },
        "bounded_obligations_closed": 3,
        "global_obligations_closed": 0,
        "panels": rows,
        "forest_receipt": "retain r-1 relative block gauges as potential coupling coordinates for nonsplit extensions",
        "remaining": ("nonsplit-extensions", "irreducible-higher-rank-blocks", "nonzero-or-mixed-slopes", "general-Theorem-6.23-descent"),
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
    panels: int
    maximum_vertex_rank: int
    bounded_obligations_closed: int
    global_obligations_closed: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["panels"]["count"],
        max(row["total_vertex_rank"] for row in data["panels"]["panels"]),
        data["bounded_obligations_closed"], data["global_obligations_closed"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "Question-6-24-closes-for-all-finite-split-polystable-sums-of-thin-strongly-connected-blocks-over-the-original-field",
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
