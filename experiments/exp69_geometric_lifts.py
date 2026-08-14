"""Experiment 69 -- Work 54 bounded geometric Graver-lift classification.

Run with Environment A's Sage interpreter because §D compares the successful
balanced geometric path with Work 53's polynomial-module resolution::

    sage -python experiments/exp69_geometric_lifts.py

The carrier census itself is ordinary exact Python/SymPy combinatorics.  The
finite grammar is exhausted to closure; only path reporting uses the separate
preregistered eight-move cap.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import os
import sys

from sage.all import ZZ, matrix

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import defect_algebra as DA
from apoly import defect_resolution as DR
from apoly import geometric_lifts as GL


PASS = 0


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def check(label: str, condition: bool, detail: str = "") -> None:
    global PASS
    condition = bool(condition)
    print(f"  [{'PASS' if condition else 'FAIL'}] {label}"
          + (f" -- {detail}" if detail else ""))
    if not condition:
        raise AssertionError(label)
    PASS += 1


def rejects(label: str, exception: type[BaseException], action) -> None:
    try:
        action()
    except exception:
        check(label, True)
        return
    check(label, False, f"expected {exception.__name__}")


def section_a(universe: GL.GadgetUniverse) -> None:
    section("A. Preregistered finite disk grammar and exhaustive closure")
    grammar = universe.grammar
    check("A1 the grammar freezes two named vertices, labels {-1,0,1}, eight faces",
          grammar.auxiliary_vertices == (6, 7)
          and grammar.auxiliary_labels == (-1, 0, 1)
          and grammar.max_auxiliary_vertices == 2
          and grammar.max_faces == 8)
    check("A2 the gadget path cap was fixed at eight moves",
          grammar.max_moves == 8 and grammar.state_ceiling == 100_000)
    check("A3 all 14 unrefined hexagon triangulations are valid seed disks",
          len(GL.base_carriers()) == 14
          and all(GL.validate_carrier(state.triangles, state.aux_labels)
                  for state in GL.base_carriers()))
    aux_counts = Counter(len(state.aux_labels) for state in universe.states)
    check("A4 exhaustive closure has 9,590 carriers with frozen aux strata",
          len(universe.states) == 9590
          and aux_counts == Counter({0: 14, 1: 504, 2: 9072}),
          str(aux_counts))
    move_counts = Counter(move.kind for move in universe.moves)
    check("A5 closure has all 72,282 directed local move occurrences",
          len(universe.moves) == 72282
          and move_counts
          == Counter({"flip": 53466, "insert": 9408, "collapse": 9408}),
          str(move_counts))
    check("A6 every stored move replays from its exact source carrier",
          all(move.verify() for move in universe.moves))
    check("A7 every flip/insertion/collapse has a literal inverse occurrence",
          all(any(reverse.source == move.target and reverse.target == move.source
                  for reverse in GL.elementary_moves(move.target))
              for move in universe.moves))
    exact_counts = Counter(move.kind for move in universe.moves
                           if move.edgewise_exact)
    check("A8 exactness is tested after geometry, not built into enumeration",
          exact_counts
          == Counter({"flip": 6776, "insert": 824, "collapse": 824}),
          str(exact_counts))
    check("A9 face count is forced by the disk Euler relation at each aux stratum",
          all(len(state.triangles) == 4 + 2 * len(state.aux_labels)
              for state in universe.states))


def section_b(chain: GL.ToricGraverChain) -> None:
    section("B. Reused Work-40 toric fiber and its four exact swaps")
    matrix_b = chain.configuration.matrix
    check("B1 the reused triangle-signature matrix is the exact 4x20 rank-4 matrix",
          matrix_b.shape == (4, 20) and matrix_b.rank() == 4)
    fiber = DA.enumerate_positive_unit_fiber(matrix_b, chain.common_signature)
    check("B2 the complete nonnegative algebraic fiber is reused at size 576",
          len(fiber) == 576)
    check("B3 the endpoint chain contains four support-two Graver moves",
          len(chain.steps) == 4 and len(chain.points) == 5
          and all(sum(value != 0 for value in step) == 2
                  and DA.is_kernel_move(matrix_b, step)
                  for step in chain.steps))
    check("B4 the four named swaps are frozen occurrence-by-occurrence",
          chain.swaps == (
              ("+345", "+045"), ("+235", "+234"),
              ("+015", "+014"), ("+125", "+124"),
          ), str(chain.swaps))
    check("B5 every algebraic point stays nonnegative with common signature",
          all(min(point) >= 0
              and DA.matrix_image(matrix_b, point) == chain.common_signature
              for point in chain.points))
    check("B6 the common endpoint polynomial is ab+a+b+1",
          str(chain.common_polynomial) == "a*b + a + b + 1")


def section_c(universe: GL.GadgetUniverse,
              chain: GL.ToricGraverChain):
    section("C. Complete lift classification and the exact geometric obstruction")
    raw_lift_counts = tuple(sum(
        GL.core_incidence(state, chain.configuration) == point
        for state in universe.states
    ) for point in chain.points)
    semantic_lifts = tuple(GL.lifts_of_point(universe, point, chain)
                           for point in chain.points)
    semantic_counts = tuple(map(len, semantic_lifts))
    check("C1 even before semantics, proper Graver intermediates have no carrier",
          raw_lift_counts == (1, 0, 0, 0, 1), str(raw_lift_counts))
    check("C2 exact full-face semantics retains only the two endpoint lifts",
          semantic_counts == (1, 0, 0, 0, 1), str(semantic_counts))
    classifications = GL.classify_graver_swaps(universe, chain)
    check("C3 all four atomic swaps receive complete endpoint no-lift certificates",
          all(result.exact_path is None and result.geometric_path is None
              and result.obstruction is not None
              and "no carrier lift" in result.obstruction
              for result in classifications))
    check("C4 the obstruction alternates target/source exactly along the chain",
          tuple((len(result.source_lifts), len(result.target_lifts))
                for result in classifications)
          == ((1, 0), (0, 0), (0, 0), (0, 1)))
    check("C5 zero-only scaffolding cannot rescue a proper intermediate",
          all(not [state for state in lifts
                   if all(label == 0 for _, label in state.aux_labels)]
              for lifts in semantic_lifts[1:4]))
    zero_scaffold_states = tuple(
        state for state in universe.states
        if all(label == 0 for _, label in state.aux_labels)
    )
    check("C6 the complete zero-scaffolding subgrammar has 1,190 carriers",
          len(zero_scaffold_states) == 1190)

    common_fiber = tuple(state for state in universe.states
                         if GL.carrier_phi(state) == chain.common_polynomial)
    check("C7 the grammar has 84 equal-Phi carriers, so the result is not a tiny fiber",
          len(common_fiber) == 84
          and Counter(len(state.aux_labels) for state in common_fiber)
          == Counter({0: 2, 2: 82}))
    endpoints = GL.selected_endpoint_paths(universe, chain)
    exact_component = GL.subgraph_component(
        universe, endpoints["source_lifts"], edgewise_exact=True)
    check("C8 T0 is isolated in the complete edgewise-exact move subgraph",
          len(exact_component) == 1
          and set(exact_component).isdisjoint(endpoints["target_lifts"]))
    check("C9 hence no exact T0--T9 path exists anywhere in the finite grammar",
          endpoints["exact"] is None)

    geometric = endpoints["geometric"]
    check("C10 unrestricted geometric moves recover the declared 3-flip fixture",
          geometric is not None and geometric.verify()
          and len(geometric.moves) == 3
          and tuple(move.kind for move in geometric.moves) == ("flip",) * 3)
    check("C11 the path is balanced but not edgewise exact",
          geometric.balanced and not geometric.edgewise_exact)
    check("C12 its exact debt profile is 0,1-b,1-a,0",
          tuple(map(str, geometric.debt_profile))
          == ("0", "1 - b", "1 - a", "0"),
          str(geometric.debt_profile))
    check("C13 the shortest positive carrier path lies inside the eight-move budget",
          len(geometric.moves) == 3 <= universe.grammar.max_moves)
    return classifications, endpoints


def section_d(endpoints: dict) -> None:
    section("D. Work-53 comparison: scalar syzygy, not graph boundary or 3-cell")
    path = endpoints["geometric"]
    occurrence = GL.original_occurrence_chain(path)
    check("D1 the balanced path uses the exact three Work-40 edge occurrences",
          occurrence == (
              1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0,
              0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
          ))
    resolution = DR.hexagon_defect_resolution()
    column = matrix(resolution.ring, 21, 1, occurrence)
    check("D2 its occurrence vector is a literal raw scalar-defect syzygy",
          resolution.occurrence_d1 * column
          == matrix(resolution.ring, 1, 1, 0))
    coordinates = resolution.occurrence_d2.solve_right(column)
    check("D3 the Work-53 raw basis reconstructs that syzygy exactly",
          resolution.occurrence_d2 * coordinates == column)
    check("D4 its frozen raw coordinates retain occurrence provenance",
          tuple(coordinates.column(0))
          == (1, 0, 0, 1, 0, 0, 0, 0, 0, 0,
              0, 0, 0, 0, 0, 0, 1, 0, 1, 0))
    boundary = resolution.incidence * matrix(ZZ, 21, 1, occurrence)
    check("D5 it is not a graph cycle: its vertex boundary is T9-T0",
          tuple(boundary.column(0))
          == (-1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0))
    six_coordinates = (resolution.occurrence_to_distinct_syzygies
                       * matrix(ZZ, coordinates))
    check("D6 it lands in constant six-generator redundancy directions only",
          six_coordinates[4, 0] == 0
          and resolution.distinct_to_minimal_syzygy * six_coordinates
          == matrix(ZZ, 1, 1, 0))
    check("D7 no atomic gadget boundary is fabricated when all four lifts fail",
          not hasattr(path, "polygraphic_filler"),
          "the balanced path supplies neither a graph cycle nor a rewrite 3-cell")


def section_e(universe: GL.GadgetUniverse, endpoints: dict) -> None:
    section("E. Independent enumeration, inverse, deletion, and malformed controls")
    reverse = GL.enumerate_gadget_universe(
        reverse_seed_order=True, reverse_move_order=True)
    check("E1 reversed seeds and move order reproduce all 9,590 carriers",
          set(reverse.states) == set(universe.states))
    move_key = lambda move: (move.kind, move.source, move.target, move.data)
    check("E2 reversed enumeration reproduces all 72,282 move occurrences",
          {move_key(move) for move in reverse.moves}
          == {move_key(move) for move in universe.moves})
    state_set = set(universe.states)
    check("E3 swapping auxiliary vertex names preserves every carrier and Phi",
          all(GL.rename_auxiliary_vertices(state) in state_set
              and GL.carrier_phi(GL.rename_auxiliary_vertices(state))
              == GL.carrier_phi(state)
              for state in universe.states))
    check("E4 permuting auxiliary labels -1<->1 preserves the carrier census",
          all(GL.make_carrier(
              state.triangles,
              ((vertex, -label) for vertex, label in state.aux_labels),
          ) in state_set for state in universe.states))

    flip_only = GL.shortest_path(
        universe, endpoints["source_lifts"], endpoints["target_lifts"],
        edgewise_exact=False, allowed_kinds=frozenset({"flip"}))
    stellar_component = GL.subgraph_component(
        universe, endpoints["source_lifts"], edgewise_exact=False,
        allowed_kinds=frozenset({"insert", "collapse"}))
    check("E5 retaining flips alone keeps the minimal balanced path",
          flip_only is not None and len(flip_only.moves) == 3)
    check("E6 removing flips destroys that path in the complete stellar subgraph",
          set(stellar_component).isdisjoint(endpoints["target_lifts"]))

    source = endpoints["geometric"].states[0]
    malformed_triangles = source.triangles[:-1]
    rejects("E7 deleting one face is rejected as a non-disk carrier", ValueError,
            lambda: GL.make_carrier(malformed_triangles))
    rejects("E8 an auxiliary label outside {-1,0,1} is rejected", ValueError,
            lambda: GL.make_carrier(
                ((0, 1, 6), (0, 5, 6), (1, 2, 6),
                 (2, 3, 6), (3, 4, 6), (4, 5, 6)), ((6, 2),)))
    rejects("E9 Boolean grammar bounds are not coerced to integers", TypeError,
            lambda: GL.GadgetGrammar(max_moves=True))
    rejects("E10 a negative path budget is rejected", ValueError,
            lambda: GL.shortest_path(
                universe, endpoints["source_lifts"], endpoints["target_lifts"],
                edgewise_exact=False, max_moves=-1))

    path = endpoints["geometric"]
    forged = GL.GadgetPath(
        path.states[:-1] + (GL.base_carriers()[2],), path.moves)
    check("E11 changing only the declared endpoint invalidates replay",
          not forged.verify() and not forged.balanced)
    check("E12 the grammar result never changes the original boundary interface",
          all(GL.carrier_boundary_edges(state) == GL.BOUNDARY_EDGES
              for state in universe.states))

    one_aux = next(state for state in universe.states
                   if state.aux_labels == ((6, 0),))
    check("E13 raw validation rejects coerced or duplicate auxiliary labels",
          not GL.validate_carrier(one_aux.triangles, ((6, False),))
          and not GL.validate_carrier(one_aux.triangles, ((6, 0.0),))
          and not GL.validate_carrier(
              one_aux.triangles, ((6, 0), (6, 1))))
    boolean_vertex_faces = tuple(
        tuple(False if vertex == 0 else vertex for vertex in triangle)
        for triangle in source.triangles
    )
    check("E14 malformed raw carrier validation fails closed",
          not GL.validate_carrier(one_aux.triangles, ((6,),))
          and not GL.validate_carrier((([], 1, 2),), ())
          and not GL.validate_carrier(boolean_vertex_faces, ()))
    rejects("E15 the canonical carrier constructor rejects Boolean vertices",
            TypeError,
            lambda: GL.make_carrier(boolean_vertex_faces))

    forged_move = GL.GadgetMove("flip", object(), object(), ())
    forged_path = GL.GadgetPath((object(), object()), (object(),))
    empty_path = GL.GadgetPath((), ())
    check("E16 forged move and path certificates fail closed",
          not forged_move.verify()
          and not forged_path.verify()
          and not empty_path.verify()
          and not empty_path.edgewise_exact
          and not empty_path.balanced)
    rejects("E17 semantic debt rejects an empty forged path", ValueError,
            lambda: empty_path.debt_profile)
    rejects("E18 enumeration-order flags require literal Booleans", TypeError,
            lambda: GL.enumerate_gadget_universe(reverse_seed_order=1))
    rejects("E19 path budgets reject Boolean integer aliases", TypeError,
            lambda: GL.shortest_path(
                universe, endpoints["source_lifts"], endpoints["target_lifts"],
                edgewise_exact=False, max_moves=True))
    rejects("E20 unknown move filters fail closed instead of returning no path",
            ValueError,
            lambda: GL.shortest_path(
                universe, endpoints["source_lifts"], endpoints["target_lifts"],
                edgewise_exact=False, allowed_kinds=frozenset({"typo"})))

    bad_adjacency = list(universe.adjacency)
    nonempty_row = next(index for index, row in enumerate(bad_adjacency) if row)
    bad_adjacency[nonempty_row] = bad_adjacency[nonempty_row][1:]
    rejects("E21 raw universes cannot omit a move from adjacency", ValueError,
            lambda: replace(universe, adjacency=tuple(bad_adjacency)))
    rejects("E22 path searches reject forged endpoint objects", TypeError,
            lambda: GL.shortest_path(
                universe, (object(),), endpoints["target_lifts"],
                edgewise_exact=False))
    forged_first_move = replace(universe.moves[0], data=("forged",))
    rejects("E23 raw universes reject non-replaying move certificates", ValueError,
            lambda: replace(
                universe,
                moves=(forged_first_move,) + universe.moves[1:],
            ))


def main() -> None:
    print("Experiment 69 -- bounded geometric lifts of the hexagon Graver chain")
    universe = GL.enumerate_gadget_universe()
    chain = GL.selected_graver_chain()
    section_a(universe)
    section_b(chain)
    _, endpoints = section_c(universe, chain)
    section_d(endpoints)
    section_e(universe, endpoints)
    section("F. Deterministic summary")
    print(f"  assertions passed                         : {PASS}")
    print("  carriers / directed moves                : 9,590 / 72,282")
    print("  Graver intermediate carrier lifts        : 0 / 0 / 0")
    print("  edgewise-exact T0--T9 path               : none (complete component)")
    print("  shortest balanced geometric path         : 3 flips, debt height 2")
    print("  Work-53 comparison                       : raw scalar syzygy, noncycle")
    print()
    print(f"ALL {PASS} WORK-54 ASSERTIONS PASSED")


if __name__ == "__main__":
    main()
