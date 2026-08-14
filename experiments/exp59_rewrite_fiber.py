"""Experiment 59 -- Work 44: an actual finite evaluation fiber.

This deterministic Sage/Python regression exhausts the AC-canonical grammar
declared in :mod:`apoly.polygraph`.  Every theorem below is about that finite
induced fiber only.  In particular, the 24 sound rewrites whose targets leave
the declared bounds are counted and are not silently promoted to internal
edges or branchings.
"""

from __future__ import annotations

from collections import Counter
import hashlib
import os
import sys

import sympy as sp

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly.polygraph import (
    ONE,
    X,
    ZERO,
    ac,
    apply_redex,
    attachment_long_exact_trace,
    build_branching_cells,
    build_x_fiber,
    chain_matrices,
    choose_twisted_subcomplex,
    compose_path,
    coverage_summary,
    direct_eval,
    directed_normal_section,
    directed_topological_order,
    enumerate_branchings,
    enumerate_universe,
    enumerate_universe_by_pair_closure,
    exact_eval,
    exponent_vector,
    fundamental_presentation,
    graph_components,
    integral_homology,
    negative_control_summary,
    pretty,
    sage_group_summary,
    sage_words_are_trivial,
    section_naturality_words,
    term_bidegree,
    term_size,
    twisted_rational_homology,
)


N_CHECKS = 0


def check(label: str, condition: bool, detail: str = "") -> None:
    global N_CHECKS
    N_CHECKS += 1
    if not condition:
        raise AssertionError(f"{label}: {detail}")
    suffix = f" -- {detail}" if detail else ""
    print(f"  [PASS] {label}{suffix}")


def section(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


section("A. Complete finite AC syntax universe and exact evaluation fiber")

universe = enumerate_universe(max_leaves=4, max_constructors=3)
recount = enumerate_universe_by_pair_closure(max_leaves=4, max_constructors=3)
check(
    "direct bidegree enumeration equals the independent pair-closure recount",
    universe == recount and len(universe) == 383,
    "383 AC classes",
)
check(
    "every enumerated term satisfies the declared leaf/constructor bounds",
    all(
        term_bidegree(term)[0] <= 4
        and term_bidegree(term)[1] <= 3
        and term_size(term) <= 7
        for term in universe
    ),
)
check(
    "AC construction flattens, sorts, and preserves operand multiplicity",
    ac("add", (X, ac("add", (ZERO, X))))
    == ac("add", (X, ZERO, X))
    and ac("mul", (ONE, X)) == ac("mul", (X, ONE)),
)
check(
    "independent recursive evaluation agrees with eval_circuit on all 383 terms",
    all(sp.expand(direct_eval(term) - exact_eval(term)) == 0 for term in universe),
)
check(
    "the canonical universe serialization has the fixed deterministic digest",
    hashlib.sha256(repr(universe).encode()).hexdigest()
    == "7ed3ee1f3146355b568d5a9ff954673f940c5aa4db040fdfee3b6e4541dda1cb",
)

fiber = build_x_fiber()
coverage = coverage_summary(fiber)
check(
    "exact eval_circuit filtering gives the complete 50-object x-fiber",
    len(fiber.vertices) == 50
    and all(sp.expand(exact_eval(term) - exact_eval(X)) == 0 for term in fiber.vertices)
    and sum(sp.expand(exact_eval(term) - exact_eval(X)) == 0 for term in universe) == 50,
)
check(
    "the complete fiber serialization has the fixed deterministic digest",
    hashlib.sha256(repr(fiber.vertices).encode()).hexdigest()
    == "43b91acb29c231e62a95ccae4a85f126e9b5100017df13036b124b69392c24d0",
)


section("B. Occurrence-typed internal 1-cells and exhaustive internal branchings")

check(
    "every redex was classified as an internal edge or an explicit exiting step",
    coverage["edge_coverage"]
    and coverage["redexes_scanned"] == 135
    and coverage["induced_edges"] == 111
    and coverage["exiting_steps"] == 24,
    "135 = 111 internal + 24 exiting",
)
rule_counts = Counter(edge.redex.rule for edge in fiber.edges)
exit_rule_counts = Counter(redex.rule for _, redex, _ in fiber.exits)
check(
    "the exact internal rule census includes genuine distributivity edges",
    rule_counts
    == Counter({"add-zero": 37, "mul-one": 36, "mul-zero": 36, "distribute": 2}),
    str(dict(rule_counts)),
)
check(
    "all 24 bound-exiting rewrites are retained in the coverage report",
    exit_rule_counts == Counter({"distribute": 24}),
)
check(
    "every exit still evaluates to x and violates a declared bidegree bound",
    all(
        sp.expand(exact_eval(rewritten) - exact_eval(X)) == 0
        and (term_bidegree(rewritten)[0] > 4
             or term_bidegree(rewritten)[1] > 3)
        for _, _, rewritten in fiber.exits
    ),
)
check(
    "every occurrence label reapplies to its recorded source and exact target",
    all(
        apply_redex(fiber.vertices[edge.source], edge.redex)
        == fiber.vertices[edge.target]
        for edge in fiber.edges
    ),
)
check(
    "edge ids are occurrence-faithful and never endpoint-deduplicated",
    tuple(edge.id for edge in fiber.edges) == tuple(range(111))
    and len({(edge.source, edge.target) for edge in fiber.edges}) == 81,
    "111 typed edges over 81 directed endpoint pairs",
)
check(
    "the two internal distributivity steps have the asserted actual endpoints",
    sorted(
        (pretty(fiber.vertices[edge.source]), pretty(fiber.vertices[edge.target]))
        for edge in fiber.edges if edge.redex.rule == "distribute"
    )
    == sorted((
        ("((0+1)*x)", "((0*x)+(1*x))"),
        ("((0+x)*1)", "((0*1)+(1*x))"),
    )),
)
check(
    "the finite induced orientation is acyclic (a relative, not global, fact)",
    len(directed_topological_order(fiber)) == 50,
)

branchings = enumerate_branchings(fiber)
check(
    "all unordered pairs of internal outgoing occurrences were enumerated",
    coverage["branching_coverage"]
    and len(branchings) == 83
    and coverage["expected_branchings"] == 83,
)
check(
    "the exact branching census separates overlap from disjoint support",
    Counter(branch.kind for branch in branchings)
    == Counter({"overlap": 77, "disjoint": 6}),
)


section("C. Genuine rewrite 2-cells: explicit composable parallel paths")

cells, unresolved = build_branching_cells(fiber)
check("every one of the 83 internal branchings has an internal explicit join", not unresolved and len(cells) == 83)
check(
    "2-cell identity is retained rather than deduplicated by its boundary",
    tuple(cell.id for cell in cells) == tuple(range(83)),
)
check(
    "every left/right path is composable and has the recorded common endpoint",
    all(
        compose_path(fiber, cell.branching.source, cell.left) == cell.common_target
        and compose_path(fiber, cell.branching.source, cell.right) == cell.common_target
        for cell in cells
    ),
)
check(
    "all six disjoint branchings attach literal two-step commuting squares",
    all(len(cell.left) == len(cell.right) == 2 for cell in cells if cell.kind == "disjoint")
    and sum(cell.kind == "disjoint" for cell in cells) == 6,
)
distribution_edges = {
    edge.id for edge in fiber.edges if edge.redex.rule == "distribute"
}
check(
    "three explicit overlapping branch joins involve an internal distributivity edge",
    sum(
        cell.branching.first in distribution_edges
        or cell.branching.second in distribution_edges
        for cell in cells
    ) == 3,
)
check(
    "the genuine 2-cell list has a fixed deterministic path digest",
    hashlib.sha256(repr(tuple(
        (cell.kind, cell.left, cell.right, cell.common_target) for cell in cells
    )).encode()).hexdigest()
    == "b7675f25ed42e107d3d49346599c6cf6181560beae5946dc949a0c50f4e59432",
)


section("D. Nonabelian pi1, integral Smith homology, and Tietze comparison")

check("the actual 1-skeleton is connected", len(graph_components(fiber)) == 1)
presentation = fundamental_presentation(fiber, cells)
check(
    "a maximal tree gives the nonabelian presentation F_62 / <83 words>",
    len(presentation.tree_edges) == 49
    and presentation.n_generators == 62
    and len(presentation.relators) == 83
    and max(map(len, presentation.relators)) == 4,
)

d1, d2 = chain_matrices(fiber, cells)
check(
    "the genuine integral cellular matrices have exact shapes and d1*d2=0",
    d1.dimensions() == (50, 111)
    and d2.dimensions() == (111, 83)
    and d1 * d2 == 0,
)

homology = integral_homology(fiber, cells, presentation)
check(
    "Smith normal form gives H0=Z, H1=0, H2=Z^21",
    homology["H0_free_rank"] == 1
    and homology["H1_free_rank"] == 0
    and homology["H1_torsion"] == ()
    and homology["H2_free_rank"] == 21,
)
check(
    "the exact boundary ranks are rank(d1)=49 and rank(d2)=62",
    homology["d1_rank"] == 49 and homology["d2_rank"] == 62,
)

forward_group = sage_group_summary(presentation)
check(
    "exact Sage Tietze simplification proves the full nonabelian pi1 trivial",
    forward_group["original_generators"] == 62
    and forward_group["original_relators"] == 83
    and forward_group["simplified_generators"] == 0
    and forward_group["simplified_relators"] == 0,
)
check(
    "Sage's independent abelianization agrees with integral H1",
    forward_group["abelian_invariants"] == (),
)

reverse_presentation = fundamental_presentation(fiber, cells, reverse_tree=True)
reverse_group = sage_group_summary(reverse_presentation)
reverse_homology = integral_homology(fiber, cells, reverse_presentation)
check(
    "the reverse maximal tree is genuinely different but collapses the same 2-complex",
    reverse_presentation.tree_edges != presentation.tree_edges
    and reverse_presentation.n_generators == presentation.n_generators
    and len(reverse_presentation.relators) == len(presentation.relators),
)
check(
    "both Tietze-equivalent presentations simplify to the empty presentation",
    reverse_group["simplified_generators"] == 0
    and reverse_group["simplified_relators"] == 0,
)
check(
    "both maximal-tree presentations have identical Smith invariants",
    reverse_homology == homology,
)


section("E. Relative/cofiber sequence for each genuine law attachment")

attachment_trace = attachment_long_exact_trace(presentation)
check("the attachment filtration checks all 83 selected genuine cells", len(attachment_trace) == 83)
check(
    "every rational LES rank identity is exact at every attachment",
    all(item["rank_exact"] for item in attachment_trace),
)
check(
    "every integral finite-order/torsion identity is exact at every attachment",
    all(item["torsion_exact"] for item in attachment_trace),
)
check(
    "every intermediate H1 group is directly certified torsion-free",
    all(
        item["H1_before"][1] == () and item["H1_after"][1] == ()
        for item in attachment_trace
    ),
)
check(
    "62 cells kill infinite H1 classes and 21 attach along zero H1 classes",
    Counter(str(item["attaching_class_order"]) for item in attachment_trace)
    == Counter({"infinite": 62, "1": 21}),
)
check(
    "the relative sequence ends at H1=0 and H2 rank 21",
    attachment_trace[-1]["H1_after"] == (0, ())
    and attachment_trace[-1]["H2_after_rank"] == 21,
)


section("F. A genuinely twisted intermediate actual subcomplex")

character, selected_relators = choose_twisted_subcomplex(presentation)
check(
    "the chosen sign character is nontrivial and the law subset is nonempty proper",
    character.count(-1) == 1
    and len(selected_relators) == 82
    and len(selected_relators) < len(cells),
    f"negative generator g{character.index(-1)}; 82/83 cells",
)
check(
    "the character descends over exactly the selected actual 2-cells",
    tuple(
        i for i, word in enumerate(presentation.relators)
        if sum(exponent_vector(word, 62)[j]
               for j, value in enumerate(character) if value == -1) % 2 == 0
    ) == selected_relators,
)

selected_cells = [cells[i] for i in selected_relators]
selected_presentation = fundamental_presentation(fiber, selected_cells)
ordinary_intermediate = integral_homology(fiber, selected_cells, selected_presentation)
twisted = twisted_rational_homology(presentation, character, selected_relators)
check(
    "the intermediate ordinary homology is H0=Z, H1=Z, H2=Z^21",
    ordinary_intermediate["H0_free_rank"] == 1
    and ordinary_intermediate["H1_free_rank"] == 1
    and ordinary_intermediate["H1_torsion"] == ()
    and ordinary_intermediate["H2_free_rank"] == 21,
)
check(
    "Fox derivatives give the exact nontrivial-local-system dimensions (0,0,21)",
    twisted["chain_ok"]
    and (twisted["H0_dimension"], twisted["H1_dimension"], twisted["H2_dimension"])
    == (0, 0, 21),
)
check(
    "the twisted test is nonvacuous: its d1 has rank one and differs from ordinary H0/H1",
    twisted["d1_rank"] == 1
    and twisted["d2_rank"] == 61
    and ordinary_intermediate["H0_free_rank"] != twisted["H0_dimension"]
    and ordinary_intermediate["H1_free_rank"] != twisted["H1_dimension"],
)


section("G. Deterministic normal section and an exact contraction obstruction")

normal_vertex = fiber.vertex_index[X]
check(
    "x is the unique internal normal form",
    [vertex for vertex in range(50) if not fiber.outgoing[vertex]] == [normal_vertex],
    f"normal vertex v{normal_vertex}",
)
section_paths = directed_normal_section(fiber, normal_vertex)
check(
    "eta_c is an actual directed rewrite path for every one of the 50 objects",
    len(section_paths) == 50
    and max(map(len, section_paths.values())) == 3
    and all(compose_path(fiber, vertex, path) == normal_vertex
            for vertex, path in section_paths.items()),
)
naturality_words = section_naturality_words(fiber, presentation, section_paths)
naturality_trivial = sage_words_are_trivial(
    presentation, naturality_words, group_summary=forward_group
)
check(
    "all 111 section-naturality loops e;eta_t versus eta_s are nullhomotopic",
    len(naturality_trivial) == 111 and all(naturality_trivial),
)
check(
    "the finite fragment has null section loops but no topological contraction",
    forward_group["simplified_generators"] == 0
    and homology["H2_free_rank"] == 21,
    "pi1=1 but H2=Z^21 is an exact obstruction",
)


section("H. Negative controls for the historical endpoint and ambient fillers")

negative = negative_control_summary(fiber, cells, presentation)
check(
    "endpoint deduplication destroys 30 typed parallel occurrences",
    negative["faithful_edges"] == 111
    and negative["endpoint_dedup_edges"] == 81
    and negative["parallel_or_loop_excess"] == 30,
)
check(
    "endpoint deduplication changes the pre-attachment cycle rank 62 -> 32",
    negative["faithful_cycle_rank"] == 62
    and negative["endpoint_dedup_cycle_rank"] == 32,
)
check(
    "an ambient fundamental-cycle filler forces H1=0 by construction",
    negative["ambient_filler_count"] == 62
    and negative["ambient_H1_rank_by_construction"] == 0,
)
check(
    "35 ambient generator fillers are not boundaries of any single actual rewrite cell",
    negative["ambient_nonlaw_fillers"] == 35,
)
check(
    "boundary dedup happens not to merge this cell list (an honest negative result)",
    negative["faithful_cells"] == negative["endpoint_boundary_classes"] == 83
    and negative["faithful_H2_rank"] == negative["boundary_dedup_H2_rank"] == 21,
)


print("\n" + "=" * 78)
print(f"ALL {N_CHECKS} WORK-44 ASSERTIONS PASSED")
print("Exact restricted theorem: the complete 50-object x-fiber has 111 typed")
print("rewrite edges and 83 genuine branching cells; pi1=1 and H2=Z^21.")
print("All 111 section-naturality loops are nullhomotopic, but the actual")
print("finite 2-complex is not contractible. No higher coherence is claimed.")
print("No claim is made beyond the declared induced-fiber bounds.")
print("=" * 78)
