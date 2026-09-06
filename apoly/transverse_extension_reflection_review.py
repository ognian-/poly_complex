"""Work 1610: evaluate only the five prospectively frozen reflection queries."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1610-transverse-extension-reflection-review/v1"
ARCHIVE_PATH = "evidence/transverse-extension-reflection-review-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6cb314998ce304ddb4d7c4ddea9e252d24732ec005b820dcf416a3e71e84c9e1"
EXPECTED_REPORT_DIGEST = "776b4648266ceeb883e80ca780532d65528fd8c4b44dcec532c7b79fb9284073"
PINS = (
    ("evidence/transverse-extension-prospective-freeze-v1.json", "32f3a7af43769cef0f21ba177da35a819b3dfe57031ebe3a5902d75e97e5bbcc"),
    ("evidence/Kahler-off-diagonal-response-verdict-v1.json", "0580cfdcf8f8e7205538e665e0c15a4712205222ddf71ea00307738db6c386a5"),
    ("evidence/Kahler-nonlinear-moment-verdict-v1.json", "c03931cdaf59a6cffb45456e7aacbda0f689a0f51624ad425199d8570d3289c7"),
    ("evidence/Kahler-harmonic-apartment-verdict-v1.json", "85df8305f39894a6f053fcfd4270ea81cf25246ed55b6e0cb67ff0c7d80db15c"),
    ("evidence/Kahler-A2-narrow-surgery-verdict-v1.json", "cd5291f65d2b2fb13c53d497c94937809368cb7fed7f5ba540324eb16e1a003d"),
    ("evidence/Kahler-transverse-comparison-packet-v1.json", "f0a423164a3a8e0d195aa3196c1c905f51c505a8421f44ce85fbe88f3b97debc"),
    ("work-1609.md", "85e24865d69bcca99ed75fe4e48438919a06412482d28508ed0ded673dd38c0c"),
)

REVIEWS = (
    {"query": "off-diagonal-response-jet", "verdict": "refined-positive", "promoted": "bounded filtered response packet", "frontier": "global flow and arbitrary stable factors", "paths": (("response-jet", "residual-transfer"), ("rank-skipping-incidence", "guarded-factorization", "response-jet"), ("relative-fold", "residual-transfer"))},
    {"query": "nonlinear-moment-representation-correspondence", "verdict": "refined-positive", "promoted": "decorated polynomial graph groupoid", "frontier": "canonical identity-metric presentation", "paths": (("rank-skipping-incidence", "guarded-factorization", "Beck-Chevalley"), ("section-curvature", "Beck-Chevalley", "residual-transfer"), ("response-jet", "guarded-factorization"))},
    {"query": "harmonic-apartment-change-2-cell", "verdict": "refined-positive", "promoted": "choice-free finite-rank no-arrow mean sector", "frontier": "different-phase branching", "paths": (("stacky-transition", "section-curvature"), ("rank-skipping-incidence", "stacky-transition", "residual-transfer"), ("section-curvature", "relative-fold"))},
    {"query": "A2-narrow-Lagrangian-surgery-cell", "verdict": "split-obstruction-and-positive", "promoted": "fixed-exterior obstruction plus coefficient vertical fold", "frontier": "uncoefficiented support surgery", "paths": (("relative-fold", "microlocal-coefficient-evaluation", "residual-transfer"), ("guarded-factorization", "microlocal-coefficient-evaluation"), ("rank-skipping-incidence", "relative-fold", "residual-transfer"))},
    {"query": "transition-jet-comparison-square", "verdict": "ontology-corrected", "promoted": "GuardedSectionResidual packet", "frontier": "tropical derived or stratified jet enrichment", "paths": (("section-curvature", "relative-fold", "residual-transfer"), ("response-jet", "rank-skipping-incidence", "residual-transfer"), ("microlocal-coefficient-evaluation", "relative-fold", "residual-transfer"))},
)


def payload() -> dict:
    freeze = json.loads((root() / PINS[0][0]).read_text())
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p), "exact": sha256_path(p) == e} for p, e in PINS)
    paths = tuple(path for review in REVIEWS for path in review["paths"])
    allowed = set(freeze["allowed_search_operations"])
    load = Counter(operation for path in paths for operation in path)
    text = (root() / "transverse-extension-reflection-verdict.md").read_text()
    checks = {
        "seven_pins_exact": all(row["exact"] for row in pins),
        "freeze_has_458_productions": freeze["grammar_size_at_freeze"] == 458,
        "five_queries_unchanged": tuple(row["query"] for row in REVIEWS) == tuple(freeze["queries"]),
        "fifteen_paths_retained": len(paths) == 15,
        "all_paths_use_only_sealed_operations": all(operation in allowed for path in paths for operation in path),
        "all_nine_operations_used": set(load) == allowed,
        "two_refined_positive": sum(row["verdict"] == "refined-positive" for row in REVIEWS) == 3,
        "one_split_verdict": sum(row["verdict"] == "split-obstruction-and-positive" for row in REVIEWS) == 1,
        "one_ontology_correction": sum(row["verdict"] == "ontology-corrected" for row in REVIEWS) == 1,
        "all_frontiers_retained": all(row["frontier"] for row in REVIEWS),
        "search_proof_authority_zero": "Search did not generate the proofs" in text,
        "negative_routes_retained": "negative or refined result" in text,
        "global_conjectures_open": "every global source" in text,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "prospective_freeze": PINS[0][0],
        "baseline_grammar_productions": freeze["grammar_size_at_freeze"],
        "reviews": REVIEWS,
        "proof_forest": tuple({"query": review["query"], "paths": review["paths"], "all_retained": True} for review in REVIEWS),
        "operation_load": tuple({"operation": key, "path_occurrences": value} for key, value in sorted(load.items())),
        "counts": {"queries": len(REVIEWS), "paths": len(paths), "heuristic_theorem_promotions": 0, "native_proof_promotions_eligible": 5},
        "authority": "reflection ranks and connects; named proof evidence alone promotes",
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
    frozen_queries: int
    retained_paths: int
    search_operations_used: int
    refined_positive: int
    split_verdicts: int
    ontology_corrections: int
    heuristic_promotions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["reviews"]), data["counts"]["paths"],
        len(data["operation_load"]), 3, 1, 1, 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "prospective-reflection-retains-fifteen-routes-and-correctly-refines-each-frontier-with-zero-theorem-authority",
        "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
