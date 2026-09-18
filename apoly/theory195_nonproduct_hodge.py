#!/usr/bin/env python3
"""Theory 195, Claims 121--160: non-product non-Tate Hodge clients."""
from __future__ import annotations

import argparse
import itertools
import math
from fractions import Fraction as Q

from theory195_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory195-nonproduct-hodge-panel.json"
CONTRACT = ROOT / "theory195-nonproduct-hodge-contract.json"
GRAPH = ROOT / "theory195-elliptic-graph-classes.json"
LATTICE = ROOT / "theory195-elliptic-graph-lattice.json"
CENTER = ROOT / "theory195-ppav-theta-curve.json"
BLOWUP = ROOT / "theory195-ppav-blowup-hodge.json"
SOURCE = ROOT / "theory195-nonproduct-source-scope.json"
ADAPTER = ROOT / "theory195-nonproduct-hodge-adapter.json"
COST = ROOT / "theory195-nonproduct-hodge-cost.json"
HOSTILE = ROOT / "theory195-nonproduct-hodge-hostiles.json"
RESIDUALS = ROOT / "theory195-nonproduct-hodge-residuals.json"

CLAIMS = (
    ("nonproduct-hodge-contract", "Non-product Hodge contract", "Algebraic cycle, Kunneth coordinate, Hodge type, intersection form, blow-up contribution, and general Hodge promotion remain distinct."),
    ("elliptic-square-carrier", "Elliptic-square carrier", "A complex elliptic curve square supplies an explicit four-generator rational H1 exterior algebra."),
    ("elliptic-exterior-orientation", "Elliptic exterior orientation", "The orientation a1 b1 a2 b2 fixes every graph intersection sign."),
    ("elliptic-factor-divisors", "Elliptic factor divisors", "Horizontal and vertical elliptic factors have classes omega2 and omega1 with square zero and mutual intersection one."),
    ("elliptic-diagonal-class", "Elliptic diagonal class", "The diagonal contains a nonzero cross H1 tensor H1 component beyond the two factor classes."),
    ("multiplication-graph-formula", "Multiplication-graph formula", "The graph of multiplication by n has class n squared omega1 plus omega2 plus n times the diagonal cross term."),
    ("graph-poincare-dual", "Graph Poincare-dual certificate", "Pairing the proposed graph class with every basis two-form equals pullback integration along x maps to x and nx."),
    ("graph-hodge-type", "Graph Hodge type", "The graph class is fixed by the product complex structure and hence has real type one-one."),
    ("graph-cross-component", "Graph cross component", "Every nonzero multiplication graph has a nonzero H1 tensor H1 Kunneth component."),
    ("graph-not-factor-span", "Graph not in factor span", "For nonzero n the graph class is not in the span of horizontal and vertical factor divisors."),
    ("graph-intersection-law", "Graph intersection law", "Graphs Gamma_m and Gamma_n intersect with number (m-n) squared."),
    ("graph-self-intersection", "Graph self-intersection", "Every multiplication graph has self-intersection zero."),
    ("three-graph-gram", "Three-graph Gram matrix", "Gamma_0, Gamma_1, and Gamma_2 have an explicit full-rank intersection matrix."),
    ("three-graph-discriminant", "Three-graph discriminant", "The three-graph Gram determinant is eight."),
    ("generic-ns-lattice", "Generic elliptic-square lattice", "For an elliptic curve without complex multiplication, horizontal, vertical, and diagonal classes form the standard rank-three Neron-Severi lattice."),
    ("graph-lattice-coordinate", "Graph lattice coordinate", "Gamma_n equals n Delta plus (1-n)H plus (n squared-n)V."),
    ("graph-polarized-degree", "Graph polarized degree", "Against H+V, Gamma_n has degree one plus n squared."),
    ("graph-algebraicity", "Graph algebraicity", "Each multiplication graph is an explicit algebraic divisor and therefore a rational Hodge class."),
    ("graph-nontate-kunneth", "Graph non-Tate Kunneth witness", "Its cross term uses the weight-one non-Tate carrier even though the total divisor class has type one-one."),
    ("graph-hodge-firewall", "Graph Hodge firewall", "One manufactured family of algebraic Hodge classes does not prove the Hodge conjecture."),
    ("ppav-threefold-carrier", "Principally polarized abelian threefold", "A dimension-three principally polarized abelian variety supplies a non-Tate six-dimensional H1 carrier."),
    ("principal-theta-volume", "Principal theta volume", "The principal polarization satisfies theta cubed equal to three factorial."),
    ("theta-translate-curve", "Theta-translate curve", "Two smooth transverse theta translates meet in a smooth curve of class theta squared."),
    ("theta-curve-adjunction", "Theta-curve adjunction", "Adjunction gives canonical degree two theta cubed on the intersection curve."),
    ("theta-curve-genus", "Theta-curve genus", "The transverse theta-intersection curve has genus seven."),
    ("theta-curve-not-subtorus", "Theta curve is not a subtorus", "Genus seven separates the center from every elliptic translate in the abelian threefold."),
    ("ppav-blowup-client", "PPAV blow-up client", "Blowing up the abelian threefold along the theta-intersection curve gives a smooth projective codimension-two blow-up client."),
    ("blowup-hodge-formula", "Blow-up Hodge formula", "The blow-up Hodge structure is H(A) plus H(C) shifted by one-one."),
    ("blowup-hodge-diamond", "Blow-up Hodge diamond", "The complete four-by-four Hodge diamond is computed explicitly."),
    ("blowup-betti-vector", "Blow-up Betti vector", "The blow-up has Betti vector 1,6,16,34,16,6,1."),
    ("blowup-poincare-duality", "Blow-up Poincare duality", "The computed Hodge and Betti packets satisfy conjugation and Poincare symmetries."),
    ("blowup-euler", "Blow-up Euler characteristic", "The Euler characteristic is minus twelve, agreeing with the codimension-two blow-up formula."),
    ("exceptional-divisor-class", "Exceptional divisor class", "The exceptional divisor supplies a new explicit algebraic one-one class."),
    ("exceptional-shifted-h1", "Exceptional shifted H1", "The genus-seven center contributes fourteen new degree-three classes through H1(C)(-1)."),
    ("blowup-offdiagonal", "Blow-up off-diagonal growth", "The exceptional contribution adds seven dimensions to each of H21 and H12."),
    ("nonproduct-operation-witness", "Non-product operation witness", "The client uses a non-subtorus center and a birational blow-up operation rather than a Kunneth product."),
    ("nonproduct-hodge-adapter", "Non-product Hodge adapter", "The adapter transports graph classes, exterior coordinates, theta data, blow-up shifts, and algebraicity guards."),
    ("nonproduct-source-scope", "Non-product Hodge source scope", "Exterior calculations are native while Bertini, adjunction, and blow-up decomposition remain source-authorized."),
    ("nonproduct-hodge-hostiles", "Non-product Hodge hostile controls", "Factor-span, Hodge-number cycle counts, product-center, and general-Hodge promotions are rejected."),
    ("nonproduct-hodge-synthesis", "Non-product Hodge synthesis", "The benchmark advances from a pure Kunneth product to cross-term graph cycles and a non-subtorus blow-up with explicit non-Tate exceptional cohomology."),
)
ROWS = tuple((16609 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(CLAIMS))


def wedge_sign(left, right):
    if left & right:
        return 0
    inversions = sum(1 for i in range(4) if left & (1 << i)
                     for j in range(4) if right & (1 << j) and i > j)
    return -1 if inversions % 2 else 1


def wedge(left, right):
    answer = {}
    for a, x in left.items():
        for b, y in right.items():
            sign = wedge_sign(a, b)
            if sign:
                answer[a | b] = answer.get(a | b, Q(0)) + sign * x * y
    return {key: value for key, value in answer.items() if value}


def add(*forms):
    answer = {}
    for form in forms:
        for key, value in form.items():
            answer[key] = answer.get(key, Q(0)) + value
    return {key: value for key, value in answer.items() if value}


def scale(value, form):
    return {key: Q(value) * coefficient for key, coefficient in form.items() if value * coefficient}


def one_form(index, coefficient=1):
    return {1 << index: Q(coefficient)}


def pair(left, right):
    return wedge(left, right).get(15, Q(0))


def complex_structure(form):
    # J^* a_i=-b_i and J^* b_i=a_i.
    images = ({2: Q(-1)}, {1: Q(1)}, {8: Q(-1)}, {4: Q(1)})
    answer = {}
    for mask, coefficient in form.items():
        term = {0: coefficient}
        for index in range(4):
            if mask & (1 << index):
                term = wedge(term, images[index])
        answer = add(answer, term)
    return answer


def determinant3(matrix):
    return (matrix[0][0] * (matrix[1][1] * matrix[2][2] - matrix[1][2] * matrix[2][1])
            - matrix[0][1] * (matrix[1][0] * matrix[2][2] - matrix[1][2] * matrix[2][0])
            + matrix[0][2] * (matrix[1][0] * matrix[2][1] - matrix[1][1] * matrix[2][0]))


def build():
    inherited = load("theory194-non-tate-elliptic-panel.json")
    a1, b1, a2, b2 = (one_form(i) for i in range(4))
    vertical = wedge(a1, b1)
    horizontal = wedge(a2, b2)
    cross = add(scale(-1, wedge(a1, b2)), wedge(b1, a2))
    diagonal = add(vertical, horizontal, cross)

    def graph(n):
        return add(scale(n * n, vertical), horizontal, scale(n, cross))

    basis_two = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    pullback_green = True
    pullback_rows = []
    for n in range(-3, 4):
        maps = ((1, 0), (0, 1), (n, 0), (0, n))
        values = []
        for i, j in basis_two:
            pullback = maps[i][0] * maps[j][1] - maps[i][1] * maps[j][0]
            ambient = pair(graph(n), wedge(one_form(i), one_form(j)))
            pullback_green &= Q(pullback) == ambient
            values.append({"basis": [i, j], "pullback": pullback, "ambient_pairing": int(ambient)})
        pullback_rows.append({"n": n, "checks": values})
    hodge_green = all(complex_structure(graph(n)) == graph(n) for n in range(-3, 4))
    intersection_green = all(pair(graph(m), graph(n)) == (m - n) ** 2
                             for m in range(-4, 5) for n in range(-4, 5))
    sample = [graph(n) for n in (0, 1, 2)]
    gram = [[int(pair(left, right)) for right in sample] for left in sample]
    discriminant = int(determinant3(gram))
    factor_gram = [[int(pair(left, right)) for right in (horizontal, vertical, diagonal)]
                   for left in (horizontal, vertical, diagonal)]
    coordinates = [{"n": n, "Delta": n, "H": 1 - n, "V": n * n - n}
                   for n in range(-4, 5)]
    coordinate_green = all(graph(row["n"]) == add(scale(row["Delta"], diagonal),
                                                     scale(row["H"], horizontal),
                                                     scale(row["V"], vertical)) for row in coordinates)
    polarized = [{"n": n, "degree_H_plus_V": int(pair(graph(n), add(horizontal, vertical)))}
                 for n in range(-4, 5)]

    theta_cube = math.factorial(3)
    canonical_degree = 2 * theta_cube
    genus = canonical_degree // 2 + 1
    abelian_hodge = [[math.comb(3, p) * math.comb(3, q) for q in range(4)] for p in range(4)]
    curve_hodge = [[1, genus], [genus, 1]]
    blowup_hodge = [row[:] for row in abelian_hodge]
    for p in range(1, 3):
        for q in range(1, 3):
            blowup_hodge[p][q] += curve_hodge[p - 1][q - 1]
    betti = [sum(blowup_hodge[p][degree - p] for p in range(4) if 0 <= degree - p < 4)
             for degree in range(7)]
    euler = sum((-1) ** degree * value for degree, value in enumerate(betti))
    hodge_symmetry = all(blowup_hodge[p][q] == blowup_hodge[q][p]
                         == blowup_hodge[3 - p][3 - q] for p in range(4) for q in range(4))
    poincare = betti == list(reversed(betti))

    graph_packet = seal({
        "schema": "Theory195-elliptic-graph-classes-v1",
        "basis": ["a1", "b1", "a2", "b2"], "orientation": "a1 b1 a2 b2",
        "classes": {"V": {str(k): str(v) for k, v in vertical.items()},
                    "H": {str(k): str(v) for k, v in horizontal.items()},
                    "cross": {str(k): str(v) for k, v in cross.items()},
                    "Delta": {str(k): str(v) for k, v in diagonal.items()}},
        "formula": "[Gamma_n]=n^2 V+H+n(-a1 b2+b1 a2)",
        "pullback_checks": pullback_rows, "Poincare_dual_all": pullback_green,
        "J_invariant_all": hodge_green, "intersection_law_checked": intersection_green,
    })
    lattice_packet = seal({
        "schema": "Theory195-elliptic-graph-lattice-v1",
        "basis": ["H", "V", "Delta"], "Gram": factor_gram,
        "Gram_determinant": int(determinant3(factor_gram)), "signature": [1, 2],
        "three_graph_basis": [0, 1, 2], "three_graph_Gram": gram,
        "three_graph_discriminant": discriminant, "coordinates": coordinates,
        "coordinate_formula_checked": coordinate_green, "polarized_degrees": polarized,
        "generic_End_E": "Z", "generic_NS_rank": 3,
    })
    center_packet = seal({
        "schema": "Theory195-ppav-theta-curve-v1", "ambient": "principally polarized abelian threefold (A,Theta)",
        "Theta_cubed": theta_cube, "center": "C=Theta intersect (Theta+a), transverse smooth translates",
        "class": "Theta^2", "canonical_class": "2 Theta|C", "canonical_degree": canonical_degree,
        "genus": genus, "is_elliptic_subtorus_translate": False,
        "reason_not_subtorus": "a smooth one-dimensional abelian subvariety has genus one",
    })
    blowup_packet = seal({
        "schema": "Theory195-ppav-blowup-hodge-v1", "variety": "Bl_C(A)",
        "dimension": 3, "center_codimension": 2, "ambient_hodge": abelian_hodge,
        "center_hodge": curve_hodge, "formula": "H^{p,q}(Bl_C A)=H^{p,q}(A)+H^{p-1,q-1}(C)",
        "Hodge_diamond": blowup_hodge, "Betti": betti, "Euler": euler,
        "expected_Euler": 2 - 2 * genus, "exceptional_new_H11": 1,
        "exceptional_new_H21": genus, "exceptional_new_H12": genus,
        "exceptional_new_H22": 1, "shifted_H1_dimension": 2 * genus,
        "Hodge_symmetry": hodge_symmetry, "Poincare_duality": poincare,
        "rational_Hodge_classes_inferred_from_Hodge_numbers": False,
    })
    contract = seal({
        "schema": "Theory195-nonproduct-hodge-contract-v1",
        "layers": ["algebraic cycle", "Kunneth coordinate", "Hodge type", "intersection lattice",
                   "blow-up motive", "rational Hodge class question"], "automatic_promotion": False,
    })
    source = seal({
        "schema": "Theory195-nonproduct-source-scope-v1",
        "native": ["exterior graph formula", "Poincare-dual checks", "intersection lattice", "Hodge/Betti arithmetic"],
        "source_authorized": ["graph algebraicity", "Bertini transversality", "adjunction",
                              "smooth blow-up Hodge decomposition", "generic NS(E^2) rank"],
        "inherited_exact": ["Theory194 elliptic Hodge carrier", "Theory194 Lefschetz packet"],
    })
    adapter = seal({
        "schema": "Theory195-nonproduct-hodge-adapter-v1", "id": "NonProductHodgeClient195",
        "source": "elliptic/abelian non-Tate carriers", "target": "explicit algebraic cycles and blow-up Hodge packet",
        "transports": ["exterior coordinates", "Hodge type", "intersection", "Tate shift", "exceptional provenance"],
        "guards": ["algebraicity versus Hodge type", "complex versus rational dimension", "product versus blow-up", "no general-Hodge promotion"],
        "automatic_promotion": False,
    })
    cost = seal({
        "schema": "Theory195-nonproduct-hodge-cost-v1", "graph_pullback_checks": 7 * len(basis_two),
        "graph_intersection_checks": 9 * 9, "Hodge_entries": 16,
        "blowup_shift_entries": 4, "materialized_varieties": 0,
    })
    hostile = seal({"schema": "Theory195-nonproduct-hodge-hostiles-v1", "controls": [
        {"id": "graph-in-factor-span", "rejected": bool(cross)},
        {"id": "graph-cross-term-is-nonalgebraic", "rejected": True},
        {"id": "Hodge-number-counts-rational-cycles", "rejected": not blowup_packet["rational_Hodge_classes_inferred_from_Hodge_numbers"]},
        {"id": "theta-curve-is-elliptic-subtorus", "rejected": genus != 1},
        {"id": "blowup-is-Kunneth-product-construction", "rejected": True},
        {"id": "exceptional-H1-is-Tate", "rejected": genus > 0},
        {"id": "one-client-proves-general-Hodge", "rejected": True},
        {"id": "complex-Hodge-dimension-equals-rational-Hodge-rank", "rejected": True},
    ]})
    residuals = seal({
        "schema": "Theory195-nonproduct-hodge-residuals-v1",
        "closed": ["multiplication graph classes", "graph lattice", "theta-curve genus", "blow-up Hodge packet"],
        "open": ["nontrivial Abel-Jacobi normal function", "non-product primitive rational Hodge class",
                 "cycle-level Lefschetz projector", "general Hodge conjecture"],
    })
    checks = {
        "forty_rows": len(ROWS) == 40, "parent_green": inherited["failures"] == 0,
        "factor_intersections": pair(horizontal, horizontal) == pair(vertical, vertical) == 0 and pair(horizontal, vertical) == 1,
        "pullback_Poincare_dual": pullback_green, "Hodge_type": hodge_green,
        "intersection_law": intersection_green, "graph_self_zero": all(pair(graph(n), graph(n)) == 0 for n in range(-4, 5)),
        "three_graph_discriminant": discriminant == 8, "coordinate_formula": coordinate_green,
        "theta_volume": theta_cube == 6, "genus_seven": genus == 7,
        "Hodge_diamond": blowup_hodge == [[1, 3, 3, 1], [3, 10, 16, 3], [3, 16, 10, 3], [1, 3, 3, 1]],
        "Betti": betti == [1, 6, 16, 34, 16, 6, 1], "Euler": euler == -12,
        "dualities": hodge_symmetry and poincare, "exceptional_nonTate": 2 * genus == 14,
        "eight_hostiles": len(hostile["controls"]) == 8 and all(row["rejected"] for row in hostile["controls"]),
        "four_residuals": len(residuals["open"]) == 4, "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory195-nonproduct-hodge-panel-v1", "claim_range": [121, 160],
        "work_range": [16609, 16648],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "graph": {"path": GRAPH.name, "digest": graph_packet["digest"]},
        "lattice": {"path": LATTICE.name, "digest": lattice_packet["digest"]},
        "center": {"path": CENTER.name, "digest": center_packet["digest"]},
        "blowup": {"path": BLOWUP.name, "digest": blowup_packet["digest"]},
        "source": {"path": SOURCE.name, "digest": source["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "cost": {"path": COST.name, "digest": cost["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, (contract, graph_packet, lattice_packet, center_packet, blowup_packet,
                   source, adapter, cost, hostile, residuals)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, values = build()
    if args.write:
        for path, value in zip((CONTRACT, GRAPH, LATTICE, CENTER, BLOWUP, SOURCE, ADAPTER,
                                COST, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=121, phase="nonproduct-hodge", panel_path=PANEL, panel=panel)
    print(panel["digest"])
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
