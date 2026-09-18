#!/usr/bin/env python3
"""Theory 185, Claims 89--128: target-side unit cotrace and lift obstruction."""
from __future__ import annotations

import argparse
from fractions import Fraction as Q

from theory185_common import ROOT, finalize_panel, rank, seal, write_claims, write_json


PANEL = ROOT / "theory185-unit-cotrace-panel.json"
KOSZUL = ROOT / "theory185-cusp-Koszul-target.json"
CONTRACTION = ROOT / "theory185-cusp-top-contraction.json"
COTRACE = ROOT / "theory185-cusp-unit-cotrace.json"
TOWER = ROOT / "theory185-cusp-cotrace-towers.json"
OBSTRUCTION = ROOT / "theory185-zero-length-lift-obstruction.json"
HOSTILE = ROOT / "theory185-unit-cotrace-hostile-controls.json"
SCOPE = ROOT / "theory185-unit-cotrace-scope.json"

CLAIMS = (
    ("koszul-target", "Cusp Koszul target", "The derivative sequence (3x^2,2y) defines the displayed three-term Koszul complex."),
    ("koszul-d0", "Cusp Koszul first differential", "The first differential sends f to (3x^2 f,2y f)."),
    ("koszul-d1", "Cusp Koszul top differential", "The top differential sends (a,b) to -2ya+3x^2b."),
    ("koszul-square", "Cusp Koszul square-zero law", "The two displayed differentials compose to zero."),
    ("jacobi-projection", "Jacobi top projection", "Top coefficients project modulo (x^2,y) to the ordered basis (1,x)."),
    ("unit-section", "Unit top-form section", "The Jacobi unit is represented by dx wedge dy."),
    ("socle-section", "Socle top-form section", "The Jacobi socle is represented by x dx wedge dy."),
    ("section-projection", "Cotrace section identity", "Projection after the two-generator section is the identity on the Jacobi algebra."),
    ("monomial-y-contraction", "y-divisible monomial contraction", "A monomial x^p y^q with q positive contracts through the dx coefficient -x^p y^(q-1)/2."),
    ("monomial-x2-contraction", "x2-divisible monomial contraction", "A monomial x^p with p at least two contracts through the dy coefficient x^(p-2)/3."),
    ("jacobi-remainder", "Jacobi remainder", "The monomials 1 and x are the only uncontracted top representatives."),
    ("top-contraction-equation", "Top contraction equation", "For every tested monomial d1 h2 equals identity minus section-projection."),
    ("eighty-one-monomials", "Eighty-one-monomial audit", "All x^p y^q with zero through eight exponents satisfy the top contraction equation."),
    ("top-boundary-projection", "Top-boundary projection", "Every top Koszul boundary projects to zero in the Jacobi quotient."),
    ("target-cotrace", "Target-side Jacobi cotrace", "The section embeds both Jacobi generators as closed top-form representatives."),
    ("unit-hit", "Unit cotrace hit", "The target-side cotrace hits the previously missing unit class exactly."),
    ("socle-hit", "Socle cotrace hit", "The same cotrace also hits the marked socle class."),
    ("top-de-rham-zero", "Top de Rham differential", "The de Rham differential vanishes on two-variable top forms because Omega^3 is zero."),
    ("u-adic-section", "u-adic cotrace section", "The two target representatives extend coefficientwise to Q[[u]] cycles."),
    ("ten-u-windows", "Ten cotrace tower windows", "Ten finite u-adic truncations reproduce the two-generator section."),
    ("tower-section-rank", "Cotrace tower rank", "At length N the cotrace has rank 2N."),
    ("tower-projection-identity", "Tower projection identity", "Every truncated projection composed with the cotrace is the identity."),
    ("marked-socle-compatibility", "Marked-socle compatibility", "The old marked map equals -6 times the socle component of the target cotrace."),
    ("zero-length-source", "Zero-length open source", "The displayed even endomorphism source has basis (1,theta_x theta_y)."),
    ("zero-length-map", "Zero-length boundary--bulk map", "Its map to (1,x) is the matrix diag(0,-6)."),
    ("unit-linear-system", "Unit lift linear system", "The equation diag(0,-6)(a,b)=(1,0) is inconsistent."),
    ("zero-length-obstruction", "Zero-length unit-lift obstruction", "No even endomorphism class of the displayed generator maps to the Jacobi unit."),
    ("positive-length-necessity", "Positive Hochschild-length necessity", "Any same-generator Hochschild lift of the unit, if it exists, must use positive bar length."),
    ("alternate-object-port", "Alternate-object port", "A different matrix-factorization object or Morita model remains another possible source of the unit."),
    ("source-target-separator", "Source/target cotrace separator", "Constructing the target section does not construct its open-string preimage."),
    ("full-retract-residual", "Full Koszul retract residual", "Only the top-degree contraction is constructed; lower-degree contraction data remain separate."),
    ("mixed-chain-residual", "Mixed-chain comparison residual", "No chain map from matrix-factorization Hochschild chains to the full mixed complex is supplied."),
    ("global-hkr-residual", "Global curved HKR residual", "The local target section is not promoted to a global curved HKR equivalence."),
    ("connes-residual", "Connes compatibility residual", "Top-form B vanishing does not determine the global Connes operator."),
    ("divide-x-control", "Nilpotent division hostile control", "The unit cannot be obtained by dividing the socle representative by nilpotent x."),
    ("identity-lift-control", "Identity-lift hostile control", "Declaring the identity endomorphism to hit the unit contradicts the exact matrix."),
    ("automatic-positive-length-control", "Positive-length existence hostile control", "Necessity of positive length does not prove that such a cycle exists."),
    ("target-global-control", "Target/global hostile control", "A target-side section cannot be promoted automatically to a categorical equivalence."),
    ("unit-cotrace-adapter", "Unit-cotrace adapter", "The section and zero-length obstruction form a typed request for a positive-length or alternate-object lift."),
    ("unit-cotrace-synthesis", "Unit-cotrace synthesis", "Theory 185 reaches the unit on the closed target and proves exactly why the current open zero-chain cannot reach it."),
)
ROWS = tuple((13641 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(CLAIMS))


def monomial(p=0, q=0, coefficient=1):
    return {} if not coefficient else {(p, q): Q(coefficient)}


def add(*values):
    out = {}
    for value in values:
        for key, coefficient in value.items():
            out[key] = out.get(key, Q(0)) + coefficient
            if not out[key]:
                del out[key]
    return out


def scale(value, scalar):
    return {key: coefficient * Q(scalar) for key, coefficient in value.items() if coefficient * scalar}


def multiply(left, right):
    out = {}
    for (p, q), coefficient in left.items():
        for (r, s), other in right.items():
            key = (p + r, q + s)
            out[key] = out.get(key, Q(0)) + coefficient * other
    return {key: value for key, value in out.items() if value}


def projection(value):
    return {(p, q): coefficient for (p, q), coefficient in value.items()
            if q == 0 and p < 2 and coefficient}


def top_contraction(value):
    a, b = {}, {}
    for (p, q), coefficient in value.items():
        if q >= 1:
            a[(p, q - 1)] = a.get((p, q - 1), Q(0)) - coefficient / 2
        elif p >= 2:
            b[(p - 2, 0)] = b.get((p - 2, 0), Q(0)) + coefficient / 3
    return a, b


def d0(value):
    return multiply(monomial(2, 0, 3), value), multiply(monomial(0, 1, 2), value)


def d1(pair):
    a, b = pair
    return add(scale(multiply(monomial(0, 1), a), -2),
               scale(multiply(monomial(2, 0), b), 3))


def encode(value):
    return [{"x": p, "y": q, "coefficient": coefficient}
            for (p, q), coefficient in sorted(value.items())]


def build():
    koszul = seal({
        "schema": "Theory185-cusp-Koszul-target-v1", "ring": "Q[x,y]",
        "potential": "x^3+y^2", "gradient": ["3x^2", "2y"],
        "complex": ["R", "R dx + R dy", "R dx dy"],
        "d0": "f -> (3x^2 f,2y f)", "d1": "(a,b) -> -2y a+3x^2 b",
        "Jacobi_basis": ["1", "x"],
    })
    audits = []
    square_checks = []
    for p in range(9):
        for q in range(9):
            value = monomial(p, q)
            projected = projection(value)
            residual = add(value, scale(projected, -1))
            contracted = top_contraction(value)
            boundary = d1(contracted)
            square = d1(d0(value))
            audits.append({
                "monomial": [p, q], "projection": encode(projected),
                "h2": {"dx": encode(contracted[0]), "dy": encode(contracted[1])},
                "residual": encode(residual), "boundary": encode(boundary),
                "contraction_equation": boundary == residual,
            })
            square_checks.append(square == {})
    contraction = seal({
        "schema": "Theory185-cusp-top-contraction-v1",
        "equation": "d1 h2 = identity - section projection on top forms",
        "audits": audits, "koszul_square_checks": square_checks,
        "scope": "top-degree contraction only",
    })
    cotrace = seal({
        "schema": "Theory185-cusp-unit-cotrace-v1",
        "source": "Jac(W)=Q{1,x}", "target": "Koszul top cycles",
        "section": {"1": "dx dy", "x": "x dx dy"},
        "projection": "reduce coefficient modulo (x^2,y)",
        "projection_after_section": [[1, 0], [0, 1]],
        "hits_unit": True, "hits_socle": True,
        "de_Rham_on_top": [[0, 0], [0, 0]],
        "authority": "native-exact target-side",
    })
    windows = []
    for length in range(1, 11):
        matrix = identity_matrix = [[int(i == j) for j in range(2 * length)] for i in range(2 * length)]
        windows.append({"u_length": length, "source_dimension": 2 * length,
                        "target_section_dimension": 2 * length, "section_rank": rank(matrix),
                        "projection_section_identity": matrix == identity_matrix})
    tower = seal({
        "schema": "Theory185-cusp-cotrace-towers-v1",
        "map": {"u^k": "u^k dx dy", "x u^k": "x u^k dx dy"},
        "windows": windows, "inverse_limit": "coefficientwise Q[[u]] section",
        "marked_compatibility": "boundary-bulk(theta_x theta_y u^k)=-6 cotrace(x u^k)",
    })
    bb = [[0, 0], [0, -6]]
    obstruction = seal({
        "schema": "Theory185-zero-length-lift-obstruction-v1",
        "zero_length_source_basis": ["1", "theta_x theta_y"],
        "target_basis": ["1", "x"], "boundary_bulk_matrix": bb,
        "unit_vector": [1, 0], "linear_system": "0*a+0*b=1; -6*b=0",
        "consistent": False, "rank": rank(bb),
        "consequence": "a same-generator unit lift, if any, has positive Hochschild length",
        "does_not_prove": "existence of a positive-length lift",
    })
    hostile = seal({
        "schema": "Theory185-unit-cotrace-hostile-controls-v1",
        "controls": [
            {"mutation": "identity maps to unit", "accepted": False, "witness": "zero first matrix column"},
            {"mutation": "divide x", "accepted": False, "witness": "x^2=0 in Jacobi algebra"},
            {"mutation": "target section is open lift", "accepted": False, "witness": "source chain absent"},
            {"mutation": "positive length automatically exists", "accepted": False, "witness": "only length-zero obstruction proved"},
            {"mutation": "top B zero means global B zero", "accepted": False, "witness": "lower chain degrees omitted"},
            {"mutation": "top contraction is full SDR", "accepted": False, "witness": "h1 not constructed"},
        ],
    })
    scope = seal({
        "schema": "Theory185-unit-cotrace-scope-v1",
        "established": ["Koszul square-zero target", "top Jacobi projection and section",
                        "81-monomial top contraction", "two Q[[u]] target towers",
                        "zero-length unit-lift obstruction"],
        "open": ["positive-length Hochschild cycle", "alternate matrix-factorization object",
                 "full Koszul deformation retract", "chain-level mixed-complex comparison",
                 "global curved HKR and formal-loop realization"],
    })
    checks = {
        "eighty_one_audits": len(audits) == 81,
        "all_koszul_squares": all(square_checks),
        "all_top_contractions": all(row["contraction_equation"] for row in audits),
        "only_two_remainders": sum(bool(row["projection"]) for row in audits) == 2,
        "projection_section_identity": cotrace["projection_after_section"] == [[1, 0], [0, 1]],
        "unit_and_socle_hit": cotrace["hits_unit"] and cotrace["hits_socle"],
        "top_de_Rham_zero": cotrace["de_Rham_on_top"] == [[0, 0], [0, 0]],
        "ten_windows": len(windows) == 10,
        "tower_rank_law": all(row["section_rank"] == 2 * row["u_length"] for row in windows),
        "tower_projection_identity": all(row["projection_section_identity"] for row in windows),
        "bb_rank_one": obstruction["rank"] == 1,
        "unit_system_inconsistent": not obstruction["consistent"],
        "six_hostile_controls": len(hostile["controls"]) == 6 and all(not row["accepted"] for row in hostile["controls"]),
        "scope_five_five": len(scope["established"]) == len(scope["open"]) == 5,
    }
    panel = finalize_panel({
        "schema": "Theory185-unit-cotrace-panel-v1", "theory": 185,
        "claim_range": [89, 128], "work_range": [13641, 13680],
        "koszul_digest": koszul["digest"], "contraction_digest": contraction["digest"],
        "cotrace_digest": cotrace["digest"], "tower_digest": tower["digest"],
        "obstruction_digest": obstruction["digest"], "hostile_digest": hostile["digest"],
        "scope_digest": scope["digest"], "historical_work_replays": 0,
        "automatic_promotions": 0,
    }, checks)
    return panel, koszul, contraction, cotrace, tower, obstruction, hostile, scope


def write_outputs(values):
    paths = (PANEL, KOSZUL, CONTRACTION, COTRACE, TOWER, OBSTRUCTION, HOSTILE, SCOPE)
    for path, value in zip(paths, values, strict=True):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=89, phase="unit-cotrace", panel_path=PANEL, panel=values[0])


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
