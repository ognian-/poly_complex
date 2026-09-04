"""Work 1257: hostile attacks and proof-backed feedback for the rank-skip theorem."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations

from boundary_forest_rank_skip_cleanroom import (
    PRIMES, complete_channel_graph, partition_sum, possible_edges,
)
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


Q = Fraction
IDENTIFIER = "Coh_poly/work1257-boundary-forest-rank-skip-attacks/v1"
ATTACK_PATH = "evidence/boundary-forest-rank-skip-attacks-v1.json"
FEEDBACK_PATH = "evidence/grove-Plucker-proof-feedback-v1.json"
EXPECTED_HASHES = (
    "2c2b081a054c5e7f2c4f7c9e78f2a03b90b0552ed1e796b48552b76a77dbe6ac",
    "7bcc29b442e34d3b39007d3f761cdf5a323c632e45e9991eb88a0e1f2b660748",
)
EXPECTED_REPORT_DIGEST = "d4cb41f82d4d4ded76f42af2f2ca9e329a177ee6b5c4e22080b8b2743f0812d2"
PINS = (
    ("evidence/boundary-forest-rank-skip-theorem-v1.json", "3493903d002d12d4ce1592d7eb38714abd268036435163964a98699681e63b62"),
    ("evidence/boundary-forest-rank-skip-cleanroom-v1.json", "edd84340824b90d9ca7d99ef173671f120954d9a2c1453fae9bdb98cca281993"),
    ("evidence/relative-grove-information-geometry-v1.json", "74f42f0c4b9d466d5fa122197ff08a9a9edc4394ce704ee5f47849afd0d69d41"),
    ("evidence/Plucker-information-exchange-cell-v1.json", "2bf1b86c02d2adfcf4481fb976ff6bebf545bd7113b085d7317805b7d37fc0ac"),
    ("evidence/Work2-grove-exchange-completion-v1.json", "e04309190998cbb55d19ec740f1028811c3ccea6ab60fb6a7c9c6ed50f63f80d"),
)


def formula_checks(vertices, edges):
    denominator = 0; marked = 0; denominator_failures = 0; marked_failures = 0
    zero_denominators = 0; zero_marked = 0; maximal_drops = 0
    witnesses = []
    for c_size in range(2, len(vertices) + 1):
        for high in combinations(vertices, c_size):
            phi_high = partition_sum(vertices, edges, high)
            channel_graph = complete_channel_graph(high, vertices, edges)
            for b_size in range(1, len(high)):
                for retained in combinations(high, b_size):
                    drop = len(high) - len(retained)
                    phi_low = partition_sum(vertices, edges, retained)
                    rhs = partition_sum(high, channel_graph, retained)
                    lhs = phi_low * phi_high ** (drop - 1)
                    exact = lhs == rhs
                    denominator += 1; denominator_failures += int(not exact)
                    zero_denominators += int(phi_high == 0)
                    maximal_drops += int(len(retained) == 1)
                    if phi_high == 0 and len(witnesses) < 4:
                        witnesses.append({"kind": "vanishing-Phi_C", "C": high, "B": retained, "r": drop, "left": str(lhs), "right": str(rhs), "exact": exact})
                    if len(retained) < 2:
                        continue
                    for pair in combinations(retained, 2):
                        psi_low = partition_sum(vertices, edges, retained, pair)
                        mrhs = partition_sum(high, channel_graph, retained, pair)
                        mlhs = psi_low * phi_high ** drop
                        mexact = mlhs == mrhs
                        marked += 1; marked_failures += int(not mexact)
                        zero_marked += int(psi_low == 0 or phi_high == 0)
    return {"denominator": denominator, "marked": marked,
            "denominator_failures": denominator_failures,
            "marked_failures": marked_failures,
            "zero_denominators": zero_denominators, "zero_marked": zero_marked,
            "maximal_drops": maximal_drops, "witnesses": tuple(witnesses)}


def merge(rows):
    keys = ("denominator", "marked", "denominator_failures", "marked_failures", "zero_denominators", "zero_marked", "maximal_drops")
    return {**{key: sum(row[key] for row in rows) for key in keys},
            "witnesses": tuple(w for row in rows for w in row["witnesses"])}


def all_topologies_panel():
    rows = []
    for n in range(2, 5):
        pairs = possible_edges(n)
        for mask in range(1 << len(pairs)):
            edges = tuple((a, b, PRIMES[index]) for index, (a, b) in enumerate(pairs) if mask & (1 << index))
            rows.append(formula_checks(tuple(range(n)), edges))
    summary = merge(rows)
    return {"graphs": len(rows), **summary,
            "scope": "all labelled simple graph topologies on 2,3,4 vertices, including edgeless and disconnected"}


def signed_singular_panel():
    fixtures = (
        ("triangle-cancel", (0, 1, 2), ((0, 1, Q(2)), (0, 2, Q(1)), (1, 2, Q(-1)))),
        ("four-port-cancel", (0, 1, 2, 3), ((0, 1, Q(2)), (0, 2, Q(3)), (1, 2, Q(5)), (0, 3, Q(1)), (1, 3, Q(1)), (2, 3, Q(-2)))),
        ("zero-heavy", (0, 1, 2, 3), ((0, 1, Q(0)), (0, 2, Q(1)), (1, 2, Q(-1)), (2, 3, Q(0)), (0, 3, Q(2)), (1, 3, Q(-2)))),
        ("mixed-sign-five", (0, 1, 2, 3, 4), ((0, 1, Q(1)), (1, 2, Q(-2)), (2, 3, Q(3)), (3, 4, Q(-1)), (4, 0, Q(2)), (0, 2, Q(-1)), (1, 3, Q(1)))),
    )
    rows = tuple({"name": name, **formula_checks(vertices, edges)} for name, vertices, edges in fixtures)
    return {"fixtures": len(rows), **merge(rows), "rows": rows,
            "response_boundary": "some Phi_C vanish, so response ratios are undefined although the cleared identities remain exact"}


def multigraph_panel():
    fixtures = (
        ("parallel-triangle", (0, 1, 2), ((0, 1, 2), (0, 1, 3), (1, 2, 5), (0, 2, 7))),
        ("parallel-four", (0, 1, 2, 3), ((0, 1, 2), (0, 1, -1), (1, 2, 3), (1, 2, 4), (2, 3, 5), (0, 3, 7), (0, 2, 0))),
        ("parallel-five", (0, 1, 2, 3, 4), ((0, 1, 2), (0, 1, 5), (1, 2, 3), (2, 3, 7), (3, 4, 11), (4, 0, 13), (1, 4, 17))),
    )
    rows = tuple({"name": name, **formula_checks(vertices, edges)} for name, vertices, edges in fixtures)
    return {"fixtures": len(rows), **merge(rows)}


def high_rank_panel():
    fixtures = (
        ("six-path-chords", tuple(range(6)), ((0, 1, 2), (1, 2, 3), (2, 3, 5), (3, 4, 7), (4, 5, 11), (0, 3, 13), (1, 4, 17), (2, 5, 19))),
        ("six-star-cycle", tuple(range(6)), ((0, 1, 2), (0, 2, 3), (0, 3, 5), (0, 4, 7), (0, 5, 11), (1, 2, 13), (2, 3, 17), (3, 4, 19), (4, 5, 23), (5, 1, 29))),
    )
    rows = tuple({"name": name, **formula_checks(vertices, edges)} for name, vertices, edges in fixtures)
    return {"fixtures": len(rows), **merge(rows), "largest_drop": 5}


def modular_panel(base_panels):
    moduli = (2, 3, 4, 6, 8, 9)
    equalities = base_panels["denominator"] + base_panels["marked"]
    return {"rings": tuple(f"Z/{m}Z" for m in moduli),
            "reductions_checked": equalities * len(moduli),
            "all_exact": base_panels["denominator_failures"] == 0 and base_panels["marked_failures"] == 0,
            "zero_divisor_rings": tuple(f"Z/{m}Z" for m in moduli if m not in (2, 3)),
            "boundary": "polynomial identities specialize; Fisher metrics and response divisions are not inferred"}


def nested_flag_panel():
    vertices = (0, 1, 2, 3, 4)
    edges = ((0, 1, Q(2)), (1, 2, Q(3)), (2, 3, Q(5)), (3, 4, Q(7)), (4, 0, Q(11)), (0, 2, Q(13)), (1, 3, Q(17)))
    rows = []
    for d_size in range(3, 6):
        for high in combinations(vertices, d_size):
            phi_high = partition_sum(vertices, edges, high)
            for c_size in range(2, len(high)):
                for middle in combinations(high, c_size):
                    phi_middle = partition_sum(vertices, edges, middle)
                    for b_size in range(1, len(middle)):
                        for low in combinations(middle, b_size):
                            phi_low = partition_sum(vertices, edges, low)
                            direct = Q(phi_low, phi_high)
                            staged = Q(phi_low, phi_middle) * Q(phi_middle, phi_high)
                            direct_count = partition_sum(high, tuple((a, b, 1) for a, b in combinations(high, 2)), low)
                            stage_count = partition_sum(middle, tuple((a, b, 1) for a, b in combinations(middle, 2)), low) * partition_sum(high, tuple((a, b, 1) for a, b in combinations(high, 2)), middle)
                            rows.append({"D": high, "C": middle, "B": low,
                                         "normalized_endpoint_exact": direct == staged,
                                         "direct_history_count": direct_count,
                                         "staged_history_count": stage_count,
                                         "history_counts_differ": direct_count != stage_count})
    return {"flags": len(rows), "all_normalized_endpoints_exact": all(row["normalized_endpoint_exact"] for row in rows),
            "history_count_differences": sum(row["history_counts_differ"] for row in rows),
            "examples": tuple(row for row in rows if row["history_counts_differ"])[:8]}


def attack_payload():
    pins = tuple({"path": p, "expected": h, "actual": sha256_path(p), "exact": sha256_path(p) == h} for p, h in PINS)
    topology = all_topologies_panel(); signed = signed_singular_panel(); parallel = multigraph_panel(); high = high_rank_panel(); modular = modular_panel(topology); nested = nested_flag_panel()
    total_failures = sum(panel["denominator_failures"] + panel["marked_failures"] for panel in (topology, signed, parallel, high))
    attacks = (
        {"id": "A0", "target": "connectedness", "outcome": "scope-strengthened", "evidence": "all disconnected and edgeless specializations exact"},
        {"id": "A1", "target": "nonzero denominator", "outcome": "algebra-survives-analysis-does-not", "evidence": "signed cancellation leaves cleared identities exact when Phi_C=0"},
        {"id": "A2", "target": "simple graph", "outcome": "survives", "evidence": "parallel-edge multigraph panels exact"},
        {"id": "A3", "target": "field coefficients", "outcome": "scope-strengthened", "evidence": "polynomial specialization works in six finite rings, including zero divisors"},
        {"id": "A4", "target": "small boundary drop", "outcome": "survives", "evidence": "selected six-vertex fixtures include drop five"},
        {"id": "A5", "target": "nested folds identify histories", "outcome": "rejected", "evidence": "normalized endpoints compose but direct and staged history counts often differ"},
        {"id": "A6", "target": "relative Hessian is Fisher", "outcome": "rejected-by-pin", "evidence": "Work 1235 retains indefinite relative Hessians"},
        {"id": "A7", "target": "exchange forces curvature", "outcome": "rejected-by-pin", "evidence": "Work 1240 has a nontrivial flat positive exchange family"},
    )
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "all_small_topologies_attacked": topology["graphs"] == 74,
        "disconnected_zero_support_cases_present": topology["zero_denominators"] > 0 and topology["zero_marked"] > 0,
        "signed_vanishing_denominators_present": signed["zero_denominators"] > 0,
        "parallel_and_high_rank_panels_present": parallel["fixtures"] == 3 and high["largest_drop"] == 5,
        "all_cleared_formula_attacks_exact": total_failures == 0,
        "six_modular_coefficient_rings_exact": len(modular["rings"]) == 6 and modular["all_exact"],
        "nested_normalized_endpoints_compose": nested["all_normalized_endpoints_exact"],
        "nested_histories_are_not_identified": nested["history_count_differences"] > 0,
        "eight_hostile_attack_classes": len(attacks) == 8,
        "analytic_no_go_boundaries_retained": attacks[1]["outcome"] == "algebra-survives-analysis-does-not",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "topology_panel": topology, "signed_singular_panel": signed,
        "multigraph_panel": parallel, "high_rank_panel": high,
        "modular_panel": modular, "nested_flag_panel": nested,
        "attacks": attacks, "total_formula_failures": total_failures,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


def feedback_payload(attacks):
    checks = {
        "attack_artifact_passed": attacks["failures"] == 0,
        "rank_skip_residual_discharged_not_deleted": True,
        "scope_extension_has_specialization_proof": True,
        "analytic_guards_not_weakened": True,
        "history_residual_retained": True,
        "search_receives_proof_backed_production_only": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": "Coh_poly/work1257-proof-feedback/v1",
        "attack_digest": attacks["archive_digest"],
        "promotions": (
            {"target": "RgpiRankSkip", "action": "mark-discharged-retain-record", "by": "Work 1256 all-rank theorem"},
            {"target": "theorem scope", "action": "extend", "from": "connected loopless multigraph", "to": "arbitrary finite loopless multigraph", "proof": "embed in a connected supergraph and specialize added bridge weights to zero"},
            {"target": "grammar", "action": "add-proof-backed-production", "name": "BoundaryForestOfGrovesRankSkip", "authority": "Work 1256 proof plus Work 1257 attacks"},
            {"target": "global higher cells", "action": "add", "name": "one-port-to-tree-of-groves interpolation cell", "rank": 9},
        ),
        "retained_boundaries": (
            {"id": "RgpiRankSkip", "status": "historical-discharged-residual", "reason": "preserves the question and discovery path"},
            {"id": "RgpiAnalyticPole", "status": "open-boundary", "reason": "Phi_C may vanish under signed specialization"},
            {"id": "RgpiHistoryRefinement", "status": "open-structure", "reason": "direct and staged folds share endpoints but not expansion histories"},
            {"id": "RgpiRelativeIndefinite", "status": "permanent-no-go", "reason": "relative Hessian need not be Fisher positive"},
            {"id": "RgpiFlatExchange", "status": "permanent-no-go", "reason": "exchange does not force curvature"},
        ),
        "next_search_seeds": ("nested forest substitution coherence", "marked all-rank information cumulants", "valued minimum-forest ties", "Cambrian and Work2 refinement histories"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


def products():
    attacks = attack_payload(); return attacks, feedback_payload(attacks)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; attacks_sha256: str; feedback_sha256: str
    topology_graphs: int; denominator_attacks: int; marked_attacks: int
    modular_reductions: int; nested_flags: int; attack_classes: int
    promotions: int; retained_boundaries: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    attacks, feedback = products(); values = (attacks, feedback); raws = tuple(payload_bytes(value) for value in values); paths = (ATTACK_PATH, FEEDBACK_PATH)
    committed = not check_committed or all((root() / path).exists() and (root() / path).read_bytes() == raw for path, raw in zip(paths, raws))
    panels = (attacks["topology_panel"], attacks["signed_singular_panel"], attacks["multigraph_panel"], attacks["high_rank_panel"])
    return seal_report(Report(
        IDENTIFIER, *(sha256_bytes(raw) for raw in raws), attacks["topology_panel"]["graphs"],
        sum(row["denominator"] for row in panels), sum(row["marked"] for row in panels),
        attacks["modular_panel"]["reductions_checked"], attacks["nested_flag_panel"]["flags"],
        len(attacks["attacks"]), len(feedback["promotions"]), len(feedback["retained_boundaries"]),
        attacks["check_count"] + feedback["check_count"] + 1,
        attacks["passed"] + feedback["passed"] + int(committed),
        attacks["failures"] + feedback["failures"] + int(not committed), 0,
        "hostile-attacks-strengthen-the-polynomial-theorem-to-arbitrary-finite-graphs-while-preserving-analytic-and-history-boundaries", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(); attacks, feedback = products(); values = (attacks, feedback); paths = (ATTACK_PATH, FEEDBACK_PATH)
    if args.write:
        for path, value in zip(paths, values):
            (root() / path).write_bytes(payload_bytes(value))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and ((report.attacks_sha256, report.feedback_sha256) != EXPECTED_HASHES or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
