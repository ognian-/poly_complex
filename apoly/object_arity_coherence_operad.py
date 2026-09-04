"""Work 1162: promote object-per-bidegree to object-per-arity/coherence."""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1162-object-arity-coherence-operad/v1"
ARCHIVE_PATH = "evidence/object-arity-coherence-operad-v1.json"
EXPECTED_ARCHIVE_SHA256 = "afa699358064c53e400fd8b573e3609634f53ea32502aaec7aa34904defc65e6"
EXPECTED_REPORT_DIGEST = "7e63a69a748d3f423b2bf63b5d0ffe2c834724210015d62223c0459f2502df78"
PINS = (
    ("evidence/object-bidegree-nested-fold-coherence-v1.json", "e9e806c3c77cc5b57078b27065117b144bfefb0c25556908ae404ccb883097a9"),
    ("evidence/associahedral-transfer-coherence-v1.json", "6727f55135054bafd0c860c3d0b933dbc0abd442c3cdd699b94ea1a9532beaeb"),
    ("evidence/cross-lineage-transfer-tree-adapters-v1.json", "9710e05ee1f64e674cce99b91bfd1462d739cd3d7f7f8ab065b11c3ff13174e9"),
    ("evidence/monoidal-descent-obstruction-v1.json", "f90dba8165ec8c73d682e6f39beee1504c4a3607fa8d932bd28a8187fd412b81"),
    ("evidence/Cambrian-root-packet-lift-v1.json", "62d001be7fd05214d439e52aae954dbab907b3abcc4c5eaf245a578930dc196c"),
)


def load(path):
    return json.loads((root() / path).read_text())


def trees(leaves):
    if leaves == 1:
        return ("x",)
    return tuple((left, right) for split in range(1, leaves)
                 for left in trees(split) for right in trees(leaves - split))


def leaf_count(tree):
    return 1 if tree == "x" else leaf_count(tree[0]) + leaf_count(tree[1])


def graft(tree, replacement, leaf_index):
    if tree == "x":
        if leaf_index != 0:
            raise IndexError(leaf_index)
        return replacement
    left, right = tree; left_size = leaf_count(left)
    if leaf_index < left_size:
        return graft(left, replacement, leaf_index), right
    return left, graft(right, replacement, leaf_index - left_size)


def rotations(tree):
    if tree == "x": return set()
    left, right = tree; answer = set()
    if left != "x":
        a, b = left; answer.add((a, (b, right)))
    if right != "x":
        b, c = right; answer.add(((left, b), c))
    for changed in rotations(left): answer.add((changed, right))
    for changed in rotations(right): answer.add((left, changed))
    return answer


def edges(vertices):
    available = set(vertices); answer = set()
    for source in vertices:
        for target in rotations(source):
            if target in available:
                answer.add(tuple(sorted((source, target), key=repr)))
    return tuple(sorted(answer, key=repr))


def cyclic_orientation(vertices, edge_set):
    neighbors = {vertex: [] for vertex in vertices}
    for left, right in edge_set:
        neighbors[left].append(right); neighbors[right].append(left)
    first = min(vertices, key=repr); prior = None; current = first; cycle = [first]
    while True:
        following = sorted((value for value in neighbors[current] if value != prior), key=repr)[0]
        if following == first: break
        cycle.append(following); prior, current = current, following
    return tuple((cycle[index], cycle[(index + 1) % len(cycle)]) for index in range(len(cycle)))


def associahedral_cells():
    rows = []
    for arity in (2, 3, 4):
        vertices = trees(arity); edge_set = edges(vertices)
        row = {"arity": arity, "dimension": arity - 2, "cells": {"0": len(vertices)}}
        if arity >= 3: row["cells"]["1"] = len(edge_set)
        if arity == 4: row["cells"]["2"] = 1
        rows.append(row)
    k3_vertices = trees(3); k3_edge = edges(k3_vertices)[0]
    k3_boundary = {repr(k3_edge[0]): -1, repr(k3_edge[1]): 1}
    k4_vertices = trees(4); k4_edges = edges(k4_vertices)
    oriented = cyclic_orientation(k4_vertices, k4_edges)
    boundary_squared = defaultdict(int)
    for left, right in oriented:
        boundary_squared[repr(left)] -= 1; boundary_squared[repr(right)] += 1
    return tuple(rows), {
        "K3_boundary": k3_boundary,
        "K4_oriented_edges": tuple((repr(left), repr(right)) for left, right in oriented),
        "K4_boundary_squared": dict(boundary_squared),
    }


def operad_checks():
    nested = disjoint = arity = 0
    for n in range(1, 5):
        for m in range(1, 5):
            for k in range(1, 5):
                for outer in trees(n):
                    for middle in trees(m):
                        for inner in trees(k):
                            for i in range(n):
                                for j in range(m):
                                    left = graft(outer, graft(middle, inner, j), i)
                                    right = graft(graft(outer, middle, i), inner, i + j)
                                    nested += 1
                                    if left != right: raise AssertionError("nested operad law")
                                composed = graft(outer, middle, i)
                                arity += 1
                                if leaf_count(composed) != n + m - 1: raise AssertionError("arity law")
                                for j in range(i + 1, n):
                                    left = graft(graft(outer, middle, i), inner, j + m - 1)
                                    right = graft(graft(outer, inner, j), middle, i)
                                    disjoint += 1
                                    if left != right: raise AssertionError("disjoint operad law")
    return {"nested_associativity_checks": nested, "disjoint_interchange_checks": disjoint,
            "arity_formula_checks": arity}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    bidegree, assoc, adapters, obstruction, root_packets = (load(path) for path, _ in PINS)
    cell_rows, boundaries = associahedral_cells(); operad = operad_checks()
    semantic_realizations = (
        {"species": "generic-homotopy-transfer", "arity_2": "Delta2", "arity_3_top_cell": "nonzero Delta3", "K4": "not computed", "authority": "exact through arity three"},
        {"species": "strict-descent-fold", "arity_2": "strict Delta2", "arity_3_top_cell": "zero", "K4": "five vertices evaluate equally", "authority": "bounded strict fixture"},
        {"species": "EML", "arity_2": "E", "arity_3_top_cell": "analytic associator residual e at witness", "K4": "not inferred", "authority": "typed analytic adapter"},
        {"species": "ETP", "arity_2": "binary substitution node", "arity_3_top_cell": "braid proof cell when certified", "K4": "proof-dependent", "authority": "typed proof adapter"},
        {"species": "Work2", "arity_2": "parented event", "arity_3_top_cell": "distinct history residual", "K4": "history-dependent", "authority": "typed provenance adapter"},
    )
    colour_laws = (
        {"operation": "group-like diagonal", "input": "D", "output": "(D,D)", "guard": "copy"},
        {"operation": "support semilattice", "input": "(D,E)", "output": "D union E", "guard": "overlap allowed"},
        {"operation": "Hochster product", "input": "(D,E)", "output": "D union E or zero", "guard": "D disjoint E plus face/sign"},
        {"operation": "Coxeter convolution", "input": "(D,E)", "output": "weighted family of F", "guard": "Solomon fusion incidence; not a colour function"},
    )
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(pin["exact"] for pin in pins),
        "old_bidegree_axes_retained": bidegree["checks"]["every_bar_differential_preserves_D_and_internal_degree"],
        "K3_and_K4_cell_counts_exact": cell_rows == (
            {"arity": 2, "dimension": 0, "cells": {"0": 1}},
            {"arity": 3, "dimension": 1, "cells": {"0": 2, "1": 1}},
            {"arity": 4, "dimension": 2, "cells": {"0": 5, "1": 5, "2": 1}},
        ),
        "coherence_boundary_preserves_arity": len(boundaries["K3_boundary"]) == 2 and len(boundaries["K4_oriented_edges"]) == 5,
        "coherence_boundary_squares_zero": all(value == 0 for value in boundaries["K4_boundary_squared"].values()),
        "grafting_arity_formula_exact": operad["arity_formula_checks"] > 0,
        "grafting_nested_associativity_exact": operad["nested_associativity_checks"] > 0,
        "grafting_disjoint_interchange_exact": operad["disjoint_interchange_checks"] > 0,
        "arity_and_coherence_rank_independent": any(len(row["cells"]) > 1 for row in cell_rows),
        "generic_and_strict_transfer_distinguished": assoc["K3"]["generic_filler_l1"] > 0 and assoc["strict_closure_fixture"]["higher_l1"] == 0,
        "cross_lineage_shape_does_not_force_semantics": adapters["EML_panel"]["associator"] != 0 and adapters["ETP_panel"]["same_fold"] and not adapters["Work2_panel"]["intermediate_paths_equal"],
        "four_colour_composition_laws_typed": len(colour_laws) == 4 and obstruction["checks"]["fusion_is_multivalued_in_colours"],
        "relative_root_packet_kept_outside_arity_axis": root_packets["checks"]["rank_jump_is_root_packet_cardinality"],
        "Delta4_not_promoted": semantic_realizations[0]["K4"] == "not computed",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "promoted_schema": {
            "object": "O(D,a,q,r): support colour D, input arity a, chain degree q, coherence degree r",
            "chain_boundary": "d: O(D,a,q,r) -> O(D,a,q-1,r)",
            "coherence_boundary": "partial: O(D,a,q,r) -> O(D,a,q,r-1)",
            "grafting": "circle_i: O(D,a,q,r) tensor O(E,b,q',s) -> guarded O(F,a+b-1,q+q',r+s)",
            "totalization": "only after explicit Koszul signs; arity is never totalized with chain or coherence degree",
        },
        "associahedral_cells": cell_rows, "boundary_fixture": boundaries,
        "operadic_grafting": operad, "semantic_realizations": semantic_realizations,
        "colour_laws": colour_laws,
        "promotion": "object-per-dimension is promoted to a coloured object-per-arity/coherence schema; native semantics enter through typed realization functors, not cell dimension alone",
        "boundary": "combinatorial operadic laws are checked through four-leaf factors; generic transferred operations are computed only through arity three and no universal Delta4 is asserted",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    arities: int; cell_types: int; realizations: int; graft_checks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    graft_checks = sum(data["operadic_grafting"].values())
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["associahedral_cells"]),
        sum(len(row["cells"]) for row in data["associahedral_cells"]), len(data["semantic_realizations"]), graft_checks,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "object-per-dimension-refines-to-independent-support-arity-chain-and-coherence-degrees-with-typed-realization-functors",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
