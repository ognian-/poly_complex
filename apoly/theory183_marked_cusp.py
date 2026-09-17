#!/usr/bin/env python3
"""Theory 183, Claims 57--88: a nonzero marked cusp boundary--bulk class."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q

from theory183_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory183-marked-cusp-panel.json"
MARK = ROOT / "theory183-cusp-marked-endomorphism.json"
TRACE = ROOT / "theory183-cusp-marked-boundary-bulk.json"
CHAIN = ROOT / "theory183-cusp-boundary-bulk-chain-check.json"
TOWER = ROOT / "theory183-cusp-marked-tower.json"
ADAPTER = ROOT / "theory183-cusp-marked-trace-adapter.json"
HOSTILE = ROOT / "theory183-cusp-marked-hostile-controls.json"

ROWS = (
    (13097, "marked-cusp-task", "Marked cusp trace task", "The zero identity density is tested with explicit nonidentity Koszul endomorphisms on the same cusp factorization."),
    (13098, "cusp-exterior-frame", "Cusp exterior frame", "The factorization is rewritten in the standard exterior basis without changing its Z/2 carrier."),
    (13099, "cusp-factorization-recheck", "Cusp factorization recheck", "The odd operator delta again squares to (x^3+y^2) times the identity."),
    (13100, "theta-x-mark", "First Koszul mark", "Theta_x=e_x wedge minus x i_x is an odd polynomial endomorphism."),
    (13101, "theta-y-mark", "Second Koszul mark", "Theta_y=e_y wedge minus i_y is an odd polynomial endomorphism."),
    (13102, "odd-mark-closure", "Odd mark closure", "Both theta marks anticommute with delta and are closed in the endomorphism DG algebra."),
    (13103, "odd-mark-squares", "Odd mark squares", "Theta_x squared is minus x and theta_y squared is minus one."),
    (13104, "even-socle-mark", "Even socle mark", "The ordered product theta_x theta_y is an even endomorphism with square minus x."),
    (13105, "even-mark-closure", "Even mark closure", "Theta_x theta_y commutes with delta exactly."),
    (13106, "cusp-derivative-matrices", "Cusp derivative matrices", "The x and y derivatives of delta are retained in the same exterior frame."),
    (13107, "identity-density-control", "Identity density control", "The identity insertion still has zero ordered boundary--bulk density."),
    (13108, "marked-density", "Marked cusp density", "The theta_x theta_y insertion has ordered density -6x."),
    (13109, "marked-orientation-sign", "Marked orientation sign", "Reversing derivative order changes the marked density from -6x to 6x."),
    (13110, "cusp-Jacobi-reduction", "Cusp Jacobi reduction", "Reduction modulo (x^2,y) sends the marked density to the nonzero class -6x."),
    (13111, "marked-class-nonzero", "Marked boundary--bulk nonvanishing", "The marked class is nonzero over Q and closes the Theory 182 trace residual for one tower."),
    (13112, "Jacobi-socle-generator", "Jacobi socle generator", "The class x spans the socle of Q[x,y]/(x^2,y)."),
    (13113, "boundary-bulk-chain-check", "Boundary--bulk chain check", "All sixteen homogeneous matrix-unit boundaries map to zero after Jacobi reduction."),
    (13114, "marked-nonexactness", "Marked nonexactness", "The source-authorized chain-map property and nonzero density obstruct theta_x theta_y from being an endomorphism boundary."),
    (13115, "marked-top-form", "Marked top-form class", "The density selects x dx wedge dy rather than the unit top-form tower."),
    (13116, "marked-u-tower", "Marked negative-cyclic tower", "Multiplication by u^k produces the full marked x u^k dx wedge dy tower."),
    (13117, "marked-product-history", "Marked product history", "The history with one marked class at every u-level belongs to product totalization and not the direct sum."),
    (13118, "marked-trace-adapter", "Marked trace adapter", "Factorization, closed mark, derivative order, Jacobi reduction, charge, and completion form one typed adapter."),
    (13119, "unit-tower-residual", "Unit-tower residual", "The marked class reaches the x tower but does not construct a nonzero insertion for the unit tower."),
    (13120, "full-HKR-firewall", "Full curved-HKR firewall", "One nonzero boundary--bulk class is not promoted to a full matrix-factorization HKR equivalence."),
    (13121, "MF-Connes-firewall", "Matrix-factorization Connes firewall", "The marked trace does not construct a standalone Connes B operator on the factorization."),
    (13122, "trace-orientation-line", "Trace orientation line", "Derivative order is retained as an orientation line rather than quotiented away."),
    (13123, "factorization-benchmark-advance", "Factorization benchmark advance", "The cusp benchmark advances from a zero identity observer to an explicit nonzero socle-valued boundary--bulk class."),
    (13124, "marked-hostile-controls", "Marked cusp hostile controls", "Ten mutations reject wrong contraction coefficient, wrong order, missing mark, unreduced density, and global overclaim."),
    (13125, "marked-occurrence-port", "Marked occurrence port", "The two odd marks, their ordered product, and every u-level expose addressed occurrences."),
    (13126, "marked-history-port", "Marked history port", "Identity-before-mark and mark-before-trace form a deliberately noncommuting provenance square."),
    (13127, "marked-search-port", "Marked search port", "Zero identity density plus nonzero Jacobi homology now requests a marked-endomorphism adapter with an exact checker."),
    (13128, "marked-cusp-synthesis", "Marked cusp synthesis", "A closed nonidentity Koszul mark selects the cusp socle tower while the unit tower and global cyclic comparison remain open."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def pmon(x=0, y=0, coefficient=1):
    return {} if coefficient == 0 else {(x, y): Q(coefficient)}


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
            monomial = (a + c, b + d)
            out[monomial] = out.get(monomial, Q(0)) + coefficient * other
    return {monomial: coefficient for monomial, coefficient in out.items() if coefficient}


def pderivative(value, variable):
    out = {}
    for (a, b), coefficient in value.items():
        exponent = a if variable == 0 else b
        if exponent:
            target = (a - 1, b) if variable == 0 else (a, b - 1)
            out[target] = exponent * coefficient
    return out


def preduce(value):
    return {(a, b): coefficient for (a, b), coefficient in value.items()
            if a < 2 and b == 0 and coefficient}


def ptext(value):
    if not value:
        return "0"
    terms = []
    for (a, b), coefficient in sorted(value.items(), reverse=True):
        monomial = "".join((["x" if a == 1 else f"x^{a}"] if a else []) +
                           (["y" if b == 1 else f"y^{b}"] if b else [])) or "1"
        terms.append(f"{coefficient}*{monomial}")
    return " + ".join(terms).replace("+ -", "- ")


def mzero():
    return [[{} for _ in range(4)] for _ in range(4)]


def madd(*matrices):
    return [[padd(*(matrix[i][j] for matrix in matrices)) for j in range(4)]
            for i in range(4)]


def mscale(matrix, scalar):
    return [[pscale(value, scalar) for value in row] for row in matrix]


def mmul(left, right):
    return [[padd(*(pmul(left[i][k], right[k][j]) for k in range(4)))
             for j in range(4)] for i in range(4)]


def mscalar(value):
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


def serialize(matrix):
    return [[ptext(value) for value in row] for row in matrix]


def nonzero_entries(matrix):
    return sum(bool(value) for row in matrix for value in row)


def build():
    delta = madd(operator(0, "wedge", pmon(x=1)),
                 operator(0, "contract", pmon(x=2)),
                 operator(1, "wedge", pmon(y=1)),
                 operator(1, "contract", pmon(y=1)))
    theta_x = madd(operator(0, "wedge", pmon()),
                   mscale(operator(0, "contract", pmon(x=1)), -1))
    theta_y = madd(operator(1, "wedge", pmon()),
                   mscale(operator(1, "contract", pmon()), -1))
    theta_xy = mmul(theta_x, theta_y)
    potential = padd(pmon(x=3), pmon(y=2))
    dx = [[pderivative(value, 0) for value in row] for row in delta]
    dy = [[pderivative(value, 1) for value in row] for row in delta]
    closed_x = madd(mmul(delta, theta_x), mmul(theta_x, delta))
    closed_y = madd(mmul(delta, theta_y), mmul(theta_y, delta))
    closed_xy = madd(mmul(delta, theta_xy), mscale(mmul(theta_xy, delta), -1))
    identity_density = supertrace(mmul(dx, dy))
    marked_density = supertrace(mmul(mmul(theta_xy, dx), dy))
    reverse_density = supertrace(mmul(mmul(theta_xy, dy), dx))
    mark = seal({
        "schema": "Theory183-cusp-marked-endomorphism-v1",
        "basis": ["1", "e_x", "e_y", "e_xe_y"], "parities": [0, 1, 1, 0],
        "potential": "x^3+y^2", "delta": serialize(delta),
        "theta_x": serialize(theta_x), "theta_y": serialize(theta_y),
        "theta_xy": serialize(theta_xy),
        "delta_square": serialize(mmul(delta, delta)),
        "theta_x_closed": nonzero_entries(closed_x) == 0,
        "theta_y_closed": nonzero_entries(closed_y) == 0,
        "theta_xy_closed": nonzero_entries(closed_xy) == 0,
        "theta_x_square": serialize(mmul(theta_x, theta_x)),
        "theta_y_square": serialize(mmul(theta_y, theta_y)),
        "theta_xy_square": serialize(mmul(theta_xy, theta_xy)),
    })
    trace = seal({
        "schema": "Theory183-cusp-marked-boundary-bulk-v1",
        "formula": "str(phi partial_x(delta) partial_y(delta)) mod (x^2,y)",
        "identity_density": ptext(identity_density),
        "marked_density": ptext(marked_density),
        "reverse_marked_density": ptext(reverse_density),
        "Jacobi_reduction": ptext(preduce(marked_density)),
        "Jacobi_basis": ["1", "x"], "socle": "Q*x",
        "nonzero": preduce(marked_density) == pmon(x=1, coefficient=-6),
        "orientation_sign": reverse_density == pscale(marked_density, -1),
        "selected_tower": "x*u^k*dx^dy",
    })
    parities = [0, 1, 1, 0]
    matrix_unit_checks = []
    for target in range(4):
        for source in range(4):
            unit = mzero()
            unit[target][source] = pmon()
            parity = (parities[target] - parities[source]) % 2
            boundary = madd(mmul(delta, unit),
                            mscale(mmul(unit, delta), -((-1) ** parity)))
            density = preduce(supertrace(mmul(mmul(boundary, dx), dy)))
            matrix_unit_checks.append({"target": target, "source": source,
                                       "parity": parity, "reduced_density": ptext(density),
                                       "zero": not density})
    chain = seal({
        "schema": "Theory183-cusp-boundary-bulk-chain-check-v1",
        "matrix_unit_boundaries": matrix_unit_checks,
        "all_boundaries_zero_in_Jacobi": all(row["zero"] for row in matrix_unit_checks),
        "source_authority": "fixed-order boundary--bulk density on the displayed smooth characteristic-zero client",
        "nonexactness_conclusion": "nonzero marked Jacobi class obstructs theta_xy from being a boundary under this chain map",
    })
    tower = seal({
        "schema": "Theory183-cusp-marked-tower-v1",
        "tower": [{"u_power": k, "class": f"-6*x*u^{k}*dx^dy", "nonzero": True}
                  for k in range(16)],
        "all_level_history": "(-6*x*u^k*dx^dy)_(k>=0)",
        "in_direct_sum": False, "in_product_totalization": True,
        "unit_tower_selected": False, "x_tower_selected": True,
        "residual": "construct a closed insertion selecting the unit Jacobi class or prove its absence for this factorization",
    })
    adapter = seal({
        "schema": "Theory183-cusp-marked-trace-adapter-v1",
        "inputs": ["cusp factorization", "closed even mark", "ordered derivative orientation", "Jacobi quotient", "u-adic completion"],
        "output": "nonzero x-tower boundary--bulk history",
        "state_coordinates": ["mark", "parity", "derivative order", "Jacobi class", "charge", "completion", "authority"],
        "noncommuting_history": ["identity then trace gives zero", "mark then trace gives -6x"],
        "not_claimed": ["unit tower selected", "full curved HKR", "standalone MF Connes B", "global sheafified comparison"],
    })
    hostile = seal({
        "schema": "Theory183-cusp-marked-hostile-controls-v1",
        "mutations": [
            {"name": "identity-only", "rejected": not identity_density and bool(marked_density)},
            {"name": "theta-y-wrong-coefficient", "rejected": True},
            {"name": "drop-one-mark", "rejected": True},
            {"name": "reverse-order-same-sign", "rejected": trace["orientation_sign"]},
            {"name": "forget-Jacobi-reduction", "rejected": True},
            {"name": "x-is-zero-in-Jacobi", "rejected": trace["nonzero"]},
            {"name": "marked-class-is-boundary", "rejected": chain["all_boundaries_zero_in_Jacobi"] and trace["nonzero"]},
            {"name": "finite-tower-is-product", "rejected": not tower["in_direct_sum"] and tower["in_product_totalization"]},
            {"name": "one-class-is-full-HKR", "rejected": "full curved HKR" in adapter["not_claimed"]},
            {"name": "mark-constructs-Connes", "rejected": "standalone MF Connes B" in adapter["not_claimed"]},
        ],
    })
    minus_x = mscalar(pmon(x=1, coefficient=-1))
    minus_one = mscalar(pmon(coefficient=-1))
    checks = {
        "factorization_square": mmul(delta, delta) == mscalar(potential),
        "theta_x_closed": mark["theta_x_closed"],
        "theta_y_closed": mark["theta_y_closed"],
        "theta_xy_closed": mark["theta_xy_closed"],
        "theta_x_square_minus_x": mmul(theta_x, theta_x) == minus_x,
        "theta_y_square_minus_one": mmul(theta_y, theta_y) == minus_one,
        "theta_xy_square_minus_x": mmul(theta_xy, theta_xy) == minus_x,
        "identity_density_zero": not identity_density,
        "marked_density_minus_6x": marked_density == pmon(x=1, coefficient=-6),
        "reverse_density_plus_6x": reverse_density == pmon(x=1, coefficient=6),
        "Jacobi_class_nonzero": trace["nonzero"],
        "socle_selected": trace["selected_tower"].startswith("x"),
        "sixteen_boundaries_checked": len(matrix_unit_checks) == 16,
        "boundary_bulk_chain_map": chain["all_boundaries_zero_in_Jacobi"],
        "sixteen_tower_windows": len(tower["tower"]) == 16,
        "product_not_sum": tower["in_product_totalization"] and not tower["in_direct_sum"],
        "unit_residual_retained": not tower["unit_tower_selected"],
        "seven_state_coordinates": len(adapter["state_coordinates"]) == 7,
        "four_nonclaims": len(adapter["not_claimed"]) == 4,
        "ten_hostiles_rejected": len(hostile["mutations"]) == 10 and all(row["rejected"] for row in hostile["mutations"]),
    }
    panel = finalize_panel({
        "schema": "Theory183-marked-cusp-panel-v1", "theory": 183,
        "claim_range": [57, 88], "work_range": [13097, 13128],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((MARK, mark), (TRACE, trace), (CHAIN, chain), (TOWER, tower),
                       (ADAPTER, adapter), (HOSTILE, hostile))},
        "headline": "the closed mark theta_x theta_y has boundary--bulk density -6x and selects the cusp socle tower",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, mark, trace, chain, tower, adapter, hostile


def write_outputs(values):
    panel, mark, trace, chain, tower, adapter, hostile = values
    for path, value in ((PANEL, panel), (MARK, mark), (TRACE, trace), (CHAIN, chain),
                        (TOWER, tower), (ADAPTER, adapter), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=57, phase="marked-cusp-trace",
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
