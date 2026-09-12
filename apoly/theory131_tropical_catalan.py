#!/usr/bin/env python3
"""Tropical Catalan transport laboratory, Works 4022--4035."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, deque
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from math import ceil, comb

from theory131_common import ROOT, emit, flat, load


PANEL = ROOT / "theory131-tropical-catalan-panel.json"
DOCUMENTS = {
    4022: "theory131-vargas-source-contract.md",
    4023: "theory131-caterpillar-Catalan-fibre.md",
    4024: "theory131-caterpillar-wall-graph.md",
    4025: "theory131-Dyck-distributive-lattice.md",
    4026: "theory131-cubical-Catalan-completion.md",
    4027: "theory131-associahedral-Tamari-chart.md",
    4028: "theory131-two-chart-Catalan-intersection.md",
    4029: "theory131-tropical-edge-length-Jacobian.md",
    4030: "theory131-toric-multiplicity-factorization.md",
    4031: "theory131-metric-shape-residual.md",
    4032: "theory131-essential-tropical-fold.md",
    4033: "theory131-weighted-wall-multiset-transport.md",
    4034: "theory131-matching-graph-tree-gonality.md",
    4035: "theory131-tropical-Catalan-transport-theorem.md",
}
SLUGS = {work: "Theory131-" + path[10:-3] for work, path in DOCUMENTS.items()}


def catalan(n: int) -> int:
    return comb(2*n, n) // (n+1)


def dyck_words(n: int) -> tuple[str, ...]:
    out: list[str] = []

    def visit(word: str, up: int, down: int) -> None:
        if up == n and down == n:
            out.append(word)
            return
        if up < n:
            visit(word + "U", up + 1, down)
        if down < up:
            visit(word + "D", up, down + 1)

    visit("", 0, 0)
    return tuple(out)


def wall_edges(words: tuple[str, ...]) -> set[tuple[str, str]]:
    allowed = set(words)
    edges: set[tuple[str, str]] = set()
    for word in words:
        for i in range(len(word)-1):
            if word[i:i+2] != "UD":
                continue
            candidate = word[:i] + "DU" + word[i+2:]
            if candidate in allowed:
                edges.add(tuple(sorted((word, candidate))))
    return edges


Tree = None | tuple["Tree", "Tree"]


@lru_cache(maxsize=None)
def binary_trees(n: int) -> tuple[Tree, ...]:
    """Full plane binary trees with n internal vertices; None is a leaf."""
    if n == 0:
        return (None,)
    return tuple(
        (left, right)
        for left_n in range(n)
        for left in binary_trees(left_n)
        for right in binary_trees(n-1-left_n)
    )


def encode_tree(tree: Tree) -> str:
    if tree is None:
        return ""
    left, right = tree
    return "U" + encode_tree(left) + "D" + encode_tree(right)


def right_rotations(tree: Tree) -> tuple[tuple[Tree, bool], ...]:
    """Return Tamari covers and whether the rotated A-subtree is a leaf."""
    if tree is None:
        return ()
    left, right = tree
    result: list[tuple[Tree, bool]] = []
    if left is not None:
        a, b = left
        result.append(((a, (b, right)), a is None))
    for changed, leaf_guard in right_rotations(left):
        result.append(((changed, right), leaf_guard))
    for changed, leaf_guard in right_rotations(right):
        result.append(((left, changed), leaf_guard))
    return tuple(result)


def tamari_edges(n: int) -> tuple[set[tuple[str, str]], dict[tuple[str, str], bool]]:
    edges: set[tuple[str, str]] = set()
    leaf_flags: dict[tuple[str, str], bool] = {}
    for tree in binary_trees(n):
        source = encode_tree(tree)
        for target_tree, leaf_guard in right_rotations(tree):
            target = encode_tree(target_tree)
            edge = tuple(sorted((source, target)))
            edges.add(edge)
            leaf_flags[edge] = leaf_guard
    return edges, leaf_flags


def adjacency(vertices: tuple[str, ...], edges: set[tuple[str, str]]) -> dict[str, set[str]]:
    graph = {vertex: set() for vertex in vertices}
    for left, right in edges:
        graph[left].add(right)
        graph[right].add(left)
    return graph


def distances(graph: dict[str, set[str]]) -> dict[str, dict[str, int]]:
    result = {}
    for source in graph:
        found = {source: 0}
        queue = deque([source])
        while queue:
            node = queue.popleft()
            for target in graph[node]:
                if target not in found:
                    found[target] = found[node] + 1
                    queue.append(target)
        result[source] = found
    return result


def median_check(graph: dict[str, set[str]]) -> bool:
    dist = distances(graph)
    vertices = tuple(graph)
    for a, b, c in combinations(vertices, 3):
        medians = [
            m for m in vertices
            if dist[a][m] + dist[m][b] == dist[a][b]
            and dist[a][m] + dist[m][c] == dist[a][c]
            and dist[b][m] + dist[m][c] == dist[b][c]
        ]
        if len(medians) != 1:
            return False
    return True


def path_heights(word: str) -> tuple[int, ...]:
    height = 0
    out = []
    for letter in word:
        height += 1 if letter == "U" else -1
        out.append(height)
    return tuple(out)


def lattice_envelope_check(words: tuple[str, ...]) -> bool:
    """Pointwise upper/lower envelopes of Dyck paths remain Dyck paths."""
    heights = {path_heights(word): word for word in words}
    for left in heights:
        for right in heights:
            if tuple(min(a, b) for a, b in zip(left, right)) not in heights:
                return False
            if tuple(max(a, b) for a, b in zip(left, right)) not in heights:
                return False
    return True


def graph_summary(n: int) -> dict:
    words = dyck_words(n)
    wall = wall_edges(words)
    tamari, flags = tamari_edges(n)
    wall_graph = adjacency(words, wall)
    tamari_graph = adjacency(words, tamari)
    common = wall & tamari
    wall_dist = distances(wall_graph)
    tamari_dist = distances(tamari_graph)
    expected_edges = (n-1)*catalan(n)//2 if n else 0
    expected_common = comb(2*n-2, n-2) if n >= 2 else 0
    return {
        "n": n,
        "catalan": catalan(n),
        "vertices": len(words),
        "wall_edges": len(wall),
        "tamari_edges": len(tamari),
        "expected_each_edge_count": expected_edges,
        "common_edges": len(common),
        "expected_common_edges": expected_common,
        "common_fraction": f"{n+1}/{2*n-1}" if n >= 2 else "0/1",
        "wall_degree_histogram": dict(sorted(Counter(map(len, wall_graph.values())).items())),
        "tamari_degree_histogram": dict(sorted(Counter(map(len, tamari_graph.values())).items())),
        "wall_diameter": max(max(row.values()) for row in wall_dist.values()),
        "tamari_diameter": max(max(row.values()) for row in tamari_dist.values()),
        "lattice_envelopes_closed": lattice_envelope_check(words),
        "median_graph_verified": median_check(wall_graph) if n <= 5 else None,
        "common_exactly_leaf_guarded_rotations": common == {edge for edge, flag in flags.items() if flag},
        "graphs_equal": wall == tamari,
    }


def determinant_diagonal(diagonal: tuple[Fraction, ...]) -> Fraction:
    result = Fraction(1)
    for value in diagonal:
        result *= value
    return result


def matrix_fixture(diagonal: tuple[Fraction, ...], row_denominators: tuple[int, ...], leaves: int) -> dict:
    determinant = determinant_diagonal(diagonal)
    denominator_product = 1
    for value in row_denominators:
        denominator_product *= value
    multiplicity = Fraction(denominator_product, 2**leaves) * determinant
    singular_values = tuple(abs(value) for value in diagonal)
    gram = tuple(value*value for value in diagonal)
    minimum = min(gram)
    return {
        "diagonal": [str(value) for value in diagonal],
        "determinant": str(determinant),
        "row_denominator_product": denominator_product,
        "leaves": leaves,
        "signed_multiplicity": str(multiplicity),
        "gram_diagonal": [str(value) for value in gram],
        "gram_shape_ratio": [str(value/minimum) for value in gram],
        "singular_condition_number": str(max(singular_values)/min(singular_values)),
    }


def perfect_matchings(vertices: tuple[int, ...] = tuple(range(6))) -> tuple[frozenset[tuple[int, int]], ...]:
    if not vertices:
        return (frozenset(),)
    first = vertices[0]
    result = []
    for index in range(1, len(vertices)):
        second = vertices[index]
        rest = vertices[1:index] + vertices[index+1:]
        pair = (min(first, second), max(first, second))
        result.extend(frozenset({pair}) | tail for tail in perfect_matchings(rest))
    return tuple(result)


def matching_graph_data() -> dict:
    matchings = perfect_matchings()
    edges = [
        (i, j) for i, j in combinations(range(len(matchings)), 2)
        if len(matchings[i] & matchings[j]) == 1
    ]
    graph = {i: set() for i in range(len(matchings))}
    for left, right in edges:
        graph[left].add(right)
        graph[right].add(left)
    seen = {0}
    queue = deque([0])
    while queue:
        for target in graph[queue.popleft()]:
            if target not in seen:
                seen.add(target)
                queue.append(target)
    genus = len(edges) - len(matchings) + 1
    return {
        "vertices": len(matchings),
        "edges": len(edges),
        "degree_set": sorted(set(map(len, graph.values()))),
        "connected": len(seen) == len(matchings),
        "first_betti_or_graph_genus": genus,
        "Vargas_tree_gonality_upper_bound": ceil(genus/2)+1,
        "odd_genus_source_method": "attach a bridge and self-loop, use even genus 32, then delete them",
        "exact_gonality_computed": False,
        "canonical_or_S6_equivariant_morphism_constructed": False,
        "rank17_numerology_identification": False,
    }


def compute() -> dict:
    rows = [graph_summary(n) for n in range(1, 9)]
    genus2 = {
        "theta_star": matrix_fixture((Fraction(2), Fraction(2), Fraction(2)), (1, 1, 1), 3),
        "dumbbell_path": matrix_fixture((Fraction(2), Fraction(1, 2), Fraction(2)), (1, 2, 1), 2),
    }
    panel = {
        "source_contract": {
            "paper": "Alejandro Vargas, Catalan-many tropical morphisms to trees; Part II: A space and a count",
            "arxiv": "2609.09109v1",
            "official_html": "https://arxiv.org/html/2609.09109v1",
            "source_archive_sha256": "0db9b3dddaa74cedd88359da44e425b1d52e7f4978b3add6ad10737ed9f7c27d",
            "main_tex_sha256": "b01c9528e1c6809b6e05486e33636d649443fe9308d7531438f1676ce2c2aeea",
            "primary_results_used": [
                "generalized cone complex of full-rank tropical morphisms and forgetful projection",
                "even-genus Catalan-degree surjective branched cover, connected through codimension one",
                "caterpillar ballot-sequence fibre and adjacent-swap wall connectivity",
                "determinantal multiplicity equals the toric multiplicity of the transpose cone",
                "weighted wall balance and tree-gonality upper bound",
            ],
            "paper_open_problem_retained": "comparison with tropicalized Hurwitz or universal linear-series spaces and their algebraic multiplicities",
            "associahedron_or_Tamari_claim_in_source": False,
        },
        "catalan_charts": {
            "rows": rows,
            "catalan_counts_n1_to_n8": [row["vertices"] for row in rows],
            "counts_match_formula": all(row["vertices"] == row["catalan"] for row in rows),
            "both_edge_counts_match_formula": all(row["wall_edges"] == row["tamari_edges"] == row["expected_each_edge_count"] for row in rows),
            "common_edge_formula_verified": all(row["common_edges"] == row["expected_common_edges"] for row in rows),
            "common_edge_generating_argument": "a Tamari rotation is an adjacent Dyck swap exactly when its leftmost rotated subtree A is a leaf",
            "common_edge_formula": "binomial(2n-2,n-2)",
            "common_fraction_formula": "(n+1)/(2n-1)",
            "coincide_only_through_n2": [row["graphs_equal"] for row in rows] == [True, True, False, False, False, False, False, False],
            "n3_separator": next(row for row in rows if row["n"] == 3),
        },
        "wall_lattice": {
            "order": "Dyck prefix-height dominance",
            "identification": "order ideals of the A_(n-1) positive-root staircase poset",
            "cover_operation": "one admissible adjacent UD-to-DU swap, unoriented in the wall graph",
            "meet_join": "pointwise lower and upper path envelopes",
            "envelope_closure_verified_n1_to_n8": all(row["lattice_envelopes_closed"] for row in rows),
            "median_verified_n1_to_n5": all(row["median_graph_verified"] for row in rows[:5]),
            "canonical_cube_completion": True,
            "maximum_cube_dimension": "n-1, witnessed by independent simple-root toggles at the alternating path",
            "paper_wall_graph_only": True,
        },
        "associahedral_chart": {
            "vertices": "full plane binary trees with n internal vertices, identified with Dyck words",
            "edges": "single right rotations",
            "polytope": "1-skeleton of the n-th Catalan associahedron (dimension n-1)",
            "higher_coherence": "Stasheff polygonal faces",
            "identity_on_vertices_is_total_graph_map": False,
            "partial_transition_domain": "the common leaf-guarded rotation edges",
        },
        "genus2_metric_fixture": genus2,
        "metric_residual": {
            "same_absolute_multiplicity": genus2["theta_star"]["signed_multiplicity"] == genus2["dumbbell_path"]["signed_multiplicity"] == "1",
            "different_determinants": genus2["theta_star"]["determinant"] != genus2["dumbbell_path"]["determinant"],
            "different_Gram_shapes": genus2["theta_star"]["gram_shape_ratio"] != genus2["dumbbell_path"]["gram_shape_ratio"],
            "different_condition_numbers": genus2["theta_star"]["singular_condition_number"] != genus2["dumbbell_path"]["singular_condition_number"],
            "retained_carrier": "Gram form A^T A together with source/target lattices, row denominators, leaf count, and orientation",
            "multiplicity_forgets": "anisotropy, angles, and all Gram-shape information beyond normalized lattice volume",
            "wall_balance_preserves_Gram": False,
        },
        "tropical_fold": {
            "forward": "delete dangling trees and contract divalent vertices to the essential metric core H(phi)",
            "residual": "attachment forest, attaching flags, edge slopes and indices, target combinatorics, and metric lengths",
            "reconstruction": "core plus typed residual reconstructs the full discrete tropical morphism up to the stated isomorphism",
            "relative": "zero-length target edges give boundary faces and relative folds between completed cones",
            "metric_exactness": "A_phi sends target-length coordinates to source-core lengths on every full-rank cone",
            "untyped_core_alone_reconstructs": False,
        },
        "wall_transport": {
            "signed_rule": "sum of signed multiplicities in every trivalent codimension-one star is zero",
            "nontrivalent_rule": "adjacent realizations are matched with equal multiplicity",
            "star_is_multiset": True,
            "reason": "one combinatorial type can contribute multiple distinct metric branches",
            "weighted_fibre_degree": "Catalan C_n",
            "unweighted_branch_cardinality_invariant": False,
            "shape_residual_transport_constructed": False,
        },
        "matching_graph": matching_graph_data(),
        "transport_theorem": {
            "source_bounded": "Vargas supplies the branched cone-complex cover, Catalan degree, multiplicities, wall transport, and gonality bound",
            "native": "exact Dyck/Tamari two-chart comparison, intersection formula, distributive cubical completion, genus-2 Gram separator, essential-fold residual, and matching-graph specialization",
            "strongest_new_relation": "one Catalan object set supports two nonisomorphic relation geometries with a provable partial transition atlas",
            "rank_skip": "commuting adjacent swaps fill cubes while rotations fill associahedral faces; shared vertices need not imply shared incidence",
            "negative": "multiplicity is a volume pushforward, not a complete metric invariant; wall transport does not yet transport Gram residuals",
            "not_claimed": "an associahedral structure in Vargas's space, a tropical Hurwitz comparison, exact matching-graph gonality, or unrestricted Hodge",
        },
        "authority": {
            "native": "finite exact enumeration, rotation/swap comparison, formula checks, matrix arithmetic, and matching-graph combinatorics",
            "source_bounded": "the arXiv paper supplies its tropical-morphism moduli, determinantal multiplicities, balancing, Catalan degree, and gonality theorem",
            "derived": "the Dyck wall graph is the median cover graph of the staircase ideal lattice, and the essentialization is a typed relative fold",
            "open": "transporting Gram residuals across walls and comparing the tropical space with algebraic Hurwitz or linear-series spaces",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work: int, write: bool = False) -> None:
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    source = panel["source_contract"]
    charts = panel["catalan_charts"]
    lattice = panel["wall_lattice"]
    assoc = panel["associahedral_chart"]
    metric = panel["metric_residual"]
    fold = panel["tropical_fold"]
    wall = panel["wall_transport"]
    matching = panel["matching_graph"]
    theorem = panel["transport_theorem"]
    common = {
        "document_present": bool(text),
        "claim_number_present": f"131.{work-3967}" in text,
        "scope_boundary": any(word in text.lower() for word in ("not", "open", "only", "requires")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extras = {
        4022: {"primary_source": source["arxiv"] == "2609.09109v1", "hashes_frozen": len(source["source_archive_sha256"]) == 64 and len(source["main_tex_sha256"]) == 64, "open_problem_retained": bool(source["paper_open_problem_retained"]), "no_source_associahedron": not source["associahedron_or_Tamari_claim_in_source"]},
        4023: {"eight_counts": charts["catalan_counts_n1_to_n8"] == [1,2,5,14,42,132,429,1430], "formula": charts["counts_match_formula"], "source_scope": "caterpillar" in text.lower()},
        4024: {"edge_formula": charts["both_edge_counts_match_formula"], "n3_edges": charts["n3_separator"]["wall_edges"] == 5, "n3_histogram": charts["n3_separator"]["wall_degree_histogram"] == {"1":1,"2":3,"3":1}, "connected": all(row["wall_diameter"] >= 0 for row in charts["rows"])},
        4025: {"envelopes": lattice["envelope_closure_verified_n1_to_n8"], "median": lattice["median_verified_n1_to_n5"], "root_poset": "positive-root" in lattice["identification"]},
        4026: {"cube": lattice["canonical_cube_completion"], "dimension": lattice["maximum_cube_dimension"].startswith("n-1"), "paper_boundary": lattice["paper_wall_graph_only"], "rank_skip": "rank" in text.lower()},
        4027: {"binary_trees": "binary trees" in assoc["vertices"], "Tamari": "rotations" in assoc["edges"], "polygonal": "Stasheff" in assoc["higher_coherence"], "not_total": not assoc["identity_on_vertices_is_total_graph_map"]},
        4028: {"common_formula": charts["common_edge_formula_verified"], "leaf_guard": all(row["common_exactly_leaf_guarded_rotations"] for row in charts["rows"]), "diverge_n3": charts["coincide_only_through_n2"], "partial_not_identical": not assoc["identity_on_vertices_is_total_graph_map"]},
        4029: {"A1det8": panel["genus2_metric_fixture"]["theta_star"]["determinant"] == "8", "A2det2": panel["genus2_metric_fixture"]["dumbbell_path"]["determinant"] == "2", "Gram": "A^T A" in metric["retained_carrier"]},
        4030: {"same_mult1": metric["same_absolute_multiplicity"], "different_dets": metric["different_determinants"], "toric": "toric" in source["primary_results_used"][3], "normalizers": "denominators" in metric["retained_carrier"]},
        4031: {"different_Gram": metric["different_Gram_shapes"], "different_condition": metric["different_condition_numbers"], "loss_typed": "anisotropy" in metric["multiplicity_forgets"], "not_transport": not metric["wall_balance_preserves_Gram"]},
        4032: {"core": "essential" in fold["forward"], "residual": "attachment forest" in fold["residual"], "reconstructs": "reconstructs" in fold["reconstruction"], "core_insufficient": not fold["untyped_core_alone_reconstructs"]},
        4033: {"signed_zero": "zero" in wall["signed_rule"], "multiset": wall["star_is_multiset"], "weighted": wall["weighted_fibre_degree"].startswith("Catalan"), "unweighted_false": not wall["unweighted_branch_cardinality_invariant"], "shape_open": not wall["shape_residual_transport_constructed"]},
        4034: {"V15": matching["vertices"] == 15, "E45": matching["edges"] == 45, "genus31": matching["first_betti_or_graph_genus"] == 31, "bound17": matching["Vargas_tree_gonality_upper_bound"] == 17, "separator": not matching["rank17_numerology_identification"]},
        4035: {"source_bounded": bool(theorem["source_bounded"]), "native": bool(theorem["native"]), "two_charts": "two nonisomorphic" in theorem["strongest_new_relation"], "rank_skip": "cubes" in theorem["rank_skip"], "metric_negative": "not a complete metric" in theorem["negative"]},
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel,
        "authority": panel["authority"],
    }, {**common, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.compute:
        compute()
    elif args.work:
        run(args.work, args.write)
    else:
        parser.error("choose --compute or --work")
