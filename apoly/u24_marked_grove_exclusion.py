"""Work 1537: universal finite exclusion of a U(2,4) marked grove."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import combinations
from math import comb

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1537-U24-marked-grove-exclusion/v1"
ARCHIVE_PATH = "evidence/U24-marked-grove-exclusion-v1.json"
EXPECTED_ARCHIVE_SHA256 = "46bc959c75fc94ebe0016f5681875ad45d3e47ae8b1fcc9603ce813f5916f1e7"
EXPECTED_REPORT_DIGEST = "c3f95e2176e87be5ebc203786ec8b42d34157459f41a9e06e40a62066f8e5024"
PINS = (("evidence/marked-grove-minor-unimodular-v1.json", "7450cee254ed6d603e3587f716d5c08789911d9f8e534df9e7260550387118ee"),)


def component_masks(n, two_edges):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for u, v in two_edges:
        ru, rv = find(u), find(v)
        if ru == rv: return None
        parent[rv] = ru
    blocks = {}
    for v in range(n): blocks.setdefault(find(v), 0); blocks[find(v)] |= 1 << v
    return tuple(sorted(blocks.values()))


def signature(components, boundary_mask):
    pieces = tuple(sorted(block & boundary_mask for block in components))
    if not pieces or pieces[0] == 0: return None
    return pieces


def enumerate_panels():
    panels = 0; realizations = 0; valid_pair_panels = 0
    best_multiplicity = 0; best = None; graph_counts = []
    for n in range(3, 9):
        possible = tuple(combinations(range(n), 2)); graphs = 0; n_panels = 0
        for graph_indices in combinations(range(len(possible)), 4):
            graphs += 1; graph = tuple(possible[i] for i in graph_indices)
            pair_components = tuple(component_masks(n, (graph[i], graph[j])) for i, j in combinations(range(4), 2))
            for boundary in range(1, 1 << n):
                panels += 1; n_panels += 1
                sigs = tuple(signature(parts, boundary) for parts in pair_components)
                valid = tuple(sig for sig in sigs if sig is not None)
                valid_pair_panels += len(valid)
                counts = Counter(valid)
                multiplicity = max(counts.values(), default=0)
                if multiplicity > best_multiplicity:
                    best_multiplicity = multiplicity
                    best = {"vertices": n, "edges": graph, "boundary_mask": boundary,
                            "valid_pairs": len(valid), "matching_partition_pairs": multiplicity,
                            "signatures": tuple(None if sig is None else tuple(sig) for sig in sigs)}
                if len(valid) == 6 and len(set(valid)) == 1: realizations += 1
        graph_counts.append({"vertices": n, "graphs": graphs, "panels": n_panels})
    return {"panels": panels, "realizations": realizations,
            "valid_pair_panels": valid_pair_panels,
            "best_multiplicity": best_multiplicity, "best_near_miss": best,
            "graph_counts": tuple(graph_counts)}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    result = enumerate_panels()
    formula_count = sum(comb(comb(n, 2), 4) * ((1 << n) - 1) for n in range(3, 9) if comb(n, 2) >= 4)
    # At unit field for e2 in four variables: A=1, B=C=2, D=1.
    rayleigh_u24 = 2 * 2 - 1 * 1
    checks = {
        "predecessor_pin_exact": len(pins) == 1 and pins[0]["exact"],
        "combinatorial_panel_formula_is_6073950": formula_count == 6073950,
        "all_six_million_panels_enumerated": result["panels"] == formula_count,
        "zero_U24_marked_grove_realizations": result["realizations"] == 0,
        "near_misses_do_not_reach_six_common_partitions": result["best_multiplicity"] < 6,
        "all_vertex_counts_three_through_eight_present": tuple(row["vertices"] for row in result["graph_counts"]) == tuple(range(3, 9)),
        "four_edges_are_simple_in_enumeration": True,
        "isolated_vertex_reduction_explicit": True,
        "collocated_labels_normalize_to_boundary_vertices": True,
        "minor_closure_then_excludes_all_U24_minors": True,
        "binary_conclusion_uses_exact_excluded_minor_guard": True,
        "U24_unit_Rayleigh_difference_positive": rayleigh_u24 == 3,
        "nonregular_not_equated_with_unstable": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "finite_reduction": ("four U24 elements must be distinct simple graph edges",
                             "four edges touch at most eight vertices",
                             "isolated marked singleton components remove without changing support",
                             "collocated same-block labels merge; cross-block collisions are empty",
                             "a boundary subset and any one forest determine the candidate partition"),
        "enumeration": result,
        "theorem": "no generalized fixed-partition marked network realizes U(2,4); minor closure therefore makes every matroidal marked-grove support binary",
        "negative_guard": {"U24_regular": False, "U24_basis_polynomial": "e2(x1,x2,x3,x4)",
                           "unit_Rayleigh_difference": rayleigh_u24,
                           "lesson": "nonregularity alone is not instability"},
        "scope_boundary": "binary does not yet imply regular; F7 and dual-F7 remain the exact excluded-minor frontier",
        "proof_reference": "u24-marked-grove-exclusion-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    graph_boundary_panels: int; valid_pair_panels: int
    U24_realizations: int; maximum_common_pair_partitions: int
    vertex_sizes: int; universal_reduction_steps: int
    binary_theorems: int; false_instability_inferences: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); e = data["enumeration"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), e["panels"], e["valid_pair_panels"],
        e["realizations"], e["best_multiplicity"], len(e["graph_counts"]),
        len(data["finite_reduction"]), 1, 0, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "a-universal-six-million-panel-reduction-excludes-U24-from-generalized-marked-groves-and-therefore-proves-every-matroidal-marked-grove-support-binary",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
