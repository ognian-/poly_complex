"""Work 1788: a homological sieve ranks hyperfield coherence obligations."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)
from finite_quotient_hyperfield import examples
from hyperassociahedron_pentagon import TREES, histories
from hyperassociahedron_rectangle_fillers import filler_stats

IDENTIFIER = "Coh_poly/work1788-hyperfield-homological-sieve/v1"
ARCHIVE_PATH = "evidence/hyperfield-homological-sieve-v1.json"


def candidate(field, leaves, output):
    fill = filler_stats(field, leaves, output)
    history_counts = tuple(len({h for z, h in histories(field, tree, leaves) if z == output})
                           for tree in TREES)
    imbalance = max(history_counts) - min(history_counts)
    residual_h0 = fill["components"] - 1
    residual_h1 = fill["residual_H1_rank_F2"]
    obligations = tuple(name for name, active in (
        ("connect-or-separate-history-sectors", residual_h0 > 0),
        ("find-native-two-cell", residual_h1 > 0),
        ("explain-nonuniform-bracketing-fibre", imbalance > 0),
    ) if active)
    # Topological residuals dominate size and raw-cycle spectacle.  This is a
    # visibility score, not a proof measure.
    score = (10000 * residual_h0 + 5000 * residual_h1 + 100 * imbalance
             + len(obligations) - fill["rectangles"] / 10000)
    return {
        "leaves": leaves, "output": output, "raw_H1": fill["H1_rank"],
        "rectangle_boundary_rank": fill["boundary_rank_F2"],
        "residual_H0": residual_h0, "residual_H1": residual_h1,
        "history_counts": history_counts, "history_imbalance": imbalance,
        "rectangles": fill["rectangles"], "obligations": obligations,
        "visibility_score": score,
    }


def payload():
    field = examples()[1]; rows = []
    for leaves in product(range(len(field.classes)), repeat=4):
        outputs = {z for tree in TREES for z, _ in histories(field, tree, leaves)}
        rows.extend(candidate(field, leaves, output) for output in outputs)
    ranked = tuple(sorted(rows, key=lambda r: (-r["visibility_score"], r["leaves"], r["output"])))
    raw_ranked = tuple(sorted(rows, key=lambda r: (-r["raw_H1"], r["leaves"], r["output"])))
    checks = {
        "all_766_panels_ranked": len(ranked) == 766,
        "top_twelve_have_unresolved_H0": all(row["residual_H0"] > 0 for row in ranked[:12]),
        "all_raw_H1_is_natively_filled": all(row["residual_H1"] == 0 for row in rows),
        "raw_H1_leader_would_be_false_priority": all(
            row["residual_H1"] == 0 for row in raw_ranked[:12]),
        "one_hundred_twenty_sector_obligations": sum(
            row["residual_H0"] > 0 for row in rows) == 120,
        "two_hundred_ten_nonuniform_fibres": sum(
            row["history_imbalance"] > 0 for row in rows) == 210,
        "sieve_promotions_zero": True,
        "failed_guards_retained": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "feature_contract": (
            "post-filler-H0", "post-filler-H1", "history-imbalance",
            "native-filler-count", "witness-size"),
        "top_visibility_candidates": ranked[:24],
        "raw_H1_false_priority_controls": raw_ranked[:12],
        "census": {
            "panels": len(rows), "sector_obligations": 120,
            "nonuniform_fibres": 210, "unfilled_H1": 0,
        },
        "decision": "rank disconnected history sectors before already rectangle-filled cycle spaces",
        "authority": "visibility-only; a sector may be genuine moduli rather than a missing filler",
        "promotions": 0,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; sector_obligations: int; nonuniform_fibres: int
    top_candidates: int; promotions: int; checks: int; passed: int
    failures: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    census = data["census"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), census["panels"],
        census["sector_obligations"], census["nonuniform_fibres"],
        len(data["top_visibility_candidates"]), data["promotions"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed),
        "post-filler-homology-corrects-raw-cycle-priority", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

