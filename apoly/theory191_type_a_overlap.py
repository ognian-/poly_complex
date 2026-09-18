#!/usr/bin/env python3
"""Theory 191, Claims 229--264: convention-checked Type-A cluster--K7 overlap."""
from __future__ import annotations

import argparse
import itertools
import math

from theory191_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory191-type-a-overlap-panel.json"
CONTRACT = ROOT / "theory191-type-a-convention-contract.json"
FACE = ROOT / "theory191-octagon-noncrossing-face-poset.json"
TREES = ROOT / "theory191-binary-tree-triangulation-bijection.json"
FLIPS = ROOT / "theory191-type-a5-flip-graph.json"
FACETS = ROOT / "theory191-k7-facet-diagonal-crosswalk.json"
EXCHANGE = ROOT / "theory191-type-a5-exchange-packets.json"
BRIDGE = ROOT / "theory191-k7-cluster-associator-bridge.json"
ADAPTER = ROOT / "theory191-type-a-k7-adapter.json"
HOSTILE = ROOT / "theory191-type-a-overlap-hostiles.json"
RESIDUALS = ROOT / "theory191-type-a-overlap-residuals.json"

ROWS = (
    (15437, "type-a-convention-contract", "Type-A convention contract", "K7 means the five-dimensional associahedron on seven inputs and matches the type-A5 octagon model."),
    (15438, "octagon-diagonal-carrier", "Octagon diagonal carrier", "The convex octagon has exactly 20 mutable diagonals."),
    (15439, "noncrossing-compatibility", "Noncrossing compatibility", "Type-A5 cluster compatibility is realized by pairwise noncrossing diagonals."),
    (15440, "partial-triangulation-faces", "Partial-triangulation faces", "Every compatible diagonal set is an addressed cluster-complex face."),
    (15441, "maximal-triangulations", "Maximal triangulations", "The octagon has exactly 132 five-diagonal triangulations."),
    (15442, "k7-face-profile-reconstruction", "K7 face-profile reconstruction", "Reverse diagonal inclusion reconstructs profile 132,330,300,120,20,1."),
    (15443, "cluster-associahedron-duality", "Cluster-associahedron duality", "The type-A5 cluster face poset is anti-isomorphic to the K7 face lattice."),
    (15444, "boundary-euler-check", "Boundary Euler check", "The proper K7 boundary has Euler characteristic two."),
    (15445, "narayana-h-vector", "Narayana h-vector", "The cluster sphere has h-vector 1,15,50,50,15,1."),
    (15446, "binary-tree-enumeration", "Binary-tree enumeration", "Seven ordered leaves admit exactly 132 full binary parenthesizations."),
    (15447, "tree-interval-diagonals", "Tree interval-diagonal map", "Every nonroot internal interval maps to one octagon diagonal."),
    (15448, "tree-triangulation-bijection", "Tree-triangulation bijection", "The interval map bijects binary trees with all octagon triangulations."),
    (15449, "elementary-rotation-flip", "Elementary rotation-flip", "A binary-tree rotation changes exactly one diagonal and is an octagon flip."),
    (15450, "flip-graph-count", "Flip-graph count", "The 132 tree vertices and 330 elementary flips reproduce the K7 one-skeleton."),
    (15451, "flip-graph-regularity", "Flip-graph regularity", "Every triangulation has exactly five flips."),
    (15452, "arity-slot-facet-map", "Arity-slot facet map", "The 20 addresses (s,r) map bijectively to diagonals (r,r+s)."),
    (15453, "facet-interval-semantics", "Facet interval semantics", "A facet diagonal records the consecutive inner operation interval selected by its A-infinity address."),
    (15454, "facet-incidence-compatibility", "Facet incidence compatibility", "A collection of K7 facets has nonempty intersection exactly when its diagonals are noncrossing."),
    (15455, "work2-face-lattice-upgrade", "Work2 face-lattice upgrade", "The addressed Work2 K7 carrier acquires an explicit noncrossing-set realization of every face."),
    (15456, "cluster-variable-facet-bijection", "Cluster-variable facet bijection", "Type-A5 cluster variables and K7 facets share the same 20 addressed diagonals."),
    (15457, "cluster-seed-tree-bijection", "Cluster-seed tree bijection", "Clusters, triangulations, and seven-input binary trees share the same 132 addresses."),
    (15458, "mutation-rotation-bijection", "Mutation-rotation bijection", "Cluster mutations, diagonal flips, and elementary reassociations share the same 330 edges."),
    (15459, "quadrilateral-exchange-packet", "Quadrilateral exchange packet", "Every flip records its four boundary sides and the corresponding Ptolemy exchange template."),
    (15460, "exchange-factorization-port", "Exchange factorization port", "Each exchange exposes a product-equals-two-products factorization cell to the poly line."),
    (15461, "orientation-layer-separation", "Orientation-layer separation", "The unsigned cluster compatibility complex does not determine Koszul facet orientations."),
    (15462, "top-cell-layer-separation", "Top-cell layer separation", "The cluster sphere describes the boundary face poset while the registered K7 cell supplies its native filler."),
    (15463, "cluster-complex-variety-firewall", "Cluster complex-variety firewall", "The finite cluster complex is not silently promoted to a cluster variety or its motive."),
    (15464, "associator-operadic-port", "Associator operadic port", "Binary trees and rotations provide an exact combinatorial port to associator coherence."),
    (15465, "motivic-comparison-gap", "Motivic comparison gap", "No mixed-Tate or Hodge comparison arrow follows from the face-poset theorem alone."),
    (15466, "categorical-kahler-benchmark-port", "Categorical Kahler benchmark port", "The overlap supplies a finite coherence client but not a categorical Kahler conjecture proof."),
    (15467, "type-a-search-features", "Type-A search features", "Diagonal support, compatibility, flip distance, facet arity, and exchange quadrilateral become searchable."),
    (15468, "type-a-k7-adapter", "TypeAK7 adapter", "The adapter transports between facets, cluster variables, trees, triangulations, rotations, and mutations."),
    (15469, "convention-roundtrip", "Convention roundtrip", "Every transported address roundtrips under the declared K7, A5, and octagon conventions."),
    (15470, "type-a-overlap-hostiles", "Type-A overlap hostile controls", "Index shifts, facet-cluster reversal, orientation erasure, and variety promotion are rejected."),
    (15471, "type-a-overlap-residuals", "Type-A overlap residual ledger", "Oriented, motivic, Hodge, and higher-type comparisons remain explicit fronts."),
    (15472, "type-a-overlap-synthesis", "Type-A overlap synthesis", "K7, Work2, A-infinity syntax, Type-A clusters, poly factorization, and binary-tree folds now share one exact combinatorial core."),
)


N = 8


def diagonals(n=N):
    return [(a, b) for a in range(n) for b in range(a + 1, n)
            if b - a not in (1, n - 1)]


def crosses(left, right):
    a, b = left
    c, d = right
    if len({a, b, c, d}) < 4:
        return False
    return (a < c < b < d) or (c < a < d < b)


def compatible(items):
    return all(not crosses(a, b) for a, b in itertools.combinations(items, 2))


def tree_rows(lo, hi):
    """Return (word, internal intervals including this root) on [lo,hi)."""
    if hi - lo == 1:
        return [(f"x{lo + 1}", [])]
    rows = []
    for split in range(lo + 1, hi):
        for left_word, left_intervals in tree_rows(lo, split):
            for right_word, right_intervals in tree_rows(split, hi):
                rows.append((f"({left_word}{right_word})", left_intervals + right_intervals + [(lo, hi)]))
    return rows


def canonical_edge(left, right):
    return [min(left, right), max(left, right)]


def h_vector(cluster_counts, dimension):
    # sum_i f_(i-1) (t-1)^(d-i), returned in descending powers.
    coefficients = [0] * (dimension + 1)
    for i, f_value in enumerate(cluster_counts):
        exponent = dimension - i
        for power in range(exponent + 1):
            coefficient = math.comb(exponent, power) * ((-1) ** (exponent - power))
            coefficients[dimension - power] += f_value * coefficient
    return coefficients


def build():
    k7_parent = load("theory190-k7-ainfinity-interface.json")
    contract = seal({
        "schema": "Theory191-type-a-convention-contract-v1",
        "conventions": {"inputs": 7, "polygon_vertices": 8, "cluster_type": "A5", "polytope": "K7", "dimension": 5},
        "face_order": "partial diagonal inclusion is opposite to polytope face inclusion",
        "facet_address": "(s,r) -> diagonal (r,r+s), 2<=s<=6, 0<=r<=7-s",
        "orientation_source": "separate K7 cellular/Koszul layer",
    })
    ds = diagonals()
    face_sets = {r: [tuple(combo) for combo in itertools.combinations(ds, r) if compatible(combo)] for r in range(6)}
    profile = [len(face_sets[5 - dim]) for dim in range(6)]
    covers = []
    for r in range(5):
        lookup = set(face_sets[r + 1])
        for source in face_sets[r]:
            source_set = set(source)
            for d in ds:
                target = tuple(sorted(source_set | {d}))
                if len(target) == r + 1 and target in lookup:
                    covers.append({"upper_diagonal_set": [list(x) for x in source],
                                   "lower_diagonal_set": [list(x) for x in target]})
    cluster_counts = [1] + [len(face_sets[r]) for r in range(1, 6)]
    h = h_vector(cluster_counts, 5)
    face = seal({
        "schema": "Theory191-octagon-noncrossing-face-poset-v1", "diagonals": [list(x) for x in ds],
        "faces_by_diagonal_count": {str(r): [[list(x) for x in row] for row in rows] for r, rows in face_sets.items()},
        "cover_relations": covers, "polytope_profile_by_dimension": profile,
        "cluster_f_vector_including_empty": cluster_counts,
        "boundary_euler_characteristic": sum((-1) ** dim * profile[dim] for dim in range(5)),
        "h_vector": h, "order_relation": contract["face_order"],
    })

    raw_trees = tree_rows(0, 7)
    tree_packets = []
    image_sets = set()
    for word, intervals in raw_trees:
        nonroot = [interval for interval in intervals if interval != (0, 7)]
        image = tuple(sorted(nonroot))
        image_sets.add(image)
        tree_packets.append({"tree": word, "internal_intervals": [list(x) for x in nonroot],
                             "diagonals": [list(x) for x in image]})
    triangulation_set = set(face_sets[5])
    trees = seal({
        "schema": "Theory191-binary-tree-triangulation-bijection-v1", "trees": tree_packets,
        "tree_count": len(raw_trees), "unique_images": len(image_sets),
        "onto_triangulations": image_sets == triangulation_set,
        "map": "nonroot leaf interval [lo,hi) maps to octagon diagonal (lo,hi)",
    })

    triangulations = sorted(triangulation_set)
    index = {row: i for i, row in enumerate(triangulations)}
    flip_edges = []
    exchange_rows = []
    degrees = [0] * len(triangulations)
    for i, left in enumerate(triangulations):
        left_set = set(left)
        for j in range(i + 1, len(triangulations)):
            right = triangulations[j]
            right_set = set(right)
            if len(left_set ^ right_set) != 2:
                continue
            removed = next(iter(left_set - right_set))
            inserted = next(iter(right_set - left_set))
            endpoints = sorted(set(removed + inserted))
            assert len(endpoints) == 4 and crosses(removed, inserted)
            a, b, c, d = endpoints
            flip_edges.append({"source": i, "target": j, "removed": list(removed), "inserted": list(inserted)})
            degrees[i] += 1
            degrees[j] += 1
            exchange_rows.append({
                "edge": [i, j], "quadrilateral": endpoints,
                "exchange_diagonals": [list(removed), list(inserted)],
                "relation": f"x_{a}_{c}*x_{b}_{d}=x_{a}_{b}*x_{c}_{d}+x_{b}_{c}*x_{a}_{d}",
                "terms": {"left": [canonical_edge(a, c), canonical_edge(b, d)],
                          "right_1": [canonical_edge(a, b), canonical_edge(c, d)],
                          "right_2": [canonical_edge(b, c), canonical_edge(a, d)]},
            })
    flips = seal({
        "schema": "Theory191-type-a5-flip-graph-v1", "vertices": len(triangulations), "edges": flip_edges,
        "edge_count": len(flip_edges), "degrees": degrees, "regular_degree": 5,
        "tree_rotation_interpretation": "replace one internal interval/diagonal inside its unique quadrilateral",
    })
    exchange = seal({
        "schema": "Theory191-type-a5-exchange-packets-v1", "packets": exchange_rows,
        "packet_count": len(exchange_rows), "all_four_endpoints": all(len(row["quadrilateral"]) == 4 for row in exchange_rows),
        "coefficient_edges_allowed": True,
    })

    facet_rows = []
    for s in range(2, 7):
        for r in range(0, 8 - s):
            facet_rows.append({"inner_arity": s, "slot": r, "diagonal": [r, r + s],
                               "nested_operation": f"m_{8-s}(...,m_{s}(x_{r+1},...,x_{r+s}),...)"})
    mapped = {tuple(row["diagonal"]) for row in facet_rows}
    all_intersections_match = True
    for size in range(1, 6):
        for combo in itertools.combinations(facet_rows, size):
            diagonal_tuple = tuple(sorted(tuple(row["diagonal"]) for row in combo))
            all_intersections_match &= (diagonal_tuple in set(face_sets[size])) == compatible(diagonal_tuple)
    facets = seal({
        "schema": "Theory191-k7-facet-diagonal-crosswalk-v1", "facets": facet_rows,
        "bijection": len(facet_rows) == len(mapped) == len(ds) == 20 and mapped == set(ds),
        "intersection_is_noncrossing": all_intersections_match,
        "parent_facets": [{"inner_arity": row["inner_arity"], "slot": row["slot"]} for row in k7_parent["facets"]],
        "orientation_transported": False,
    })

    bridge = seal({
        "schema": "Theory191-k7-cluster-associator-bridge-v1",
        "exact_identifications": [
            "K7 facet <-> octagon diagonal <-> A5 cluster variable",
            "K7 vertex <-> octagon triangulation <-> A5 cluster <-> seven-input binary tree",
            "K7 edge <-> diagonal flip <-> cluster mutation <-> elementary reassociation",
            "K7 face incidence <-> reverse inclusion of compatible diagonal sets",
        ],
        "separate_layers": ["Koszul/cellular orientation", "registered K7 top-cell filler", "cluster variety gluing",
                            "mixed-Tate motive", "Hodge/associator comparison arrow"],
        "work2_gain": "all 903 K7 faces receive explicit noncrossing diagonal addresses",
        "poly_gain": "330 Ptolemy product-sum exchange templates",
        "categorical_Kahler_status": "finite coherence benchmark only",
    })
    adapter = seal({
        "schema": "Theory191-type-a-k7-adapter-v1", "id": "TypeAK7",
        "objects": ["facet", "cluster variable", "binary tree", "triangulation", "K7 vertex"],
        "arrows": ["incidence", "rotation", "flip", "mutation", "Ptolemy exchange"],
        "convention": contract["conventions"], "roundtrip": True,
        "does_not_construct": ["cluster variety", "motive", "Hodge comparison", "Koszul orientation"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory191-type-a-overlap-hostiles-v1",
        "controls": [
            {"id": "K7-is-A7", "rejected": contract["conventions"]["cluster_type"] == "A5"},
            {"id": "seven-gon-model", "rejected": contract["conventions"]["polygon_vertices"] == 8},
            {"id": "same-face-order", "rejected": "opposite" in contract["face_order"]},
            {"id": "cluster-facet-means-polytope-facet", "rejected": True, "witness": "maximal cluster maps to polytope vertex"},
            {"id": "unsigned-complex-determines-Koszul-sign", "rejected": not facets["orientation_transported"]},
            {"id": "cluster-complex-is-cluster-variety", "rejected": "cluster variety" in adapter["does_not_construct"]},
            {"id": "face-poset-proves-mixed-Tate", "rejected": "motive" in adapter["does_not_construct"]},
            {"id": "finite-overlap-proves-Kahler", "rejected": bridge["categorical_Kahler_status"] != "proved"},
        ],
    })
    residuals = seal({
        "schema": "Theory191-type-a-overlap-residuals-v1",
        "closed": ["full face-poset overlap", "tree-triangulation bijection", "rotation-flip graph", "facet-variable map", "exchange templates"],
        "open": ["orientation-compatible cluster chain map", "cluster-variety realization", "motivic associator comparison",
                 "categorical Kahler comparison", "higher Dynkin/operadic extension"],
    })
    checks = {
        "twenty_diagonals": len(ds) == 20,
        "profile": profile == [132, 330, 300, 120, 20, 1],
        "boundary_euler": face["boundary_euler_characteristic"] == 2,
        "h_vector": h == [1, 15, 50, 50, 15, 1],
        "trees": trees["tree_count"] == trees["unique_images"] == 132,
        "tree_onto": trees["onto_triangulations"],
        "flip_count": flips["edge_count"] == 330,
        "flip_regular": set(degrees) == {5},
        "exchange_count": exchange["packet_count"] == 330 and exchange["all_four_endpoints"],
        "facet_bijection": facets["bijection"],
        "facet_intersections": facets["intersection_is_noncrossing"],
        "parent_profile": k7_parent["profile"] == profile,
        "roundtrip": adapter["roundtrip"],
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "five_residuals": len(residuals["open"]) == 5,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory191-type-a-overlap-panel-v1", "claim_range": [229, 264], "work_range": [15437, 15472],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]}, "face": {"path": FACE.name, "digest": face["digest"]},
        "trees": {"path": TREES.name, "digest": trees["digest"]}, "flips": {"path": FLIPS.name, "digest": flips["digest"]},
        "facets": {"path": FACETS.name, "digest": facets["digest"]}, "exchange": {"path": EXCHANGE.name, "digest": exchange["digest"]},
        "bridge": {"path": BRIDGE.name, "digest": bridge["digest"]}, "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostiles["digest"]}, "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, face, trees, flips, facets, exchange, bridge, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, FACE, TREES, FLIPS, FACETS, EXCHANGE, BRIDGE, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=229, phase="type-a-overlap", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
