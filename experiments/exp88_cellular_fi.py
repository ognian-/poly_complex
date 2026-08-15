"""Experiment 88 -- cellular topology and finite functoriality (Work 73).

Run in Environment A.  The gate first runs the Work-49/50 regressions, then
builds the three exact natural 3-complexes once.  Every boundary support,
local incidence-star complex, single 3-cell deletion, and finite bound-poset
chain map is checked.  The failed naive occurrence transposition is retained;
no FI-module or representation-stability claim is made.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import cellular_topology as ct  # noqa: E402
from apoly import rewrite_functoriality as rf  # noqa: E402
from apoly.polygraph3 import build_natural_three_tower  # noqa: E402
from apoly.rewrite_tower import build_rewrite_tower  # noqa: E402


PASSED = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASSED
    if not bool(condition):
        raise AssertionError(f"{label}: {detail!r}")
    PASSED += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def rejects(thunk, exception: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


def run_checked(script: str, needle: str) -> tuple[int, bool]:
    environment = dict(os.environ)
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    environment["PYTHONPYCACHEPREFIX"] = "/tmp/apoly-exp88-regression-pycache"
    result = subprocess.run(
        [sys.executable, "-u", str(ROOT / "experiments" / script)],
        cwd=ROOT, env=environment, text=True, stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT, check=False,
    )
    return result.returncode, needle in result.stdout


def independent_circle(complex_, index: int) -> bool:
    cell = complex_.stage.cells[index]
    oriented = []
    for signed in cell.boundary:
        edge = complex_.stage.fiber.edges[abs(signed) - 1]
        oriented.append((edge.source, edge.target) if signed > 0
                        else (edge.target, edge.source))
    return (
        len(oriented) >= 2
        and all(oriented[position][1]
                == oriented[(position + 1) % len(oriented)][0]
                for position in range(len(oriented)))
        and len({abs(value) for value in cell.boundary}) == len(oriented)
        and len({left for left, _right in oriented}) == len(oriented)
    )


def independent_sphere(complex_, index: int) -> bool:
    stage = complex_.stage
    faces = {row for row in range(complex_.d3.nrows())
             if complex_.d3[row, index]}
    coefficients = {row: int(complex_.d3[row, index]) for row in faces}
    edge_faces: dict[int, set[int]] = {}
    vertices = set()
    adjacency = {face: set() for face in faces}
    for face in faces:
        for signed in stage.cells[face].boundary:
            edge = abs(signed) - 1
            edge_faces.setdefault(edge, set()).add(face)
            edge_value = stage.fiber.edges[edge]
            vertices.update((edge_value.source, edge_value.target))
    for incident in edge_faces.values():
        for left in incident:
            adjacency[left].update(incident - {left})
    unseen = set(faces)
    components = 0
    while unseen:
        components += 1
        frontier = [unseen.pop()]
        while frontier:
            neighbors = adjacency[frontier.pop()] & unseen
            unseen.difference_update(neighbors)
            frontier.extend(neighbors)
    boundary = Counter()
    for face, coefficient in coefficients.items():
        for signed in stage.cells[face].boundary:
            edge = abs(signed) - 1
            boundary[edge] += coefficient * (1 if signed > 0 else -1)
            if boundary[edge] == 0:
                del boundary[edge]
    links_cyclic = True
    for vertex in vertices:
        incident_edges = {
            edge for edge in edge_faces
            if vertex in (stage.fiber.edges[edge].source,
                          stage.fiber.edges[edge].target)
        }
        degrees = Counter({edge: 0 for edge in incident_edges})
        link_adjacency = {edge: set() for edge in incident_edges}
        corners = 0
        for face in faces:
            at_vertex = {
                abs(signed) - 1 for signed in stage.cells[face].boundary
                if vertex in (
                    stage.fiber.edges[abs(signed) - 1].source,
                    stage.fiber.edges[abs(signed) - 1].target,
                )
            }
            if at_vertex:
                if len(at_vertex) != 2:
                    links_cyclic = False
                    break
                left, right = tuple(at_vertex)
                degrees[left] += 1
                degrees[right] += 1
                link_adjacency[left].add(right)
                link_adjacency[right].add(left)
                corners += 1
        if not links_cyclic:
            break
        link_unseen = set(incident_edges)
        link_components = 0
        while link_unseen:
            link_components += 1
            frontier = [link_unseen.pop()]
            while frontier:
                neighbors = link_adjacency[frontier.pop()] & link_unseen
                link_unseen.difference_update(neighbors)
                frontier.extend(neighbors)
        if (link_components != 1 or corners != len(incident_edges)
                or any(value != 2 for value in degrees.values())):
            links_cyclic = False
            break
    return (
        components == 1
        and all(len(value) == 2 for value in edge_faces.values())
        and links_cyclic
        and len(vertices) - len(edge_faces) + len(faces) == 2
        and all(abs(value) == 1 for value in coefficients.values())
        and not boundary
    )


def coordinate_images(matrix_) -> tuple[int, ...]:
    return tuple(next(row for row in range(matrix_.nrows())
                      if matrix_[row, column] == 1)
                 for column in range(matrix_.ncols()))


print("Experiment 88 -- cellular topology and finite functoriality", flush=True)


section("A. Work-49/50 predecessor regressions")

code64, needle64 = run_checked(
    "exp64_rewrite_tower.py", "ALL 50 WORK-49 ASSERTIONS PASSED"
)
check("A1 Work-49 exp64 remains 50/50", code64 == 0 and needle64,
      f"returncode={code64}")
code65, needle65 = run_checked(
    "exp65_rewrite_3coherence.py", "exp65: 63/63 checks passed"
)
check("A2 Work-50 exp65 remains 63/63", code65 == 0 and needle65,
      f"returncode={code65}")


rewrite_tower = build_rewrite_tower(retain_h2_representatives=False)
natural_tower = build_natural_three_tower(rewrite_tower)
# Construct the small functor before the larger local-incidence payload so the
# gate's peak memory remains deterministic.
functoriality = rf.build_rewrite_functoriality_campaign(natural_tower)
topology = ct.build_cellular_topology_campaign(natural_tower)


section("B. Complete chains and every regular cell boundary")

expected_counts = (
    (50, 111, 83, 21),
    (179, 522, 580, 236),
    (265, 770, 845, 339),
)
expected_ranks = ((49, 62, 21), (178, 344, 236), (264, 506, 339))
check("B1 all three natural complexes have the frozen complete cell counts",
      tuple(stage.chain.cell_counts for stage in topology.stages)
      == expected_counts)
check("B2 all d1,d2,d3 ranks are exact", tuple(
      stage.chain.differential_ranks for stage in topology.stages)
      == expected_ranks)
check("B3 every full complex has Euler characteristic one",
      tuple(stage.chain.euler_characteristic for stage in topology.stages)
      == (1, 1, 1))
check("B4 every full complex has H0=Z and H1=H2=H3=0 integrally",
      all(stage.chain.homology
          == (ct.Z_GROUP, ct.ZERO_GROUP, ct.ZERO_GROUP, ct.ZERO_GROUP)
          for stage in topology.stages))
check("B5 all complete cellular boundary products vanish",
      all(stage.chain.chain_products_zero for stage in topology.stages))

two_total = sum(len(stage.two_boundaries) for stage in topology.stages)
check("B6 all 1,508 genuine 2-cell boundaries are classified",
      two_total == 83 + 580 + 845)
check("B7 an independent traversal makes every 2-boundary an embedded circle",
      all(independent_circle(complex_, item.cell.index)
          for complex_, stage in zip(natural_tower.complexes, topology.stages)
          for item in stage.two_boundaries))
check("B8 every 2-boundary has distinct unit cellular edge coefficients",
      all(item.embedded_circle and item.unit_edge_coefficients
          for stage in topology.stages for item in stage.two_boundaries))
check("B9 exact 2-boundary length distributions replay",
      tuple(Counter(len(item.signed_edges) for item in stage.two_boundaries)
            for stage in topology.stages) == (
          Counter({4: 41, 2: 33, 3: 9}),
          Counter({4: 294, 2: 194, 3: 80, 5: 12}),
          Counter({4: 457, 2: 248, 3: 122, 5: 18}),
      ))

three_total = sum(len(stage.three_boundaries) for stage in topology.stages)
check("B10 all 596 attached natural 3-boundaries are classified",
      three_total == 21 + 236 + 339)
check("B11 every 3-boundary independently replays as a combinatorial sphere",
      all(independent_sphere(complex_, item.cell.index)
          for complex_, stage in zip(natural_tower.complexes, topology.stages)
          for item in stage.three_boundaries))
check("B12 every support is connected, closed, oriented, and has cyclic links",
      all(item.connected and item.cyclic_vertex_links
          and item.closed_oriented_manifold
          and item.edge_degree_distribution == ((2, len(item.edge_indices)),)
          for stage in topology.stages for item in stage.three_boundaries))
check("B13 every support has Euler two and integral homology (Z,0,Z)",
      all(item.euler_characteristic == 2
          and item.boundary_homology
          == (ct.Z_GROUP, ct.ZERO_GROUP, ct.Z_GROUP)
          for stage in topology.stages for item in stage.three_boundaries))
check("B14 every top boundary uses only unit face coefficients",
      all(all(abs(value) == 1 for value in item.face_coefficients)
          for stage in topology.stages for item in stage.three_boundaries))
check("B15 private faces are positive and unique across natural generators",
      all(len({item.private_face for item in stage.three_boundaries})
              == len(stage.three_boundaries)
          for stage in topology.stages))


section("C. Whole-complex topology and every local incidence star")

check("C1 the CW-poset regular-cell screens pass at all three bounds",
      all(stage.whole.regular_cell_screen
          and stage.whole.cw_poset_intervals_spherical
          for stage in topology.stages))
check("C2 none of the three whole complexes is pure",
      tuple(stage.whole.orphan_counts_by_dimension for stage in topology.stages)
      == ((20, 39, 19), (39, 75, 36), (63, 121, 58))
      and not any(stage.whole.purity for stage in topology.stages))
check("C3 the complete codimension-one incidence distributions are frozen",
      tuple(stage.whole.codimension_one_incidence_distribution
            for stage in topology.stages) == (
          ((0, 19), (1, 61), (2, 3)),
          ((0, 36), (1, 347), (2, 161), (3, 9), (4, 13),
           (5, 3), (6, 4), (7, 2), (8, 3), (10, 1), (13, 1)),
          ((0, 58), (1, 523), (2, 218), (3, 4), (4, 9), (5, 7),
           (6, 8), (7, 3), (8, 2), (10, 2), (11, 2), (12, 5),
           (13, 1), (14, 2), (24, 1)),
      ))
check("C4 boundary-candidate and overfull face counts are explicit",
      tuple((stage.whole.boundary_face_count,
             stage.whole.overfull_face_count) for stage in topology.stages)
      == ((61, 0), (347, 36), (523, 46)))
check("C5 top-cell adjacency has 20,73,105 components",
      tuple(stage.whole.top_adjacency_components for stage in topology.stages)
      == (20, 73, 105))
check("C6 closed and with-boundary pseudomanifold screens both fail",
      all(not stage.whole.closed_pseudomanifold
          and not stage.whole.pseudomanifold_with_boundary
          and not stage.whole.manifold_claimed for stage in topology.stages))

local_counts = tuple(len(stage.local_incidence) for stage in topology.stages)
check("C7 every one of 4,001 cells has an incidence-star substitute",
      local_counts == (265, 1517, 2219) and sum(local_counts) == 4001)
check("C8 every local strict-coface boundary sequence is a chain complex",
      all(item.chain_products_zero for stage in topology.stages
          for item in stage.local_incidence))
check("C9 every local integral homology group is torsion-free in this census",
      all(not group.torsion for stage in topology.stages
          for item in stage.local_incidence for group in item.local_homology))
check("C10 local chain and homology Euler characteristics agree cellwise",
      all(
          sum((-1) ** degree * count
              for degree, count in enumerate(item.coface_chain_counts))
          == sum((-1) ** degree * group.free_rank
                 for degree, group in enumerate(item.local_homology))
          for stage in topology.stages for item in stage.local_incidence
      ))
check("C11 there are exactly 14,42,62 distinct local-homology profiles",
      tuple(len(stage.local_profile_counts) for stage in topology.stages)
      == (14, 42, 62))
check("C12 every top-cell interior has local H3=Z",
      all(item.local_homology == (
          ct.ZERO_GROUP, ct.ZERO_GROUP, ct.ZERO_GROUP, ct.Z_GROUP
      ) for stage in topology.stages for item in stage.local_incidence
          if item.cell.dimension == 3))
check("C13 every unattached 2-cell interior has local H2=Z",
      all(item.local_homology == (
          ct.ZERO_GROUP, ct.ZERO_GROUP, ct.Z_GROUP, ct.ZERO_GROUP
      ) for stage in topology.stages for item in stage.local_incidence
          if item.cell.dimension == 2 and not item.strict_cofaces))

check("C14 all four augmented algebraic contraction identities replay",
      all(stage.contraction.augmented_chain_contraction
          and stage.contraction.degree_zero_identity
          and stage.contraction.degree_one_identity
          and stage.contraction.degree_two_identity
          and stage.contraction.degree_three_identity
          for stage in topology.stages))
check("C15 no discrete-Morse, simple-homotopy, or topological contraction is claimed",
      all(not stage.contraction.discrete_morse_matching_certified
          and not stage.contraction.simple_homotopy_certified
          and not stage.contraction.topological_contraction_certified
          for stage in topology.stages))


section("D. Every single natural 3-cell deletion")

deletion_counts = tuple(len(stage.deletions) for stage in topology.stages)
check("D1 all 21+236+339 single deletions are evaluated",
      deletion_counts == (21, 236, 339) and sum(deletion_counts) == 596)
check("D2 every deletion has complete H0..H3=(Z,0,Z,0)",
      all(item.homology == (
          ct.Z_GROUP, ct.ZERO_GROUP, ct.Z_GROUP, ct.ZERO_GROUP
      ) for stage in topology.stages for item in stage.deletions))
check("D3 every deletion has Euler characteristic two",
      all(item.euler_characteristic == 2
          for stage in topology.stages for item in stage.deletions))
check("D4 all retained columns stay independent and leave one free quotient",
      all(item.retained_columns_independent
          and item.retained_column_count == len(stage.three_boundaries) - 1
          for stage in topology.stages for item in stage.deletions))
check("D5 every omitted column has its exact primitive private-coordinate separator",
      all(
          item.separator_value == 1 and item.omitted_cycle_primitive
          and natural_tower.complexes[stage_index].d3[
              item.private_face, item.removed_cell.index
          ] == 1
          and all(natural_tower.complexes[stage_index].d3[
                      item.private_face, column
                  ] == 0
                  for column in range(len(stage.three_boundaries))
                  if column != item.removed_cell.index)
          for stage_index, stage in enumerate(topology.stages)
          for item in stage.deletions
      ))
check("D6 every stored omitted sparse cycle equals its literal d3 column",
      all(item.omitted_cycle == tuple(
          (row, int(natural_tower.complexes[stage_index].d3[
              row, item.removed_cell.index
          ]))
          for row in range(natural_tower.complexes[stage_index].d3.nrows())
          if natural_tower.complexes[stage_index].d3[
              row, item.removed_cell.index
          ]
      ) for stage_index, stage in enumerate(topology.stages)
          for item in stage.deletions))
check("D7 deletion preserves the regular-cell screen but never purity",
      all(item.regular_cell_screen and not item.purity
          for stage in topology.stages for item in stage.deletions))
check("D7a every deletion has the complete post-deletion local-cell census",
      all(item.local_cell_count == sum(item.cell_counts)
          and item.changed_local_cells_recomputed > 0
          and sum(count for _, count in item.local_profile_counts)
          == item.local_cell_count
          for stage in topology.stages for item in stage.deletions))
check("D7b every post-deletion strict-coface complex and Euler identity replays",
      all(item.all_local_chain_products_zero
          and item.all_local_euler_identities
          for stage in topology.stages for item in stage.deletions))
check("D7c every post-deletion local integral homology group is torsion-free",
      all(item.all_local_homology_torsion_free
          for stage in topology.stages for item in stage.deletions))
check("D8 no deletion is a closed or bounded pseudomanifold",
      all(not item.closed_pseudomanifold
          and not item.pseudomanifold_with_boundary
          for stage in topology.stages for item in stage.deletions))
check("D9 exact deletion incidence profiles number 5,55,85",
      tuple(len({
          (item.orphan_counts_by_dimension,
           item.codimension_one_incidence_distribution,
           item.top_adjacency_components)
          for item in stage.deletions
      }) for stage in topology.stages) == (5, 55, 85))
check("D10 deletion top-adjacency component distributions replay",
      tuple(Counter(item.top_adjacency_components for item in stage.deletions)
            for stage in topology.stages) == (
          Counter({19: 19, 20: 2}),
          Counter({73: 187, 72: 40, 74: 9}),
          Counter({105: 260, 104: 66, 106: 13}),
      ))
check("D11 only the homology comparison to a punctured ball is retained",
      all(item.same_homology_as_punctured_three_ball
          and not item.punctured_three_ball_claimed
          and not item.fundamental_boundary_class_claimed
          for stage in topology.stages for item in stage.deletions))
check("D12 Boolean deletion indices fail closed",
      rejects(lambda: ct.classify_three_cell_deletion(
          natural_tower.complexes[0], topology.stages[0], True
      ), TypeError, "exact integer"))
check("D13 out-of-range deletion indices fail closed",
      rejects(lambda: ct.classify_three_cell_deletion(
          natural_tower.complexes[0], topology.stages[0], 21
      ), ValueError, "outside"))
check("D14 a topology certificate from another stage fails closed",
      rejects(lambda: ct.classify_three_cell_deletion(
          natural_tower.complexes[0], topology.stages[1], 0
      ), ValueError, "another stage"))


section("E. The actual finite thin-poset functor")

finite = functoriality.finite_functor
check("E1 the source category has exactly three objects and six thin arrows",
      finite.objects == ((4, 3), (5, 3), (5, 4))
      and len(finite.arrows) == len(finite.maps) == 6)
check("E2 F0 through F3 have all exact identity/inclusion shapes",
      tuple(item.shapes for item in finite.maps) == (
          ((50, 50), (111, 111), (83, 83), (21, 21)),
          ((179, 50), (522, 111), (580, 83), (236, 21)),
          ((265, 50), (770, 111), (845, 83), (339, 21)),
          ((179, 179), (522, 522), (580, 580), (236, 236)),
          ((265, 179), (770, 522), (845, 580), (339, 236)),
          ((265, 265), (770, 770), (845, 845), (339, 339)),
      ))
check("E3 every F0,F1,F2,F3 is a positive coordinate inclusion",
      all(all(item.coordinate_inclusions) for item in finite.maps))
check("E4 every d1,d2,d3 naturality square commutes",
      finite.all_boundary_squares_natural
      and all(all(item.boundary_naturality) for item in finite.maps))
check("E5 all three identity laws hold in every chain degree",
      finite.identity_laws == (True, True, True))
check("E6 all ten composable-arrow laws hold in every chain degree",
      len(finite.composition_laws) == 10 and all(finite.composition_laws))

maps = finite.map_by_arrow
direct = maps[rf.BoundArrow((4, 3), (5, 4))]
first = maps[rf.BoundArrow((4, 3), (5, 3))]
second = maps[rf.BoundArrow((5, 3), (5, 4))]
check("E7 direct F0..F3 equal their two-step coordinate composites",
      all(tuple(coordinate_images(second.__dict__[f"f{dimension}"])[index]
                for index in coordinate_images(first.__dict__[f"f{dimension}"]))
          == coordinate_images(direct.__dict__[f"f{dimension}"])
          for dimension in range(4)))
check("E8 the surviving object is named only as the finite thin-poset functor",
      finite.actual_category
      == "finite thin category on (4,3)<(5,3)<(5,4)"
      and not finite.fi_module_claimed
      and not finite.representation_stability_claimed)
check("E9 a backwards bound arrow fails closed",
      rejects(lambda: finite.map_for((5, 4), (4, 3)), ValueError,
              "coordinatewise"))
check("E10 Boolean bound coordinates fail closed",
      rejects(lambda: rf.BoundArrow((True, 3), (5, 3)), TypeError,
              "exact bound"))
check("E11 a forged d3-naturality flag fails map verification",
      not replace(first, boundary_naturality=(True, True, False)).verifies(
          natural_tower.complexes[0], natural_tower.complexes[1]
      ))


section("F. Literal syntax audit and the failed naive FI square")

audit = functoriality.symmetry_audit
failure = audit.failed_square
check("F1 every variable leaf is the single indistinguishable symbol x",
      audit.variable_names == ("x",))
check("F2 stages do not even have a fixed number of x occurrences",
      audit.variable_occurrence_distributions == (
          ((1, 38), (2, 10), (3, 2)),
          ((1, 114), (2, 45), (3, 17), (4, 3)),
          ((1, 161), (2, 74), (3, 26), (4, 4)),
      ))
check("F3 occurrence keys are constructor paths and operand slots",
      audit.all_occurrence_keys_are_structural_paths
      and not audit.finite_set_label_field_present
      and not audit.fixed_cardinality_label_object_present)
check("F4 no symmetric-group action or FI injection family is fabricated",
      not audit.symmetric_group_action_constructed
      and not audit.fi_injection_maps_constructed)
check("F5 the smallest failed source is exactly (0+(1*x)) of bidegree (3,2)",
      failure.bound == (4, 3) and failure.source_vertex == 9
      and failure.source_pretty == "(0+(1*x))"
      and failure.source_bidegree == (3, 2))
check("F6 its naive transposition swaps add-zero and nested mul-one occurrences",
      (failure.first_edge, failure.second_edge) == (24, 25)
      and failure.first_key.rule == "add-zero"
      and failure.first_key.node_path == tuple()
      and failure.second_key.rule == "mul-one"
      and failure.second_key.node_path == (1,))
check("F7 the exact d1 residual is target_10 minus target_48",
      failure.residual == ((10, 1), (48, -1))
      and failure.first_target == 48 and failure.second_target == 10
      and not failure.d1_naturality)
check("F8 the residual independently equals the two d1 columns' difference",
      tuple((index, int(value)) for index, value in enumerate(
          natural_tower.complexes[0].stage.d1.column(failure.second_edge)
          - natural_tower.complexes[0].stage.d1.column(failure.first_edge)
      ) if value) == failure.residual)
check("F9 only the weaker finite functor survives",
      audit.surviving_functor == finite.name)
check("F10 ranks 21,236,339 remain finite data, never a stability theorem",
      audit.rank_sequence == (21, 236, 339)
      and not audit.stability_extrapolation_claimed)
check("F11 all four FI/stability nonclaims are explicit",
      len(functoriality.exact_nonclaims) == 4
      and any("not an FI-module" in item
              for item in functoriality.exact_nonclaims)
      and any("stable range" in item
              for item in functoriality.exact_nonclaims))


section("G. Malformed incidence controls and scope boundary")

check("G1 invalid cell dimensions fail closed",
      rejects(lambda: ct.CellReference(4, 0), ValueError, "0..3"))
check("G2 one-edge circles fail closed",
      rejects(lambda: ct.TwoCellBoundaryCertificate(
          ct.CellReference(2, 0), (1,), (0,), True, True
      ), ValueError, "at least two"))
first_sphere = topology.stages[0].three_boundaries[0]
check("G3 mismatched 3-boundary supports fail closed",
      rejects(lambda: replace(
          first_sphere,
          face_coefficients=first_sphere.face_coefficients[:-1],
      ), ValueError, "disagree"))
local_with_cofaces = next(
    item for item in topology.stages[0].local_incidence
    if len(item.strict_cofaces) > 1
)
check("G4 unsorted incidence-poset cofaces fail closed",
      rejects(lambda: replace(
          local_with_cofaces,
          strict_cofaces=tuple(reversed(local_with_cofaces.strict_cofaces)),
      ), ValueError, "sorted"))
check("G5 untyped topology inputs fail closed",
      rejects(lambda: ct.audit_natural_three_complex("not-a-complex"),
              TypeError, "NaturalThreeComplex"))
check("G6 all stage nonclaims reject ball and simple-homotopy promotions",
      all(len(stage.exact_nonclaims) == 4
          and "punctured 3-ball" in stage.exact_nonclaims[0]
          and "simple-homotopy" in stage.exact_nonclaims[3]
          for stage in topology.stages))
check("G7 neither campaign extrapolates representation stability",
      not topology.stability_claimed
      and not finite.representation_stability_claimed)


print(f"\nAll {PASSED} Work-73 checks passed.", flush=True)
