"""Experiment 65 -- natural 3-cells on the persistent rewrite tower.

The experiment builds deterministic normal sections on the stable Work-49
cell model.  Every edge filler is recursively pasted from an actual
occurrence-branching disk, and every candidate 3-boundary is the comparison
of those induced fillers around one genuine 2-cell.  Only nondegenerate
natural comparisons are attached.  Raw vectors in the cellular kernel are
never accepted as 3-cell witnesses.

All conclusions are exact statements about ``U_(4,3)``, ``U_(5,3)``, and
``U_(5,4)``.  The experiment does not assert global coherent normalization or
finite derivation type.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
from pathlib import Path
import sys

_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from sage.all import ZZ, identity_matrix, matrix, vector

from apoly.polygraph import X, chain_matrices, compose_path, directed_topological_order
from apoly.polygraph3 import (
    NaturalSphere,
    NormalPathWitness,
    attach_natural_spheres,
    build_natural_three_complex,
    build_natural_three_tower,
    build_normal_section,
    coherence_summary,
    compare_normal_sections,
    gauge_twisted_complex,
    natural_filling,
    remove_one_three_cell,
    validate_edge_fillers,
    validate_natural_sphere,
    validate_normal_section,
)
from apoly.rewrite_tower import (
    RewriteTowerStage,
    build_policy_cells,
    build_rewrite_tower,
    rebuild_fiber_in_vertex_order,
    stable_cell_key,
    stable_cell_witness,
    stable_edge_key,
    stable_path_key,
)


N_CHECKS = 0


def section(title: str) -> None:
    print("\n" + "=" * 78, flush=True)
    print(title, flush=True)
    print("=" * 78, flush=True)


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


def signed_counter(values) -> dict:
    return {key: value for key, value in values.items() if value}


def independent_edge_loop(stage, section_, edge_key) -> dict:
    result = Counter({edge_key: 1})
    for key in section_.path_map[edge_key.target]:
        result[key] += 1
    for key in section_.path_map[edge_key.source]:
        result[key] -= 1
    return signed_counter(result)


def independent_cell_boundary(stage, stable_chain) -> dict:
    result = Counter()
    for cell_key, coefficient in stable_chain:
        cell = stage.cells[stage.cell_index[cell_key]]
        for signed in cell.boundary:
            key = stable_edge_key(stage.fiber, abs(signed) - 1)
            result[key] += coefficient if signed > 0 else -coefficient
    return signed_counter(result)


def _add_index_chain(target: dict[int, int], source: dict[int, int], scale: int) -> None:
    """Small independent sparse-chain helper used only by this review gate."""

    for index, coefficient in source.items():
        target[index] = target.get(index, 0) + scale * coefficient
        if target[index] == 0:
            del target[index]


def independent_normal_paths(stage, choice, inherited=None):
    """Reconstruct the stable lex section without using ``polygraph3`` builders."""

    if choice not in ("lex-first", "lex-last"):
        raise ValueError("independent section choice must be lex-first or lex-last")
    inherited = {} if inherited is None else dict(inherited)
    if not set(inherited) <= set(stage.fiber.vertices):
        raise ValueError("independent inherited section left the target fiber")
    paths = {}
    normal = stage.fiber.vertex_index[X]
    reverse = choice == "lex-last"
    for vertex_id in reversed(directed_topological_order(stage.fiber)):
        term = stage.fiber.vertices[vertex_id]
        if term == X:
            path = ()
        elif term in inherited:
            path = inherited[term]
        else:
            outgoing = sorted(
                stage.fiber.outgoing[vertex_id],
                key=lambda edge_id: repr(stable_edge_key(stage.fiber, edge_id)),
                reverse=reverse,
            )
            if not outgoing:
                raise AssertionError("independent section found a nonnormal sink")
            first_edge = stable_edge_key(stage.fiber, outgoing[0])
            if first_edge.target not in paths:
                raise AssertionError("independent section violated topological recursion")
            path = (first_edge,) + paths[first_edge.target]
        edge_ids = tuple(stage.edge_index[key] for key in path)
        if compose_path(stage.fiber, vertex_id, edge_ids) != normal:
            raise AssertionError("independent section path does not reach x")
        paths[term] = path
    return paths


def independent_contraction(stage, paths):
    """Rebuild ``H``, all comparison spheres, and ``d3`` from stable disks.

    This code intentionally does not call the production edge-filler or sphere
    constructors.  Its only inputs are a Work-49 stage and the independently
    reconstructed stable normal paths.
    """

    pair_map = {}
    for cell in stage.cells:
        first = stable_edge_key(stage.fiber, cell.branching.first)
        second = stable_edge_key(stage.fiber, cell.branching.second)
        pair = frozenset((first, second))
        if len(pair) != 2 or pair in pair_map:
            raise AssertionError("independent branching-pair map is not faithful")
        pair_map[pair] = cell
    expected_pairs = sum(
        len(stage.fiber.outgoing[source])
        * (len(stage.fiber.outgoing[source]) - 1) // 2
        for source in range(len(stage.fiber.vertices))
    )
    if len(pair_map) != expected_pairs:
        raise AssertionError("independent reconstruction lacks a branching disk")

    cell_boundaries = []
    for cell in stage.cells:
        boundary = {}
        for signed in cell.boundary:
            edge_id = abs(signed) - 1
            boundary[edge_id] = boundary.get(edge_id, 0) + (
                1 if signed > 0 else -1
            )
            if boundary[edge_id] == 0:
                del boundary[edge_id]
        cell_boundaries.append(boundary)

    fillers = {}
    for vertex_id in reversed(directed_topological_order(stage.fiber)):
        for edge_id in sorted(
            stage.fiber.outgoing[vertex_id],
            key=lambda value: repr(stable_edge_key(stage.fiber, value)),
        ):
            edge = stage.fiber.edges[edge_id]
            edge_key = stable_edge_key(stage.fiber, edge_id)
            source = stage.fiber.vertices[edge.source]
            chosen = paths[source][0]
            chain = {}
            if edge_key != chosen:
                cell = pair_map[frozenset((edge_key, chosen))]
                first = stable_edge_key(stage.fiber, cell.branching.first)
                second = stable_edge_key(stage.fiber, cell.branching.second)
                if first == edge_key and second == chosen:
                    orientation = 1
                    edge_tail = stable_path_key(stage.fiber, cell.left[1:])
                    chosen_tail = stable_path_key(stage.fiber, cell.right[1:])
                elif second == edge_key and first == chosen:
                    orientation = -1
                    edge_tail = stable_path_key(stage.fiber, cell.right[1:])
                    chosen_tail = stable_path_key(stage.fiber, cell.left[1:])
                else:
                    raise AssertionError("independent pair map changed orientation")
                chain[cell.id] = orientation
                for dependency in edge_tail:
                    _add_index_chain(chain, fillers[dependency], -1)
                for dependency in chosen_tail:
                    _add_index_chain(chain, fillers[dependency], 1)

            boundary = {}
            for cell_id, coefficient in chain.items():
                _add_index_chain(boundary, cell_boundaries[cell_id], coefficient)
            loop = {edge_id: 1}
            for key in paths[stage.fiber.vertices[edge.target]]:
                loop_id = stage.edge_index[key]
                loop[loop_id] = loop.get(loop_id, 0) + 1
                if loop[loop_id] == 0:
                    del loop[loop_id]
            for key in paths[source]:
                loop_id = stage.edge_index[key]
                loop[loop_id] = loop.get(loop_id, 0) - 1
                if loop[loop_id] == 0:
                    del loop[loop_id]
            if boundary != loop:
                raise AssertionError("independent edge filler has the wrong boundary")
            fillers[edge_key] = chain

    h = matrix(ZZ, len(stage.cells), len(stage.fiber.edges))
    for edge in stage.fiber.edges:
        for row, coefficient in fillers[stable_edge_key(stage.fiber, edge)].items():
            h[row, edge.id] = coefficient

    sphere_vectors = []
    for cell in stage.cells:
        chain = {cell.id: 1}
        for edge_key in stable_path_key(stage.fiber, cell.left):
            _add_index_chain(chain, fillers[edge_key], -1)
        for edge_key in stable_path_key(stage.fiber, cell.right):
            _add_index_chain(chain, fillers[edge_key], 1)
        sphere_vectors.append(vector(
            ZZ, [chain.get(index, 0) for index in range(len(stage.cells))]
        ))
    projector = matrix(ZZ, sphere_vectors).transpose()
    attached_indices = tuple(
        index for index, value in enumerate(sphere_vectors) if value
    )
    d3 = projector.matrix_from_columns(attached_indices)
    return {
        "paths": paths,
        "fillers": fillers,
        "homotopy": h,
        "projector": projector,
        "attached_indices": attached_indices,
        "d3": d3,
    }


def independent_inclusion_d3(source, target, comparison):
    """Coordinate inclusion on independently reconstructed stable 3-cells."""

    target_by_key = {
        target["stage"].cell_keys[index]: position
        for position, index in enumerate(target["attached_indices"])
    }
    result = matrix(
        ZZ, len(target["attached_indices"]), len(source["attached_indices"])
    )
    for source_position, source_index in enumerate(source["attached_indices"]):
        key = source["stage"].cell_keys[source_index]
        result[target_by_key[key], source_position] = 1
    if target["d3"] * result != comparison.f2 * source["d3"]:
        raise AssertionError("independent stable 3-cell inclusion is not a chain map")
    return result


section("A. Natural occurrence-level van Kampen fillers")

rewrite_tower = build_rewrite_tower(
    join_policy="nearest", retain_h2_representatives=True
)
first = build_natural_three_tower(rewrite_tower, "lex-first")
summary = coherence_summary(first)
check(
    "the natural construction covers the three declared Work-49 stages",
    summary["bounds"] == ((4, 3), (5, 3), (5, 4)),
)
check(
    "one spherical comparison is retained for every genuine 2-cell",
    summary["candidate_counts"] == (83, 580, 845),
    str(summary["candidate_counts"]),
)
check(
    "only nondegenerate natural spheres are attached",
    summary["attached_3cell_counts"] == (21, 236, 339),
    str(summary["attached_3cell_counts"]),
)
check(
    "degenerate comparisons are retained but do not manufacture H3",
    summary["degenerate_candidate_counts"] == (62, 344, 506),
    str(summary["degenerate_candidate_counts"]),
)
check(
    "every stable normal path replays all the way to x",
    all(
        compose_path(
            item.stage.fiber,
            item.stage.fiber.vertex_index[entry.source],
            tuple(item.stage.edge_index[key] for key in entry.path),
        ) == item.stage.fiber.vertex_index[item.section.normal]
        for item in first.complexes for entry in item.section.entries
    ),
)
check(
    "the number of zero edge fillers is exactly the normal-section tree size",
    tuple(sum(not filler.two_chain for filler in item.fillers)
          for item in first.complexes) == (49, 178, 264),
)
check(
    "all other edge fillers name an actual branching cell and full witness",
    all(
        filler.branching_cell in item.stage.cell_index
        and filler.branching_witness == stable_cell_witness(
            item.stage.fiber,
            item.stage.cells[item.stage.cell_index[filler.branching_cell]],
        )
        and filler.orientation in (-1, 1)
        for item in first.complexes for filler in item.fillers
        if filler.two_chain
    ),
)
check(
    "an independent sparse expansion verifies every edge-filler boundary",
    all(
        independent_cell_boundary(item.stage, filler.two_chain)
        == independent_edge_loop(item.stage, item.section, filler.edge)
        for item in first.complexes for filler in item.fillers
    ),
)
check(
    "the public filler replayer accepts all recursively generated witnesses",
    all(validate_edge_fillers(item.stage, item.section, item.fillers)
        for item in first.complexes),
)
check(
    "every candidate retains the source disk and its two ordered stable paths",
    all(
        candidate.cell_witness == stable_cell_witness(item.stage.fiber, cell)
        and candidate.cell == stable_cell_key(item.stage.fiber, cell)
        for item in first.complexes
        for candidate, cell in zip(item.candidates, item.stage.cells)
    ),
)
check(
    "an independent sparse expansion makes every comparison spherical",
    all(not independent_cell_boundary(item.stage, candidate.two_chain)
        for item in first.complexes for candidate in item.candidates),
)


section("B. Integral projector, homology, and persistent fillings")

check(
    "the van Kampen shadow gives P = I - H d2 exactly over ZZ",
    all(
        item.candidate_projector
        == identity_matrix(ZZ, len(item.stage.cells))
        - item.homotopy_matrix * item.stage.d2
        for item in first.complexes
    ),
)
check(
    "each candidate projector is an idempotent onto cycles",
    all(
        item.candidate_projector * item.candidate_projector
        == item.candidate_projector
        and item.stage.d2 * item.candidate_projector == 0
        for item in first.complexes
    ),
)
check(
    "every attached d3 satisfies d2*d3=0",
    all(item.stage.d2 * item.d3 == 0 for item in first.complexes),
)
check(
    "private unit coordinates prove integral independence and spanning",
    all(
        all(
            int(item.d3[source_coordinate, column])
            == (1 if row == column else 0)
            for row, source_coordinate in enumerate(item.attached_candidate_indices)
            for column in range(len(item.attached))
        )
        for item in first.complexes
    ),
)
check(
    "the attached finite 3-complexes have exact integral H2=H3=0",
    summary["H2_free_ranks"] == (0, 0, 0)
    and summary["H3_free_ranks"] == (0, 0, 0)
    and summary["all_integral_torsion"] == (((), ()), ((), ()), ((), ())),
)
check(
    "all adjacent natural projectors and 3-boundaries are cellular",
    all(
        comparison.projector_natural and comparison.chain_map_ok
        for comparison in first.comparisons
    ),
)
check(
    "normal paths, edge pastings, and candidates persist literally by stable key",
    all(
        comparison.section_paths_retained
        and comparison.edge_fillers_retained
        and comparison.candidates_retained
        for comparison in first.comparisons
    ),
)
check(
    "the direct natural 3-cell inclusion equals the two-step composite",
    first.functorial_f3,
)

old_basis = rewrite_tower.stages[0].h2_basis_matrix
if old_basis is None:
    raise AssertionError("Work-49 old H2 representatives were not retained")
old_fillings = tuple(
    natural_filling(first.complexes[0], old_basis.row(index))
    for index in range(old_basis.nrows())
)
check(
    "all 21 original persistent H2 representatives have exact natural fillings",
    len(old_fillings) == 21
    and all(filling.three_chain for filling in old_fillings),
)
first_images = rewrite_tower.comparisons[0].f2 * old_basis.transpose()
final_images = rewrite_tower.composite.f2 * old_basis.transpose()
check(
    "the same 21 classes are naturally filled after both tower inclusions",
    all(
        natural_filling(first.complexes[1], first_images.column(index)).three_chain
        and natural_filling(first.complexes[2], final_images.column(index)).three_chain
        for index in range(21)
    ),
)
check(
    "there is no unclassified persistent quotient class in the full attachment",
    all(item.homology["H2_free_rank"] == 0
        and item.homology["H2_torsion"] == ()
        for item in first.complexes),
    "every cycle z is filled by the literal identity z=Pz",
)


section("C. Independent stable-lex contraction and integral lattice audit")

independent_first = []
inherited_paths = None
for stage, produced in zip(rewrite_tower.stages, first.complexes):
    paths = independent_normal_paths(stage, "lex-first", inherited_paths)
    audit = independent_contraction(stage, paths)
    audit["stage"] = stage
    independent_first.append(audit)
    inherited_paths = paths
independent_first = tuple(independent_first)

check(
    "an independent stable-key recursion reproduces every lex-first normal path",
    all(audit["paths"] == produced.section.path_map
        for audit, produced in zip(independent_first, first.complexes)),
)
check(
    "the independently pasted branching disks reproduce H occurrence-by-occurrence",
    all(audit["homotopy"] == produced.homotopy_matrix
        for audit, produced in zip(independent_first, first.complexes)),
)
check(
    "independent spherical comparison chains reproduce P and the attached d3",
    all(
        audit["projector"] == produced.candidate_projector
        and audit["attached_indices"] == produced.attached_candidate_indices
        and audit["d3"] == produced.d3
        for audit, produced in zip(independent_first, first.complexes)
    ),
)
check(
    "the independent matrices satisfy the full integral contraction identities",
    all(
        audit["projector"]
        == identity_matrix(ZZ, len(audit["stage"].cells))
        - audit["homotopy"] * audit["stage"].d2
        and audit["stage"].d2 * audit["homotopy"] * audit["stage"].d2
        == audit["stage"].d2
        and audit["stage"].d2 * audit["projector"] == 0
        and audit["projector"]**2 == audit["projector"]
        for audit in independent_first
    ),
)
check(
    "im(P)=ker(d2) integrally and ker(P)=im(H*d2) at all three bounds",
    all(
        audit["projector"].rank()
        == audit["stage"].homology["H2_free_rank"]
        and (identity_matrix(ZZ, len(audit["stage"].cells))
             - audit["projector"]).rank()
        == audit["stage"].homology["d2_rank"]
        and identity_matrix(ZZ, len(audit["stage"].cells))
        - audit["projector"] == audit["homotopy"] * audit["stage"].d2
        and audit["projector"] * (
            identity_matrix(ZZ, len(audit["stage"].cells))
            - audit["projector"]
        ) == 0
        and audit["stage"].d2 * (
            identity_matrix(ZZ, len(audit["stage"].cells))
            - audit["projector"]
        ) == audit["stage"].d2
        for audit in independent_first
    ),
    "for every integral cycle z, Pz=z-H*d2*z=z; I-P=H*d2 projects onto ker(P)",
)
check(
    "private source coordinates make every independent sphere basis primitive",
    all(
        all(
            audit["d3"][source_index, column]
            == (1 if row == column else 0)
            for row, source_index in enumerate(audit["attached_indices"])
            for column in range(audit["d3"].ncols())
        )
        and audit["stage"].d2 * audit["d3"] == 0
        and audit["d3"].rank() == audit["d3"].ncols()
        for audit in independent_first
    ),
)

independent_f3 = tuple(
    independent_inclusion_d3(
        independent_first[index], independent_first[index + 1], comparison
    )
    for index, comparison in enumerate(rewrite_tower.comparisons)
)
direct_independent_f3 = independent_inclusion_d3(
    independent_first[0], independent_first[2], rewrite_tower.composite
)
check(
    "H, P, and d3 are independently natural under both stable inclusions",
    all(
        target["homotopy"] * comparison.f1
        == comparison.f2 * source["homotopy"]
        and target["projector"] * comparison.f2
        == comparison.f2 * source["projector"]
        and target["d3"] * f3 == comparison.f2 * source["d3"]
        for source, target, comparison, f3 in zip(
            independent_first,
            independent_first[1:],
            rewrite_tower.comparisons,
            independent_f3,
        )
    ),
)
check(
    "the independently reconstructed F3 inclusion is strictly functorial",
    independent_f3[1] * independent_f3[0] == direct_independent_f3,
)

old_cycle_images = (
    old_basis.transpose(),
    rewrite_tower.comparisons[0].f2 * old_basis.transpose(),
    rewrite_tower.composite.f2 * old_basis.transpose(),
)
check(
    "all 21 old integral classes lie in each independently reconstructed d3 image",
    all(
        audit["d3"] * vector(
            ZZ, [cycles[index, column]
                 for index in audit["attached_indices"]]
        ) == cycles.column(column)
        and any(cycles[index, column]
                for index in audit["attached_indices"])
        for audit, cycles in zip(independent_first, old_cycle_images)
        for column in range(21)
    ),
)
check(
    "every possible one-sphere deletion has its explicit primitive coordinate dual",
    all(
        audit["d3"][source_index, column]
        == (1 if row == column else 0)
        for audit in independent_first
        for row, source_index in enumerate(audit["attached_indices"])
        for column in range(audit["d3"].ncols())
    ),
    "the source-coordinate dual kills every retained column and detects the omitted one",
)


section("D. Alternate normal sections")

last = build_natural_three_tower(rewrite_tower, "lex-last")
changed_paths = tuple(
    sum(left.section.path_map[term] != right.section.path_map[term]
        for term in left.section.path_map)
    for left, right in zip(first.complexes, last.complexes)
)
check(
    "lex-last is a genuinely different normal-section control",
    changed_paths == (42, 163, 247),
    f"changed paths={changed_paths}",
)
check(
    "the alternate section changes every displayed d3 matrix",
    all(left.d3 != right.d3
        for left, right in zip(first.complexes, last.complexes)),
)
section_comparisons = tuple(
    compare_normal_sections(left, right)
    for left, right in zip(first.complexes, last.complexes)
)
check(
    "exact inverse integer changes of basis identify both boundary modules",
    all(item.unimodular and item.same_boundary_module
        for item in section_comparisons),
)
check(
    "lex-last independently gives the same integral H2/H3 classification",
    coherence_summary(last)["H2_free_ranks"] == (0, 0, 0)
    and coherence_summary(last)["H3_free_ranks"] == (0, 0, 0),
)
check(
    "the alternate normal sections are themselves stable through the tower",
    all(item.chain_map_ok and item.candidates_retained
        for item in last.comparisons),
)

independent_last = []
inherited_paths = None
for stage, produced in zip(rewrite_tower.stages, last.complexes):
    paths = independent_normal_paths(stage, "lex-last", inherited_paths)
    audit = independent_contraction(stage, paths)
    audit["stage"] = stage
    independent_last.append(audit)
    inherited_paths = paths
independent_last = tuple(independent_last)
check(
    "the independent recursion also reproduces every lex-last H, P, and d3",
    all(
        audit["paths"] == produced.section.path_map
        and audit["homotopy"] == produced.homotopy_matrix
        and audit["projector"] == produced.candidate_projector
        and audit["d3"] == produced.d3
        for audit, produced in zip(independent_last, last.complexes)
    ),
)
check(
    "lex-first and lex-last independently span the same integral cycle lattice",
    all(
        all(
            right["d3"] * vector(
                ZZ, [left["d3"][index, column]
                     for index in right["attached_indices"]]
            ) == left["d3"].column(column)
            for column in range(left["d3"].ncols())
        )
        and all(
            left["d3"] * vector(
                ZZ, [right["d3"][index, column]
                     for index in left["attached_indices"]]
            ) == right["d3"].column(column)
            for column in range(right["d3"].ncols())
        )
        for left, right in zip(independent_first, independent_last)
    ),
)


section("E. Selected twisted H2/H3")

twisted = tuple(gauge_twisted_complex(item) for item in first.complexes)
check(
    "the selected sign transports are nonconstant on edges",
    tuple(item.negative_transport_edges for item in twisted) == (42, 301, 335),
)
check(
    "the sign transport has equal holonomy around every genuine 2-cell",
    all(item.cell_holonomy_trivial for item in twisted),
)
check(
    "all twisted chain products vanish exactly",
    all(item.d1 * item.d2 == 0 and item.d2 * item.d3 == 0
        for item in twisted),
)
check(
    "the gauge-conjugate local systems have exact H2=H3=0",
    all(
        item.homology["H2_free_rank"] == 0
        and item.homology["H3_free_rank"] == 0
        and item.homology["gauge_equivalent_to_ordinary"]
        for item in twisted
    ),
    "the connection is explicitly holonomy-trivial, not a claimed character scan",
)


section("F. Remove-one and malformed-witness controls")

removed = tuple(remove_one_three_cell(item) for item in first.complexes)
check(
    "removing one natural 3-cell leaves exact H2=ZZ and H3=0",
    all(
        item.homology["H2_free_rank"] == 1
        and item.homology["H2_torsion"] == ()
        and item.homology["H3_free_rank"] == 0
        for item in removed
    ),
)
check(
    "a primitive dual cocycle separates every remove-one quotient class",
    all(
        item.dual_value == 1 and item.homology["exact_dual_obstruction"]
        for item in removed
    ),
)
check(
    "the duals annihilate every retained boundary and detect the omitted one",
    all(
        all(
            sum(item.dual_cocycle[row] * int(item.d3[row, column])
                for row in range(item.d3.nrows())) == 0
            for column in range(item.d3.ncols())
        )
        and sum(left * right for left, right in zip(
            item.dual_cocycle, item.quotient_generator
        )) == 1
        for item in removed
    ),
)
removed_last = tuple(
    remove_one_three_cell(item, item.attached[-1].cell)
    for item in first.complexes
)
check(
    "a different stable-key-last deletion has the same explicit dual obstruction",
    all(
        item.dual_value == 1
        and item.homology["H2_free_rank"] == 1
        and item.homology["H3_free_rank"] == 0
        and all(
            sum(item.dual_cocycle[row] * int(item.d3[row, column])
                for row in range(item.d3.nrows())) == 0
            for column in range(item.d3.ncols())
        )
        for item in removed_last
    ),
)

base = first.complexes[0]
nonzero_filler = next(item for item in base.fillers if item.two_chain)
forged_filler = replace(nonzero_filler, orientation=-nonzero_filler.orientation)
forged_fillers = tuple(
    forged_filler if item.edge == nonzero_filler.edge else item
    for item in base.fillers
)
rejects(
    "a malformed edge-pasting orientation is rejected",
    ValueError,
    lambda: validate_edge_fillers(base.stage, base.section, forged_fillers),
)
nonzero_sphere = base.attached[0]
forged_sphere = replace(nonzero_sphere, two_chain=())
rejects(
    "a malformed spherical cellular shadow is rejected",
    ValueError,
    lambda: validate_natural_sphere(
        base.stage, base.section, base.fillers, forged_sphere
    ),
)
used_by_sphere = set(nonzero_sphere.left_path) | set(nonzero_sphere.right_path)
unused_filler = next(item for item in base.fillers
                     if item.edge not in used_by_sphere)
foreign_key = replace(unused_filler.edge, rule=unused_filler.edge.rule + "-forged")
foreign_filler = replace(unused_filler, edge=foreign_key)
foreign_fillers = tuple(
    foreign_filler if item.edge == unused_filler.edge else item
    for item in base.fillers
)
rejects(
    "a foreign filler key outside the locally used sphere paths is rejected",
    ValueError,
    lambda: validate_natural_sphere(
        base.stage, base.section, foreign_fillers, nonzero_sphere
    ),
)
rejects(
    "the attachment API also rejects an incomplete/foreign filler family",
    ValueError,
    lambda: attach_natural_spheres(replace(base, fillers=foreign_fillers)),
)
rejects(
    "an arbitrary cellular kernel vector cannot be attached as a 3-cell",
    TypeError,
    lambda: attach_natural_spheres(base, (old_basis.row(0),)),
)
rejects(
    "a degenerate comparison cannot manufacture a free 3-generator",
    ValueError,
    lambda: attach_natural_spheres(
        base, (base.candidates[base.degenerate_candidate_indices[0]],)
    ),
)
rejects(
    "a natural sphere cannot be attached twice",
    ValueError,
    lambda: attach_natural_spheres(base, (nonzero_sphere, nonzero_sphere)),
)

entry = next(item for item in base.section.entries if item.source != base.section.normal)
bad_entry = NormalPathWitness(entry.source, ())
bad_section = replace(
    base.section,
    entries=tuple(
        bad_entry if item.source == entry.source else item
        for item in base.section.entries
    ),
)
rejects(
    "a malformed normal path is rejected by replay",
    ValueError,
    lambda: validate_normal_section(base.stage, bad_section),
)
noncycle_index = next(
    column for column in range(base.stage.d2.ncols())
    if base.stage.d2.column(column)
)
rejects(
    "a noncycle is rejected by the natural-filling API",
    ValueError,
    lambda: natural_filling(
        base,
        vector(
            ZZ,
            [1 if index == noncycle_index else 0
             for index in range(len(base.stage.cells))],
        ),
    ),
)
rejects(
    "an undeclared twisted gauge is rejected",
    ValueError,
    lambda: gauge_twisted_complex(base, "invented-character"),
)


section("G. Stable-key re-enumeration control")

original = rewrite_tower.stages[0]
reverse_fiber = rebuild_fiber_in_vertex_order(
    original.fiber, tuple(reversed(original.fiber.vertices))
)
reverse_cells, unresolved = build_policy_cells(reverse_fiber, "nearest")
if unresolved:
    raise AssertionError("reversed enumeration unexpectedly left a branching unresolved")
reverse_d1, reverse_d2 = chain_matrices(reverse_fiber, reverse_cells)
reverse_rank = reverse_d2.rank()
reverse_stage = RewriteTowerStage(
    bound=original.bound,
    join_policy="nearest",
    fiber=reverse_fiber,
    cells=reverse_cells,
    inherited_cells=0,
    new_cells=len(reverse_cells),
    homology={
        "chain_ok": reverse_d1 * reverse_d2 == 0,
        "d2_rank": reverse_rank,
        "H2_free_rank": len(reverse_cells) - reverse_rank,
    },
    d1=reverse_d1,
    d2=reverse_d2,
    h2_basis_matrix=None,
)
reverse_section = build_normal_section(reverse_stage, "lex-first")
reverse_complex = build_natural_three_complex(
    reverse_stage, reverse_section, choice="lex-first"
)
check(
    "stable normal paths ignore the reversed numeric vertex enumeration",
    reverse_section.entries == base.section.entries,
)
check(
    "stable recursive edge fillers ignore the reversed enumeration",
    {item.edge: item for item in reverse_complex.fillers}
    == {item.edge: item for item in base.fillers},
)
check(
    "stable natural sphere witnesses ignore the reversed enumeration",
    {item.cell: item for item in reverse_complex.candidates}
    == {item.cell: item for item in base.candidates},
)
check(
    "the reversed construction reproduces the integral 21-generator basis",
    len(reverse_complex.attached) == 21
    and reverse_complex.homology["H2_free_rank"] == 0
    and reverse_complex.homology["H3_free_rank"] == 0,
)


section("H. Scope boundary")

check(
    "the summary explicitly refuses global coherence and FDT claims",
    not summary["global_coherence_claimed"]
    and not summary["finite_derivation_type_claimed"],
)
check(
    "all attached generators are replayable natural spheres, never raw kernels",
    all(isinstance(sphere, NaturalSphere)
        for item in first.complexes for sphere in item.attached),
)

print(f"\nexp65: {N_CHECKS}/{N_CHECKS} checks passed", flush=True)
