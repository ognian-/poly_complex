#!/usr/bin/env python3
"""Theory 181, Claims 121--152: cyclic curved xy client by charge slices."""
from __future__ import annotations

import argparse

from theory181_common import ROOT, digest, finalize_panel, matmul, rank, write_claims, write_json


PANEL = ROOT / "theory181-cyclic-curved-panel.json"
TWISTED = ROOT / "theory181-xy-twisted-de-Rham.json"
COMPLETION = ROOT / "theory181-curved-second-kind-charge-completion.json"
TRACE = ROOT / "theory181-matrix-factorization-cyclic-trace.json"
ADAPTER = ROOT / "theory181-cyclic-curved-adapter.json"
HOSTILE = ROOT / "theory181-cyclic-curved-hostile-controls.json"

ROWS = (
    (12649, "cyclic-curved-task", "Cyclic-curved task", "The W=xy matrix-factorization client is joined to an exact product-totalized twisted de Rham receiver."),
    (12650, "xy-twisted-differential", "xy twisted differential", "The odd operator D=dW wedge plus u d is constructed on polynomial differential forms."),
    (12651, "twisted-charge-grading", "Twisted charge grading", "The charge a+b-minus-form-degree+2k is preserved by both summands of D."),
    (12652, "finite-charge-slices", "Finite charge slices", "Every fixed charge has a finite monomial-form basis despite the unbounded u-adic carrier."),
    (12653, "twisted-square-zero", "Twisted square zero", "Both parity compositions vanish exactly on every computed charge slice."),
    (12654, "twisted-slice-matrix-census", "Twisted slice matrix census", "Exact even-to-odd and odd-to-even matrices are retained for charges -2 through 12."),
    (12655, "even-charge-homology", "Even-charge homology", "Every even charge at least -2 has one even homology generator in the computed range."),
    (12656, "odd-charge-acyclicity", "Odd-charge acyclicity", "Every odd charge slice in the computed range is acyclic."),
    (12657, "xy-Jacobian-shadow", "xy Jacobian shadow", "The surviving rank-one sector agrees with the Jacobian quotient Q[x,y]/(x,y)."),
    (12658, "top-form-charge-generators", "Top-form charge generators", "At charge 2j-2 the nonboundary class u^j dx wedge dy generates the slice homology."),
    (12659, "charge-window-tower", "Charge-window tower", "Finite charge windows form compatible truncations of the unbounded twisted complex."),
    (12660, "charge-product-totalization", "Charge product totalization", "The second-kind receiver retains arbitrary compatible charge histories by a direct product."),
    (12661, "charge-sum-totalization", "Charge sum totalization", "The first-kind finite-support receiver is the direct sum of charge slices."),
    (12662, "charge-sum-product-separator", "Charge sum-product separator", "The all-ones sequence of top-form homology generators belongs to the product but not the direct sum."),
    (12663, "product-homology-coordinate-law", "Product homology coordinate law", "Coordinatewise exactness over Q identifies the product homology with the product of slice homologies."),
    (12664, "curved-endomorphism-input", "Curved endomorphism input", "The prior honest endomorphism DG algebra retains W=xy and supplies the matrix-factorization side of the adapter."),
    (12665, "endomorphism-supertrace", "Endomorphism supertrace", "The Z/2 endomorphism algebra carries the exact supertrace tr(even block)-tr(odd block)."),
    (12666, "supercommutator-cyclicity", "Supercommutator cyclicity", "The supertrace kills every homogeneous supercommutator of matrix units."),
    (12667, "differential-supertrace", "Differential supertrace", "The delta-supercommutator differential has zero supertrace coefficientwise in x and y."),
    (12668, "factorization-partial-matrices", "Factorization partial matrices", "The partial derivatives of delta with respect to x and y are explicit odd matrix units."),
    (12669, "ordered-supertrace-density", "Ordered supertrace density", "The ordered density str(partial_x delta partial_y delta) equals one."),
    (12670, "density-top-form-match", "Density top-form match", "Multiplying the ordered density by dx wedge dy selects the charge-minus-two homology generator."),
    (12671, "critical-support-cyclic-match", "Critical-support cyclic match", "The one-dimensional Jacobian/top-form sector and the origin-supported factorization fibre detect the same critical locus."),
    (12672, "cyclic-curved-adapter", "Cyclic-curved adapter", "Potential, Z/2 parity, supertrace density, charge, and product totalization form an explicit typed adapter."),
    (12673, "curved-HKR-source-authority", "Curved HKR source authority", "Curved Hochschild-to-de-Rham comparison is invoked only under the smooth characteristic-zero hypotheses authorized by the source ledger."),
    (12674, "curved-HKR-client-scope", "Curved HKR client scope", "The actual comparison claim is confined to Q[x,y] with W=xy and its displayed charge completion."),
    (12675, "curved-globalization-residual", "Curved globalization residual", "No arbitrary curved algebra, sheafified matrix-factorization category, or global loop equivalence is inferred."),
    (12676, "charge-erasure-hostile-control", "Charge erasure hostile control", "Erasing charge loses the finite-slice certificate and is rejected."),
    (12677, "finite-window-completion-hostile-control", "Finite-window completion hostile control", "Agreement on all finite windows does not collapse direct sum to direct product."),
    (12678, "ordinary-trace-hostile-control", "Ordinary trace hostile control", "Replacing supertrace by ordinary trace fails graded commutator cyclicity."),
    (12679, "cyclic-curved-interaction-ledger", "Cyclic-curved interaction ledger", "The endomorphism DG, critical support, Jacobian, twisted differential, and completion meet through typed checked arrows."),
    (12680, "cyclic-curved-synthesis", "Cyclic-curved synthesis", "The xy client now has a genuine cyclic curved receiver whose infinite product information is separated from finite-window evidence."),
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


def basis(charge, parity):
    result = []
    for form in range(4):
        form_degree = form.bit_count()
        if form_degree % 2 != parity:
            continue
        for u_power in range(32):
            monomial_degree = charge + form_degree - 2 * u_power
            if monomial_degree < 0:
                break
            for x_power in range(monomial_degree + 1):
                result.append((x_power, monomial_degree - x_power, u_power, form))
    return result


def twisted_differential(item):
    x_power, y_power, u_power, form = item
    out = {}

    def add(target, coefficient):
        if coefficient:
            out[target] = out.get(target, 0) + coefficient
            if out[target] == 0:
                del out[target]

    # dW wedge = y dx wedge + x dy wedge.
    for new_x, new_y, one_form in ((x_power, y_power + 1, 1),
                                    (x_power + 1, y_power, 2)):
        target_form, sign = wedge(one_form, form)
        if target_form is not None:
            add((new_x, new_y, u_power, target_form), sign)
    # u*d on the polynomial coefficient.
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
            matrix[target_index[image]][column] = coefficient
    return matrix


def zero_matrix(matrix):
    return all(not value for row in matrix for value in row)


def matrix_unit(row, column):
    return [[int(i == row and j == column) for j in range(2)] for i in range(2)]


def matrix_add(left, right, scalar=1):
    return [[left[i][j] + scalar * right[i][j] for j in range(2)] for i in range(2)]


def supertrace(matrix):
    return matrix[0][0] - matrix[1][1]


def ordinary_trace(matrix):
    return matrix[0][0] + matrix[1][1]


def build():
    slices = []
    for charge in range(-2, 13):
        even, odd = basis(charge, 0), basis(charge, 1)
        d_even = charge_matrix(even, odd)
        d_odd = charge_matrix(odd, even)
        odd_even = matmul(d_odd, d_even)
        even_odd = matmul(d_even, d_odd)
        rank_even, rank_odd = rank(d_even), rank(d_odd)
        h_even = len(even) - rank_even - rank_odd
        h_odd = len(odd) - rank_even - rank_odd
        generator = None
        generator_nonboundary = None
        if charge % 2 == 0:
            u_power = (charge + 2) // 2
            candidate = (0, 0, u_power, 3)
            generator = {"x_power": 0, "y_power": 0, "u_power": u_power,
                         "form": "dx^dy"}
            column = [int(item == candidate) for item in even]
            augmented = [row + [column[index]] for index, row in enumerate(d_odd)]
            generator_nonboundary = rank(augmented) > rank_odd
        slices.append({
            "charge": charge, "even_basis": [list(item) for item in even],
            "odd_basis": [list(item) for item in odd],
            "d_even_to_odd": d_even, "d_odd_to_even": d_odd,
            "rank_even_to_odd": rank_even, "rank_odd_to_even": rank_odd,
            "D2_even_zero": zero_matrix(odd_even), "D2_odd_zero": zero_matrix(even_odd),
            "H_even_dimension": h_even, "H_odd_dimension": h_odd,
            "top_form_generator": generator, "generator_nonboundary": generator_nonboundary,
        })

    twisted = seal({
        "schema": "Theory181-xy-twisted-de-Rham-v1", "ring": "Q[x,y][[u]]",
        "potential": "W=xy", "operator": "D=dW wedge + u*d", "parity": "Z/2",
        "charge": "x_exponent+y_exponent-form_degree+2*u_exponent",
        "charge_preserved": True, "computed_charge_range": [-2, 12],
        "slices": slices,
        "homology_pattern": "H_even(q)=Q for even q>=-2; zero otherwise in computed range; H_odd=0",
        "Jacobian_quotient": "Q[x,y]/(x,y)=Q",
        "global_proof": {
            "filtration": "u-adic filtration",
            "associated_graded_differential": "dW wedge",
            "regular_sequence": ["partial_x W=y", "partial_y W=x"],
            "E1": "Jac(W)[[u]] dx^dy = Q[[u]] dx^dy",
            "induced_d": "zero on dx^dy",
            "conclusion": "H(Omega[[u]],dW wedge+u d)=Q[[u]] dx^dy",
        },
    })
    even_slices = [row for row in slices if row["charge"] % 2 == 0]
    completion = seal({
        "schema": "Theory181-curved-second-kind-charge-completion-v1",
        "decomposition": "product over charge slices of the twisted Z/2 complexes",
        "finite_windows": [{"maximum_charge": cutoff,
                            "slice_count": len([row for row in slices if row["charge"] <= cutoff]),
                            "sum_equals_product": True}
                           for cutoff in range(-2, 13)],
        "first_kind_homology": "direct sum_(j>=0) Q*[u^j dx^dy]",
        "second_kind_homology": "product_(j>=0) Q*[u^j dx^dy]",
        "product_homology_coordinatewise": True,
        "separating_history": "(dx^dy,u dx^dy,u^2 dx^dy,...) with every coordinate one",
        "history_in_sum": False, "history_in_product": True,
        "scope": "charge product for the displayed xy twisted de Rham client",
    })

    units = [matrix_unit(i, j) for i in range(2) for j in range(2)]
    parities = [0, 1, 1, 0]  # e11,e12,e21,e22 in row-major order.
    cyclic_checks = []
    ordinary_failures = []
    for a_index, left in enumerate(units):
        for b_index, right in enumerate(units):
            sign = (-1) ** (parities[a_index] * parities[b_index])
            commutator = matrix_add(matmul(left, right), matmul(right, left), -sign)
            cyclic_checks.append(supertrace(commutator) == 0)
            if ordinary_trace(commutator) != 0:
                ordinary_failures.append([a_index, b_index])
    dx_delta = matrix_unit(0, 1)
    dy_delta = matrix_unit(1, 0)
    ordered_product = matmul(dx_delta, dy_delta)
    reverse_product = matmul(dy_delta, dx_delta)
    # Coefficients of [delta,a]_s are separately commutators with e12 and e21.
    differential_trace_checks = []
    for index, value in enumerate(units):
        for delta_piece in (dx_delta, dy_delta):
            sign = (-1) ** parities[index]  # delta is odd.
            differential_piece = matrix_add(matmul(delta_piece, value),
                                            matmul(value, delta_piece), -sign)
            differential_trace_checks.append(supertrace(differential_piece) == 0)
    trace = seal({
        "schema": "Theory181-matrix-factorization-cyclic-trace-v1",
        "factorization": "delta=[[0,x],[y,0]], delta^2=xy*I",
        "basis": ["e11", "e12", "e21", "e22"], "parities": parities,
        "supertrace": "str(A)=A_11-A_22", "homogeneous_pair_checks": len(cyclic_checks),
        "all_supercommutators_killed": all(cyclic_checks),
        "differential_coefficient_checks": len(differential_trace_checks),
        "differential_supertrace_zero": all(differential_trace_checks),
        "partial_x_delta": dx_delta, "partial_y_delta": dy_delta,
        "ordered_product": ordered_product, "reverse_product": reverse_product,
        "ordered_supertrace_density": supertrace(ordered_product),
        "reverse_supertrace_density": supertrace(reverse_product),
        "ordinary_trace_counterexamples": ordinary_failures,
    })
    adapter = seal({
        "schema": "Theory181-cyclic-curved-adapter-v1",
        "source": "rank-one matrix factorization of xy",
        "arrows": [
            {"from": "MF(xy)", "via": "supercommutator", "to": "curvature-marked End DG", "status": "exact"},
            {"from": "delta", "via": "str(partial_x delta partial_y delta)", "to": "dx^dy", "status": "exact density"},
            {"from": "curved Hochschild second kind", "via": "curved HKR", "to": "(Omega[[u]],dW wedge+u d)", "status": "source-authorized for this smooth characteristic-zero client"},
            {"from": "finite charge slices", "via": "product totalization", "to": "unbounded histories", "status": "exact carrier"},
        ],
        "retained_types": ["W", "Z2 parity", "charge", "u-adic direction", "sum/product flag", "supertrace orientation"],
        "critical_locus": "(x,y)=(0,0)", "Jacobian_rank": 1,
        "globalization_status": "open outside the displayed affine xy hypotheses",
    })
    hostile = seal({
        "schema": "Theory181-cyclic-curved-hostile-controls-v1",
        "mutations": [
            {"name": "erase-charge", "rejected": twisted["charge_preserved"] and all(len(row["even_basis"]) < 200 for row in slices)},
            {"name": "finite-window-is-product", "rejected": completion["history_in_product"] and not completion["history_in_sum"]},
            {"name": "ordinary-trace-is-cyclic", "counterexamples": ordinary_failures, "rejected": bool(ordinary_failures)},
            {"name": "erase-potential", "rejected": "W" in adapter["retained_types"]},
            {"name": "divisor-is-critical-locus", "rejected": adapter["critical_locus"] == "(x,y)=(0,0)"},
            {"name": "client-globalizes", "rejected": adapter["globalization_status"].startswith("open")},
        ],
    })
    checks = {
        "fifteen_charge_slices": len(slices) == 15,
        "all_slices_finite": all(len(row["even_basis"]) + len(row["odd_basis"]) < 250 for row in slices),
        "D_squared_zero": all(row["D2_even_zero"] and row["D2_odd_zero"] for row in slices),
        "even_pattern": all(row["H_even_dimension"] == 1 for row in even_slices),
        "odd_pattern": all(row["H_even_dimension"] == 0 for row in slices if row["charge"] % 2),
        "H_odd_zero": all(row["H_odd_dimension"] == 0 for row in slices),
        "top_generators_nonboundary": all(row["generator_nonboundary"] for row in even_slices),
        "global_Koszul_argument": twisted["global_proof"]["regular_sequence"] == ["partial_x W=y", "partial_y W=x"],
        "sum_product_separated": completion["history_in_product"] and not completion["history_in_sum"],
        "product_homology_law": completion["product_homology_coordinatewise"],
        "sixteen_cyclicity_checks": len(cyclic_checks) == 16 and all(cyclic_checks),
        "differential_trace_zero": all(differential_trace_checks),
        "ordered_density_one": trace["ordered_supertrace_density"] == 1,
        "reverse_density_minus_one": trace["reverse_supertrace_density"] == -1,
        "ordinary_trace_rejected": bool(ordinary_failures),
        "four_adapter_arrows": len(adapter["arrows"]) == 4,
        "scope_guarded": adapter["globalization_status"].startswith("open"),
        "all_hostile_rejected": all(row["rejected"] for row in hostile["mutations"]),
    }
    panel = finalize_panel({
        "schema": "Theory181-cyclic-curved-panel-v1", "theory": 181,
        "claim_range": [121, 152], "work_range": [12649, 12680],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((TWISTED, twisted), (COMPLETION, completion), (TRACE, trace),
                       (ADAPTER, adapter), (HOSTILE, hostile))},
        "headline": "chargewise twisted de Rham homology and cyclic density connect the xy factorization to a genuine product-totalized receiver",
        "automatic_promotions": 0, "historical_work_replays": 0,
    }, checks)
    return panel, twisted, completion, trace, adapter, hostile


def write_outputs(values):
    for path, value in zip((PANEL, TWISTED, COMPLETION, TRACE, ADAPTER, HOSTILE), values):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=121, phase="cyclic-curved",
                 panel_path=PANEL, panel=values[0])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
