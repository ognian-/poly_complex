"""Experiment 86 -- exact cluster/tropical/moduli bridge gate.

Run in Environment A::

    python experiments/exp86_cluster_moduli.py

The gate independently reconstructs all 105 labelled six-leaf trivalent
trees by leaf insertion, isolates the fourteen cyclic-planar types, replays
the exact Pluecker initial forms, reconstructs one associahedral real chamber,
and checks all fifteen retain-four cross-ratio maps.  The final comparison to
Works 55 and 65 is deliberately negative and narrow: it records the exact
failure of the declared chart-factorization trial and does not promote that
failure to a theorem about the full complex forgetful morphism.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
from itertools import combinations
from pathlib import Path
import sys

import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import cluster_moduli_bridge as cmb  # noqa: E402
from apoly import detour_dictionary as dd  # noqa: E402
from apoly import realization_monodromy as rm  # noqa: E402
from apoly import realization_scheme as rs  # noqa: E402


PASSED = 0
OPEN = "open-real-chamber-(1,infinity)"
ONE = "lambda=1"
INFINITY = "lambda=infinity"


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}")


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASSED
    if not bool(condition):
        raise AssertionError(f"{label}: {detail!r}")
    PASSED += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}")


def rejects(thunk, exception: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


# ---------------------------------------------------------------------------
# Independent finite combinatorics
# ---------------------------------------------------------------------------


Edge = tuple[int, int]
TreeGraph = tuple[Edge, ...]


def edge(left: int, right: int) -> Edge:
    return tuple(sorted((left, right)))  # type: ignore[return-value]


def insert_leaf(graph: TreeGraph, leaf: int) -> set[TreeGraph]:
    """Insert one labelled leaf by subdividing each edge in turn."""

    internal = leaf + 4  # centre is 6; inserted internal vertices are 7,8,9
    result = set()
    for old_edge in graph:
        left, right = old_edge
        new_edges = tuple(item for item in graph if item != old_edge) + (
            edge(left, internal), edge(right, internal), edge(leaf, internal),
        )
        result.add(tuple(sorted(new_edges)))
    return result


def independent_tree_graphs() -> tuple[tuple[int, ...], set[TreeGraph]]:
    graphs = {tuple(sorted((edge(0, 6), edge(1, 6), edge(2, 6))))}
    progression = [len(graphs)]
    for leaf in range(3, 6):
        graphs = {
            enlarged
            for graph in graphs
            for enlarged in insert_leaf(graph, leaf)
        }
        progression.append(len(graphs))
    return tuple(progression), graphs


def component_after_cut(graph: TreeGraph, start: int,
                        removed: Edge) -> set[int]:
    adjacency: dict[int, set[int]] = {}
    for current in graph:
        if current == removed:
            continue
        left, right = current
        adjacency.setdefault(left, set()).add(right)
        adjacency.setdefault(right, set()).add(left)
    seen = {start}
    frontier = [start]
    while frontier:
        vertex = frontier.pop()
        for neighbor in adjacency.get(vertex, set()):
            if neighbor not in seen:
                seen.add(neighbor)
                frontier.append(neighbor)
    return seen


def independent_canonical_split(side: set[int],
                                universe: tuple[int, ...] = tuple(range(6))
                                ) -> tuple[int, ...]:
    first = tuple(sorted(side))
    second = tuple(label for label in universe if label not in side)
    if len(first) < len(second):
        return first
    if len(second) < len(first):
        return second
    return min(first, second)


def split_system(graph: TreeGraph) -> tuple[tuple[int, ...], ...]:
    splits = []
    for current in graph:
        component = component_after_cut(graph, current[0], current)
        leaf_side = component & set(range(6))
        if 2 <= len(leaf_side) <= 4:
            splits.append(independent_canonical_split(leaf_side))
    return tuple(sorted(splits))


def independent_cyclic_split(split: tuple[int, ...]) -> bool:
    side = set(split)
    transitions = sum(
        ((index in side) != ((index + 1) % 6 in side))
        for index in range(6)
    )
    return transitions == 2


def independent_diagonals() -> tuple[tuple[int, int], ...]:
    return tuple(
        pair for pair in combinations(range(6), 2)
        if pair[1] != pair[0] + 1 and pair != (0, 5)
    )


def independent_diagonal_split(diagonal: tuple[int, int]) -> tuple[int, ...]:
    left, right = diagonal
    return independent_canonical_split(set(range(left, right)))


def independent_crosses(first: tuple[int, int],
                        second: tuple[int, int]) -> bool:
    if set(first) & set(second):
        return False
    a, b = first
    c, d = second
    return (a < c < b) != (a < d < b)


def independent_faces() -> tuple[tuple[tuple[int, int], ...], ...]:
    diagonals = independent_diagonals()
    return tuple(sorted(
        (
            subset
            for size in range(4)
            for subset in combinations(diagonals, size)
            if all(not independent_crosses(left, right)
                   for left, right in combinations(subset, 2))
        ),
        key=lambda item: (len(item), item),
    ))


# ---------------------------------------------------------------------------
# Independent exact algebra and boundary classification
# ---------------------------------------------------------------------------


def independent_initial_data(panel: cmb.InitialFormPanel):
    weights = dict(panel.weight_vector)
    rows = []
    for quadruple in combinations(range(6), 4):
        i, j, k, ell = quadruple
        terms = (
            ((i, j), (k, ell)),
            ((i, k), (j, ell)),
            ((i, ell), (j, k)),
        )
        term_weights = tuple(weights[a] + weights[b] for a, b in terms)
        minimum = min(term_weights)
        indices = tuple(index for index, value in enumerate(term_weights)
                        if value == minimum)
        positive = len(indices) >= 2 and {
            (1, -1, 1)[index] > 0 for index in indices
        } == {False, True}
        rows.append((quadruple, terms, term_weights, indices, positive))
    return tuple(rows)


def independent_boundary_image(
    fixed: tuple[tuple[int, int], ...],
    retained: tuple[int, int, int, int],
) -> tuple[str, tuple[int, ...]]:
    partitions = set()
    for diagonal in fixed:
        global_side = set(independent_diagonal_split(diagonal))
        restricted = global_side & set(retained)
        if len(restricted) == 2:
            partitions.add(independent_canonical_split(restricted, retained))
    if len(partitions) > 1:
        raise AssertionError("compatible splits induced two four-point nodes")
    if not partitions:
        return OPEN, tuple()
    partition = next(iter(partitions))
    side = set(partition)
    a, b, c, d = retained
    if side in ({a, b}, {c, d}):
        return ONE, partition
    if side in ({a, d}, {b, c}):
        return INFINITY, partition
    if side in ({a, c}, {b, d}):
        return "lambda=0", partition
    raise AssertionError("unknown four-point partition")


def expected_cross_ratios() -> dict[tuple[int, int, int, int], sp.Expr]:
    u, v, w = cmb.CHART_SYMBOLS
    return {
        (0, 1, 2, 3): u,
        (0, 1, 2, 4): v,
        (0, 1, 2, 5): w,
        (0, 1, 3, 4): v / u,
        (0, 1, 3, 5): w / u,
        (0, 1, 4, 5): w / v,
        (0, 2, 3, 4): (v - 1) / (u - 1),
        (0, 2, 3, 5): (w - 1) / (u - 1),
        (0, 2, 4, 5): (w - 1) / (v - 1),
        (0, 3, 4, 5): (u - w) / (u - v),
        (1, 2, 3, 4): u * (v - 1) / (v * (u - 1)),
        (1, 2, 3, 5): u * (w - 1) / (w * (u - 1)),
        (1, 2, 4, 5): v * (w - 1) / (w * (v - 1)),
        (1, 3, 4, 5): v * (u - w) / (w * (u - v)),
        (2, 3, 4, 5): (v - 1) * (u - w) / ((w - 1) * (u - v)),
    }


def independent_first_minor(potential: sp.Expr, coordinate: sp.Expr
                            ) -> tuple[tuple[str, str], sp.Expr] | None:
    for left, right in combinations(cmb.CHART_SYMBOLS, 2):
        minor = sp.factor(
            sp.diff(potential, left) * sp.diff(coordinate, right)
            - sp.diff(potential, right) * sp.diff(coordinate, left)
        )
        if minor != 0:
            return (str(left), str(right)), minor
    return None


print("Experiment 86 -- cluster/tropical/moduli bridge")


section("A. Triangulations, A3 clusters, and all labelled tree types")

cluster = cmb.cluster_tropical_certificate()
progression, graphs = independent_tree_graphs()
independent_systems = {split_system(graph) for graph in graphs}
module_systems = {tree.splits for tree in cluster.all_tree_types}
independent_planar = {
    system for system in independent_systems
    if all(independent_cyclic_split(split) for split in system)
}

check("A1 the frozen cluster/tree certificate verifies", cluster.verifies())
check("A2 leaf insertion independently gives 1,3,15,105 trees",
      progression == (1, 3, 15, 105), progression)
check("A3 all 105 insertion graphs have distinct maximal split systems",
      len(graphs) == len(independent_systems) == 105)
check("A4 the independent split systems equal the module census",
      independent_systems == module_systems)
check("A5 the six-leaf split-ray census is exactly 25",
      len(cmb.all_nontrivial_splits()) == 25)
check("A6 the independent circular-interval test isolates 14 trees",
      len(independent_planar) == 14)
check("A7 the independent planar trees equal the positive-tree rows",
      independent_planar
      == {tree.splits for tree in cluster.positive_tree_types})
check("A8 all fourteen hexagon triangulations and clusters are distinct",
      len(cluster.rows) == len({row.triangulation for row in cluster.rows})
      == len({row.cluster for row in cluster.rows}) == 14)
check("A9 each row is an explicit triangulation/cluster/tree bijection",
      all(
          tuple(sorted(independent_diagonal_split(diagonal)
                       for diagonal in row.cluster)) == row.tree.splits
          and row.tree.splits in independent_planar
          for row in cluster.rows
      ))

cluster_edges = {
    (left.index, right.index)
    for left, right in combinations(cluster.rows, 2)
    if len(set(left.cluster) & set(right.cluster)) == 2
}
check("A10 one-diagonal cluster exchange gives 21 edges",
      len(cluster_edges) == 21)
check("A11 the A3 exchange graph is cubic",
      Counter(index for edge_pair in cluster_edges for index in edge_pair)
      == Counter({index: 3 for index in range(14)}))
check("A12 the boundary-side leaf convention is explicit and load-bearing",
      cluster.leaf_label_convention
      == "marking i labels the boundary side from polygon vertex i to i+1"
      and all(cmb.split_to_diagonal(cmb.diagonal_to_split(diagonal)) == diagonal
              for diagonal in independent_diagonals()))
check("A13 a noncyclic split cannot be promoted to a polygon diagonal",
      rejects(lambda: cmb.split_to_diagonal((0, 2)), ValueError, "not cyclic"))
check("A14 an out-of-range diagonal fails closed",
      rejects(lambda: cmb.diagonal_to_split((0, 6)), ValueError, "do not define"))
check("A15 incompatible crossing splits cannot form a trivalent tree",
      rejects(lambda: cmb.TrivalentTreeType(((0, 1, 2), (0, 2, 3), (4, 5))),
              ValueError, "compatible"))


section("B. Positive tropical, full tropical, and Groebner ambient")

fan = cmb.fan_separation_certificate()
all_panels = tuple(cmb.initial_form_panel_for_tree(tree)
                   for tree in cluster.all_tree_types)
independent_rows = tuple(independent_initial_data(panel)
                         for panel in all_panels)

check("B1 the fan-separation certificate verifies", fan.verifies())
check("B2 the finite fan counts remain 25 rays, 105 trees, and 14 planar trees",
      (fan.split_ray_count, fan.full_tropical_tree_count,
       fan.positive_tropical_tree_count) == (25, 105, 14))
check("B3 every tree panel independently has two exact minima per quadric",
      Counter(len(row[3]) for panel in independent_rows for row in panel)
      == Counter({2: 105 * 15}))
check("B4 all 105 tree metrics lie in full tropical Gr(2,6)",
      all(panel.tropical and all(len(row[3]) >= 2 for row in replay)
          for panel, replay in zip(all_panels, independent_rows)))
check("B5 exactly the fourteen cyclic-planar metrics are positive tropical",
      sum(panel.positive_tropical for panel in all_panels) == 14
      and all(panel.positive_tropical == panel.tree.cyclic_planar
              for panel in all_panels))
check("B6 positivity is independently the opposite-sign minimum condition",
      all(panel.positive_tropical == all(row[4] for row in replay)
          for panel, replay in zip(all_panels, independent_rows)))
check("B7 the representative positive initial form is replayed exactly",
      fan.positive_panel.forms[0].term_weights == (-6, -8, -8)
      and fan.positive_panel.forms[0].minimum_indices == (1, 2))
check("B8 the nonplanar tropical representative has a same-sign obstruction",
      any(row.quadruple == (0, 3, 4, 5)
          and row.term_weights == (-11, -3, -11)
          and row.minimum_indices == (0, 2)
          and not row.is_positive
          for row in fan.nonplanar_tropical_panel.forms))
check("B9 the generic ambient weight has fifteen monomial initial forms",
      Counter(len(row.minimum_indices)
              for row in fan.generic_groebner_panel.forms)
      == Counter({1: 15})
      and not fan.generic_groebner_panel.tropical)
check("B10 quotient dimensions distinguish the tropical fan from its ambient",
      (fan.reduced_tropical_dimension,
       fan.reduced_groebner_ambient_dimension) == (3, 9))
check("B11 the full Groebner fan is explicitly not enumerated",
      not fan.full_groebner_fan_enumerated
      and "Groebner" in cmb.work71_bridge_certificate().exact_nonclaims[0])
check("B12 a forged full-fan enumeration claim fails verification",
      not replace(fan, full_groebner_fan_enumerated=True).verifies())

bad_weights = list(fan.positive_panel.weight_vector)
bad_weights[0] = (bad_weights[0][0], 0.0)
check("B13 inexact initial-form weights fail closed",
      rejects(lambda: replace(fan.positive_panel,
                              weight_vector=tuple(bad_weights)),
              TypeError, "exact integer"))
check("B14 corrupting one exact initial form fails verification",
      not replace(
          fan.positive_panel,
          forms=(replace(fan.positive_panel.forms[0],
                         term_weights=(-6, -8, -7)),)
          + fan.positive_panel.forms[1:],
      ).verifies())


section("C. One closed real chamber, not the whole real moduli space")

chamber = cmb.real_chamber_face_poset_certificate()
faces = independent_faces()
module_faces = {face.fixed_diagonals: face for face in chamber.faces}
independent_covers = {
    (lower, upper)
    for lower in faces
    for upper in faces
    if len(lower) == len(upper) + 1 and set(lower) > set(upper)
}
module_covers = {
    (chamber.faces[lower].fixed_diagonals,
     chamber.faces[upper].fixed_diagonals)
    for lower, upper in chamber.cover_relations
}

check("C1 the real-chamber face-poset certificate verifies", chamber.verifies())
check("C2 noncrossing subsets independently give 45 nonempty faces",
      len(faces) == 45 and set(faces) == set(module_faces))
check("C3 the chamber f-vector is 14,21,9,1 with one empty face",
      Counter(3 - len(face) for face in faces)
      == Counter({0: 14, 1: 21, 2: 9, 3: 1})
      and chamber.augmented_f_vector == (1, 14, 21, 9, 1))
check("C4 all face vertices are exactly their extending clusters",
      all(
          face.vertex_indices == tuple(
              row.index for row in cluster.rows
              if set(fixed) <= set(row.cluster)
          )
          for fixed, face in module_faces.items()
      ))
check("C5 the 93 cover relations replay independently",
      len(independent_covers) == 93
      and independent_covers == module_covers)
check("C6 precisely one of the sixty real chambers is selected",
      (chamber.selected_closed_chambers,
       chamber.whole_real_chamber_count) == (1, 60))
check("C7 the whole real Mbar_(0,6) is not identified with one polytope",
      not chamber.whole_real_space_identified_with_polytope)
check("C8 the imported Devadoss boundary is explicit",
      "imported" not in chamber.imported_source_contract.lower()
      and "one closed" in chamber.imported_source_contract)
check("C9 forging a whole-space identification fails verification",
      not replace(chamber,
                  whole_real_space_identified_with_polytope=True).verifies())


section("D. All fifteen retain-four maps and every chamber stratum")

family = cmb.forgetful_family_certificate()
expected = expected_cross_ratios()
sample = {cmb.CHART_SYMBOLS[0]: 2,
          cmb.CHART_SYMBOLS[1]: 3,
          cmb.CHART_SYMBOLS[2]: 5}

check("D1 the forgetful-family certificate verifies", family.verifies())
check("D2 all fifteen four-marking subsets occur exactly once",
      tuple(item.retained for item in family.maps)
      == tuple(combinations(range(6), 4)))
check("D3 all fifteen formulas equal the hard-coded exact chart formulas",
      all(sp.cancel(item.formula - expected[item.retained]) == 0
          for item in family.maps))
check("D4 every map is nonconstant and hits the selected open real interval",
      all(item.formula.free_symbols
          and sp.cancel(item.formula).subs(sample) > 1
          for item in family.maps))
check("D5 the first map literally recovers the Work-65 cross-ratio convention",
      sp.cancel(rs.cross_ratio_from_minors(
          (1, 2, 3, 4), rs.projective_frame_minors(cmb.CHART_SYMBOLS[0], 1)
      ) - family.maps[0].formula) == 0)

boundary_rows = 0
boundary_match = True
for item in family.maps:
    actual = {
        image.fixed_diagonals: (
            image.source_dimension,
            image.target_locus,
            image.retained_partition,
        )
        for image in item.stratum_images
    }
    replay = {
        fixed: (3 - len(fixed),) + independent_boundary_image(
            fixed, item.retained
        )
        for fixed in faces
    }
    boundary_rows += len(replay)
    boundary_match &= actual == replay

check("D6 all 675 stratum images replay by restricted stable splits",
      boundary_rows == 15 * 45 and boundary_match)
check("D7 every selected chamber maps only to open, lambda=1, or infinity",
      all({image.target_locus for image in item.stratum_images}
          == {OPEN, ONE, INFINITY}
          for item in family.maps))
check("D8 no cyclic-chamber stratum maps to the crossing lambda=0 boundary",
      all(image.target_locus != "lambda=0"
          for item in family.maps for image in item.stratum_images))
check("D9 open-complex, compact-complex, and selected-real loci stay typed",
      all("M_(0,6)(C)" in item.open_complex_map
          and "Mbar_(0,6)(C)" in item.compact_complex_map
          and "real" in item.selected_real_chamber_image
          for item in family.maps))
check("D10 Kapranov and stable extension remain imported contracts",
      family.kapranov_chow_contract_imported
      and family.stable_forgetful_extension_imported)
check("D11 the selected chamber is explicitly not the whole real space",
      not family.real_chamber_is_whole_space)
check("D12 repeated retained labels fail closed",
      rejects(lambda: cmb.forgetful_cross_ratio((0, 1, 2, 2)),
              ValueError, "distinct"))
check("D13 unsorted retained labels fail closed",
      rejects(lambda: cmb.forgetful_cross_ratio((1, 0, 2, 3)),
              ValueError, "increasing"))
check("D14 out-of-range retained labels fail closed",
      rejects(lambda: cmb.forgetful_cross_ratio((0, 1, 2, 6)),
              ValueError, "0..5"))
check("D15 corrupting an exact cross ratio fails verification",
      not replace(family.maps[0], formula=cmb.CHART_SYMBOLS[0] + 1).verifies())


section("E. Exact negative intertwining screen")

obstruction = cmb.intertwining_obstruction_certificate()
potentials = cmb.work55_potential_expressions()
failure_by_key = {
    (item.retained, item.triangulation_index): item
    for item in obstruction.factorization_failures
}
replayed_failures = {
    (retained, index): independent_first_minor(
        potential, expected[retained]
    )
    for retained in combinations(range(6), 4)
    for index, potential in enumerate(potentials)
}

check("E1 the obstruction certificate verifies", obstruction.verifies())
check("E2 the declared Work-55 chart trial is exact and explicit",
      obstruction.declared_trial_substitution
      == "a=u, b=v on the fixed six-point chart")
check("E3 all 210 map/potential pairs have a nonzero Jacobian minor",
      len(failure_by_key) == 15 * 14
      and all(value is not None for value in replayed_failures.values()))
check("E4 every stored first obstruction equals the independent derivative",
      all(
          failure.variable_pair == replayed_failures[key][0]
          and sp.cancel(failure.jacobian_minor
                        - replayed_failures[key][1]) == 0
          for key, failure in failure_by_key.items()
      ))
check("E5 the Work-55 specialization remains its fourteen exact values",
      obstruction.specialized_work55_values
      == tuple(int(potential.subs({cmb.CHART_SYMBOLS[0]: 2,
                                   cmb.CHART_SYMBOLS[1]: 5}))
               for potential in potentials))
check("E6 the chosen associahedral chamber is contractible",
      obstruction.selected_real_chamber_pi1_rank == 0
      and tuple() in faces)

separator = rm.equal_phi_separator()
check("E7 Work-65 gamma_0 has the stored nonidentity projective matrix",
      obstruction.work65_projective_matrix == separator.projective_matrix
      == ((3, 2), (-2, -1))
      and obstruction.work65_projective_matrix != ((1, 0), (0, 1)))
check("E8 the Work-65 action fixes Phi but changes its refinement",
      separator.scalar_fixed and separator.colors_fixed
      and separator.refinement_changed
      and obstruction.work65_generator_nontrivial)
check("E9 no genuine Work-55/Work-65 intertwiner is claimed",
      obstruction.genuine_intertwiners == tuple()
      and len(obstruction.obstruction_codes) == 4)
check("E10 the exact nonclaim preserves the full-complex pullback question",
      "does not rule out a morphism between restricted local systems"
      in obstruction.exact_nonclaim
      and "pullback along the full complex forgetful morphism"
      in obstruction.exact_nonclaim)
check("E11 forging an intertwiner fails verification",
      not replace(obstruction,
                  genuine_intertwiners=("forged",)).verifies())
check("E12 erasing Work-65 nontriviality fails verification",
      not replace(obstruction,
                  work65_generator_nontrivial=False).verifies())


section("F. Imported-theorem and nonclaim contracts")

bridge = cmb.work71_bridge_certificate()
relations = {item.identifier: item for item in dd.relation_manifest()}

check("F1 the aggregate Work-71 bridge certificate verifies", bridge.verifies())
check("F2 all five imported claims are named rather than silently proved",
      len(bridge.imported_claims) == 5
      and any("Kapranov" in item for item in bridge.imported_claims)
      and any("Speyer" in item for item in bridge.imported_claims))
check("F3 the dictionary types the positive fan only as a subfan",
      relations["positive-in-full-tropical"].kind is dd.RelationKind.SUBFAN)
check("F4 the dictionary types positive/GKZ only combinatorially",
      relations["positive-to-secondary-combinatorics"].kind
      is dd.RelationKind.COMBINATORIAL_EQUIVALENCE)
check("F5 the dictionary keeps Kapranov at index six and complex compact",
      (relations["kapranov-index-six"].source,
       relations["kapranov-index-six"].target)
      == ("chow-gr26-torus", "mbar06-complex"))
check("F6 open and compact retain-four maps remain distinct contracts",
      relations["forget-six-to-four-open"].target == "m04-complex"
      and relations["forget-six-to-four-compact"].target == "mbar04-complex")
check("F7 all six dangerous overclaims are explicitly negated",
      len(bridge.exact_nonclaims) == 6
      and any("full Groebner fan" in item for item in bridge.exact_nonclaims)
      and any("whole real" in item for item in bridge.exact_nonclaims)
      and any("Fock-Goncharov" in item for item in bridge.exact_nonclaims)
      and any("intertwiner" in item for item in bridge.exact_nonclaims)
      and any("restricted local-system morphisms" in item
              for item in bridge.exact_nonclaims))
check("F8 corrupting an imported claim fails aggregate verification",
      not replace(bridge, imported_claims=bridge.imported_claims[:-1]).verifies())


print(f"\nAll {PASSED} Work-71 checks passed.")
