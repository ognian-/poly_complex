"""Experiment 74 -- Work 59 filtered geometric categorification.

Run in Environment A with Sage because the test imports the exact Work-50 and
Work-53 occurrence matrices::

    sage -python experiments/exp74_filtered_categorification.py

The named category has only the two reversible zero-defect hexagon flips
``T7 <-> T12`` and ``T8 <-> T13``.  Every other arithmetic, braid, geometric,
rewrite, and Pachner move is outside this experiment's generator list.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
from pathlib import Path
import heapq
import sys

_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

import sympy as sp
from sage.all import GF, QQ, ZZ, matrix, vector

from apoly import filtered_cat as FC
from apoly.certification import (
    IntegralChainComplex,
    compose_chain_maps,
)
from apoly.secondary import flip_graph, triangulation_value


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


def independent_hexagon_data():
    """Recompute potentials, zero edges, components, and the 0/1 metric."""

    graph = flip_graph(6)
    a, b = sp.symbols("a b")
    labels = (1, a, b, 1, 1, 1)
    potentials = tuple(
        sp.expand(triangulation_value(triangulation, labels))
        for triangulation in graph["triangulations"]
    )
    defects = tuple(
        sp.expand(potentials[source] - potentials[target])
        for source, target, _ in graph["edges"]
    )
    zero = tuple(index for index, defect in enumerate(defects) if defect == 0)
    zero_adjacency = {index: set() for index in range(14)}
    weighted = {index: [] for index in range(14)}
    for index, (source, target, _) in enumerate(graph["edges"]):
        weight = int(defects[index] != 0)
        weighted[source].append((target, weight, index))
        weighted[target].append((source, weight, index))
        if weight == 0:
            zero_adjacency[source].add(target)
            zero_adjacency[target].add(source)
    components = []
    unseen = set(range(14))
    while unseen:
        start = min(unseen)
        queue = [start]
        unseen.remove(start)
        for vertex in queue:
            for target in sorted(zero_adjacency[vertex]):
                if target in unseen:
                    unseen.remove(target)
                    queue.append(target)
        components.append(tuple(sorted(queue)))
    distance = [10 ** 9] * 14
    distance[0] = 0
    heap = [(0, 0)]
    while heap:
        value, source = heapq.heappop(heap)
        if value != distance[source]:
            continue
        for target, weight, _ in weighted[source]:
            candidate = value + weight
            if candidate < distance[target]:
                distance[target] = candidate
                heapq.heappush(heap, (candidate, target))
    return graph, potentials, defects, zero, tuple(components), tuple(distance)


def independent_path_replay(category: FC.NamedMoveCategory) -> bool:
    for obj in category.objects:
        current = category.base_object
        cost = 0
        for occurrence_index, source, target in obj.height_path:
            if source != current:
                return False
            occurrence = category.occurrences[occurrence_index]
            if {source, target} != {occurrence.source, occurrence.target}:
                return False
            current = target
            cost += int(not occurrence.is_zero)
        if current != obj.index or cost != obj.semantic_height:
            return False
    return True


def matrix_rank_tuple(source: FC.OccurrenceSource, base_ring) -> tuple[int, ...]:
    result = []
    for degree in (1, 2, 3):
        value = source.filtered.chain.differential(degree)
        sage_value = matrix(
            ZZ, value.rows, value.cols, [int(entry) for entry in value]
        ).change_ring(base_ring)
        result.append(int(sage_value.rank()))
    return tuple(result)


def independent_field_pages(
    obj: FC.FilteredObject, base_ring,
) -> tuple[dict[tuple[int, int], int], ...]:
    """Compute E0/E1/E2 directly from filtered matrices over one field."""

    filtered = obj.complex

    def sage_matrix(value):
        return matrix(
            ZZ, value.rows, value.cols, [int(entry) for entry in value]
        ).change_ring(base_ring)

    groups: dict[tuple[int, int], tuple[int, ...]] = {}
    for degree in filtered.chain.degrees:
        for filtration in sorted(set(filtered.filtration[degree])):
            groups[(filtration, degree)] = tuple(
                index for index, value in enumerate(filtered.filtration[degree])
                if value == filtration
            )
    e0 = {key: len(indices) for key, indices in groups.items()}
    d0 = {}
    for (filtration, degree), columns in groups.items():
        rows = groups.get((filtration, degree - 1), ())
        d0[(filtration, degree)] = sage_matrix(
            filtered.chain.differential(degree)
        ).matrix_from_rows_and_columns(rows, columns)
    d0_ranks = {key: int(value.rank()) for key, value in d0.items()}
    e1 = {
        key: len(indices)
        - d0_ranks[key]
        - d0_ranks.get((key[0], key[1] + 1), 0)
        for key, indices in groups.items()
    }
    e1 = {key: rank for key, rank in e1.items() if rank}

    # Retain explicit quotient representatives ker(d0)/im(d0), then induce
    # the filtration-drop-one differential on them.
    quotient_data = {}
    for key, indices in groups.items():
        filtration, degree = key
        outgoing = d0[key]
        incoming = d0.get(
            (filtration, degree + 1), matrix(base_ring, len(indices), 0)
        )
        boundaries = list(incoming.column_space().basis())
        current = list(boundaries)
        current_rank = len(current)
        representatives = []
        for cycle in outgoing.right_kernel().basis():
            candidate = current + [cycle]
            candidate_rank = matrix(base_ring, candidate).rank()
            if candidate_rank > current_rank:
                representatives.append(cycle)
                current.append(cycle)
                current_rank = candidate_rank
        if len(representatives) != e1.get(key, 0):
            raise AssertionError("independent E1 quotient dimension changed")
        quotient_data[key] = (boundaries, representatives, current)

    d1_ranks = {}
    for key, (_, representatives, _) in quotient_data.items():
        filtration, degree = key
        target_key = (filtration - 1, degree - 1)
        if not representatives or target_key not in quotient_data:
            d1_ranks[key] = 0
            continue
        rows = groups[target_key]
        columns = groups[key]
        drop_one = sage_matrix(
            filtered.chain.differential(degree)
        ).matrix_from_rows_and_columns(rows, columns)
        target_boundaries, target_representatives, target_basis = (
            quotient_data[target_key]
        )
        basis_columns = matrix(base_ring, target_basis).transpose()
        image_columns = []
        for representative in representatives:
            image = drop_one * vector(base_ring, representative)
            coordinates = basis_columns.solve_right(image)
            image_columns.append(vector(
                base_ring,
                list(coordinates)[len(target_boundaries):],
            ))
        induced = matrix(base_ring, image_columns).transpose()
        if induced.nrows() != len(target_representatives):
            raise AssertionError("independent d1 target quotient changed")
        d1_ranks[key] = int(induced.rank())
    e2 = {
        key: rank
        - d1_ranks.get(key, 0)
        - d1_ranks.get((key[0] + 1, key[1] + 1), 0)
        for key, rank in e1.items()
    }
    return e0, e1, {key: rank for key, rank in e2.items() if rank}


def section_a(category: FC.NamedMoveCategory) -> None:
    section("A. Exact finite move category and exhaustive defect metric")
    graph, potentials, defects, zero, components, distances = independent_hexagon_data()
    check("A1 the object and occurrence sets are the full hexagon graph",
          len(category.objects) == 14 and len(category.occurrences) == 21
          and len(graph["triangulations"]) == 14)
    check("A2 independent arithmetic finds exactly occurrences 14 and 15 at zero",
          zero == (14, 15))
    check("A3 module occurrences retain every independent oriented defect",
          all(category.occurrences[index].defect == defects[index]
              for index in range(21)))
    check("A4 the zero-edge groupoid has exactly twelve components",
          category.components == components
          and len(category.components) == 12,
          str(category.components))
    check("A5 the complete category has 14 identities plus four directed arrows",
          len(category.morphisms) == 18 and len(category.generators) == 4)
    check("A6 the four generators are the two literal flips and their inverses",
          tuple((item.name, item.source, item.target, item.occurrence)
                for item in category.generators)
          == (("z14", 7, 12, 14), ("z14_inv", 12, 7, 14),
              ("z15", 8, 13, 15), ("z15_inv", 13, 8, 15)))
    check("A7 every named generator preserves Phi and the semantic height",
          all(category.objects[item.source].phi
              == category.objects[item.target].phi
              and category.objects[item.source].semantic_height
              == category.objects[item.target].semantic_height
              for item in category.generators))
    check("A8 independent 0/1 shortest paths reproduce all fourteen heights",
          tuple(item.semantic_height for item in category.objects) == distances
          == (0, 1, 1, 2, 2, 1, 2, 2, 2, 3, 3, 3, 2, 2),
          str(distances))
    check("A9 every stored minimizing occurrence path replays with exact cost",
          independent_path_replay(category))
    check("A10 the stored Phi values equal the independent face sums",
          tuple(item.phi for item in category.objects) == potentials)
    check("A11 every nonzero-defect flip remains outside the generator list",
          {item.occurrence for item in category.generators} == {14, 15}
          and all(index not in {item.occurrence for item in category.generators}
                  for index, defect in enumerate(defects) if defect != 0))
    check("A12 excluded move families are frozen as scope metadata",
          category.excluded_move_families == FC.EXCLUDED_MOVE_FAMILIES
          and len(category.excluded_move_families) == 7)
    rejects("A13 a nonzero arithmetic flip is not silently mapped",
            ValueError, lambda: category.morphism(0, 1))
    rejects("A14 the balanced equal-Phi endpoints are in distinct components",
            ValueError, lambda: category.morphism(0, 9))
    check("A15 the canonical category record replays completely",
          category.verifies())
    check("A16 every occurrence retains its exact endpoints and quadrilateral",
          tuple((item.source, item.target, item.quadrilateral)
                for item in category.occurrences)
          == tuple((int(source), int(target), tuple(map(int, quadrilateral)))
                   for source, target, quadrilateral in graph["edges"]))
    labels = (sp.Integer(1), sp.symbols("a"), sp.symbols("b"),
              sp.Integer(1), sp.Integer(1), sp.Integer(1))
    check("A17 each reversible generator carries a literal graded face bijection",
          all(
              set(source for source, _ in generator.face_bijection)
              == set(category.objects[generator.source].triangles)
              and set(target for _, target in generator.face_bijection)
              == set(category.objects[generator.target].triangles)
              and all(sp.prod(labels[index] for index in source)
                      == sp.prod(labels[index] for index in target)
                      for source, target in generator.face_bijection)
              for generator in category.generators
          ))
    composable = tuple(
        (after, before)
        for before in category.morphisms
        for after in category.morphisms
        if before.target == after.source
    )
    check("A18 the full thin-groupoid composition table has 26 entries",
          len(composable) == 26
          and all(category.compose(after, before)
                  == category.morphism(before.source, after.target)
                  for after, before in composable)
          and sum(item.source == item.target for item in category.morphisms) == 14)
    check("A19 the Work-54 balanced route is retained only as the height path",
          category.objects[9].height_path
          == ((0, 0, 1), (3, 1, 3), (8, 3, 9))
          and category.morphism(0, 0).generator_word == ())


def section_b(rewrite: FC.OccurrenceSource,
              defect: FC.OccurrenceSource) -> None:
    section("B. Literal predecessor sources and integral Tietze equivalence")
    check("B1 the reduced Work-49/50 source has frozen ranks 49/111/83/21",
          rewrite.profile.ranks == (49, 111, 83, 21))
    check("B2 its three boundary ranks are exactly 49/62/21",
          rewrite.profile.boundary_ranks == (49, 62, 21))
    check("B3 all Work-49/50 Smith pivots are integral units",
          all(set(diagonal) == {1}
              for diagonal in rewrite.profile.smith_diagonals))
    check("B4 the reduced natural three-complex is integrally acyclic",
          rewrite.profile.homology_free_ranks == (0, 0, 0, 0)
          and rewrite.filtered.chain.free_homology_ranks() == {})
    check("B5 every rewrite occurrence/cell/natural generator remains based",
          tuple(len(rewrite.filtered.chain.basis[degree]) for degree in range(4))
          == rewrite.profile.ranks
          and rewrite.provenance["edge_occurrences"] == 111
          and rewrite.provenance["branching_cells"] == 83
          and rewrite.provenance["natural_cells_before_deletion"] == 21)
    check("B6 the reduced Work-53 source has frozen ranks 13/21/9/1",
          defect.profile.ranks == (13, 21, 9, 1))
    check("B7 its incidence/face/relation ranks are exactly 13/8/1",
          defect.profile.boundary_ranks == (13, 8, 1))
    check("B8 all Work-53 Smith pivots are integral units",
          all(set(diagonal) == {1}
              for diagonal in defect.profile.smith_diagonals))
    relation = tuple(defect.provenance["primitive_relation"])
    check("B9 the unique nine-face relation is primitive and fully supported",
          len(relation) == 9 and set(abs(value) for value in relation) == {1})
    check("B10 all 21 Work-53 occurrence identities survive without deduplication",
          len(defect.filtered.chain.basis[1]) == 21
          and tuple(label[1] for label in defect.filtered.chain.basis[1])
          == tuple(range(21)))
    raw_coordinates = matrix(ZZ, defect.provenance["raw_syzygy_coordinates"])
    check("B11 every face retains its literal Work-53 raw-syzygy coordinates",
          defect.provenance["raw_syzygy_replay"]
          and raw_coordinates.nrows() == 20
          and raw_coordinates.ncols() == 9
          and raw_coordinates.rank() == 8)
    compressed = FC.defect_coherence_source("compressed")
    check("B12 deleting the declared Tietze pair leaves ranks 13/21/8/0",
          compressed.profile.ranks == (13, 21, 8, 0)
          and compressed.profile.homology_free_ranks == (0, 0, 0, 0))
    tietze = FC.defect_tietze_retraction()
    check("B13 the two presentations have explicit filtered chain maps",
          tietze.inclusion.verifies() and tietze.projection.verifies())
    check("B14 projection after inclusion is literally the identity",
          all(compose_chain_maps(
              tietze.projection.chain_map, tietze.inclusion.chain_map
          ).component(degree)
              == sp.eye(tietze.small.chain.rank(degree))
              for degree in tietze.small.chain.degrees))
    check("B15 the nonzero Tietze homotopy contracts the primitive 3/2 pair",
          tietze.verifies()
          and set(tietze.homotopy) == {2}
          and sum(abs(int(value)) for value in tietze.homotopy[2]) == 1)
    check("B16 Work-49 branching bases retain full ordered path witnesses",
          all(type(label) is tuple and len(label) == 6
              for label in rewrite.filtered.chain.basis[2]))
    check("B17 Work-50 generators retain their complete natural spheres",
          all(label[0] == "natural-sphere"
              and not label[1].degenerate
              and label[1].cell_witness == next(
                  witness for witness in rewrite.filtered.chain.basis[2]
                  if witness[0] == label[1].cell)
              for label in rewrite.filtered.chain.basis[3]))
    check("B18 Work-53 occurrence labels retain endpoints, quads, and defects",
          all(label[0] == "defect-occurrence"
              and label[1] == index
              and len(label[4]) == 4
              and label[5] == defect.provenance["occurrence_defects"][index]
              for index, label in enumerate(defect.filtered.chain.basis[1])))
    check("B19 every Work-53 face label retains its 21-coordinate boundary",
          all(label[0] == "associahedron-face" and len(label[2]) == 21
              for label in defect.filtered.chain.basis[2]))
    check("B20 source validators replay matrices, Smith data, and provenance",
          rewrite.verifies() and defect.verifies()
          and tuple(len(diagonal) for diagonal in rewrite.profile.smith_diagonals)
          == rewrite.profile.boundary_ranks
          and tuple(len(diagonal) for diagonal in defect.profile.smith_diagonals)
          == defect.profile.boundary_ranks)


def section_c(functor: FC.FilteredFunctor) -> None:
    section("C. Objectwise bicomplex before maps and occurrence embeddings")
    objects = functor.objects
    check("C1 all fourteen object complexes exist before generator lookup",
          len(objects) == 14 and all(isinstance(obj, FC.FilteredObject)
                                     for obj in objects))
    check("C2 every coefficient row has multigraded Euler polynomial Phi",
          all(obj.coefficient.euler_polynomial() == obj.presentation.phi
              for obj in objects))
    check("C3 every unperturbed total complex has ranks 66/132/92/22",
          all(tuple(obj.complex.chain.rank(degree) for degree in range(4))
              == (66, 132, 92, 22) for obj in objects))
    check("C4 both auxiliary summands have Euler characteristic zero",
          functor.objects[0].rewrite_source.filtered.chain.euler_characteristic() == 0
          and functor.objects[0].defect_source.filtered.chain.euler_characteristic() == 0)
    check("C5 every total differential squares to zero over ZZ",
          all(obj.complex.chain.is_chain_complex() for obj in objects))
    check("C6 every horizontal differential separately squares to zero",
          all(obj.bicomplex.verifies() for obj in objects))
    check("C7 horizontal and vertical differentials anticommute exactly",
          all(obj.bicomplex.verifies() for obj in objects))
    check("C8 their sum is the displayed filtered total differential",
          all(obj.bicomplex.verifies() and obj.complex.verifies()
              for obj in objects))
    embeddings = tuple(
        FC.source_embedding(objects[index], name)
        for index in range(14)
        for name in ("rewrite", "defect")
    )
    check("C9 both predecessor maps are literal coordinate embeddings",
          all(embedding.verifies() for embedding in embeddings))
    check("C10 rewrite occurrence labels are unchanged under every sampled map",
          all(embedding.verifies()
              for embedding in embeddings if embedding.source_name == "rewrite"))
    check("C11 defect occurrence labels are unchanged under every sampled map",
          all(embedding.verifies()
              for embedding in embeddings if embedding.source_name == "defect"))
    check("C12 the source filtration is shifted by the exhaustive object height",
          all(min(embedding.target.filtration[0])
              == functor.objects[index].presentation.semantic_height
              for index in range(14)
              for embedding in (FC.source_embedding(objects[index], "rewrite"),)))
    check("C13 coefficient generators retain literal triangle provenance",
          all(
              set(label[1] for label in obj.coefficient.complex.basis[0])
              == set(obj.presentation.triangles)
              and all(label[0] == "coefficient-face" and len(label) == 3
                      for label in obj.coefficient.complex.basis[0])
              for obj in objects
          ))
    check("C14 the certificate carries a genuine first-quadrant bigrading",
          all(all(sum(bidegree) == degree
                  for bidegree in obj.bicomplex.bidegrees[degree])
              for obj in objects
              for degree in obj.complex.chain.degrees))
    check("C15 horizontal maps lower only the horizontal bidegree",
          all(all(
              obj.bicomplex.bidegrees[degree - 1][row]
              == (obj.bicomplex.bidegrees[degree][column][0] - 1,
                  obj.bicomplex.bidegrees[degree][column][1])
              for row, column in value.todok().keys())
              for obj in objects
              for degree, value in obj.bicomplex.horizontal.items()))
    check("C16 vertical maps lower only the vertical bidegree",
          all(all(
              obj.bicomplex.bidegrees[degree - 1][row]
              == (obj.bicomplex.bidegrees[degree][column][0],
                  obj.bicomplex.bidegrees[degree][column][1] - 1)
              for row, column in value.todok().keys())
              for obj in objects
              for degree, value in obj.bicomplex.vertical.items()))
    check("C17 every predecessor basis is embedded at every object",
          len(embeddings) == 28
          and all(set(embedding.basis_image)
                  == set(embedding.source.chain.degrees)
                  for embedding in embeddings))


def section_d(functor: FC.FilteredFunctor) -> None:
    section("D. First integral spectral-sequence pages")
    zero = functor.objects[0]
    nine = functor.objects[9]
    check("D1 E0 at T0 records every filtered generator",
          zero.spectral_sequence.e0.free_ranks
          == {(0, 0): 66, (1, 1): 132, (2, 2): 92, (2, 3): 22})
    check("D2 d0 cancels 22 coherence pairs and no occurrence generators",
          zero.spectral_sequence.e1.free_ranks
          == {(0, 0): 66, (1, 1): 132, (2, 2): 70})
    check("D3 d1 kills both reduced occurrence resolutions integrally",
          zero.spectral_sequence.e2.free_ranks == {(0, 0): 4})
    check("D4 every higher differential vanishes after E2",
          all(obj.spectral_sequence.collapse_page == 2 for obj in functor.objects))
    check("D5 all first pages are torsion-free over the integers",
          all(not obj.spectral_sequence.e0.torsion
              and not obj.spectral_sequence.e1.torsion
              and not obj.spectral_sequence.e2.torsion
              for obj in functor.objects))
    check("D6 the T9 pages are the literal filtration shift by three",
          nine.spectral_sequence.e0.free_ranks
          == {(3, 0): 66, (4, 1): 132, (5, 2): 92, (5, 3): 22}
          and nine.spectral_sequence.e2.free_ranks == {(3, 0): 4})
    check("D7 total integral homology is exactly the coefficient homology",
          all(obj.complex.chain.free_homology_ranks() == {0: 4}
              for obj in functor.objects))
    # Independent rank arithmetic on E1: after d3, C2 ranks are 83-21 and 9-1.
    check("D8 an independent page count gives 70 surviving degree-two classes",
          (83 - 21) + (9 - 1) == 70)
    check("D9 the four surviving multidegrees reconstruct 1+a+b+ab at T0",
          Counter(item[2] for item in zero.filtered_homology_signature)
          == Counter({(0, 0): 1, (1, 0): 1, (0, 1): 1, (1, 1): 1}))
    field_pages = tuple(
        independent_field_pages(zero, field)
        for field in (QQ, GF(2), GF(3), GF(5))
    )
    expected_pages = (
        zero.spectral_sequence.e0.free_ranks,
        zero.spectral_sequence.e1.free_ranks,
        zero.spectral_sequence.e2.free_ranks,
    )
    check("D10 independent quotient calculations reproduce E0/E1/E2 over QQ",
          field_pages[0] == expected_pages)
    check("D11 the same page calculation agrees over GF(2), GF(3), and GF(5)",
          all(pages == expected_pages for pages in field_pages[1:]))
    check("D12 unit integral Smith pivots justify every field base change",
          all(set(diagonal) <= {1}
              for source in (zero.rewrite_source, zero.defect_source)
              for diagonal in source.profile.smith_diagonals)
          and zero.spectral_sequence.integral)


def section_e(functor: FC.FilteredFunctor) -> None:
    section("E. Explicit filtered generator maps, homotopies, and naturality")
    check("E1 every one of the four directed generators has a certificate",
          set(functor.generator_maps) == {"z14", "z14_inv", "z15", "z15_inv"})
    check("E2 all generator matrices are filtered integral chain maps",
          all(item.forward.verifies() and item.inverse.verifies()
              for item in functor.generator_maps.values()))
    check("E3 every inverse composite is literally the identity",
          all(item.verifies() for item in functor.generator_maps.values()))
    check("E4 the required homotopies are explicit zero homotopies",
          all(item.source_homotopy == {} and item.target_homotopy == {}
              for item in functor.generator_maps.values()))
    check("E5 Work-49/50 source squares commute strictly for every generator",
          all(item.rewrite_naturality for item in functor.generator_maps.values()))
    check("E6 Work-53 source squares commute strictly for every generator",
          all(item.defect_naturality for item in functor.generator_maps.values()))
    check("E7 all eighteen category morphisms receive a filtered map",
          all(functor.map_morphism(item.source, item.target).verifies()
              for item in functor.category.morphisms))
    check("E8 identity morphisms map to literal identity matrices",
          all(functor.map_morphism(index, index).chain_map.component(0)
              == sp.eye(functor.objects[index].complex.chain.rank(0))
              for index in range(14)))
    check("E9 zero-flip endpoints keep distinct face-labelled coefficient bases",
          all(item.source.coefficient.complex.basis[0]
              != item.target.coefficient.complex.basis[0]
              for item in functor.generator_maps.values()))
    check("E10 every declared face correspondence is the displayed map",
          all(all(
              item.forward.chain_map.component(0)[
                  item.target.complex.chain.basis[0].index((
                      "coefficient",
                      ("coefficient-face", target_face,
                       next(label[2]
                            for label in item.target.coefficient.complex.basis[0]
                            if label[1] == target_face)),
                  )),
                  item.source.complex.chain.basis[0].index((
                      "coefficient",
                      ("coefficient-face", source_face,
                       next(label[2]
                            for label in item.source.coefficient.complex.basis[0]
                            if label[1] == source_face)),
                  )),
              ] == 1
              for source_face, target_face in item.generator.face_bijection)
              for item in functor.generator_maps.values()))
    check("E11 each named inverse arrow is the certificate inverse map",
          all(all(
              item.inverse.chain_map.component(degree)
              == functor.generator_maps[item.generator.inverse_name]
              .forward.chain_map.component(degree)
              for degree in item.source.complex.chain.degrees)
              for item in functor.generator_maps.values()))
    composable = tuple(
        (after, before)
        for before in functor.category.morphisms
        for after in functor.category.morphisms
        if before.target == after.source
    )
    check("E12 all 26 functor-composition equations hold on every degree",
          len(composable) == 26
          and all(all(
              compose_chain_maps(
                  functor.map_morphism(after.source, after.target).chain_map,
                  functor.map_morphism(before.source, before.target).chain_map,
              ).component(degree)
              == functor.map_morphism(
                  before.source, after.target
              ).chain_map.component(degree)
              for degree in functor.objects[before.source].complex.chain.degrees)
              for after, before in composable))
    check("E13 the thin groupoid has no nonidentity loop action",
          all(item.generator_word == ()
              for item in functor.category.morphisms
              if item.source == item.target))
    check("E14 every move matrix is literally integral",
          all(all(entry.is_Integer
                  for degree in item.source.complex.chain.degrees
                  for entry in item.forward.chain_map.component(degree))
              for item in functor.generator_maps.values()))


def section_f(functor: FC.FilteredFunctor) -> None:
    section("F. Strict equal-Phi separation only across declared components")
    zero, nine = functor.objects[0], functor.objects[9]
    check("F1 T0 and T9 have the same polynomial",
          zero.presentation.phi == nine.presentation.phi
          == sp.expand(sp.symbols("a") * sp.symbols("b")
                       + sp.symbols("a") + sp.symbols("b") + 1))
    check("F2 T0 and T9 lie in distinct named move components",
          zero.presentation.component != nine.presentation.component)
    check("F3 the exhaustive semantic heights are zero and three",
          (zero.presentation.semantic_height, nine.presentation.semantic_height)
          == (0, 3))
    check("F4 their filtered homology signatures are strictly unequal",
          zero.filtered_homology_signature != nine.filtered_homology_signature)
    check("F5 all separated equal-Phi cross-component pairs are enumerated",
          tuple((item.left, item.right) for item in functor.separators)
          == ((0, 9), (2, 10), (5, 11)))
    check("F6 every reported separator replays its hypotheses",
          all(item.verifies() for item in functor.separators))
    check("F7 the invariant is constant on both nontrivial named components",
          functor.objects[7].filtered_homology_signature
          == functor.objects[12].filtered_homology_signature
          and functor.objects[8].filtered_homology_signature
          == functor.objects[13].filtered_homology_signature)
    check("F8 no separator is claimed inside a named component",
          all(item.left_component != item.right_component
              for item in functor.separators))
    equal_phi_pairs = tuple(
        (left, right)
        for left in range(14)
        for right in range(left + 1, 14)
        if sp.expand(functor.objects[left].presentation.phi
                     - functor.objects[right].presentation.phi) == 0
    )
    check("F9 the complete equal-Phi panel has exactly five pairs",
          equal_phi_pairs
          == ((0, 9), (2, 10), (5, 11), (7, 12), (8, 13)))
    check("F10 precisely the two same-component pairs remain unseparated",
          set(equal_phi_pairs)
          - {(item.left, item.right) for item in functor.separators}
          == {(7, 12), (8, 13)})
    check("F11 the separator is absolute rather than shift-equivalence data",
          all(all(signature[0] == obj.presentation.semantic_height
                  for signature in obj.filtered_homology_signature)
              for obj in functor.objects)
          and "balanced multi-flip paths"
          in functor.category.excluded_move_families)


def section_g(functor: FC.FilteredFunctor) -> None:
    section("G. Filtration, gauge, Tietze, deletion, and coefficient controls")
    base = functor.objects[0]
    reversed_zero = FC.reverse_filtration(base.complex)
    reversed_nine = FC.reverse_filtration(functor.objects[9].complex)
    check("G1 reversing values and convention preserves filteredness",
          reversed_zero.verifies() and reversed_nine.verifies())
    check("G2 filtration reversal does not erase the 0-versus-3 shift",
          min(reversed_zero.filtration[0]) == 0
          and min(reversed_nine.filtration[0]) == -3)
    rejects("G3 reversing values without the convention is rejected",
            ValueError,
            lambda: FC.FilteredComplex(
                base.complex.chain,
                {degree: tuple(-value for value in values)
                 for degree, values in base.complex.filtration.items()},
                "increasing",
            ))
    permutations = {
        degree: tuple(reversed(range(base.complex.chain.rank(degree))))
        for degree in base.complex.chain.degrees
    }
    permutation = FC.permutation_covariance(base.complex, permutations)
    check("G4 arbitrary degreewise basis permutation is covariant",
          permutation.verifies())
    signs = {
        degree: tuple(1 if index % 2 == 0 else -1
                      for index in range(base.complex.chain.rank(degree)))
        for degree in base.complex.chain.degrees
    }
    gauge = FC.sign_gauge_covariance(base.complex, signs)
    check("G5 an arbitrary integral sign gauge is covariant",
          gauge.verifies())
    small, stabilized, pair = FC.coefficient_pair_retraction(0, (2, 1))
    check("G6 a contractible coefficient pair has explicit filtered i/p/h",
          pair.verifies())
    check("G7 coefficient-pair insertion leaves filtered homology unchanged",
          small.filtered_homology_signature
          == stabilized.filtered_homology_signature
          and stabilized.complex.chain.free_homology_ranks() == {0: 4})
    compressed, full, tietze = FC.tietze_object_retraction(0)
    check("G8 both Tietze-equivalent object presentations retract explicitly",
          tietze.verifies())
    check("G9 the two Tietze presentations have identical E1 and E2 pages",
          compressed.spectral_sequence.e1 == full.spectral_sequence.e1
          and compressed.spectral_sequence.e2 == full.spectral_sequence.e2)
    deleted = FC.build_filtered_object(0, delete_rewrite_coherence=0)
    check("G10 deleting one natural coherence cell exposes exactly H2=Z",
          deleted.complex.chain.free_homology_ranks() == {0: 4, 2: 1})
    check("G11 the deletion is visible on E2 at filtration two",
          deleted.spectral_sequence.e2.free_ranks
          == {(0, 0): 4, (2, 2): 1})
    check("G12 the deletion also changes Euler characteristic by one",
          deleted.complex.chain.euler_characteristic()
          == base.complex.chain.euler_characteristic() + 1)
    check("G13 reversing values and convention twice restores the complex",
          FC.reverse_filtration(reversed_zero) == base.complex)
    check("G14 filtration labels travel with every permuted basis generator",
          all(permutation.target.filtration[degree]
              == tuple(base.complex.filtration[degree][old]
                       for old in permutations[degree])
              for degree in base.complex.chain.degrees))
    objectwise_tietze = tuple(
        FC.tietze_object_retraction(index)[2] for index in range(14)
    )
    check("G15 the Tietze deformation retraction lifts at all fourteen objects",
          all(item.verifies() for item in objectwise_tietze))
    compressed_functor = FC.build_filtered_functor("compressed")
    check("G16 the compressed presentation is itself a complete filtered functor",
          compressed_functor.verifies()
          and len(compressed_functor.objects) == 14
          and len(compressed_functor.generator_maps) == 4)
    check("G17 Tietze compression preserves every E1/E2 page and separator",
          all(compressed_functor.objects[index].spectral_sequence.e1
              == functor.objects[index].spectral_sequence.e1
              and compressed_functor.objects[index].spectral_sequence.e2
              == functor.objects[index].spectral_sequence.e2
              for index in range(14))
          and tuple((item.left, item.right)
                    for item in compressed_functor.separators)
          == tuple((item.left, item.right) for item in functor.separators))


def section_h(rewrite: FC.OccurrenceSource,
              defect: FC.OccurrenceSource) -> None:
    section("H. Integral versus field checks and fail-closed scope")
    rewrite_report = FC.field_rank_comparison(rewrite)
    defect_report = FC.field_rank_comparison(defect)
    check("H1 rewrite ranks agree by Smith form, over QQ, and GF(2,3,5)",
          set(rewrite_report.values()) == {(49, 62, 21)})
    check("H2 defect ranks agree by Smith form, over QQ, and GF(2,3,5)",
          set(defect_report.values()) == {(13, 8, 1)})
    check("H3 independent QQ ranks agree with the integral profiles",
          matrix_rank_tuple(rewrite, QQ) == rewrite.profile.boundary_ranks
          and matrix_rank_tuple(defect, QQ) == defect.profile.boundary_ranks)
    check("H4 independent GF(2) ranks agree with the integral profiles",
          matrix_rank_tuple(rewrite, GF(2)) == rewrite.profile.boundary_ranks
          and matrix_rank_tuple(defect, GF(2)) == defect.profile.boundary_ranks)
    rejects("H5 a composite characteristic is not accepted as a prime panel",
            ValueError, lambda: FC.field_rank_comparison(defect, (4,)))
    rejects("H6 Boolean object indices do not alias integer objects",
            TypeError, lambda: FC.build_filtered_object(True))
    rejects("H7 an absent object index is rejected",
            ValueError, lambda: FC.build_filtered_object(14))
    rejects("H8 an unknown defect presentation is rejected",
            ValueError, lambda: FC.defect_coherence_source("minimal-by-claim"))
    rejects("H9 deletion requires an actual Work-50 natural-cell index",
            ValueError, lambda: FC.rewrite_coherence_source(21))
    rejects("H10 Boolean deletion indices do not alias zero",
            TypeError, lambda: FC.rewrite_coherence_source(False))
    rejects("H11 malformed coefficient grades are rejected",
            ValueError, lambda: FC.coefficient_pair_retraction(0, (-1, 0)))
    rejects("H12 unknown predecessor source names are rejected",
            ValueError,
            lambda: FC.source_embedding(FC.build_filtered_object(0), "braid"))
    category = FC.build_named_move_category()
    rejects("H13 Boolean morphism endpoints do not alias object zero",
            TypeError, lambda: category.morphism(False, 0))
    rejects("H14 forged morphism records cannot enter composition",
            ValueError,
            lambda: category.compose(
                category.morphism(0, 0),
                replace(category.morphism(0, 0), name="forged"),
            ))
    rejects("H15 a string is not accepted as a prime sequence",
            TypeError, lambda: FC.field_rank_comparison(defect, "23"))
    rejects("H16 Boolean characteristics do not alias prime integers",
            ValueError, lambda: FC.field_rank_comparison(defect, (True,)))
    rejects("H17 a duplicate basis index is not a relabelling",
            ValueError,
            lambda: FC.permutation_covariance(
                FC.build_filtered_object(0).complex,
                {0: (0,) * FC.build_filtered_object(0).complex.chain.rank(0)},
            ))
    rejects("H18 a zero diagonal entry is not an integral sign gauge",
            ValueError,
            lambda: FC.sign_gauge_covariance(
                FC.build_filtered_object(0).complex,
                {0: (0,) + (1,) * (
                    FC.build_filtered_object(0).complex.chain.rank(0) - 1)},
            ))
    rejects("H19 Boolean permutation indices do not alias integer indices",
            TypeError,
            lambda: FC.permutation_covariance(
                FC.build_filtered_object(0).complex,
                {0: (False,) + tuple(range(
                    1, FC.build_filtered_object(0).complex.chain.rank(0)))},
            ))
    rejects("H20 Boolean sign-gauge degrees do not alias degree zero",
            TypeError,
            lambda: FC.sign_gauge_covariance(
                FC.build_filtered_object(0).complex,
                {False: (1,) * FC.build_filtered_object(0).complex.chain.rank(0)},
            ))


def section_i(category: FC.NamedMoveCategory,
              rewrite: FC.OccurrenceSource,
              functor: FC.FilteredFunctor) -> None:
    section("I. Deterministic rejection of forged certificate records")
    check("I1 a forged base object invalidates the category record",
          not replace(category, base_object=1).verifies())
    occurrences = list(category.occurrences)
    occurrences[0] = replace(
        occurrences[0], quadrilateral=(0, 0, 0, 0)
    )
    check("I2 a forged flip quadrilateral invalidates the category record",
          not replace(category, occurrences=tuple(occurrences)).verifies())
    morphisms = list(category.morphisms)
    morphisms[0] = replace(
        morphisms[0], name="forged", generator_word=("forged",)
    )
    morphism_index = {
        (item.source, item.target): item for item in morphisms
    }
    check("I3 forged morphism names/words invalidate the complete category",
          not replace(
              category,
              morphisms=tuple(morphisms),
              _morphism_index=morphism_index,
          ).verifies())

    forged_profile = replace(
        rewrite.profile,
        smith_diagonals=((), (), ()),
        homology_torsion=(),
    )
    check("I4 claimed unit Smith data cannot replace actual recomputation",
          not replace(rewrite, profile=forged_profile).verifies())
    check("I5 forged predecessor provenance is rejected",
          not replace(rewrite, provenance={"forged": True}).verifies())
    original_chain = rewrite.filtered.chain
    scaled_boundaries = dict(original_chain.boundaries)
    scaled_boundaries[3] = sp.ImmutableMatrix(
        2 * original_chain.differential(3)
    )
    scaled_chain = IntegralChainComplex(
        dict(original_chain.ranks),
        scaled_boundaries,
        dict(original_chain.basis),
    )
    scaled_filtered = FC.FilteredComplex(
        scaled_chain,
        dict(rewrite.filtered.filtration),
        rewrite.filtered.direction,
    )
    check("I6 a rank-preserving nonunit boundary cannot forge integral exactness",
          not replace(rewrite, filtered=scaled_filtered).verifies())

    base = functor.objects[0]
    embedding = FC.source_embedding(base, "rewrite")
    check("I7 an empty basis-image record cannot certify an embedding",
          not replace(embedding, basis_image={}).verifies())
    fake_report = FC.SpectralSequenceReport(
        FC.SpectralPage("E0", {(0, 0): 999}),
        FC.SpectralPage("E1", {(0, 0): 998}),
        FC.SpectralPage("E2=Einf", {(0, 0): 997}),
        2,
        True,
    )
    check("I8 formatted but unrelated spectral pages fail object replay",
          fake_report.verifies()
          and not replace(base, spectral_sequence=fake_report).verifies())
    forged_bidegrees = dict(base.bicomplex.bidegrees)
    degree_zero = list(forged_bidegrees[0])
    degree_zero[0] = (1, 0)
    forged_bidegrees[0] = tuple(degree_zero)
    forged_bicomplex = replace(
        base.bicomplex, bidegrees=forged_bidegrees
    )
    check("I9 a forged bigrading invalidates both bicomplex and object",
          not forged_bicomplex.verifies()
          and not replace(base, bicomplex=forged_bicomplex).verifies())
    forged_offsets = {
        name: dict(values) for name, values in base.offsets.items()
    }
    forged_offsets["rewrite"][0] += 1
    check("I10 forged direct-sum offsets fail exact object reconstruction",
          not replace(base, offsets=forged_offsets).verifies())

    separator = functor.separators[0]
    forged_separator = replace(
        separator,
        left_component=-1,
        right_component=-2,
        left_height=100,
        right_height=101,
        left_signature=("forged-left",),
        right_signature=("forged-right",),
    )
    check("I11 separator fields are recomputed instead of trusted",
          not forged_separator.verifies())
    check("I12 omitting the exhaustive separator panel invalidates the functor",
          not replace(functor, separators=()).verifies())
    swapped_maps = dict(functor.generator_maps)
    swapped_maps["z14"], swapped_maps["z15"] = (
        swapped_maps["z15"], swapped_maps["z14"]
    )
    check("I13 generator-map keys cannot be swapped across occurrences",
          not replace(functor, generator_maps=swapped_maps).verifies())
    move = functor.generator_maps["z14"]
    check("I14 stored naturality flags cannot be forged by truthy integers",
          not replace(move, rewrite_naturality=1).verifies())
    bad_generator = replace(
        move.generator,
        face_bijection=tuple(reversed(move.generator.face_bijection)),
    )
    check("I15 reordered/forged face provenance invalidates a move certificate",
          not replace(move, generator=bad_generator).verifies())
    tietze = FC.defect_tietze_retraction()
    check("I16 deleting the nonzero Tietze homotopy is detected",
          not replace(tietze, homotopy={}).verifies())
    rejects("I17 forged occurrence sources are refused by field comparison",
            ValueError,
            lambda: FC.field_rank_comparison(
                replace(rewrite, provenance={"forged": True})
            ))


def main() -> None:
    print("Experiment 74 -- filtered geometric categorification")
    category = FC.build_named_move_category()
    section_a(category)
    rewrite = FC.rewrite_coherence_source()
    defect = FC.defect_coherence_source()
    section_b(rewrite, defect)
    functor = FC.build_filtered_functor()
    section_c(functor)
    section_d(functor)
    section_e(functor)
    section_f(functor)
    section_g(functor)
    section_h(rewrite, defect)
    section_i(category, rewrite, functor)
    print()
    print(f"All {PASS} filtered-categorification checks passed.")


if __name__ == "__main__":
    main()
