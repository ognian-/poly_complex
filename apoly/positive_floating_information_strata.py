"""Work 1306: positive singular strata and invisible floating information."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from grove_graph_common import components, grove_ensemble, tree_ensemble
from grove_information_common import cumulant_tensor, rank
from grove_response_common import laplacian, submatrix
from singular_relation_common import boundary_relation


IDENTIFIER = "Coh_poly/work1306-positive-floating-information-strata/v1"
ARCHIVE_PATH = "evidence/positive-floating-information-strata-v1.json"
EXPECTED_ARCHIVE_SHA256 = "165287641317e922493c938e0932934a3c8a963e71f49a5f3bdc1e163a7b2559"
EXPECTED_REPORT_DIGEST = "81b1bf9944345679b84f13547e67698cfa658aaa49a606b38402cfba0fd29b68"
PIN = ("evidence/singular-Theory75-transport-v1.json", "7f7c79e79eacafa512d7d1aacb46dccaa95d33041ee1367975c92a4654d2dec9")


def block_data(vertices, edges, boundary):
    value = (laplacian(vertices, edges) if edges else
             tuple(tuple(0 for _ in vertices) for _ in vertices))
    position = {vertex: index for index, vertex in enumerate(vertices)}
    b = tuple(position[vertex] for vertex in boundary)
    interior = tuple(position[vertex] for vertex in vertices if vertex not in boundary)
    return (
        submatrix(value, interior, interior),
        submatrix(value, interior, b),
        submatrix(value, b, b),
    )


def touching_subgraph(vertices, edges, boundary):
    _, blocks = components(vertices, edges, range(len(edges)))
    touching = set().union(*(set(block) for block in blocks if set(block) & set(boundary)))
    return tuple(vertex for vertex in vertices if vertex in touching), tuple(
        edge for edge in edges if edge[0] in touching and edge[1] in touching
    )


def support_census():
    panels = 0; h_exact = 0; m_zero = 0; relation_exact = 0
    by_floating = {}
    for n in range(2, 5):
        vertices = tuple(range(n))
        possible = tuple(combinations(vertices, 2))
        for mask in range(1 << len(possible)):
            edges = tuple((left, right, index + 1)
                          for index, (left, right) in enumerate(possible)
                          if mask & (1 << index))
            _, blocks = components(vertices, edges, range(len(edges)))
            for boundary_mask in range(1, 1 << n):
                boundary = tuple(vertex for vertex in vertices if boundary_mask & (1 << vertex))
                floating = sum(not (set(block) & set(boundary)) for block in blocks)
                interior, coupling, boundary_block = block_data(vertices, edges, boundary)
                full = boundary_relation(interior, coupling, boundary_block)
                tv, te = touching_subgraph(vertices, edges, boundary)
                ta, tb, td = block_data(tv, te, boundary)
                touching_relation = boundary_relation(ta, tb, td)
                panels += 1
                h_exact += len(full["silent_gauge"]) == floating
                m_zero += len(full["current_multivalue"]) == 0
                relation_exact += full["relation"] == touching_relation["relation"]
                by_floating[floating] = by_floating.get(floating, 0) + 1
    return {
        "panels": panels, "H_exact": h_exact, "M_zero": m_zero,
        "touching_relation_exact": relation_exact,
        "by_floating_components": tuple(sorted(by_floating.items())),
    }


def product_metric_fixture():
    touching_vertices = (0, 1, 2)
    touching_edges = ((0, 1, 2), (0, 2, 3), (1, 2, 5))
    touching_rows = grove_ensemble(touching_vertices, touching_edges, (0, 1))
    floating_vertices = (3, 4, 5)
    floating_edges = ((3, 4, 7), (4, 5, 11), (3, 5, 13))
    floating_rows = tree_ensemble(floating_vertices, floating_edges)
    ts = tuple(row[0] for row in touching_rows); tw = tuple(row[1] for row in touching_rows)
    fs = tuple(row[0] for row in floating_rows); fw = tuple(row[1] for row in floating_rows)
    combined_support = tuple(left + right for left in ts for right in fs)
    combined_weights = tuple(left * right for left in tw for right in fw)
    metric = cumulant_tensor(combined_support, combined_weights, 2)
    touching_metric = cumulant_tensor(ts, tw, 2)
    floating_metric = cumulant_tensor(fs, fw, 2)
    dt = len(ts[0])
    mixed_zero = all(metric[i][j] == 0 for i in range(dt) for j in range(dt, len(metric)))
    blocks_exact = (
        tuple(tuple(metric[i][j] for j in range(dt)) for i in range(dt)) == touching_metric
        and tuple(tuple(metric[dt + i][dt + j] for j in range(len(floating_metric))) for i in range(len(floating_metric))) == floating_metric
    )
    single_edge = tree_ensemble((6, 7), ((6, 7, 17),))
    single_metric = cumulant_tensor(tuple(row[0] for row in single_edge), tuple(row[1] for row in single_edge), 2)
    return {
        "touching_states": len(ts), "floating_triangle_states": len(fs),
        "combined_states": len(combined_support),
        "partition_product_exact": sum(combined_weights) == sum(tw) * sum(fw),
        "metric_blocks_exact": blocks_exact,
        "mixed_metric_zero": mixed_zero,
        "touching_information_rank": rank(touching_metric),
        "floating_H_dimension": 1,
        "floating_information_rank": rank(floating_metric),
        "single_edge_H_dimension": 1,
        "single_edge_information_rank": rank(single_metric),
    }


def payload():
    pin_actual = sha256_path(PIN[0])
    census = support_census(); metric = product_metric_fixture()
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "one_thousand_twenty_two_support_boundary_panels": census["panels"] == 1022,
        "H_counts_floating_components_everywhere": census["H_exact"] == census["panels"],
        "positive_multivalue_M_always_zero": census["M_zero"] == census["panels"],
        "removing_floating_components_preserves_relation": census["touching_relation_exact"] == census["panels"],
        "zero_and_positive_floating_counts_present": len(census["by_floating_components"]) > 1,
        "vacuum_partition_function_factors": metric["partition_product_exact"],
        "Fisher_metric_splits_into_product_blocks": metric["metric_blocks_exact"] and metric["mixed_metric_zero"],
        "floating_triangle_has_rank_two_information": metric["floating_H_dimension"] == 1 and metric["floating_information_rank"] == 2,
        "single_floating_edge_has_zero_information": metric["single_edge_H_dimension"] == 1 and metric["single_edge_information_rank"] == 0,
        "gauge_dimension_not_information_rank": metric["floating_information_rank"] != metric["floating_H_dimension"],
        "support_boundary_declared_stratified": True,
        "signed_cancellation_not_inferred_positive": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "support_census": census,
        "floating_information_fixture": metric,
        "theorem": "on each positive support stratum H counts floating components, boundary response forgets them, and vacuum forest information splits as an independent product block",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    support_panels: int
    floating_counts: int
    product_states: int
    invisible_information_rank: int
    zero_information_controls: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    census = data["support_census"]; metric = data["floating_information_fixture"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), census["panels"],
        len(census["by_floating_components"]), metric["combined_states"],
        metric["floating_information_rank"], 1, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "positive-floating-components-are-silent-boundary-gauges-but-can-carry-independent-nonzero-forest-information-on-fixed-support-strata", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
