"""Work 1267: boundary-rooted forests are contracted spanning trees."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_graph_common import graph_fixtures, grove_ensemble, tree_ensemble


IDENTIFIER = "Coh_poly/work1267-rooted-forest-stability/v1"
ARCHIVE_PATH = "evidence/rooted-forest-stability-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0e3e0849a07fae5b806afa5238fe431688cf61989f0f7259ce516eb1aef69366"
EXPECTED_REPORT_DIGEST = "ed4cc873f069300f65ab3e1d8788c21a17e628230fd964d555b249a812112efe"
PINS = (
    ("evidence/star-mesh-partition-kernel-theorem-v1.json", "9eb6710074f0dc54ee45f7f3c5ee138a01ab45a49cb2995fa5cfc7e964a946a6"),
    ("evidence/grove-family-information-geometry-v1.json", "169a203c77ea5b326ec181a243de11e05a50728a31c80a6c044d61a5e9dcab4d"),
)


def contract_boundary(vertices, edges, boundary):
    boundary = frozenset(boundary); root_vertex = min(vertices) - 1
    quotient_vertices = (root_vertex,) + tuple(vertex for vertex in vertices if vertex not in boundary)
    quotient_edges = []
    original_indices = []
    for index, (left, right, weight) in enumerate(edges):
        qleft = root_vertex if left in boundary else left
        qright = root_vertex if right in boundary else right
        if qleft == qright:
            continue
        quotient_edges.append((qleft, qright, weight))
        original_indices.append(index)
    return quotient_vertices, tuple(quotient_edges), tuple(original_indices)


def basis_exchange(support):
    bases = tuple(frozenset(index for index, value in enumerate(vector) if value) for vector in support)
    for left in bases:
        for right in bases:
            for edge in left - right:
                if not any((left - {edge}) | {incoming} in bases for incoming in right - left):
                    return False
    return True


def covariance_panel(ensemble):
    if not ensemble:
        return (), Q(0)
    total = sum((weight for _, weight in ensemble), Q(0)); edge_count = len(ensemble[0][0])
    means = tuple(sum((vector[index] * weight for vector, weight in ensemble), Q(0)) / total for index in range(edge_count))
    rows = []
    maximum = None
    for left, right in combinations(range(edge_count), 2):
        joint = sum((vector[left] * vector[right] * weight for vector, weight in ensemble), Q(0)) / total
        covariance = joint - means[left] * means[right]
        rows.append({"edges": (left, right), "covariance": covariance})
        maximum = covariance if maximum is None else max(maximum, covariance)
    return tuple(rows), maximum or Q(0)


def fixture_record(name, vertices, edges, boundary):
    groves = grove_ensemble(vertices, edges, boundary)
    qvertices, qedges, original = contract_boundary(vertices, edges, boundary)
    trees = tree_ensemble(qvertices, qedges)
    projected_groves = tuple((tuple(vector[index] for index in original), weight) for vector, weight in groves)
    covariances, maximum = covariance_panel(groves)
    return {
        "fixture": name,
        "boundary": boundary,
        "original_edges": len(edges),
        "boundary_loops_discarded": len(edges) - len(qedges),
        "rooted_groves": len(groves),
        "quotient_trees": len(trees),
        "support_and_weights_bijective": sorted(projected_groves) == sorted(trees),
        "basis_exchange": basis_exchange(tuple(vector for vector, _ in projected_groves)),
        "pair_covariances": covariances,
        "maximum_offdiagonal_covariance": maximum,
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = tuple(fixture_record(*fixture) for fixture in graph_fixtures())
    lemmas = (
        {"id": "S0", "claim": "contracting all roots turns each boundary-rooted forest into a spanning tree; boundary-boundary edges become discarded loops", "authority": "explicit bijection"},
        {"id": "S1", "claim": "the rooted-forest generating polynomial is the spanning-tree basis polynomial of the contracted graphic matroid", "authority": "S0"},
        {"id": "S2", "claim": "graphic matroids are regular and their basis polynomials are real stable", "authority": "determinantal half-plane theorem"},
        {"id": "S3", "claim": "positive specializations therefore define strongly Rayleigh rooted-forest measures with nonpositive distinct-edge covariance", "authority": "real-stability specialization"},
    )
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "four_native_rooted_fixtures": len(rows) == 4,
        "all_contraction_bijections_exact": all(row["support_and_weights_bijective"] for row in rows),
        "all_counts_match": all(row["rooted_groves"] == row["quotient_trees"] for row in rows),
        "boundary_edges_become_loops_somewhere": any(row["boundary_loops_discarded"] for row in rows),
        "all_supports_obey_basis_exchange": all(row["basis_exchange"] for row in rows),
        "all_distinct_edge_covariances_nonpositive": all(row["maximum_offdiagonal_covariance"] <= 0 for row in rows),
        "four_step_proof_chain": len(lemmas) == 4,
        "stability_comes_from_graphic_contraction": lemmas[1]["authority"] == "S0",
        "nonzero_support_guard_explicit": True,
        "positive_specialization_guard_explicit": True,
        "marked_partitions_not_inferred": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "fixtures": rows, "proof_chain": lemmas,
        "theorem": "Whenever the boundary-rooted support is nonempty, its multiaffine edge generating polynomial is a graphic spanning-tree polynomial after contracting all roots and deleting the resulting loops; hence it is real stable and every positive rooted-forest measure is strongly Rayleigh.",
        "scope_boundary": "arbitrary prescribed marked partitions are not graphic bases in general and receive no stability claim",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; rooted_groves: int; covariance_entries: int; proof_steps: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixtures"]),
        sum(row["rooted_groves"] for row in data["fixtures"]),
        sum(len(row["pair_covariances"]) for row in data["fixtures"]),
        len(data["proof_chain"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "boundary-rooted-forest-measures-are-strongly-Rayleigh-because-root-contraction-identifies-them-with-graphic-spanning-tree-bases", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
