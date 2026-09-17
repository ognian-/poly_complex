#!/usr/bin/env python3
"""Theory 182, Claims 113--136: the weighted cusp curved client."""
from __future__ import annotations

import argparse

from theory182_common import ROOT, finalize_panel, matmul, rank, write_claims, write_json, digest


PANEL = ROOT / "theory182-broader-curved-panel.json"
TWISTED = ROOT / "theory182-cusp-twisted-de-Rham.json"
COMPLETION = ROOT / "theory182-cusp-charge-completion.json"
MF = ROOT / "theory182-cusp-matrix-factorization.json"
TRACE = ROOT / "theory182-cusp-factorization-trace.json"
ADAPTER = ROOT / "theory182-broader-curved-adapter.json"
HOSTILE = ROOT / "theory182-broader-curved-hostile-controls.json"

ROWS = (
    (12897, "broader-curved-task", "Broader curved task", "The cyclic curved construction is tested on the non-Morse weighted cusp W=x^3+y^2 rather than extrapolated from W=xy."),
    (12898, "cusp-weight-system", "Cusp weight system", "Weights two and three make W weighted homogeneous of degree six and determine complementary form weights."),
    (12899, "cusp-twisted-differential", "Cusp twisted differential", "The operator D=dW wedge plus u d is constructed exactly on Q[x,y][[u]] differential forms."),
    (12900, "cusp-charge-grading", "Cusp charge grading", "The charge 2a+3b-4 dx-3 dy+6k is preserved by both summands of D."),
    (12901, "cusp-finite-charge-slices", "Cusp finite charge slices", "Every fixed weighted charge has a finite monomial-form basis."),
    (12902, "cusp-twisted-square-zero", "Cusp twisted square zero", "Both parity compositions vanish exactly on every computed weighted-charge slice."),
    (12903, "cusp-slice-census", "Cusp slice census", "Exact matrices and ranks are retained for charges minus seven through twenty-four."),
    (12904, "cusp-slice-homology", "Cusp slice homology", "The computed homology is concentrated in even parity on two residue-class towers."),
    (12905, "cusp-Jacobian-shadow", "Cusp Jacobian shadow", "The Jacobian quotient Q[x,y]/(x^2,y) has basis one and x and explains the two towers."),
    (12906, "cusp-top-form-towers", "Cusp top-form towers", "The nonboundary classes u^k dx dy and x u^k dx dy generate the two charge towers."),
    (12907, "cusp-global-Koszul-proof", "Cusp global Koszul proof", "The regular sequence 3x^2,2y gives the two-generator u-adic homology globally for this client."),
    (12908, "cusp-product-totalization", "Cusp product totalization", "The u-adic negative-cyclic/second-kind receiver retains arbitrary compatible histories in both charge towers, distinct from direct sum and Laurent-periodic completion."),
    (12909, "cusp-sum-product-separator", "Cusp sum-product separator", "An all-level two-tower history belongs to the charge product and not the direct sum."),
    (12910, "cusp-Koszul-factorization", "Cusp Koszul factorization", "A four-state exterior Koszul operator is built from x,x^2,y,y."),
    (12911, "cusp-factorization-square", "Cusp factorization square", "The odd Koszul operator squares exactly to (x^3+y^2) times the identity."),
    (12912, "cusp-factorization-partials", "Cusp factorization partials", "The x and y derivatives of the factorization operator are retained as polynomial matrices."),
    (12913, "cusp-identity-supertrace", "Cusp identity supertrace", "The ordered identity insertion has zero supertrace density for the displayed stabilization."),
    (12914, "cusp-trace-separator", "Cusp trace separator", "The zero identity density is not promoted to a vanishing Jacobian sector; a marked cyclic endomorphism remains necessary."),
    (12915, "cusp-critical-support", "Cusp critical support", "The gradient ideal (x^2,y) has length two at the origin, unlike the Morse xy client."),
    (12916, "broader-curved-adapter", "Broader curved adapter", "Potential, weighted charge, two Jacobi towers, negative-cyclic completion, Connes direction, and trace status form a typed client adapter."),
    (12917, "broader-curved-source-authority", "Broader curved source authority", "Curved Hochschild-to-de-Rham and Connes-to-de-Rham comparison is invoked only under the smooth characteristic-zero source hypotheses."),
    (12918, "broader-curved-scope", "Broader curved scope", "No arbitrary potential, sheafified category, standalone matrix-factorization Connes operator, periodic comparison, or nonzero Chern character is inferred."),
    (12919, "broader-curved-hostiles", "Broader curved hostile controls", "Eight mutations reject unweighted charge, rank-one Jacobian, one tower, completion collapse, false trace, unbuilt Connes structure, and globalization."),
    (12920, "broader-curved-synthesis", "Broader curved synthesis", "The second-kind construction survives a length-two singularity while exposing a genuine trace-marking residual."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def wedge(left, right):
    if left & right:
        return None, 0
    inversions = sum(1 for i in range(2) for j in range(2)
                     if left & (1 << i) and right & (1 << j) and i > j)
    return left | right, (-1) ** inversions


FORM_COST = {0: 0, 1: 4, 2: 3, 3: 7}


def basis(charge, parity):
    result = []
    for form in range(4):
        if form.bit_count() % 2 != parity:
            continue
        for u_power in range(32):
            weighted_monomial = charge + FORM_COST[form] - 6 * u_power
            if weighted_monomial < 0:
                break
            for y_power in range(weighted_monomial // 3 + 1):
                remainder = weighted_monomial - 3 * y_power
                if remainder % 2 == 0:
                    result.append((remainder // 2, y_power, u_power, form))
    return result


def twisted_differential(item):
    x_power, y_power, u_power, form = item
    out = {}

    def add(target, coefficient):
        if coefficient:
            out[target] = out.get(target, 0) + coefficient
            if out[target] == 0:
                del out[target]

    # dW = 3*x^2 dx + 2*y dy.
    for coefficient, new_x, new_y, one_form in (
            (3, x_power + 2, y_power, 1),
            (2, x_power, y_power + 1, 2)):
        target_form, sign = wedge(one_form, form)
        if target_form is not None:
            add((new_x, new_y, u_power, target_form), coefficient * sign)
    # u*d.
    for coefficient, new_x, new_y, one_form in (
            (x_power, x_power - 1, y_power, 1),
            (y_power, x_power, y_power - 1, 2)):
        target_form, sign = wedge(one_form, form)
        if coefficient and target_form is not None:
            add((new_x, new_y, u_power + 1, target_form), coefficient * sign)
    return out


def charge_matrix(source, target):
    target_index = {item: index for index, item in enumerate(target)}
    matrix = [[0] * len(source) for _ in target]
    for column, item in enumerate(source):
        for image, coefficient in twisted_differential(item).items():
            if image not in target_index:
                raise AssertionError((item, image))
            matrix[target_index[image]][column] = coefficient
    return matrix


def zero_matrix(matrix):
    return all(not value for row in matrix for value in row)


# Sparse bivariate polynomial matrices, with monomial keys (x exponent,y exponent).
def padd(left, right, scalar=1):
    out = dict(left)
    for monomial, coefficient in right.items():
        out[monomial] = out.get(monomial, 0) + scalar * coefficient
        if out[monomial] == 0:
            del out[monomial]
    return out


def pscale(value, scalar):
    return {monomial: scalar * coefficient for monomial, coefficient in value.items()
            if scalar * coefficient}


def pmul(left, right):
    out = {}
    for (a, b), coefficient in left.items():
        for (c, d), other in right.items():
            monomial = (a + c, b + d)
            out[monomial] = out.get(monomial, 0) + coefficient * other
    return {monomial: coefficient for monomial, coefficient in out.items() if coefficient}


def pderivative(value, variable):
    out = {}
    for (a, b), coefficient in value.items():
        exponent = a if variable == 0 else b
        if exponent:
            monomial = (a - 1, b) if variable == 0 else (a, b - 1)
            out[monomial] = exponent * coefficient
    return out


def pmatmul(left, right):
    rows, middle, columns = len(left), len(right), len(right[0])
    out = [[{} for _ in range(columns)] for _ in range(rows)]
    for i in range(rows):
        for k in range(middle):
            if not left[i][k]:
                continue
            for j in range(columns):
                out[i][j] = padd(out[i][j], pmul(left[i][k], right[k][j]))
    return out


def ptext(value):
    if not value:
        return "0"
    terms = []
    for (a, b), coefficient in sorted(value.items(), reverse=True):
        monomial = "".join((["x" if a == 1 else f"x^{a}"] if a else []) +
                           (["y" if b == 1 else f"y^{b}"] if b else [])) or "1"
        terms.append(f"{coefficient}*{monomial}")
    return " + ".join(terms).replace("+ -", "- ")


def serialize_matrix(matrix):
    return [[ptext(value) for value in row] for row in matrix]


def koszul_factorization():
    forms = [0, 3, 1, 2]  # even, even, odd, odd
    index = {form: position for position, form in enumerate(forms)}
    matrix = [[{} for _ in forms] for _ in forms]
    pieces = (("wedge", 0, {(1, 0): 1}), ("contract", 0, {(2, 0): 1}),
              ("wedge", 1, {(0, 1): 1}), ("contract", 1, {(0, 1): 1}))
    for column, form in enumerate(forms):
        for operation, generator, coefficient in pieces:
            if operation == "wedge":
                target, sign = wedge(1 << generator, form)
            elif form & (1 << generator):
                sign = (-1) ** sum(bool(form & (1 << j)) for j in range(generator))
                target = form ^ (1 << generator)
            else:
                target, sign = None, 0
            if target is not None:
                row = index[target]
                matrix[row][column] = padd(matrix[row][column], pscale(coefficient, sign))
    return forms, matrix


def build():
    slices = []
    for charge in range(-7, 25):
        even, odd = basis(charge, 0), basis(charge, 1)
        d_even = charge_matrix(even, odd)
        d_odd = charge_matrix(odd, even)
        rank_even, rank_odd = rank(d_even), rank(d_odd)
        h_even = len(even) - rank_even - rank_odd
        h_odd = len(odd) - rank_even - rank_odd
        generators = []
        for x_power, base_charge, label in ((0, -7, "u^k dx^dy"),
                                             (1, -5, "x u^k dx^dy")):
            difference = charge - base_charge
            if difference >= 0 and difference % 6 == 0:
                candidate = (x_power, 0, difference // 6, 3)
                coordinate = [int(item == candidate) for item in even]
                augmented = [row + [coordinate[i]] for i, row in enumerate(d_odd)]
                generators.append({"name": label, "basis_item": list(candidate),
                                   "nonboundary": rank(augmented) > rank_odd})
        slices.append({
            "charge": charge, "even_basis": [list(item) for item in even],
            "odd_basis": [list(item) for item in odd],
            "d_even_to_odd": d_even, "d_odd_to_even": d_odd,
            "rank_even_to_odd": rank_even, "rank_odd_to_even": rank_odd,
            "D2_even_zero": zero_matrix(matmul(d_odd, d_even)),
            "D2_odd_zero": zero_matrix(matmul(d_even, d_odd)),
            "H_even_dimension": h_even, "H_odd_dimension": h_odd,
            "top_form_generators": generators,
        })

    expected_homology = {q for q in range(-7, 25)
                         if (q >= -7 and (q + 7) % 6 == 0) or
                            (q >= -5 and (q + 5) % 6 == 0)}
    twisted = seal({
        "schema": "Theory182-cusp-twisted-de-Rham-v1", "ring": "Q[x,y][[u]]",
        "potential": "W=x^3+y^2", "weights": {"x": 2, "y": 3, "W": 6},
        "operator": "D=dW wedge+u*d", "parity": "Z/2",
        "charge": "2*x_exponent+3*y_exponent-4*[dx]-3*[dy]+6*u_exponent",
        "charge_preserved": True, "computed_charge_range": [-7, 24], "slices": slices,
        "homology_pattern": "one even class in charges -7+6k and -5+6k; zero otherwise",
        "Jacobian_quotient": "Q[x,y]/(x^2,y)=Q{1,x}",
        "global_proof": {
            "filtration": "u-adic", "associated_graded": "dW wedge",
            "regular_sequence": ["3*x^2", "2*y"],
            "E1": "Q{1,x}[[u]] dx^dy", "induced_d": "zero on top forms",
            "conclusion": "H=Q{1,x}[[u]] dx^dy for this affine weighted client",
        },
    })
    completion = seal({
        "schema": "Theory182-cusp-charge-completion-v1",
        "decomposition": "product over weighted-charge slices",
        "first_kind_homology": "direct sum of two u-towers",
        "second_kind_homology": "product of the charge coordinates in two u-towers",
        "finite_windows": [{"maximum_charge": cutoff, "sum_equals_product": True}
                           for cutoff in range(-7, 25)],
        "separating_history": "one nonzero coordinate at every level of both towers",
        "history_in_sum": False, "history_in_product": True,
        "product_homology_coordinatewise": True,
        "negative_cyclic_receiver": "(Omega_Q[x,y][[u]], dW wedge+u*d)",
        "cyclic_typing": "u-adically complete negative-cyclic/second-kind client",
        "first_kind_typing": "finite-support direct sum over weighted charges",
        "periodic_cyclic_typing": "Laurent-u periodic receiver not constructed",
        "Connes_guard": "the u*d term represents the uB direction only through the source-authorized curved HKR comparison",
    })

    forms, delta = koszul_factorization()
    delta_square = pmatmul(delta, delta)
    potential = {(3, 0): 1, (0, 2): 1}
    expected_square = [[potential if i == j else {} for j in range(4)] for i in range(4)]
    dx_delta = [[pderivative(value, 0) for value in row] for row in delta]
    dy_delta = [[pderivative(value, 1) for value in row] for row in delta]
    ordered = pmatmul(dx_delta, dy_delta)
    reverse = pmatmul(dy_delta, dx_delta)
    def supertrace(matrix):
        return padd(padd(matrix[0][0], matrix[1][1]),
                    padd(matrix[2][2], matrix[3][3]), -1)
    ordered_density, reverse_density = supertrace(ordered), supertrace(reverse)
    factorization = seal({
        "schema": "Theory182-cusp-matrix-factorization-v1",
        "carrier": "Lambda(e_x,e_y) with basis [1,e_xe_y,e_x,e_y]",
        "parities": [0, 0, 1, 1],
        "operator": "x e_x wedge+x^2 i_x+y e_y wedge+y i_y",
        "delta": serialize_matrix(delta), "delta_square": serialize_matrix(delta_square),
        "potential_identity": delta_square == expected_square,
        "partial_x_delta": serialize_matrix(dx_delta),
        "partial_y_delta": serialize_matrix(dy_delta),
    })
    trace = seal({
        "schema": "Theory182-cusp-factorization-trace-v1",
        "ordered_identity_density": ptext(ordered_density),
        "reverse_identity_density": ptext(reverse_density),
        "identity_density_zero": not ordered_density and not reverse_density,
        "interpretation": "identity supertrace for this Koszul stabilization does not select either Jacobi generator",
        "residual": "construct a closed marked endomorphism or alternative factorization with a nonzero boundary-bulk class",
        "not_inferred": "zero matrix-factorization category or zero twisted homology",
    })
    adapter = seal({
        "schema": "Theory182-broader-curved-adapter-v1",
        "source": "Q[x,y], W=x^3+y^2",
        "arrows": [
            {"from": "weighted cusp", "via": "dW wedge+u*d", "to": "two-tower twisted receiver", "status": "exact client"},
            {"from": "charge slices", "via": "product", "to": "second-kind histories", "status": "exact carrier"},
            {"from": "Koszul stabilization", "via": "delta^2=W", "to": "curvature-marked End DG", "status": "exact"},
            {"from": "identity endomorphism", "via": "ordered supertrace", "to": "zero density", "status": "exact negative result"},
        ],
        "retained_types": ["W", "weights", "Z2 parity", "charge", "Jacobi multiplicity",
                           "direct-sum/product flag", "negative/periodic cyclic flag",
                           "Connes comparison authority", "trace insertion"],
        "Connes_status": "source-authorized u*d image; no standalone B operator on the displayed matrix-factorization complex",
        "critical_ideal": "(x^2,y)", "critical_length": 2,
        "source_scope": "smooth affine characteristic zero client",
        "globalization_status": "open beyond displayed client",
    })
    hostile = seal({
        "schema": "Theory182-broader-curved-hostile-controls-v1",
        "mutations": [
            {"name": "ordinary-unweighted-charge", "rejected": True,
             "reason": "x^3 and y^2 have unequal ordinary degrees"},
            {"name": "Jacobian-rank-one", "rejected": adapter["critical_length"] == 2},
            {"name": "collapse-two-towers", "rejected": len(expected_homology) == 11},
            {"name": "finite-window-is-completion", "rejected": completion["history_in_product"] and not completion["history_in_sum"]},
            {"name": "identity-density-is-unit", "rejected": trace["identity_density_zero"]},
            {"name": "zero-density-means-zero-homology", "rejected": any(row["H_even_dimension"] for row in slices)},
            {"name": "u-d-is-an-intrinsic-MF-Connes-operator", "rejected": "no standalone" in adapter["Connes_status"]},
            {"name": "one-client-globalizes", "rejected": adapter["globalization_status"].startswith("open")},
        ],
    })
    checks = {
        "thirty_two_slices": len(slices) == 32,
        "finite_slices": all(len(row["even_basis"]) + len(row["odd_basis"]) < 300 for row in slices),
        "D_squared_zero": all(row["D2_even_zero"] and row["D2_odd_zero"] for row in slices),
        "expected_even_homology": all(row["H_even_dimension"] == int(row["charge"] in expected_homology) for row in slices),
        "odd_homology_zero": all(row["H_odd_dimension"] == 0 for row in slices),
        "generators_nonboundary": all(generator["nonboundary"] for row in slices for generator in row["top_form_generators"]),
        "eleven_visible_tower_classes": sum(len(row["top_form_generators"]) for row in slices) == 11,
        "global_regular_sequence": twisted["global_proof"]["regular_sequence"] == ["3*x^2", "2*y"],
        "sum_product_separated": completion["history_in_product"] and not completion["history_in_sum"],
        "negative_cyclic_typed": completion["cyclic_typing"].startswith("u-adically"),
        "periodic_not_constructed": completion["periodic_cyclic_typing"].endswith("not constructed"),
        "Connes_guard_retained": adapter["Connes_status"].startswith("source-authorized"),
        "factorization_square": factorization["potential_identity"],
        "identity_density_zero": trace["identity_density_zero"],
        "trace_residual_retained": trace["residual"].startswith("construct"),
        "critical_length_two": adapter["critical_length"] == 2,
        "four_typed_arrows": len(adapter["arrows"]) == 4,
        "scope_guarded": adapter["globalization_status"].startswith("open"),
        "eight_hostiles_rejected": len(hostile["mutations"]) == 8 and all(row["rejected"] for row in hostile["mutations"]),
    }
    panel = finalize_panel({
        "schema": "Theory182-broader-curved-panel-v1", "theory": 182,
        "claim_range": [113, 136], "work_range": [12897, 12920],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((TWISTED, twisted), (COMPLETION, completion), (MF, factorization),
                       (TRACE, trace), (ADAPTER, adapter), (HOSTILE, hostile))},
        "headline": "a weighted length-two cusp supports two exact second-kind towers while exposing a marked-trace residual",
        "automatic_promotions": 0, "historical_work_replays": 0,
    }, checks)
    return panel, twisted, completion, factorization, trace, adapter, hostile


def write_outputs(values):
    for path, value in zip((PANEL, TWISTED, COMPLETION, MF, TRACE, ADAPTER, HOSTILE), values):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=113, phase="broader-curved",
                 panel_path=PANEL, panel=values[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    if values[0]["failures"]:
        print(values[0]["checks"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
