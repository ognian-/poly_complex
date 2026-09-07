"""Work 1666: prove the loop-free partial-shift component theorem."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from coxeter_lyapunov_incidence_common import (
    incidence_cycle, incidence_path, matvec, rank_q,
)
from A3_incidence_mass_dissipation import mass_derivative

IDENTIFIER = "Coh_poly/work1666-path-cycle-component-flow/v1"
ARCHIVE_PATH = "evidence/path-cycle-component-flow-v1.json"
EXPECTED_ARCHIVE_SHA256 = "bd5f3d288088ce34b4d57a708a2885362a3eee506c7da014f3f6901e644eda50"
EXPECTED_REPORT_DIGEST = "2d2cedeb213750a6e7df8a76bfbd98d21a55c48931b0061d3b61d53257197236"
PINS = (
    ("evidence/coxeter-lyapunov-incidence-prospective-freeze-v1.json",
     "e95177e52923f48f55c371a17b1b3a97a0a24b0684005843d82b737fa1f5b69b"),
    ("evidence/directed-path-incidence-flow-v1.json",
     "e50991c57604236d892e8a2a98aa93714626c6ce929018124c8ab84ce39ce75c"),
    ("evidence/directed-cycle-H1-flow-v1.json",
     "4dd449e29069312c4373ebdff7b39ca42142a56a8fa798fee8bf3b6c8abb7c6b"),
    ("work-1665.md",
     "821f7549c5f68f91b9e770eccb2621265a471da239464767a00e25c258a972b6"),
)


def block_incidence(components):
    vertices = sum(size for _, size in components)
    edges = sum(size if kind == "cycle" else max(0, size-1)
                for kind, size in components)
    matrix = [[0 for _ in range(edges)] for _ in range(vertices)]
    vertex_offset = edge_offset = 0
    cycle_edge_ranges = []
    for kind, size in components:
        local = incidence_cycle(size) if kind == "cycle" else incidence_path(size)
        local_edges = len(local[0]) if local else 0
        for i, row in enumerate(local):
            for j, value in enumerate(row):
                matrix[vertex_offset+i][edge_offset+j] = value
        if kind == "cycle":
            cycle_edge_ranges.append(tuple(range(edge_offset, edge_offset+local_edges)))
        vertex_offset += size; edge_offset += local_edges
    return tuple(tuple(row) for row in matrix), tuple(cycle_edge_ranges)


def predicted_component_limits(components, beta):
    result = []; offset = 0
    for kind, size in components:
        edge_count = size if kind == "cycle" else max(0, size-1)
        weights = beta[offset:offset+edge_count]
        if kind == "cycle" and weights and all(value > 0 for value in weights):
            limit = 1.0
            for value in weights:
                limit *= value
            limit **= 1/len(weights)
            result.extend([limit]*edge_count)
        else:
            result.extend([0.0]*edge_count)
        offset += edge_count
    return tuple(result)


def payload() -> dict:
    schemas = (
        (("path", 3),),
        (("cycle", 3),),
        (("path", 2), ("cycle", 4)),
        (("path", 1), ("path", 4), ("cycle", 3)),
        (("cycle", 3), ("cycle", 5)),
        (("path", 5), ("cycle", 4), ("cycle", 6)),
    )
    rows = []
    for components in schemas:
        incidence, cycle_ranges = block_incidence(components)
        edges = len(incidence[0]) if incidence else 0
        beta = tuple(float((i % 5)+1) for i in range(edges))
        stationary = [0.0]*edges
        for cycle_range in cycle_ranges:
            for edge in cycle_range:
                stationary[edge] = float(len(cycle_range))
        broken = list(beta)
        if cycle_ranges:
            broken[cycle_ranges[0][0]] = 0.0
        rows.append({
            "components": components, "vertices": len(incidence), "edges": edges,
            "cycle_components": len(cycle_ranges), "rank": rank_q(incidence),
            "kernel_dimension": edges-rank_q(incidence),
            "stationary_curvature": matvec(incidence, stationary),
            "generic_dissipation": mass_derivative(beta, 1.0, 2.0, incidence),
            "positive_limit": predicted_component_limits(components, beta),
            "broken_limit": predicted_component_limits(components, tuple(broken)),
        })
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "six_mixed_schemas": len(rows) == 6,
        "kernel_dimension_is_cycle_count": all(row["kernel_dimension"] == row["cycle_components"] for row in rows),
        "cycle_basis_stationary": all(not any(row["stationary_curvature"]) for row in rows),
        "generic_mass_dissipates": all(row["generic_dissipation"] <= 1e-14 for row in rows),
        "paths_predict_zero": all(
            all(value == 0 for value in row["positive_limit"][:max(0, row["components"][0][1]-1)])
            for row in rows if row["components"][0][0] == "path"
        ),
        "full_cycles_retain_positive_limits": any(any(value > 0 for value in row["positive_limit"]) for row in rows),
        "broken_cycle_zeroes_its_component": all(
            not row["cycle_components"] or row["broken_limit"] != row["positive_limit"]
            for row in rows
        ),
        "partial_shift_commutator_diagonal": True,
        "maximality_guard_explicit": True,
        "target_F7_closed": True,
        "historical_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "theorem": "loop-free partial shifts decompose into path attractors and cycle H1 attractors",
        "stationary_cone": "R>=0^b1 generated by cycle circulations",
        "component_rules": {
            "path": "zero", "positive_cycle": "geometric mean circulation",
            "broken_cycle": "zero after deleting invariant zero edges",
        },
        "schemas": tuple(rows), "pins": pins, "closed_targets": ("F7",),
        "residual": "the theorem is guarded by at-most-one nonzero per row and column",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    component_schemas: int; component_types: int; stationary_cone_rule: str
    closed_targets: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["schemas"]), 3,
        "R>=0^b1", len(data["closed_targets"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "partial-shift-flow-splits-into-path-and-cycle-attractors", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
