"""Experiment 64 -- exact persistent rewrite tower (Work 49).

This fail-fast experiment constructs the three declared finite ``x`` fibers

``U_(4,3) -> U_(5,3) -> U_(5,4)``

with stable occurrence keys and inherited genuine branching disks.  It checks
the cellular inclusion maps over ``ZZ``, their induced ``H1/H2`` persistence,
all exits that become internal, reversed enumeration, and a second valid join
policy.  The complexes stop in dimension two.  Persistent ``H2`` classes are
therefore recorded for Work 50 rather than filled by invented 3-cells.

Nothing here concerns an unrestricted fiber, global termination/confluence,
contractibility, pseudonaturality, finite derivation type, or all local
systems.
"""

from __future__ import annotations

from dataclasses import replace
from math import comb
from pathlib import Path
import sys

import sympy as sp

_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from apoly.polygraph import (
    X,
    compose_path,
    enumerate_universe,
    exact_eval,
    find_redexes,
)
from apoly.rewrite_tower import (
    DEFAULT_BOUNDS,
    build_policy_cells,
    build_rewrite_tower,
    build_tower_stage,
    endpoint_dedup_counts,
    persistence_summary,
    policy_comparison,
    rebuild_fiber_in_vertex_order,
    stable_boundary_key,
    stable_cell_key,
    stable_cell_witness,
    stable_edge_key,
    stable_exit_key,
)


N_CHECKS = 0


def check(label: str, condition: bool, detail: str = "") -> None:
    global N_CHECKS
    if not condition:
        raise AssertionError(label + (f": {detail}" if detail else ""))
    N_CHECKS += 1
    suffix = f" -- {detail}" if detail else ""
    print(f"  [PASS] {label}{suffix}", flush=True)


def rejects(label: str, exception: type[BaseException], action) -> None:
    try:
        action()
    except exception:
        check(label, True)
        return
    check(label, False, f"expected {exception.__name__}")


def section(title: str) -> None:
    print("\n" + "=" * 78, flush=True)
    print(title, flush=True)
    print("=" * 78, flush=True)


def coordinate_columns(matrix_) -> bool:
    """Every column is one positive coordinate vector."""
    return all(
        sum(abs(int(value)) for value in matrix_.column(column)) == 1
        and sum(int(value) for value in matrix_.column(column)) == 1
        for column in range(matrix_.ncols())
    )


section("A. Exact bounded census and genuine inherited 2-complexes")

nearest = build_rewrite_tower(join_policy="nearest")
expected = (
    # universe, vertices, edges, exits, cells, d1 rank, d2 rank, H2
    (383, 50, 111, 24, 83, 49, 62, 21),
    (1613, 179, 522, 97, 580, 178, 344, 236),
    (2279, 265, 770, 217, 845, 264, 506, 339),
)
observed = tuple(
    (
        len(stage.fiber.universe),
        len(stage.fiber.vertices),
        len(stage.fiber.edges),
        len(stage.fiber.exits),
        len(stage.cells),
        stage.homology["d1_rank"],
        stage.homology["d2_rank"],
        stage.homology["H2_free_rank"],
    )
    for stage in nearest.stages
)
check(
    "the three preliminary Audit-3 census rows are reproduced exactly",
    observed == expected,
    str(observed),
)
check(
    "direct exact evaluation independently recounts every complete x-fiber",
    all(
        sum(
            sp.expand(exact_eval(term) - exact_eval(X)) == 0
            for term in enumerate_universe(*bound)
        ) == len(stage.fiber.vertices)
        for bound, stage in zip(DEFAULT_BOUNDS, nearest.stages)
    ),
)
check(
    "every redex is independently recounted as one edge or one recorded exit",
    all(
        sum(len(find_redexes(term)) for term in stage.fiber.vertices)
        == len(stage.fiber.edges) + len(stage.fiber.exits)
        for stage in nearest.stages
    ),
)
check(
    "every unordered internal outgoing pair is represented by one genuine disk",
    all(
        sum(comb(len(stage.fiber.outgoing[vertex]), 2)
            for vertex in range(len(stage.fiber.vertices))) == len(stage.cells)
        for stage in nearest.stages
    ),
)
check(
    "all selected left/right paths compose to their recorded common targets",
    all(
        compose_path(stage.fiber, cell.branching.source, cell.left)
        == cell.common_target
        and compose_path(stage.fiber, cell.branching.source, cell.right)
        == cell.common_target
        for stage in nearest.stages for cell in stage.cells
    ),
)
check(
    "old branching disks are retained and only genuinely new disks are added",
    tuple((stage.inherited_cells, stage.new_cells) for stage in nearest.stages)
    == ((0, 83), (83, 497), (580, 265)),
)
fresh_recompute_changes = []
for source, target in zip(nearest.stages, nearest.stages[1:]):
    fresh_cells, fresh_unresolved = build_policy_cells(target.fiber, "nearest")
    fresh_by_key = {
        stable_cell_key(target.fiber, cell): cell for cell in fresh_cells
    }
    fresh_recompute_changes.append(sum(
        stable_cell_witness(source.fiber, source.cells[source_cell])
        != stable_cell_witness(target.fiber, fresh_by_key[key])
        for source_cell, key in enumerate(source.cell_keys)
    ))
    if fresh_unresolved:
        raise AssertionError("fresh larger-stage policy left a branching unresolved")
check(
    "fresh shortest recomputation happens to retain these chosen witnesses",
    tuple(fresh_recompute_changes) == (0, 0),
    (f"changed inherited witnesses={tuple(fresh_recompute_changes)}; "
     "an honest negative result, not a replacement for literal copying"),
)
check(
    "all three genuine cellular complexes satisfy d1*d2=0 over ZZ",
    all(stage.d1 * stage.d2 == 0 for stage in nearest.stages),
)


section("B. Stable occurrence identity survives a reversed enumeration")

reverse_rows = []
numeric_instability = []
for stage in nearest.stages:
    fiber = stage.fiber
    reverse = rebuild_fiber_in_vertex_order(fiber, tuple(reversed(fiber.vertices)))
    forward_edges = {stable_edge_key(fiber, edge) for edge in fiber.edges}
    reverse_edges = {stable_edge_key(reverse, edge) for edge in reverse.edges}
    forward_exits = {stable_exit_key(fiber, witness) for witness in fiber.exits}
    reverse_exits = {stable_exit_key(reverse, witness) for witness in reverse.exits}
    forward_cells, forward_unresolved = build_policy_cells(fiber, "nearest")
    reverse_cells, reverse_unresolved = build_policy_cells(reverse, "nearest")
    forward_by_key = {
        stable_cell_key(fiber, cell): (
            stable_cell_witness(fiber, cell), stable_boundary_key(fiber, cell)
        )
        for cell in forward_cells
    }
    reverse_by_key = {
        stable_cell_key(reverse, cell): (
            stable_cell_witness(reverse, cell), stable_boundary_key(reverse, cell)
        )
        for cell in reverse_cells
    }
    reverse_rows.append((
        set(fiber.vertices) == set(reverse.vertices),
        forward_edges == reverse_edges,
        forward_exits == reverse_exits,
        forward_by_key == reverse_by_key,
        not forward_unresolved and not reverse_unresolved,
    ))
    numeric_instability.append(
        {(edge.source, edge.target, edge.redex.label) for edge in fiber.edges}
        != {(edge.source, edge.target, edge.redex.label) for edge in reverse.edges}
    )

check(
    "vertex, edge, exit, full chosen-path, and boundary keys ignore enumeration",
    all(all(row) for row in reverse_rows),
)
check(
    "numeric endpoint/occurrence labels change under the reversed enumeration",
    all(numeric_instability),
    "unstable numeric ids are an explicit negative control",
)
check(
    "stable edge keys retain rule, constructor path, slot, and exact endpoints",
    all(
        key.occurrence_label == edge.redex.label
        and key.source == stage.fiber.vertices[edge.source]
        and key.target == stage.fiber.vertices[edge.target]
        for stage in nearest.stages
        for edge in stage.fiber.edges
        for key in (stable_edge_key(stage.fiber, edge),)
    ),
)


section("C. Explicit integral cellular inclusions and exit promotion")

first, second = nearest.comparisons
composite = nearest.composite
check(
    "vertex inclusion counts are independently the stable-key subset counts",
    tuple((len(item.vertex_map), item.f0.nrows())
          for item in nearest.comparisons)
    == ((50, 179), (179, 265))
    and all(
        set(source.fiber.vertices) <= set(target.fiber.vertices)
        for source, target in zip(nearest.stages, nearest.stages[1:])
    ),
)
check(
    "edge inclusion counts are independently the stable occurrence subsets",
    tuple((len(item.edge_map), item.f1.nrows())
          for item in nearest.comparisons)
    == ((111, 522), (522, 770))
    and all(
        set(source.edge_index) <= set(target.edge_index)
        for source, target in zip(nearest.stages, nearest.stages[1:])
    ),
)
check(
    "2-cell inclusion counts are independently the stable branching subsets",
    tuple((len(item.cell_map), item.f2.nrows())
          for item in nearest.comparisons)
    == ((83, 580), (580, 845))
    and all(
        set(source.cell_keys) <= set(target.cell_keys)
        for source, target in zip(nearest.stages, nearest.stages[1:])
    ),
)
check(
    "F0, F1, and F2 are literal injective coordinate maps",
    all(
        coordinate_columns(matrix_)
        for comparison in nearest.comparisons + (nearest.composite,)
        for matrix_ in (comparison.f0, comparison.f1, comparison.f2)
    ),
)
check(
    "both adjacent inclusions satisfy the two cellular chain-map equations",
    all(comparison.chain_map_ok for comparison in nearest.comparisons)
    and all(
        target.d1 * comparison.f1 == comparison.f0 * source.d1
        and target.d2 * comparison.f2 == comparison.f1 * source.d2
        for source, target, comparison in zip(
            nearest.stages, nearest.stages[1:], nearest.comparisons
        )
    ),
)
check(
    "the direct U_(4,3)->U_(5,4) maps equal the two-step composites",
    nearest.functorial_chain_maps
    and second.f0 * first.f0 == composite.f0
    and second.f1 * first.f1 == composite.f1
    and second.f2 * first.f2 == composite.f2,
)
check(
    "each retained disk has literally the same ordered paths and signed boundary",
    all(
        stable_cell_witness(source.fiber, source.cells[source_cell])
        == stable_cell_witness(target.fiber, target.cells[target_cell])
        and stable_boundary_key(source.fiber, source.cells[source_cell])
        == stable_boundary_key(target.fiber, target.cells[target_cell])
        for source, target, comparison in zip(
            nearest.stages, nearest.stages[1:], nearest.comparisons
        )
        for source_cell, target_cell in enumerate(comparison.cell_map)
    ),
)
check(
    "exactly 18 U_(4,3) exits become internal at U_(5,3), while six remain exits",
    len(first.became_internal) == 18 and len(first.remained_exits) == 6,
)
check(
    "no U_(5,3) exit is absorbed by constructor growth alone",
    len(second.became_internal) == 0 and len(second.remained_exits) == 97,
)
check(
    "every promoted or retained exit is found by its full occurrence key",
    all(key in nearest.stages[1].edge_index for key in first.became_internal)
    and all(
        key in {stable_exit_key(nearest.stages[1].fiber, witness)
                for witness in nearest.stages[1].fiber.exits}
        for key in first.remained_exits
    ),
)


section("D. Exact integral H1/H2 persistence and retained old representatives")

persistence = persistence_summary(nearest)
check(
    "integral homology is H0=Z, H1=0 and H2=Z^(21,236,339)",
    all(stage.homology["H0_free_rank"] == 1 for stage in nearest.stages)
    and persistence["H1_free_ranks"] == (0, 0, 0)
    and persistence["H2_free_ranks"] == (21, 236, 339)
    and all(not stage.homology["H1_torsion"] for stage in nearest.stages),
)
check(
    "the two H2 maps have full source ranks 21 and 236",
    persistence["H2_map_ranks"] == (21, 236)
    and first.h2_injective and second.h2_injective,
)
check(
    "the exact H2 inclusions are primitive with all Smith factors one",
    first.h2_primitive and second.h2_primitive
    and set(first.h2_smith_diagonal) == {1}
    and set(second.h2_smith_diagonal) == {1}
    and persistence["H2_cokernel_torsion"] == ((), ()),
)
check(
    "the successive integral H2 cokernels are free of ranks 215 and 103",
    persistence["H2_cokernel_free_ranks"] == (215, 103),
)
check(
    "retained source bases have 21 and 236 explicit integral 2-cycles",
    nearest.stages[0].h2_basis_matrix.dimensions() == (21, 83)
    and nearest.stages[1].h2_basis_matrix.dimensions() == (236, 580)
    and nearest.stages[0].d2 * nearest.stages[0].h2_basis_matrix.transpose() == 0
    and nearest.stages[1].d2 * nearest.stages[1].h2_basis_matrix.transpose() == 0,
)
check(
    "explicit target-cell image matrices reconstruct both source H2 bases",
    first.h2_map.matrix_from_rows(list(first.cell_map))
    == nearest.stages[0].h2_basis_matrix.transpose()
    and second.h2_map.matrix_from_rows(list(second.cell_map))
    == nearest.stages[1].h2_basis_matrix.transpose(),
)
check(
    "all 21 old representatives remain independent through the final bound",
    composite.h2_map.matrix_from_rows(list(composite.cell_map))
    == nearest.stages[0].h2_basis_matrix.transpose()
    and second.f2 * first.h2_map == composite.h2_map
    and nearest.functorial_h2_map,
)
check(
    "the derived field barcode has births 21, 215, and 103 with no deaths",
    persistence["H2_births"] == (21, 215, 103)
    and persistence["H2_field_intervals"] == (
        ("U_(4,3)", "U_(5,4)", 21),
        ("U_(5,3)", "U_(5,4)", 215),
        ("U_(5,4)", "U_(5,4)", 103),
    ),
)
check(
    "Work 49 adds no 3-cells and kills no H2 class by a fabricated filler",
    persistence["C3_cell_counts"] == (0, 0, 0)
    and persistence["H2_deaths_by_3cells"] == 0,
)


section("E. A second genuine join choice gives the same persistence ranks")

normal = build_rewrite_tower(
    join_policy="normal", retain_h2_representatives=False
)
choice_rows = policy_comparison(nearest, normal)
check(
    "nearest and normal policies use exactly the same stable branching cells",
    all(
        set(left.cell_keys) == set(right.cell_keys)
        for left, right in zip(nearest.stages, normal.stages)
    ),
)
check(
    "the two valid policies genuinely choose different disk boundaries",
    tuple(row["different_chosen_boundaries"] for row in choice_rows)
    == (81, 578, 843),
)
check(
    "every normal-policy path is an actual parallel rewrite path",
    all(
        compose_path(stage.fiber, cell.branching.source, cell.left)
        == cell.common_target
        and compose_path(stage.fiber, cell.branching.source, cell.right)
        == cell.common_target
        for stage in normal.stages for cell in stage.cells
    ),
)
check(
    "both join choices have the same exact H1/H2 stage ranks",
    all(
        row["first_H1"] == row["second_H1"] == 0
        and row["first_H2"] == row["second_H2"]
        for row in choice_rows
    ),
)
check(
    "the second policy independently satisfies every cellular comparison map",
    normal.functorial_chain_maps
    and all(comparison.chain_map_ok for comparison in normal.comparisons)
    and tuple(comparison.h2_rank for comparison in normal.comparisons)
    == (21, 236),
)


section("F. Endpoint and deduplication negative controls")

negative = tuple(endpoint_dedup_counts(stage) for stage in nearest.stages)
check(
    "endpoint-only edge identity deletes 30, 160, and 211 occurrences",
    tuple((row["faithful_edges"], row["endpoint_edges"]) for row in negative)
    == ((111, 81), (522, 362), (770, 559)),
)
check(
    "endpoint-only branching identity deletes 21, 218, and 286 genuine disks",
    tuple((row["faithful_cells"], row["endpoint_cells"]) for row in negative)
    == ((83, 62), (580, 362), (845, 559)),
)
check(
    "boundary deduplication happens not to merge these selected disks",
    tuple((row["faithful_cells"], row["boundary_classes"]) for row in negative)
    == ((83, 83), (580, 580), (845, 845)),
    "an honest negative result, not permission to discard cell identity",
)
check(
    "rule occurrence multiplicities survive even when endpoints coincide",
    all(row["faithful_edges"] > row["endpoint_edges"] for row in negative),
)


section("G. Malformed-input and policy-mixing controls")

rejects(
    "a one-coordinate grammar bound is rejected before enumeration",
    ValueError,
    lambda: build_rewrite_tower(bounds=((4,), (5, 3), (5, 4))),
)
rejects(
    "boolean bound coordinates are rejected rather than coerced to integers",
    ValueError,
    lambda: build_rewrite_tower(bounds=((True, 3), (5, 3), (5, 4))),
)
rejects(
    "nonintegral bound coordinates are rejected before enumeration",
    ValueError,
    lambda: build_rewrite_tower(bounds=((4.0, 3), (5, 3), (5, 4))),
)
rejects(
    "a nonnested stage order is rejected",
    ValueError,
    lambda: build_rewrite_tower(bounds=((5, 3), (4, 3), (5, 4))),
)
rejects(
    "an unknown join policy is rejected before constructing a stage",
    ValueError,
    lambda: build_rewrite_tower(join_policy="nearest-ish"),
)
rejects(
    "the H2-retention switch rejects truthy non-booleans",
    TypeError,
    lambda: build_rewrite_tower(retain_h2_representatives="yes"),
)
rejects(
    "a negative numeric edge alias cannot forge a stable occurrence key",
    ValueError,
    lambda: stable_edge_key(nearest.stages[0].fiber, -1),
)
rejects(
    "a boolean numeric edge alias cannot forge a stable occurrence key",
    TypeError,
    lambda: stable_edge_key(nearest.stages[0].fiber, True),
)
rejects(
    "a vertex order with an omitted/duplicate term is rejected",
    ValueError,
    lambda: rebuild_fiber_in_vertex_order(
        nearest.stages[0].fiber,
        nearest.stages[0].fiber.vertices[:-1]
        + (nearest.stages[0].fiber.vertices[0],),
    ),
)
rejects(
    "a parent disk policy cannot be mislabeled as a different child policy",
    ValueError,
    lambda: build_tower_stage(
        (5, 3), "normal", parent=nearest.stages[0], retain_h2_basis=False
    ),
)
rejects(
    "a malformed disk cannot swap in a path from the other occurrence",
    ValueError,
    lambda: stable_cell_witness(
        nearest.stages[0].fiber,
        replace(
            nearest.stages[0].cells[0],
            left=nearest.stages[0].cells[0].right,
        ),
    ),
)


print("\n" + "=" * 78, flush=True)
print(f"ALL {N_CHECKS} WORK-49 ASSERTIONS PASSED", flush=True)
print("Exact finite module: H1=0 and H2 ranks 21 -> 236 -> 339;", flush=True)
print("both H2 maps are primitive injections, with births 21, 215, 103.", flush=True)
print("The 21 old classes survive to U_(5,4); 18 old exits become internal.", flush=True)
print("No 3-cells, unrestricted coherence, FDT, or global claim is made.", flush=True)
print("=" * 78, flush=True)
