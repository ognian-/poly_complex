"""exp61 -- cancellation complexes and exact carrier certificates (work 46).

The experiment has four independent cuts:

* replace historical zero-differential ``CatPhi`` presentation tables by the
  coefficientwise identity-cancellation complex and exhibit integral maps and
  a homotopy for the one chosen stabilization move;
* recognize all vertex and edge links of explicit simplicial 3-complexes;
* replay two finite Pachner histories as construction certificates; and
* separate the Poincare homology sphere from ``boundary Delta^4`` using the
  actual Sage fundamental-group presentations and exhaustive maps to ``A5``.

No expected Hom count is substituted into the enumeration, and no floating
point calculation or random sampling is used.
"""

from __future__ import annotations

from collections import Counter
import sys
from pathlib import Path

import sympy as sp
from sage.all import AlternatingGroup, simplicial_complexes

_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from apoly.cat import CatPhi, cat_phi, distinguishes_equal_phi, euler_characteristic
from apoly.cell import CellComplex, passes_homology_3sphere_screen
from apoly.certification import (
    ChainMap,
    IntegralChainComplex,
    PachnerMove,
    certify_simplicial_3complex,
    coefficientwise_cancellation,
    compose_chain_maps,
    enumerate_homomorphisms_to_finite_group,
    fundamental_group_certificate,
    identity_chain_map,
    integral_homology_signature,
    permute_chain_basis,
    replay_pachner_history,
    stabilize_canceling_pair,
    verify_chain_homotopy,
)
from apoly.core import ArithComplex, make_vars
from apoly import pachner as P


_PASS = 0


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def check(label: str, condition: bool, detail: str = "") -> None:
    global _PASS
    if not condition:
        raise AssertionError(label + (f": {detail}" if detail else ""))
    _PASS += 1
    print(f"  [PASS] {label}" + (f"  -- {detail}" if detail else ""))


def rejects_value_error(label: str, thunk) -> None:
    try:
        thunk()
    except ValueError:
        check(label, True)
        return
    check(label, False, "malformed public input was accepted")


def add_face(complex_: ArithComplex, labels) -> None:
    vertices = [complex_.add_vertex(label) for label in labels]
    complex_.add_face(vertices)


def one_x_presentation(x, *, with_pair: bool) -> ArithComplex:
    result = ArithComplex(name="x plus optional canceling pair")
    add_face(result, (x, 1, 1))
    if with_pair:
        add_face(result, (x, 1, 1))
        add_face(result, (x, -1, 1))
    return result


def manual_cat(positive: int, negative: int, x) -> CatPhi:
    counts = Counter()
    if positive:
        counts[(0, (1,))] = positive
    if negative:
        counts[(1, (1,))] = negative
    return CatPhi(counts, {"x": 0}, {"x": x}, positive + negative,
                  positive + negative)


def cancellation_section() -> None:
    section("§A  coefficientwise cancellation and explicit chain homotopy")
    (x,) = make_vars("x")
    before = one_x_presentation(x, with_pair=False)
    after = one_x_presentation(x, with_pair=True)
    old_before, old_after = cat_phi(before), cat_phi(after)
    new_before = coefficientwise_cancellation(old_before)
    new_after = coefficientwise_cancellation(old_after)

    phi_equal, cat_equal, _ = distinguishes_equal_phi(before, after)
    check("A1  inserting one (+x,-x) presentation pair preserves Phi",
          phi_equal and before.value() == after.value() == x)
    check("A2  historical zero-differential CatPhi changes under that move",
          not cat_equal and old_before.counts != old_after.counts)
    check("A3  historical zero-differential total ranks change from 1 to 3",
          old_before.total_rank() == 1 and old_after.total_rank() == 3)
    check("A4  both historical Euler characteristics are still Phi=x",
          euler_characteristic(old_before) == euler_characteristic(old_after) == x)
    check("A5  both cancellation-complex Euler polynomials are Phi=x",
          new_before.euler_polynomial() == new_after.euler_polynomial() == x)

    q = (1,)
    block_before = new_before.blocks[q]
    block_after = new_after.blocks[q]
    check("A6  coefficient table is presentation-independent in this move",
          new_before.coefficient_table() == new_after.coefficient_table() == {q: 1})
    check("A7  multigraded homology is H0=Z in degree x on both sides",
          new_before.homology_table() == new_after.homology_table()
          == {q: {0: 1}})
    check("A8  homology rank equals the absolute coefficient",
          new_after.total_homology_rank() == abs(block_after.coefficient) == 1)

    stabilization = stabilize_canceling_pair(block_before.complex, grade=q)
    check("A9  explicit canceling-pair stabilization certificate verifies",
          stabilization.verifies())
    check("A10 inclusion and projection are integral chain maps",
          stabilization.inclusion.is_chain_map()
          and stabilization.projection.is_chain_map())
    pi = compose_chain_maps(stabilization.projection, stabilization.inclusion)
    check("A11 p o i is the identity in every original degree",
          all(pi.component(n) == sp.eye(block_before.complex.rank(n))
              for n in block_before.complex.degrees))
    identity = identity_chain_map(stabilization.stabilized)
    ip = compose_chain_maps(stabilization.inclusion, stabilization.projection)
    check("A12 d h + h d = id - i p in every stabilized degree",
          verify_chain_homotopy(identity, ip, stabilization.homotopy))
    check("A13 stabilization is literally old d direct-sum [1]",
          stabilization.stabilized.differential(1)
          == sp.ImmutableMatrix([[0], [1]]))

    # Canonical coefficientwise pairing chooses the first positive basis;
    # explicit stabilization appended the new pair.  A degree-zero swap is
    # the exact isomorphism between those ordered presentations.
    permutation = permute_chain_basis(stabilization.stabilized, {0: (1, 0)})
    check("A14 the required within-degree basis permutation is a chain isomorphism",
          permutation.verifies())
    check("A15 permuted stabilization equals the canonical after-move differential",
          permutation.permuted.ranks == block_after.complex.ranks
          and permutation.permuted.differential(1)
          == block_after.complex.differential(1))
    into_after = compose_chain_maps(permutation.forward, stabilization.inclusion)
    out_of_after = compose_chain_maps(stabilization.projection, permutation.inverse)
    check("A16 the displayed move has explicit chain maps in both directions",
          into_after.is_chain_map() and out_of_after.is_chain_map()
          and compose_chain_maps(out_of_after, into_after).component(0) == sp.eye(1))

    positive_heavy = coefficientwise_cancellation(manual_cat(3, 1, x)).blocks[q].complex
    negative_heavy = coefficientwise_cancellation(manual_cat(1, 3, x)).blocks[q].complex
    positive_stab = stabilize_canceling_pair(positive_heavy, grade=q)
    negative_stab = stabilize_canceling_pair(negative_heavy, grade=q)
    check("A17 block stabilization works when positive rank exceeds negative rank",
          positive_stab.verifies()
          and positive_stab.original.free_homology_ranks()
          == positive_stab.stabilized.free_homology_ranks() == {0: 2})
    check("A18 block stabilization works when negative rank exceeds positive rank",
          negative_stab.verifies()
          and negative_stab.original.free_homology_ranks()
          == negative_stab.stabilized.free_homology_ranks() == {1: 2})

    rejects_value_error(
        "A19 absent-degree basis metadata is rejected",
        lambda: IntegralChainComplex({0: 1}, {}, {0: ("x",), 1: ("ghost",)}),
    )
    rejects_value_error(
        "A20 negative chain degrees are rejected",
        lambda: IntegralChainComplex({-1: 1}, {}, {-1: ("x",)}),
    )
    rejects_value_error(
        "A21 malformed chain-map matrix shapes are rejected",
        lambda: ChainMap(positive_heavy, positive_heavy, {0: sp.zeros(2, 2)}),
    )
    rejects_value_error(
        "A22 permutations in absent degrees are rejected",
        lambda: permute_chain_basis(positive_heavy, {9: ()}),
    )

    (y,) = make_vars("y")
    multi = ArithComplex(name="three monomial blocks")
    for _ in range(3):
        add_face(multi, (x, 1, 1))
    add_face(multi, (x, -1, 1))
    add_face(multi, (y, 1, 1))
    for _ in range(3):
        add_face(multi, (y, -1, 1))
    add_face(multi, (x, y, 1))
    add_face(multi, (x, y, -1))
    add_face(multi, (x, 0, y))
    old_multi = cat_phi(multi)
    new_multi = coefficientwise_cancellation(old_multi)
    axis = old_multi.axis
    qx = tuple(1 if i == axis["x"] else 0 for i in range(2))
    qy = tuple(1 if i == axis["y"] else 0 for i in range(2))
    qxy = tuple(1 for _ in range(2))
    check("A23 three-block presentation has Phi=2x-2y",
          multi.value() == 2 * x - 2 * y)
    check("A24 direct-sum Euler polynomial equals Phi coefficientwise",
          new_multi.euler_polynomial() == multi.value())
    check("A25 exact coefficient table is {x:2,y:-2}",
          new_multi.coefficient_table() == {qx: 2, qy: -2})
    check("A26 homology records two positive x and two negative y classes",
          new_multi.homology_table() == {qx: {0: 2}, qy: {1: 2}})
    check("A27 the zero xy coefficient block is explicitly contractible",
          qxy in new_multi.blocks
          and new_multi.blocks[qxy].complex.free_homology_ranks() == {})
    check("A28 killed zero-labelled faces create no block",
          old_multi.n_faces == 11 and old_multi.n_active == 10
          and len(new_multi.blocks) == 3)


def link_section():
    section("§B  exact vertex and edge link certificates")
    tetrahedron_facets = [(0, 1, 2, 3)]
    boundary_four_simplex = [
        tuple(sorted(set(range(5)) - {omitted})) for omitted in range(5)
    ]
    triple_face = [
        (0, 1, 2, 3),
        (0, 1, 2, 4),
        (0, 1, 2, 5),
    ]

    tetrahedron = certify_simplicial_3complex(tetrahedron_facets)
    check("B1 a tetrahedron is certified as a 3-manifold with boundary",
          tetrahedron.kind == "3_manifold_with_boundary" and tetrahedron.valid)
    check("B2 all four tetrahedron vertex links are combinatorial D2",
          len(tetrahedron.vertex_links) == 4
          and all(link.kind == "D2" for link in tetrahedron.vertex_links.values()))
    check("B3 all six tetrahedron edge links are intervals",
          len(tetrahedron.edge_links) == 6
          and all(link.kind == "interval" for link in tetrahedron.edge_links.values()))
    check("B4 tetrahedron vertex-link Euler/boundary data is exact",
          all(link.euler_characteristic == 1
                  and link.boundary_components == 1
                  and len(link.boundary_edges) == 3
              for link in tetrahedron.vertex_links.values()))
    check("B5 tetrahedron has exactly four boundary triangles",
          len(tetrahedron.boundary_triangles) == 4)

    sphere = certify_simplicial_3complex(boundary_four_simplex)
    check("B6 boundary Delta4 is certified as a closed 3-manifold",
          sphere.kind == "closed_3_manifold" and sphere.valid)
    check("B7 all five boundary-Delta4 vertex links are combinatorial S2",
          len(sphere.vertex_links) == 5
          and all(link.kind == "S2" for link in sphere.vertex_links.values()))
    check("B8 all ten boundary-Delta4 edge links are S1",
          len(sphere.edge_links) == 10
          and all(link.kind == "S1" for link in sphere.edge_links.values()))
    check("B9 closed vertex links have chi=2 and empty boundary",
          all(link.euler_characteristic == 2
                  and link.boundary_components == 0
                  and not link.boundary_edges
              for link in sphere.vertex_links.values()))

    singular = certify_simplicial_3complex(triple_face)
    check("B10 three tetrahedra sharing one face are rejected",
          not singular.valid and singular.kind == "invalid")
    check("B11 the negative records triangle incidence three and bad links",
          singular.triangle_incidence[(0, 1, 2)] == 3
          and any("incidence" in issue for issue in singular.issues)
          and any(not link.valid for link in singular.vertex_links.values())
          and any(not link.valid for link in singular.edge_links.values()))
    return boundary_four_simplex


def pachner_section() -> None:
    section("§C  replayed finite Pachner construction certificates")
    tetrahedron = P.tetrahedron()
    subdivided = P.pachner_1_4(tetrahedron, tetrahedron.tets[0])
    interior_vertex = P.find_4_1_vertices(subdivided)[0][0]
    one_four = replay_pachner_history(
        tetrahedron,
        (
            PachnerMove("1-4", tuple(sorted(tetrahedron.tets[0])), 0),
            PachnerMove("4-1", (interior_vertex,)),
        ),
        tetrahedron,
    )
    check("C1 exact 1->4->1 history applies and recovers its endpoint",
          one_four.valid and one_four.endpoint_matches)
    check("C2 exact tetrahedron counts along the history are 1,4,1",
          tuple(len(state) for state in one_four.states) == (1, 4, 1))
    check("C3 every 1<->4 state has valid low-dimensional links",
          all(kind == "3_manifold_with_boundary" for kind in one_four.local_kinds))
    check("C4 every 1<->4 step preserves the literal boundary",
          one_four.exact_boundary_preserved == (True, True))

    two = P.bipyramid_2()
    face = P.find_2_3_pairs(two)[0]
    three = P.pachner_2_3(two, face)
    edge = P.find_3_2_edges(three)[0]
    two_three = replay_pachner_history(
        two,
        (
            PachnerMove("2-3", tuple(sorted(face))),
            PachnerMove("3-2", tuple(sorted(edge))),
        ),
        two,
    )
    check("C5 exact 2->3->2 history applies and recovers its endpoint",
          two_three.valid and two_three.endpoint_matches)
    check("C6 exact tetrahedron counts along the history are 2,3,2",
          tuple(len(state) for state in two_three.states) == (2, 3, 2))
    check("C7 every 2<->3 state has valid low-dimensional links",
          all(kind == "3_manifold_with_boundary" for kind in two_three.local_kinds))
    check("C8 every 2<->3 step preserves the literal boundary",
          two_three.exact_boundary_preserved == (True, True))


def carrier_from_facets(facets) -> CellComplex:
    facets = [tuple(map(int, facet)) for facet in facets]
    vertices = sorted(set().union(*(set(facet) for facet in facets)))
    carrier = CellComplex(labels={vertex: 1 for vertex in vertices})
    for facet in facets:
        ordered = sorted(facet)
        base = carrier.add_face(ordered[1:])
        carrier.add_cell(ordered[0], base)
    return carrier


def fundamental_group_section(boundary_four_simplex) -> None:
    section("§D  homology-sphere false positive and the A5 detector")
    poincare_sage = simplicial_complexes.PoincareHomologyThreeSphere()
    poincare_facets = [
        tuple(int(vertex) for vertex in facet) for facet in poincare_sage.facets()
    ]
    poincare = certify_simplicial_3complex(poincare_facets)
    standard = certify_simplicial_3complex(boundary_four_simplex)

    check("D1 Sage Poincare fixture has 16 vertices and 90 tetrahedra",
          len(set().union(*(set(f) for f in poincare_facets))) == 16
          and len(poincare_facets) == 90)
    check("D2 Poincare and boundary Delta4 both have all vertex links S2",
          poincare.kind == standard.kind == "closed_3_manifold"
          and all(link.kind == "S2" for link in poincare.vertex_links.values())
          and all(link.kind == "S2" for link in standard.vertex_links.values()))
    check("D3 both have all edge links S1",
          all(link.kind == "S1" for link in poincare.edge_links.values())
          and all(link.kind == "S1" for link in standard.edge_links.values()))

    homology_p = integral_homology_signature(poincare_facets)
    homology_s = integral_homology_signature(boundary_four_simplex)
    expected_homology = {0: (0,), 3: (0,)}
    check("D4 both have the same ordinary integral homology as S3",
          homology_p == homology_s == expected_homology,
          f"H={homology_p}")

    pi_p = fundamental_group_certificate(poincare_facets)
    pi_s = fundamental_group_certificate(boundary_four_simplex)
    check("D5 Sage exposes a two-generator, two-relator Poincare presentation",
          pi_p.generator_count == 2 and len(pi_p.relator_words) == 2
          and all(pi_p.relator_words))
    check("D6 the presentation orders separate 120 from 1",
          pi_p.order == 120 and pi_s.order == 1)
    check("D7 boundary Delta4 has the empty presentation",
          pi_s.generator_count == 0 and pi_s.relator_words == ())

    a5 = AlternatingGroup(5)
    hom_p = enumerate_homomorphisms_to_finite_group(pi_p, a5)
    hom_s = enumerate_homomorphisms_to_finite_group(pi_s, a5)
    check("D8 Poincare enumeration tests all 60^2 generator assignments",
          hom_p.assignments_checked == 3600
          and hom_p.relator_words == pi_p.relator_words)
    check("D9 actual relator substitution finds exactly 121 maps to A5",
          hom_p.homomorphism_count == 121)
    check("D10 the image distribution is one trivial map plus 120 surjections",
          hom_p.image_order_counts == {1: 1, 60: 120})
    check("D11 the trivial source has exactly one map to A5",
          hom_s.assignments_checked == hom_s.homomorphism_count == 1
          and hom_s.image_order_counts == {1: 1})
    check("D12 normalized trivial-cocycle values are 121/60 versus 1/60",
          hom_p.normalized_groupoid_count == sp.Rational(121, 60)
          and hom_s.normalized_groupoid_count == sp.Rational(1, 60))

    automorphism_count = int(a5.holomorph().order() // a5.order())
    check("D13 the 120 surjections match |Aut(A5)| and have kernel order two",
          automorphism_count == 120
          and pi_p.order // a5.order() == 2
          and int(pi_p.group.center().order()) == 2)

    poincare_carrier = carrier_from_facets(poincare_facets)
    check("D14 the old homology-sphere screen retains its false positive",
          passes_homology_3sphere_screen(poincare_carrier)
          and pi_p.order == 120)
    check("D15 homology plus all low links cannot recognize S3",
          homology_p == homology_s
          and {link.kind for link in poincare.vertex_links.values()}
              == {link.kind for link in standard.vertex_links.values()} == {"S2"}
          and {link.kind for link in poincare.edge_links.values()}
              == {link.kind for link in standard.edge_links.values()} == {"S1"}
          and pi_p.order != pi_s.order)


def main() -> int:
    print("=" * 78)
    print("exp61 -- coefficientwise categorification + exact carrier certificates")
    print("=" * 78)
    cancellation_section()
    boundary_four_simplex = link_section()
    pachner_section()
    fundamental_group_section(boundary_four_simplex)
    print()
    print("=" * 78)
    print(f"exp61 summary: {_PASS} PASS, 0 FAIL ({_PASS} checks, fail-fast)")
    print("All exact checks passed; arbitrary 3-sphere/3-ball recognition remains open.")
    print("=" * 78)
    return 0


if __name__ == "__main__":
    sys.exit(main())
