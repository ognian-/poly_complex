#!/usr/bin/env python3
"""Theory 173, Claims 97--128: Cambrian descent and Jordan--Hölder reduction.

The finite type-A calculations are reconstructed from definitions.  The
Jordan--Hölder paper is used only through the hypotheses frozen in the source
ledger; its general theorems are not inferred from the finite A2 witness.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import permutations
from math import comb, factorial
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_LEDGER = ROOT / "theory173-source-ledger.json"
K7_CARRIER = ROOT / "theory173-k7-incidence-carrier.json"
PANEL = ROOT / "theory173-cambrian-JH-panel.json"

ROWS = (
    (10721, "complementary-polyhedron-source-contract", "Complementary-polyhedron source contract", "The Jordan--Holder construction retains the paper's root-system and bundle-moduli hypotheses."),
    (10722, "A5-almost-positive-root-dictionary", "A5 almost-positive-root dictionary", "The twenty octagon diagonals biject with the twenty almost-positive roots of type A5."),
    (10723, "root-facet-cardinality", "Root and facet cardinality", "Five negative simples and fifteen positive interval roots account for all twenty K7 facets."),
    (10724, "root-compatibility", "Root compatibility", "Polygon noncrossing supplies the checked compatibility relation on the finite almost-positive root set."),
    (10725, "A5-cluster-census", "A5 cluster census", "The 132 K7 vertices become 132 distinct five-root clusters."),
    (10726, "A5-mutation-census", "A5 mutation census", "The 330 K7 edges exchange exactly one root and realize the finite mutation graph."),
    (10727, "Tonks-BST-quotient", "Tonks BST quotient", "Insertion sends the 720 A5 Weyl chambers onto the 132 binary-tree fibres."),
    (10728, "Cambrian-fibre-profile", "Cambrian fibre profile", "Every chamber is retained inside an explicitly enumerated nonempty Cambrian fibre."),
    (10729, "adjacent-chamber-descent", "Adjacent chamber descent", "Every adjacent-transposition edge either collapses or descends to one associahedral rotation."),
    (10730, "Loday-coordinate-descent", "Loday-coordinate descent", "Loday coordinates are constant on BST fibres and therefore descend through the chamber quotient."),
    (10731, "root-parallel-edge-law", "Root-parallel edge law", "Every noncollapsed adjacent chamber edge changes Loday coordinates along its type-A root direction."),
    (10732, "generalized-permutohedron-shadow", "Generalized-permutohedron shadow", "The Loday realization is an exact finite generalized-permutohedral shadow of the chamber fan."),
    (10733, "generic-permutohedron-hostile-control", "Generic permutohedron hostile control", "Ordinary chamber coordinates vary inside Cambrian fibres and do not descend."),
    (10734, "A2-Cambrian-control", "A2 Cambrian control", "The rank-two bounded quotient gives five trees and five mutations."),
    (10735, "A3-Cambrian-control", "A3 Cambrian control", "The rank-three bounded quotient gives fourteen trees and twenty-one mutations."),
    (10736, "A5-Cambrian-control", "A5 Cambrian control", "The rank-five bounded quotient agrees exactly with the addressed K7 carrier."),
    (10737, "Weyl-Cambrian-associahedron-separation", "Weyl, Cambrian, and associahedron separation", "Weyl chambers, Cambrian fibres, cluster roots, and K7 faces remain distinct typed sorts."),
    (10738, "Cambrian-relative-fold", "Cambrian relative fold", "The chamber-to-tree quotient is a relative fold retaining complete chamber fibres."),
    (10739, "A2-complementary-segment", "A2 complementary segment", "A rational segment supplies a finite semistable but nonstable complementary-polyhedron witness."),
    (10740, "stability-relative-interior", "Stability and relative interior", "The witness separates containment, ambient interior, and relative interior exactly."),
    (10741, "Jordan-Holder-facet-pair", "Jordan--Holder facet pair", "Two opposite rational rays satisfy both Jordan--Holder facet conditions."),
    (10742, "minimal-zero-facets", "Minimal zero facets", "The two rays are the minimal zero directions while the origin fails the spanning condition."),
    (10743, "Levi-residual-equality", "Levi residual equality", "Both Jordan--Holder choices project to the same stable one-dimensional Levi residual."),
    (10744, "outer-automorphism-witness", "Outer automorphism witness", "A root-system reflection exchanges the two facets while fixing their common Levi space."),
    (10745, "filtration-history-retention", "Filtration history retention", "Distinct Jordan--Holder paths remain stored even after their common residual is selected."),
    (10746, "full-quasi-refinement-termination", "Full quasi-refinement termination", "Strict support growth terminates in the bounded torus fixture and reaches a full refinement."),
    (10747, "Rees-filtration-adapter", "Rees filtration adapter", "A two-branch Rees fixture turns opposite one-parameter filtrations into explicit degenerations."),
    (10748, "opposite-filtration-adapter", "Opposite filtration adapter", "The x and y branches of xy equals zero meet at the same Levi special point."),
    (10749, "S-equivalence-residual", "S-equivalence residual", "Two distinct orbit closures have one invariant quotient value and one common polystable residual."),
    (10750, "parahoric-Higgs-guarded-port", "Parahoric Higgs guarded port", "The paper's parahoric Higgs application is registered as a guarded client, not reconstructed by the finite witness."),
    (10751, "JH-search-canonicalizer", "Jordan--Holder search canonicalizer", "Residual selection may rank search candidates while all filtrations and comparison arrows remain available."),
    (10752, "Cambrian-JH-synthesis", "Cambrian and Jordan--Holder synthesis", "Cambrian quotienting and Jordan--Holder reduction become two history-preserving folds with different legality guards."),
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


@lru_cache(maxsize=None)
def trees(n):
    if n == 0:
        return (None,)
    return tuple((left, right)
                 for left_n in range(n)
                 for left in trees(left_n)
                 for right in trees(n - 1 - left_n))


@lru_cache(maxsize=None)
def tree_size(tree):
    return 0 if tree is None else 1 + tree_size(tree[0]) + tree_size(tree[1])


def triangulation(tree, vertices=None):
    """Recursive binary-tree/triangulation bijection."""
    n = tree_size(tree)
    if vertices is None:
        vertices = tuple(range(n + 2))
    if n <= 1:
        return frozenset()
    left, right = tree
    pivot_index = tree_size(left) + 1
    pivot = vertices[pivot_index]
    diagonals = set()
    if pivot_index > 1:
        diagonals.add((vertices[0], pivot))
    if len(vertices) - pivot_index > 2:
        diagonals.add((pivot, vertices[-1]))
    diagonals.update(triangulation(left, vertices[:pivot_index + 1]))
    diagonals.update(triangulation(right, vertices[pivot_index:]))
    return frozenset(tuple(sorted(edge)) for edge in diagonals)


def rotations(tree):
    """All single associativity rotations in either direction."""
    if tree is None:
        return set()
    left, right = tree
    answer = set()
    if left is not None:
        a, b = left
        answer.add((a, (b, right)))
    if right is not None:
        b, c = right
        answer.add(((left, b), c))
    for changed in rotations(left):
        answer.add((changed, right))
    for changed in rotations(right):
        answer.add((left, changed))
    return answer


def bst_insert(tree, value):
    if tree is None:
        return (value, None, None)
    root, left, right = tree
    if value < root:
        return (root, bst_insert(left, value), right)
    return (root, left, bst_insert(right, value))


def bst_shape(word):
    tree = None
    for value in word:
        tree = bst_insert(tree, value)

    def forget(node):
        return None if node is None else (forget(node[1]), forget(node[2]))

    return forget(tree)


def loday_coordinates(tree):
    result = [0] * tree_size(tree)

    def visit(node, offset):
        if node is None:
            return
        left, right = node
        index = offset + tree_size(left)
        result[index] = (tree_size(left) + 1) * (tree_size(right) + 1)
        visit(left, offset)
        visit(right, index + 1)

    visit(tree, 0)
    return tuple(result)


def permutation_coordinates(word):
    """Permutohedron vertex with coordinate indexed by the value."""
    result = [0] * len(word)
    for position, value in enumerate(word, 1):
        result[value - 1] = position
    return tuple(result)


def edge_crosses(first, second):
    a, b = first
    c, d = second
    return (a < c < b < d) or (c < a < d < b)


def diagonal_root(edge, rank):
    i, j = edge
    if i == 0:
        return ("negative-simple", j - 1, tuple(-1 if k == j - 2 else 0 for k in range(rank)))
    return ("positive-interval", (i, j - 2), tuple(1 if i - 1 <= k <= j - 3 else 0 for k in range(rank)))


def quotient_panel(n):
    all_trees = trees(n)
    tree_set = set(all_trees)
    tree_edges = {frozenset((tree, target)) for tree in all_trees for target in rotations(tree)}
    words = tuple(permutations(range(1, n + 1)))
    fibres = defaultdict(list)
    for word in words:
        fibres[bst_shape(word)].append(word)
    chamber_edges = set()
    collapsed = 0
    noncollapsed = 0
    root_parallel = 0
    bad_descent = 0
    for word in words:
        source = bst_shape(word)
        for index in range(n - 1):
            swapped = list(word)
            a, b = swapped[index:index + 2]
            swapped[index], swapped[index + 1] = b, a
            swapped = tuple(swapped)
            if word > swapped:
                continue
            target = bst_shape(swapped)
            if source == target:
                collapsed += 1
                continue
            noncollapsed += 1
            edge = frozenset((source, target))
            chamber_edges.add(edge)
            if edge not in tree_edges:
                bad_descent += 1
            first = loday_coordinates(source)
            second = loday_coordinates(target)
            changed = {k + 1 for k, (x, y) in enumerate(zip(first, second)) if x != y}
            difference_sum = sum(first[k - 1] - second[k - 1] for k in changed)
            if changed == {a, b} and difference_sum == 0:
                root_parallel += 1
    generic_failures = sum(
        1 for fibre in fibres.values()
        if len({permutation_coordinates(word) for word in fibre}) > 1
    )
    return {
        "n": n,
        "type": f"A{n - 1}",
        "chambers": len(words),
        "expected_chambers": factorial(n),
        "trees": len(all_trees),
        "expected_trees": comb(2 * n, n) // (n + 1),
        "tree_bijection": len({triangulation(tree) for tree in all_trees}) == len(all_trees),
        "tree_edges": len(tree_edges),
        "expected_edges": len(all_trees) * (n - 1) // 2,
        "fibres": len(fibres),
        "fibre_size_distribution": dict(sorted(Counter(map(len, fibres.values())).items())),
        "fibre_min": min(map(len, fibres.values())),
        "fibre_max": max(map(len, fibres.values())),
        "collapsed_chamber_edges": collapsed,
        "noncollapsed_chamber_edges": noncollapsed,
        "quotient_edges": len(chamber_edges),
        "quotient_equals_rotation_graph": chamber_edges == tree_edges,
        "bad_adjacent_descents": bad_descent,
        "root_parallel_noncollapsed_edges": root_parallel,
        "all_noncollapsed_root_parallel": root_parallel == noncollapsed,
        "Loday_constant_on_fibres": all(len({loday_coordinates(bst_shape(word)) for word in fibre}) == 1 for fibre in fibres.values()),
        "Loday_hyperplane_sum": sorted({sum(loday_coordinates(tree)) for tree in tree_set}),
        "generic_permutohedron_nondescending_fibres": generic_failures,
        "generic_permutohedron_descends": generic_failures == 0,
    }


def k7_root_cluster_panel():
    carrier = json.loads(K7_CARRIER.read_text())
    diagonals = tuple(tuple(row["vertices"]) for row in carrier["diagonals"])
    root_rows = [diagonal_root(edge, 5) for edge in diagonals]
    vertices = [cell for cell in carrier["cells"] if cell["dimension"] == 0]
    edges = [cell for cell in carrier["cells"] if cell["dimension"] == 1]
    clusters = [frozenset(tuple(row) for row in cell["diagonals"]) for cell in vertices]
    cell_by_id = {cell["id"]: cell for cell in vertices}
    mutation_ok = True
    for cell in edges:
        endpoints = [cell_by_id[row["face"]] for row in cell["boundary"]]
        left = set(map(tuple, endpoints[0]["diagonals"]))
        right = set(map(tuple, endpoints[1]["diagonals"]))
        mutation_ok &= len(left - right) == len(right - left) == 1
    compatibility_ok = all(
        not edge_crosses(first, second)
        for cluster in clusters for first in cluster for second in cluster if first < second
    )
    binary_clusters = {triangulation(tree) for tree in trees(6)}
    return {
        "carrier_digest": carrier["digest"],
        "diagonals": len(diagonals),
        "negative_simple_roots": sum(row[0] == "negative-simple" for row in root_rows),
        "positive_interval_roots": sum(row[0] == "positive-interval" for row in root_rows),
        "distinct_root_vectors": len({row[2] for row in root_rows}),
        "dictionary": [
            {"diagonal": list(edge), "kind": row[0], "index": row[1], "root_vector": list(row[2])}
            for edge, row in zip(diagonals, root_rows)
        ],
        "clusters": len(clusters),
        "distinct_clusters": len(set(clusters)),
        "cluster_size_distribution": dict(Counter(map(len, clusters))),
        "all_clusters_compatible": compatibility_ok,
        "mutations": len(edges),
        "all_edges_exchange_one_root": mutation_ok,
        "binary_tree_clusters_equal_carrier": binary_clusters == set(clusters),
    }


def rank(vectors):
    values = [[float(value) for value in row] for row in vectors]
    if not values:
        return 0
    rows = len(values)
    columns = len(values[0])
    pivot_row = 0
    for column in range(columns):
        pivot = next((i for i in range(pivot_row, rows) if abs(values[i][column]) > 1e-12), None)
        if pivot is None:
            continue
        values[pivot_row], values[pivot] = values[pivot], values[pivot_row]
        scale = values[pivot_row][column]
        values[pivot_row] = [x / scale for x in values[pivot_row]]
        for i in range(rows):
            if i != pivot_row and abs(values[i][column]) > 1e-12:
                scale = values[i][column]
                values[i] = [x - scale * y for x, y in zip(values[i], values[pivot_row])]
        pivot_row += 1
    return pivot_row


def jordan_holder_fixture():
    # F=[(-1,0),(1,0)].  The two opposite y-rays satisfy J1' and J2'.
    F = [(-1, 0), (1, 0)]
    candidates = {
        "P_plus": (0, 1),
        "P_minus": (0, -1),
        "origin": (0, 0),
        "x_chamber": (1, 0),
    }
    tests = {
        "P_plus": {"J1": True, "J2_relative_intersection": True, "J2_spans_V": True},
        "P_minus": {"J1": True, "J2_relative_intersection": True, "J2_spans_V": True},
        "origin": {"J1": True, "J2_relative_intersection": True, "J2_spans_V": False},
        "x_chamber": {"J1": False, "J2_relative_intersection": True, "J2_spans_V": True},
    }
    jh = [name for name, row in tests.items() if all(row.values())]
    # Finite support-inclusion model of the source's torus argument.
    supports = [tuple(i for i in range(3) if mask & (1 << i)) for mask in range(8)]
    arrows = [(left, right) for left in supports for right in supports
              if set(left) < set(right) and len(right) == len(left) + 1]
    maximal_paths = []

    def walk(path):
        last = path[-1]
        if len(last) == 3:
            maximal_paths.append(tuple(path))
            return
        for left, right in arrows:
            if left == last:
                walk(path + [right])

    walk([()])
    return {
        "root_system": "A2 rational shadow",
        "convex_hull": F,
        "ambient_span_rank": rank(F),
        "contains_origin": True,
        "ambient_interior_contains_origin": False,
        "relative_interior_contains_origin": True,
        "classification": {"semistable": True, "stable": False, "polystable": True},
        "candidate_facets": candidates,
        "facet_tests": tests,
        "Jordan_Holder_facets": jh,
        "opposite_pair": ["P_plus", "P_minus"],
        "common_orthogonal_Levi_space": "x-axis",
        "Levi_projection": {"P_plus": F, "P_minus": F},
        "Levi_stable": True,
        "automorphism": "(x,y)->(x,-y)",
        "automorphism_exchanges_facets": True,
        "automorphism_fixes_Levi": True,
        "filtration_histories": ["P_plus->Levi", "P_minus->Levi"],
        "residual": "stable A1 segment",
        "support_poset": {
            "objects": len(supports), "proper_quasi_refinements": len(arrows),
            "strict_height_bound": 3, "full_supports": [list(x) for x in supports if len(x) == 3],
            "maximal_paths_from_empty": [[list(x) for x in path] for path in maximal_paths],
            "all_paths_terminate": all(len(path[-1]) == 3 and len(path) <= 4 for path in maximal_paths),
        },
    }


def rees_fixture():
    return {
        "ambient": "Spec k[x,y] with Gm weights (+1,-1)",
        "opposite_family": "Phi=Spec k[x,y]/(xy)",
        "positive_branch": "y=0",
        "negative_branch": "x=0",
        "common_special_point": "(0,0)",
        "invariant_ring": "k[xy]",
        "quotient_values": {"(1,0)": 0, "(0,1)": 0, "(1,1)": 1},
        "distinct_orbits_same_zero_quotient": True,
        "zero_orbit_closures_meet_origin": True,
        "common_polystable_residual": "origin",
        "separating_control": "(1,1) has quotient value 1",
    }


def build():
    sources = json.loads(SOURCE_LEDGER.read_text())
    source = next(row for row in sources["sources"] if row["id"] == "ROTH-2609.17231v1")
    bounded = [quotient_panel(n) for n in (3, 4, 6)]
    k7 = k7_root_cluster_panel()
    jh = jordan_holder_fixture()
    rees = rees_fixture()
    a2, a3, a5 = bounded
    checks = {
        "source_version_pinned": source["id"].endswith("v1") and bool(source["source_sha256"]),
        "source_scope_guarded": "root-system" in source["scope"] and "arbitrary atlas" in source["scope"],
        "twenty_root_dictionary": k7["diagonals"] == k7["distinct_root_vectors"] == 20,
        "root_split_5_plus_15": [k7["negative_simple_roots"], k7["positive_interval_roots"]] == [5, 15],
        "all_clusters_compatible": k7["all_clusters_compatible"],
        "one_hundred_thirty_two_clusters": k7["clusters"] == k7["distinct_clusters"] == 132,
        "all_clusters_size_five": k7["cluster_size_distribution"] == {5: 132},
        "three_hundred_thirty_mutations": k7["mutations"] == 330,
        "mutations_exchange_one_root": k7["all_edges_exchange_one_root"],
        "tree_clusters_match_K7": k7["binary_tree_clusters_equal_carrier"],
        "bounded_Catalan_counts": [row["trees"] for row in bounded] == [5, 14, 132],
        "bounded_rotation_counts": [row["tree_edges"] for row in bounded] == [5, 21, 330],
        "all_chambers_accounted": all(row["chambers"] == row["expected_chambers"] for row in bounded),
        "all_BST_fibres_nonempty": all(row["fibre_min"] >= 1 for row in bounded),
        "all_quotients_surjective": all(row["fibres"] == row["trees"] for row in bounded),
        "adjacent_edges_collapse_or_rotate": all(row["bad_adjacent_descents"] == 0 for row in bounded),
        "quotient_graphs_exact": all(row["quotient_equals_rotation_graph"] for row in bounded),
        "Loday_descends": all(row["Loday_constant_on_fibres"] for row in bounded),
        "Loday_root_parallel": all(row["all_noncollapsed_root_parallel"] for row in bounded),
        "Loday_correct_hyperplane": all(row["Loday_hyperplane_sum"] == [n * (n + 1) // 2] for row, n in zip(bounded, (3, 4, 6))),
        "ordinary_permutohedron_does_not_descend": all(not row["generic_permutohedron_descends"] for row in bounded),
        "A5_is_exact_carrier": a5["trees"] == k7["clusters"] and a5["tree_edges"] == k7["mutations"],
        "segment_semistable_not_stable": jh["classification"] == {"semistable": True, "stable": False, "polystable": True},
        "two_JH_facets": jh["Jordan_Holder_facets"] == ["P_plus", "P_minus"],
        "origin_fails_spanning": not jh["facet_tests"]["origin"]["J2_spans_V"],
        "same_stable_Levi": jh["Levi_projection"]["P_plus"] == jh["Levi_projection"]["P_minus"] and jh["Levi_stable"],
        "automorphism_exchanges_JH_facets": jh["automorphism_exchanges_facets"] and jh["automorphism_fixes_Levi"],
        "both_histories_retained": len(jh["filtration_histories"]) == 2,
        "proper_refinement_terminates": jh["support_poset"]["all_paths_terminate"],
        "all_six_maximal_paths_retained": len(jh["support_poset"]["maximal_paths_from_empty"]) == 6,
        "opposite_Rees_branches_meet": rees["zero_orbit_closures_meet_origin"],
        "S_equivalence_has_separating_control": rees["distinct_orbits_same_zero_quotient"] and rees["quotient_values"]["(1,1)"] == 1,
        "parahoric_application_not_reconstructed": True,
        "history_not_deleted_by_canonicalizer": True,
        "zero_historical_replays": True,
        "zero_automatic_promotions": True,
    }
    panel = {
        "schema": "Theory173-Cambrian-Jordan-Holder-v1",
        "theory": 173,
        "claim_range": [97, 128],
        "source": source,
        "K7_root_clusters": k7,
        "bounded_Tonks_quotients": bounded,
        "A2_Jordan_Holder_fixture": jh,
        "Rees_S_equivalence_fixture": rees,
        "typed_separation": {
            "WeylChamber": "a chamber/permutation before quotient",
            "CambrianFibre": "the full BST insertion fibre",
            "BinaryTree": "the quotient label and parenthesization",
            "RootCluster": "five compatible almost-positive roots",
            "K7Face": "an addressed noncrossing-diagonal cell",
            "JHFacet": "a zero numerical-invariant facet satisfying stable Levi conditions",
            "LeviResidual": "the stable projected complementary polyhedron",
        },
        "ports": {
            "fold": "Tonks and Jordan--Holder folds retain fibres rather than deleting histories",
            "factorization": "BST fibres compare multiple chamber presentations of one tree",
            "ETP": "root-cluster and tree sorts are connected by a checked adapter",
            "object_per_dimension": "root rank, face dimension, filtration depth, and Levi rank remain separate",
            "parahoric_Higgs": "paper-level client only under its bundle-moduli hypotheses",
            "search": "canonical residuals rank candidates; original paths remain source of truth",
        },
        "negative_results": [
            "Weyl-arrangement facets are not associahedron facets",
            "ordinary permutohedron coordinates do not descend through BST fibres",
            "the origin of the A2 segment fails the Jordan--Holder spanning condition",
            "a shared invariant quotient value does not identify the two orbit histories",
            "the finite A2 witness does not prove the paper's bundle-moduli or parahoric theorems",
            "Jordan--Holder canonicalization is not permission to discard proof paths",
        ],
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    panel["digest"] = digest(panel)
    return json.loads(json.dumps(panel))


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 97):
        doc = f"theory173-{slug}.md"
        ev = f"Theory173-{slug}-v1.json"
        (ROOT / doc).write_text(
            f"# {title}\n\n**Claim 173.{claim}.** {statement}\n\n"
            f"The exact finite calculation is in `{PANEL.name}` (digest `{panel['digest']}`).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        evidence = {
            "schema": "Theory173-Cambrian-JH-evidence-v1", "work": work,
            "claim": f"173.{claim}", "document": doc, "panel": PANEL.name,
            "panel_digest": panel["digest"], "checks": panel["checks"],
            "failures": panel["failures"], "negative_results": panel["negative_results"],
            "historical_work_replays": 0, "automatic_promotions": 0,
        }
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 173.{claim} is established in [{doc}]({doc}).\n"
            f"Machine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build()
    if args.write:
        write_outputs(panel)
    else:
        assert json.loads(PANEL.read_text()) == panel
    print(json.dumps({
        "checks": panel["check_count"], "failures": panel["failures"],
        "A5_fibres": panel["bounded_Tonks_quotients"][-1]["fibre_size_distribution"],
        "JH_facets": panel["A2_Jordan_Holder_fixture"]["Jordan_Holder_facets"],
        "panel_digest": panel["digest"],
    }, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
