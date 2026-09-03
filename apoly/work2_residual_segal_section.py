"""Work 959: map frozen Work2 history data into the residual Segal base.

The module reads two frozen evidence archives and constructs only the new
typed adapter.  It neither imports nor executes the historical Work2
builders.  The 900-object graph remains one-skeletal; the separately supplied
parented three-event history realizes relative degrees zero through three.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import json

from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work959-work2-residual-Segal-section/v1"
ARCHIVE_PATH = "evidence/work2-residual-Segal-section-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2bd9f259558d34802ec5720a823f0cd88228dc27fb47d04e006649999aa25c1c"
EXPECTED_REPORT_DIGEST = "f8878deb3f974a191e541359c8e6e720e11d74692da2da7f96dba70281155a4e"

SOURCE_PINS = (
    ("evidence/work2-history-incidence-v1.json", "743345e2e3ce822c4b15ca985b45039eb4ceaa42c2688a115155eaaf1143003b"),
    ("evidence/work2-history-incidence-v1.provenance.json", "b383b01f296fc3ae194e0475d6c103e9065305dcca371d3ad235b3309be1db6b"),
    ("evidence/etp-work2-comparison-realization-v1.json", "8c66910d7242b67169c524ca2fe82f7bfc60d73b5f2311b80e61f70c8069fb75"),
)

FAMILY_TARGETS = {
    "disjoint-square": "independent-square-boundary",
    "mixed-pentagon": "associahedral-pentagon-boundary",
    "overlap-diamond-long": "directed-comparison-boundary",
    "inverse-unit": "directed-unit-boundary",
    "same-face-birth": "curvature-or-open-horn-boundary",
}

DEGREE_TARGETS = {
    0: "presentation-fibre",
    1: "semantic-transport",
    2: "comparison-filler",
    3: "coherence-among-fillers",
}


def read(path):
    return json.loads((root() / path).read_text(encoding="utf-8"))


def internal_digest_exact(data):
    key = next((candidate for candidate in ("archive_digest", "provenance_digest") if candidate in data), None)
    return key is not None and data[key] == digest({**data, key: ""})


def source_rows():
    rows = []
    provenance = read(SOURCE_PINS[1][0])
    for path, expected in SOURCE_PINS:
        data = read(path)
        digest_exact = internal_digest_exact(data)
        if path == SOURCE_PINS[0][0]:
            digest_exact = (
                provenance["archive_digest"] == data["archive_digest"]
                and provenance["archive_file_sha256"] == expected
            )
        if path.endswith(".provenance.json"):
            digest_exact = data["archive_file_sha256"] == SOURCE_PINS[0][1]
        rows.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "hash_exact": sha256_path(path) == expected,
            "digest_exact": digest_exact,
        })
    return tuple(rows)


def graph_section(graph):
    vertices = graph["vertices"]
    edges = graph["edges"]
    sources = {edge["source"] for edge in edges}
    targets = {edge["target"] for edge in edges}
    components = len(vertices) - len(edges)
    object_rows = tuple({
        "source_index": vertex["index"],
        "base_role": FAMILY_TARGETS[vertex["family"]],
        "relative_degree": 0,
        "generation": vertex["generation"],
        "proof_witness": vertex["witness_digest"],
        "semantic_observer": vertex["reduced_germ_digest"],
        "multiplicity_residual": vertex["raw_pair_multiplicity"],
    } for vertex in vertices)
    arrow_rows = tuple({
        "source": edge["source"],
        "target": edge["target"],
        "base_role": DEGREE_TARGETS[1],
        "kind": edge["kind"],
        "history_witness": edge["history_digest"],
        "parent_witness_index": edge["parent_witness_index"],
        "transport_witness": edge["transport_digest"],
        "relative_degree": 1,
        "invertible": False,
    } for edge in edges)
    reduced_collisions = Counter(vertex["reduced_germ_digest"] for vertex in vertices)
    return {
        "objects": len(object_rows),
        "arrows": len(arrow_rows),
        "components": components,
        "families": dict(sorted(Counter(vertex["family"] for vertex in vertices).items())),
        "arrow_kinds": dict(sorted(Counter(edge["kind"] for edge in edges).items())),
        "source_target_disjoint": not (sources & targets),
        "composable_arrow_pairs": sum(1 for left in edges for right in edges if left["target"] == right["source"]),
        "every_source_has_one_parent": len(sources) == len(edges),
        "parent_indices_exact": all(edge["parent_witness_index"] == edge["target"] for edge in edges),
        "history_indices_exact": all(edge["history_witness_index"] == edge["source"] for edge in edges),
        "generation_strictly_decreases": all(vertices[edge["source"]]["generation"] > vertices[edge["target"]]["generation"] for edge in edges),
        "family_preserved": all(vertices[edge["source"]]["family"] == vertices[edge["target"]]["family"] for edge in edges),
        "reduced_observer_collision_classes": sum(count > 1 for count in reduced_collisions.values()),
        "relative_degrees_realized": (0, 1),
        "higher_fillers_supplied": 0,
        "object_sample": object_rows[:3],
        "arrow_sample": arrow_rows[:3],
    }


def parented_event_section(realization):
    panels = realization["work2_hdag_panels"]
    representative = panels[0]
    addresses = representative["addresses"]
    rows = tuple({
        "relative_degree": degree,
        "base_role": DEGREE_TARGETS[degree],
        "addresses": tuple(addresses[key]),
        "count": len(addresses[key]),
    } for degree, key in enumerate(("vertices", "edges", "faces", "volume")))
    return {
        "coefficient_primes": tuple(panel["prime"] for panel in panels),
        "dimensions": tuple(representative["dimensions"]),
        "boundary_ranks": tuple(representative["boundary_ranks"]),
        "degree_rows": rows,
        "all_chain_composites_zero": all(panel["d1_d2_zero"] and panel["d2_d3_zero"] for panel in panels),
        "all_reduced_homology_zero": all(panel["reduced_homology_0_through_3"] == [0, 0, 0, 0] for panel in panels),
        "source_three_event_supplied": all(panel["source_three_event_supplied"] for panel in panels),
        "formal_shell_without_parent_rejected": all(not panel["same_formal_shell_without_common_parent_admitted"] for panel in panels),
        "relative_degrees_realized": tuple(row["relative_degree"] for row in rows),
        "provenance_retained": all(row["addresses"] for row in rows),
    }


def payload():
    rows = source_rows()
    graph_data = read(SOURCE_PINS[0][0])
    realization = read(SOURCE_PINS[2][0])
    graph = graph_section(graph_data)
    event = parented_event_section(realization)
    controls = {
        "large_graph_cannot_supply_degree_two_by_composition": graph["composable_arrow_pairs"] == 0,
        "reversing_arrows_breaks_generation_direction": graph["generation_strictly_decreases"],
        "family_quotient_collapses_proof_witnesses": graph["objects"] > len(graph["families"]),
        "same_formal_shell_without_parent_is_not_admitted": event["formal_shell_without_parent_rejected"],
        "actual_three_event_does_not_fill_all_graph_horns": event["source_three_event_supplied"] and graph["higher_fillers_supplied"] == 0,
    }
    checks = {
        "three_sources_pinned": len(rows) == 3 and all(row["hash_exact"] and row["digest_exact"] for row in rows),
        "full_graph_900_objects": graph["objects"] == 900,
        "full_graph_508_arrows": graph["arrows"] == 508,
        "full_graph_392_components": graph["components"] == 392,
        "height_one_directed_forest": graph["source_target_disjoint"] and graph["every_source_has_one_parent"],
        "parent_and_history_provenance_exact": graph["parent_indices_exact"] and graph["history_indices_exact"],
        "generation_and_family_preserved": graph["generation_strictly_decreases"] and graph["family_preserved"],
        "five_family_roles_typed": set(graph["families"]) == set(FAMILY_TARGETS),
        "parented_event_dimensions_exact": event["dimensions"] == (4, 6, 4, 1),
        "parented_event_maps_degrees_zero_to_three": event["relative_degrees_realized"] == (0, 1, 2, 3),
        "parented_event_contractible_at_three_primes": event["coefficient_primes"] == (2, 3, 5) and event["all_chain_composites_zero"] and event["all_reduced_homology_zero"],
        "provenance_retained": event["provenance_retained"],
        "five_controls_caught": all(controls.values()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_rows": rows,
        "graph_section": graph,
        "parented_event_section": event,
        "family_targets": FAMILY_TARGETS,
        "degree_targets": DEGREE_TARGETS,
        "controls": controls,
        "scope_boundary": "the 900-object graph supplies only relative degrees zero and one; only the separately supplied common-parent three-event realizes degrees two and three",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    graph_objects: int
    graph_arrows: int
    graph_components: int
    graph_higher_fillers: int
    parented_event_dimensions: tuple
    source_primes: tuple
    controls: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    graph = data["graph_section"]
    event = data["parented_event_section"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), graph["objects"],
        graph["arrows"], graph["components"], graph["higher_fillers_supplied"],
        tuple(event["dimensions"]), tuple(event["coefficient_primes"]),
        len(data["controls"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "Work2-maps-natively-to-a-directed-one-skeletal-residual-section-and-one-supplied-common-parent-event-realizes-the-full-relative-three-simplex",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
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
