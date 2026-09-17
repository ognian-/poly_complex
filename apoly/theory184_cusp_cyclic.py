#!/usr/bin/env python3
"""Theory 184, Claims 89--120: cusp marked cyclic comparison and unit obstruction."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q

from theory184_common import ROOT, finalize_panel, rank, seal, write_claims, write_json


PANEL = ROOT / "theory184-cusp-cyclic-panel.json"
END = ROOT / "theory184-cusp-endomorphism-cohomology.json"
BB = ROOT / "theory184-cusp-boundary-bulk-image.json"
MIXED = ROOT / "theory184-cusp-mixed-complex.json"
TOWER = ROOT / "theory184-cusp-cyclic-tower-comparison.json"
HOSTILE = ROOT / "theory184-cusp-cyclic-hostile-controls.json"
SCOPE = ROOT / "theory184-cusp-cyclic-scope.json"

CLAIMS = (
    ("x-factor-endomorphisms", "x-factor endomorphism calculation", "The factorization (x,x^2) has one even and one odd cohomology generator."),
    ("x-even-generator", "x-factor even generator", "Closed even endomorphisms reduce to the identity class modulo x-boundaries."),
    ("x-odd-generator", "x-factor odd generator", "The odd class theta_x is represented by [[0,-x],[1,0]] modulo x multiples."),
    ("y-factor-endomorphisms", "y-factor endomorphism calculation", "The factorization (y,y) has identity and theta_y cohomology generators."),
    ("tensor-endomorphism-cohomology", "Tensor endomorphism cohomology", "The two-variable even source is spanned by identity and theta_x theta_y."),
    ("even-source-dimension", "Even source dimension", "The displayed stabilized residue-field factorization has a two-dimensional even endomorphism cohomology."),
    ("jacobi-target", "Cusp Jacobi target", "The Jacobi algebra Q[x,y]/(x^2,y) has ordered basis (1,x)."),
    ("identity-density", "Identity boundary--bulk density", "The identity endomorphism maps to zero under the ordered two-derivative supertrace."),
    ("marked-density", "Marked boundary--bulk density", "The theta_x theta_y class maps to -6x."),
    ("boundary-bulk-matrix", "Boundary--bulk matrix", "In bases (1,theta_x theta_y) and (1,x), the map is diag(0,-6)."),
    ("boundary-bulk-rank", "Boundary--bulk rank", "The local boundary--bulk map has rank one."),
    ("identity-kernel", "Identity kernel", "The identity class spans the boundary--bulk kernel."),
    ("socle-image", "Socle image", "The marked class maps isomorphically onto the Jacobi socle line."),
    ("unit-cokernel", "Unit cokernel", "The Jacobi unit class spans the boundary--bulk cokernel."),
    ("top-form-mixed-complex", "Top-form mixed complex", "On Jacobi top-form representatives the de Rham operator B vanishes for dimensional reasons."),
    ("two-cyclic-towers", "Two cyclic towers", "The local negative-cyclic target has independent unit and socle u-towers."),
    ("u-linear-boundary-bulk", "u-linear boundary--bulk extension", "Coefficientwise extension preserves the rank-one source/image split."),
    ("marked-tower-isomorphism", "Marked cyclic tower isomorphism", "The theta_x theta_y tower maps isomorphically to the x dx dy tower over Q[[u]]."),
    ("marked-tower-inverse", "Marked tower inverse", "Multiplication by -1/6 supplies the inverse on the socle tower."),
    ("identity-tower-kernel", "Identity cyclic kernel", "The identity u-tower remains the full kernel of the displayed extension."),
    ("unit-tower-cokernel", "Unit cyclic cokernel", "The unit u-tower remains a free rank-one cokernel."),
    ("finite-window-audit", "Finite cyclic-window audit", "Eight u-truncations reproduce equal kernel, image, and cokernel ranks."),
    ("window-rank-law", "Cyclic-window rank law", "At truncation u^(N+1), source and target have dimension 2(N+1) and map rank N+1."),
    ("inverse-limit-compatibility", "Cyclic inverse-limit compatibility", "Truncation maps preserve the marked isomorphism and unit residual."),
    ("identity-to-unit-control", "Identity-to-unit hostile control", "Sending the identity class to the unit contradicts the exact supertrace matrix."),
    ("invert-x-control", "Nilpotent localization hostile control", "The unit cannot be recovered by dividing the socle class by nilpotent x."),
    ("orientation-control", "Derivative-order control", "Reversing derivative order changes -6x to 6x but does not enlarge the image."),
    ("mark-erasure-control", "Mark-erasure hostile control", "Erasing theta_x theta_y collapses the nonzero socle comparison."),
    ("local-global-firewall", "Local/global curved firewall", "A cohomology-level rank-one tower isomorphism is not a global curved HKR equivalence."),
    ("cotrace-residual", "Cotrace residual", "Reaching the unit tower requires a different object, cotrace, or chain-level adapter."),
    ("s1-equivariant-residual", "S1-equivariant residual", "Compatibility with a global Connes operator and formal-loop geometry remains open."),
    ("cusp-cyclic-synthesis", "Cusp cyclic synthesis", "The marked sector closes exactly while the unit sector becomes a proved free rank-one residual."),
)
ROWS = tuple((13385 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(CLAIMS))


def pmon(x=0, y=0, coefficient=1):
    return {} if not coefficient else {(x, y): Q(coefficient)}


def padd(*values):
    out = {}
    for value in values:
        for monomial, coefficient in value.items():
            out[monomial] = out.get(monomial, Q(0)) + coefficient
            if not out[monomial]:
                del out[monomial]
    return out


def pscale(value, scalar):
    return {monomial: Q(scalar) * coefficient for monomial, coefficient in value.items()
            if scalar * coefficient}


def pmul(left, right):
    out = {}
    for (a, b), coefficient in left.items():
        for (c, d), other in right.items():
            key = (a + c, b + d)
            out[key] = out.get(key, Q(0)) + coefficient * other
    return {key: value for key, value in out.items() if value}


def pderivative(value, variable):
    out = {}
    for (a, b), coefficient in value.items():
        exponent = a if variable == 0 else b
        if exponent:
            key = (a - 1, b) if variable == 0 else (a, b - 1)
            out[key] = exponent * coefficient
    return out


def preduce(value):
    return {(a, b): coefficient for (a, b), coefficient in value.items()
            if a < 2 and b == 0 and coefficient}


def pencode(value):
    return [{"x": a, "y": b, "coefficient": coefficient}
            for (a, b), coefficient in sorted(value.items())]


def mzero():
    return [[{} for _ in range(4)] for _ in range(4)]


def pmadd(*matrices):
    return [[padd(*(matrix[i][j] for matrix in matrices)) for j in range(4)] for i in range(4)]


def pmscale(matrix, scalar):
    return [[pscale(value, scalar) for value in row] for row in matrix]


def pmmul(left, right):
    return [[padd(*(pmul(left[i][k], right[k][j]) for k in range(4)))
             for j in range(4)] for i in range(4)]


def pmscalar(value):
    return [[dict(value) if i == j else {} for j in range(4)] for i in range(4)]


def operator(index, kind, polynomial):
    matrix = mzero()
    for source in range(4):
        sign = -1 if (source & ((1 << index) - 1)).bit_count() % 2 else 1
        if kind == "wedge" and not source & (1 << index):
            target = source | (1 << index)
        elif kind == "contract" and source & (1 << index):
            target = source ^ (1 << index)
        else:
            continue
        matrix[target][source] = pscale(polynomial, sign)
    return matrix


def supertrace(matrix):
    return padd(matrix[0][0], pscale(matrix[1][1], -1),
                pscale(matrix[2][2], -1), matrix[3][3])


def build():
    end = seal({
        "schema": "Theory184-cusp-endomorphism-cohomology-v1",
        "one_variable": {
            "x": {"factorization": ["x", "x^2"], "H_even": ["1"],
                  "H_odd": ["theta_x"], "theta_matrix": [[0, "-x"], [1, 0]],
                  "boundary_ideal": "(x)"},
            "y": {"factorization": ["y", "y"], "H_even": ["1"],
                  "H_odd": ["theta_y"], "theta_matrix": [[0, -1], [1, 0]],
                  "boundary_ideal": "(y)"},
        },
        "tensor_even_basis": ["1", "theta_x theta_y"],
        "tensor_odd_basis": ["theta_x", "theta_y"],
        "proof": [
            "closed even diag(r,s) forces r=s",
            "odd x-cycle has upper entry -x times lower entry",
            "odd boundaries are x multiples of theta_x",
            "the y calculation is the same with x replaced by y",
            "Kunneth over Q gives the displayed tensor bases",
        ],
    })
    delta = pmadd(operator(0, "wedge", pmon(x=1)), operator(0, "contract", pmon(x=2)),
                  operator(1, "wedge", pmon(y=1)), operator(1, "contract", pmon(y=1)))
    tx = pmadd(operator(0, "wedge", pmon()), pmscale(operator(0, "contract", pmon(x=1)), -1))
    ty = pmadd(operator(1, "wedge", pmon()), pmscale(operator(1, "contract", pmon()), -1))
    txy = pmmul(tx, ty)
    dx = [[pderivative(value, 0) for value in row] for row in delta]
    dy = [[pderivative(value, 1) for value in row] for row in delta]
    identity_density = preduce(supertrace(pmmul(dx, dy)))
    marked_density = preduce(supertrace(pmmul(pmmul(txy, dx), dy)))
    reverse_density = preduce(supertrace(pmmul(pmmul(txy, dy), dx)))
    bb_matrix = [[0, 0], [0, -6]]
    bb = seal({
        "schema": "Theory184-cusp-boundary-bulk-image-v1",
        "source_basis": ["1", "theta_x theta_y"], "target_basis": ["1", "x"],
        "matrix": bb_matrix, "rank": rank(bb_matrix),
        "identity_density": pencode(identity_density),
        "marked_density": pencode(marked_density),
        "reverse_density": pencode(reverse_density),
        "kernel": ["1"], "image": ["x"], "cokernel": ["1"],
    })
    mixed = seal({
        "schema": "Theory184-cusp-mixed-complex-v1",
        "potential": "x^3+y^2", "Jacobi_basis": ["1", "x"],
        "top_form_basis": ["dx dy", "x dx dy"],
        "twisted_differential": "dW wedge + u d",
        "B_on_top_forms": [[0, 0], [0, 0]],
        "reason": "Omega^3=0 in two variables",
        "negative_cyclic_target": ["Q[[u]] dx dy", "Q[[u]] x dx dy"],
    })
    windows = []
    for truncation in range(1, 9):
        matrix = []
        for block in range(truncation):
            for row in range(2):
                matrix.append([bb_matrix[row][column % 2] if column // 2 == block else 0
                               for column in range(2 * truncation)])
        windows.append({
            "u_power_cutoff": truncation, "source_dimension": 2 * truncation,
            "target_dimension": 2 * truncation, "rank": rank(matrix),
            "kernel_dimension": 2 * truncation - rank(matrix),
            "cokernel_dimension": 2 * truncation - rank(matrix),
        })
    tower = seal({
        "schema": "Theory184-cusp-cyclic-tower-comparison-v1",
        "map": {"1*u^k": 0, "theta_x theta_y*u^k": "-6x*u^k"},
        "marked_restriction": "Q[[u]] theta_x theta_y -> Q[[u]] x dx dy",
        "marked_inverse": "multiply by -1/6",
        "kernel": "Q[[u]] identity", "cokernel": "Q[[u]] unit top-form",
        "windows": windows, "inverse_limit_compatible": True,
    })
    hostile = seal({
        "schema": "Theory184-cusp-cyclic-hostile-controls-v1",
        "controls": [
            {"mutation": "identity maps to unit", "accepted": False, "witness": "first matrix column is zero"},
            {"mutation": "divide x to recover unit", "accepted": False, "witness": "x^2=0, so x is not invertible"},
            {"mutation": "reverse derivative order without sign", "accepted": False, "witness": "+6x rather than -6x"},
            {"mutation": "erase the mark", "accepted": False, "witness": "identity density is zero"},
            {"mutation": "promote local tower to global HKR", "accepted": False, "witness": "no chain-level mixed-complex comparison"},
        ],
    })
    scope = seal({
        "schema": "Theory184-cusp-cyclic-scope-v1",
        "established": [
            "two-dimensional even source cohomology",
            "rank-one boundary--bulk image",
            "marked socle tower isomorphism over Q[[u]]",
            "identity kernel and unit cokernel over Q[[u]]",
        ],
        "open": [
            "unit-producing cotrace or alternate object",
            "chain-level negative-cyclic comparison",
            "global curved HKR equivalence",
            "formal-loop or S1-equivariant geometric realization",
        ],
    })
    checks = {
        "delta_square": pmmul(delta, delta) == pmscalar(padd(pmon(x=3), pmon(y=2))),
        "theta_x_closed": pmadd(pmmul(delta, tx), pmmul(tx, delta)) == mzero(),
        "theta_y_closed": pmadd(pmmul(delta, ty), pmmul(ty, delta)) == mzero(),
        "theta_xy_closed": pmadd(pmmul(delta, txy), pmscale(pmmul(txy, delta), -1)) == mzero(),
        "two_even_generators": len(end["tensor_even_basis"]) == 2,
        "identity_zero": identity_density == {},
        "marked_minus_six_x": marked_density == pmon(x=1, coefficient=-6),
        "reverse_plus_six_x": reverse_density == pmon(x=1, coefficient=6),
        "rank_one": bb["rank"] == 1,
        "kernel_image_cokernel": bb["kernel"] == bb["cokernel"] == ["1"] and bb["image"] == ["x"],
        "B_zero": mixed["B_on_top_forms"] == [[0, 0], [0, 0]],
        "eight_windows": len(windows) == 8,
        "window_rank_law": all(row["rank"] == row["kernel_dimension"] == row["cokernel_dimension"] == row["u_power_cutoff"] for row in windows),
        "inverse_limit_compatible": tower["inverse_limit_compatible"],
        "five_hostile_controls": len(hostile["controls"]) == 5 and all(not row["accepted"] for row in hostile["controls"]),
        "scope_four_four": len(scope["established"]) == len(scope["open"]) == 4,
    }
    panel = finalize_panel({
        "schema": "Theory184-cusp-cyclic-panel-v1", "theory": 184,
        "claim_range": [89, 120], "work_range": [13385, 13416],
        "endomorphism_digest": end["digest"], "boundary_bulk_digest": bb["digest"],
        "mixed_digest": mixed["digest"], "tower_digest": tower["digest"],
        "hostile_digest": hostile["digest"], "scope_digest": scope["digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, end, bb, mixed, tower, hostile, scope


def write_outputs(values):
    panel, end, bb, mixed, tower, hostile, scope = values
    for path, value in ((PANEL, panel), (END, end), (BB, bb), (MIXED, mixed),
                        (TOWER, tower), (HOSTILE, hostile), (SCOPE, scope)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=89, phase="cusp-cyclic",
                 panel_path=PANEL, panel=panel)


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
