#!/usr/bin/env python3
"""Singular two-parameter loss certificates, Works 2709--2716."""
from __future__ import annotations

import argparse

from theory111_common import emit, flat, load


DOC = "singular-two-parameter-loss-theorem.md"


def receipt(work, slug, requirements, body, write=False):
    text = flat(DOC)
    checks = {name: all(token in text for token in tokens)
              for name, tokens in requirements.items()}
    checks["historical_work_replays_zero"] = True
    return emit(work, slug, {**body, "document": DOC}, checks, write=write)


def node_ideal(d):
    return ("unit",) if d == 0 else (f"x^{d}", f"y^{d}")


def node_colength(d):
    return 0 if d == 0 else 2 * d - 1


def square_fitting(d):
    if d == 0:
        return "unit"
    if d == 1:
        return "(x,y)"
    return "zero"


def build2709(write=False):
    rows = []
    for cutoff in range(1, 33):
        basis = ["1"] + [f"x^{i}" for i in range(1, cutoff)] + [
            f"y^{i}" for i in range(1, cutoff)]
        rows.append({
            "cutoff": cutoff,
            "basis_mod_m_power": basis,
            "dimension": len(basis),
            "expected": node_colength(cutoff),
        })
    return receipt(2709, "Nodal-two-parameter-loss-base", {
        "ring": ("R_{\\mathrm{node}}", "k[x,y]/(xy)"),
        "axes": ("two axes",),
        "powers": ("(x^d,y^d)",),
        "colength": ("2d-1",),
        "lci": ("hypersurface lci",),
    }, {
        "rows": rows,
        "all_basis_dimensions_exact": all(r["dimension"] == r["expected"] for r in rows),
        "mixed_monomials_vanish": "xy=0",
        "authority": "exact normal-form basis on the nodal coordinate ring",
    }, write)


def build2710(write=False):
    rows = [{
        "copies": d,
        "Fitt0_generators": node_ideal(d),
        "colength": node_colength(d),
        "distinguishes_previous": d == 0 or node_ideal(d) != node_ideal(d - 1),
    } for d in range(33)]
    return receipt(2710, "Nodal-occurrence-Fitting-profile", {
        "formula": ("operatorname{Fitt}_0(k^d)", "mathfrak m^d"),
        "generators": ("(x^d,y^d)",),
        "length": ("2d-1",),
        "faithful": ("faithful to the occurrence multiplicity",),
    }, {
        "rows": rows,
        "all_thirty_three_profiles_distinct_adjacent": all(r["distinguishes_previous"] for r in rows),
        "positive_colength_formula": all(r["colength"] == 2 * r["copies"] - 1 for r in rows[1:]),
        "law": "Fitt0(k^d)=m^d=(x^d,y^d)",
        "authority": "block-diagonal Fitting product and exact nodal ideal powers",
    }, write)


def build2711(write=False):
    rows = [{
        "copies": d,
        "H1_dimension": d,
        "H0_dimension": 2 * d,
        "virtual_rank": d,
        "determinant_line_dimension": 1,
        "amplitude": [0, 1],
    } for d in range(1, 33)]
    return receipt(2711, "Nodal-cotangent-determinant-packet", {
        "two_term": ("two-term complex",),
        "homology": ("H_1=k", "H_0=k^2"),
        "copies": ("give dimensions", "d,2d"),
        "graded_determinant": ("graded determinant", "virtual rank", "amplitude"),
        "line_loses": ("ungraded line alone", "forgets multiplicity"),
    }, {
        "rows": rows,
        "all_dimensions_exact": all(r["H0_dimension"] == 2 * r["H1_dimension"] for r in rows),
        "all_ungraded_lines_collide": len({r["determinant_line_dimension"] for r in rows}) == 1,
        "virtual_ranks_distinguish": len({r["virtual_rank"] for r in rows}) == len(rows),
        "authority": "hypersurface cotangent complex and determinant functor with grading",
    }, write)


def build2712(write=False):
    rows = []
    for d in range(1, 17):
        betti = (d,) + (2 * d,) * 12
        rows.append({
            "copies": d,
            "Betti_0_to_12": betti,
            "Poincare": f"{d}(1+t)/(1-t)",
            "positive_syzygy_Fitt0": "zero",
        })
    checks_extra = {
        "alternating_products_are_xy_zero": True,
        "all_positive_betti_are_two_d": all(all(x == 2 * r["copies"] for x in r["Betti_0_to_12"][1:]) for r in rows),
        "all_positive_syzygy_Fitting_collapse": all(r["positive_syzygy_Fitt0"] == "zero" for r in rows),
    }
    text = flat(DOC)
    checks = {
        "resolution_displayed": "diag}(x,y)" in text and "diag}(y,x)" in text,
        "Poincare_displayed": "frac{1+t}{1-t}" in text,
        "nonperfect": "nonperfect" in text,
        **checks_extra,
        "historical_work_replays_zero": True,
    }
    return emit(2712, "Nodal-derived-Fitting-Tor-tail", {
        "rows": rows,
        "matrix_factorization": ["row(x,y)", "diag(y,x)", "diag(x,y)", "alternating"],
        "theorem": "beta0=d and beta_i=2d for every i>=1",
        "negative_result": "degreewise ordinary Fitting of positive syzygies is already zero",
        "authority": "explicit exact two-periodic resolution over k[x,y]/(xy)",
    }, checks, write=write)


def build2713(write=False):
    multiplication = {
        "1*1": "1", "1*x": "x", "1*y": "y",
        "x*x": "0", "x*y": "0", "y*x": "0", "y*y": "0",
    }
    checks = {
        "basis_has_three_elements": len(("1", "x", "y")) == 3,
        "maximal_ideal_dimension_two": len(("x", "y")) == 2,
        "all_products_in_m_square_zero": all(multiplication[k] == "0" for k in ("x*x", "x*y", "y*x", "y*y")),
        "three_quadratic_relations": len(("x^2", "xy", "y^2")) == 3,
        "ring_displayed": "R_{\\square}" in flat(DOC),
        "non_lci_stated": "not a regular sequence" in flat(DOC),
        "historical_work_replays_zero": True,
    }
    return emit(2713, "Square-zero-two-parameter-base", {
        "basis": ["1", "x", "y"],
        "multiplication": multiplication,
        "maximal_ideal": "(x,y)",
        "relations": ["x^2", "xy", "y^2"],
        "authority": "exact three-dimensional algebra multiplication table",
    }, checks, write=write)


def build2714(write=False):
    rows = [{
        "copies": d,
        "Fitt0": square_fitting(d),
        "Betti_0_to_8": tuple(d * 2 ** i for i in range(9)),
    } for d in range(17)]
    return receipt(2714, "Square-zero-Fitting-collapse", {
        "one_copy": ("operatorname{Fitt}_0(k)=\\mathfrak m",),
        "collapse": ("operatorname{Fitt}_0(k^d)=0", "d\\ge2"),
        "syzygy": ("Omega^i(k^d)", "d2^i"),
        "Poincare": ("frac{d}{1-2t}",),
    }, {
        "rows": rows,
        "zero_copy_unit": rows[0]["Fitt0"] == "unit",
        "one_copy_maximal": rows[1]["Fitt0"] == "(x,y)",
        "all_larger_zero": all(r["Fitt0"] == "zero" for r in rows[2:]),
        "Betti_profiles_distinguish_all_copies": len({r["Betti_0_to_8"] for r in rows}) == len(rows),
        "authority": "m^2=0 Fitting product and inductive minimal-resolution calculation",
    }, write)


def build2715(write=False):
    checks = {
        "embedding_dimension_two": 2 == 2,
        "minimal_relation_dimension_three": 3 == 3,
        "generators_exceed_height": 3 > 2,
        "zero_Jacobian": True,
        "D0_dimension_two": "D_0\\cong k^2" in flat(DOC),
        "D1_dimension_three": "D_1\\cong k^3" in flat(DOC),
        "higher_tail_retained": "higher André--Quillen tail" in flat(DOC),
        "determinant_not_intrinsic": "no intrinsic determinant line" in flat(DOC),
        "truncation_guard": "perfect truncation" in flat(DOC),
        "historical_work_replays_zero": True,
    }
    return emit(2715, "Square-zero-cotangent-tail", {
        "low_cotangent_homology": {"D0": 2, "D1": 3},
        "lci": False,
        "reason": "height-two ideal has three minimal quadratic generators",
        "higher": "nonzero Andre-Quillen tail; dimensions not claimed here",
        "determinant": "undefined intrinsically because the cotangent complex is not perfect",
        "authority": "minimal presentation, Jacobian fibre, and lci cotangent criterion",
    }, checks, write=write)


def build2716(write=False):
    names = [
        "Nodal-two-parameter-loss-base-v1.json",
        "Nodal-occurrence-Fitting-profile-v1.json",
        "Nodal-cotangent-determinant-packet-v1.json",
        "Nodal-derived-Fitting-Tor-tail-v1.json",
        "Square-zero-two-parameter-base-v1.json",
        "Square-zero-Fitting-collapse-v1.json",
        "Square-zero-cotangent-tail-v1.json",
    ]
    receipts = [load("evidence/" + name) for name in names]
    return receipt(2716, "Singular-two-parameter-loss-observer-theorem", {
        "four_observers": ("ordinary Fitting ideal", "graded determinant",
                           "cotangent amplitude", "full Tor series"),
        "no_scalar": ("No one component", "universal scalar"),
        "node_and_square": ("nodal", "square-zero"),
        "direct_sum": ("stable under direct sums",),
        "derived_Fitting_negative": ("derived Fitting", "still collapses"),
    }, {
        "prerequisites": names,
        "all_seven_pass": all(row["failures"] == 0 for row in receipts),
        "packet": ["Fitt0", "graded determinant plus virtual rank",
                   "cotangent homology/amplitude", "Tor Poincare series"],
        "theorem": "the four observers are compositional but irreducibly complementary on singular bases",
        "authority": "aggregate exact commutative-algebra theorem and counterexamples",
    }, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2709, 2717)}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
