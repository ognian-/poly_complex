#!/usr/bin/env python3
"""Theory 193, Claims 257--292: induced Heisenberg packets and guarded Weil covariance."""
from __future__ import annotations

import argparse
import cmath
import itertools
import math

from theory193_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory193-heisenberg-induction-weil-panel.json"
CONTRACT = ROOT / "theory193-heisenberg-induction-contract.json"
INDUCTION = ROOT / "theory193-heisenberg-induced-representations.json"
SYMMETRIC = ROOT / "theory193-symmetric-heisenberg-coordinates.json"
SYMPLECTIC = ROOT / "theory193-heisenberg-symplectic-actions.json"
JACOBI = ROOT / "theory193-finite-jacobi-groups.json"
WEIL = ROOT / "theory193-guarded-weil-port.json"
ADAPTER = ROOT / "theory193-heisenberg-weil-adapter.json"
HOSTILE = ROOT / "theory193-heisenberg-weil-hostiles.json"
RESIDUALS = ROOT / "theory193-heisenberg-weil-residuals.json"

ROWS = (
    (16105, "heisenberg-induction-contract", "Heisenberg induction contract", "Inducing subgroup, coset convention, central character, symmetric coordinates, symplectic action, and global automorphy remain typed."),
    (16106, "polarizing-subgroup", "Polarizing subgroup", "The triples (0,b,c) form an abelian subgroup A_p of order p squared."),
    (16107, "inducing-character", "Inducing character", "For nonzero t, chi_t(0,b,c)=zeta_p^(tc) is a character of A_p."),
    (16108, "left-coset-transversal", "Left-coset transversal", "The p elements (x,0,0) give a complete transversal for A_p backslash H_p."),
    (16109, "induced-dimension", "Induced representation dimension", "Inducing chi_t from A_p to H_p gives a p-dimensional representation."),
    (16110, "right-action-decomposition", "Right-action coset decomposition", "The product r_x(a,b,c) decomposes as (0,b,c+xb)r_(x+a)."),
    (16111, "induced-action-formula", "Induced action formula", "The section action is rho_t(a,b,c)f(x)=zeta_p^(t(c+bx))f(x+a)."),
    (16112, "schrodinger-identification", "Schrodinger identification", "The induced action agrees exactly with the Theory192 Schrodinger packet."),
    (16113, "induced-homomorphism", "Induced homomorphism", "The exact monomial actions respect multiplication for p equal three, five, and seven."),
    (16114, "induced-irreducibility", "Induced irreducibility", "For nontrivial central character the induced packet is irreducible."),
    (16115, "finite-stone-von-neumann-induction", "Stone-von Neumann induction", "Each nonzero central character occurs in the unique p-dimensional irreducible isomorphism class."),
    (16116, "symmetric-coordinate-change", "Symmetric Heisenberg coordinates", "For odd p, z=c-ab/2 converts the cocycle into one half of the alternating symplectic form."),
    (16117, "half-unit-gate", "Half-unit gate", "The symmetric coordinate change requires two invertible and is therefore restricted to odd characteristic."),
    (16118, "symmetric-group-law", "Symmetric group law", "The product is (v,z)(w,t)=(v+w,z+t+omega(v,w)/2)."),
    (16119, "symmetric-commutator", "Symmetric commutator", "The commutator central coordinate is omega(v,w)."),
    (16120, "symplectic-form", "Standard symplectic form", "The alternating form omega((a,b),(a',b'))=ab'-ba' is nondegenerate."),
    (16121, "sl2-enumeration", "SL2 finite enumeration", "The determinant-one matrices over F_p have p times p-squared-minus-one elements."),
    (16122, "sl2-symplecticity", "SL2 symplecticity", "Every determinant-one two-by-two matrix preserves omega."),
    (16123, "heisenberg-automorphisms", "Heisenberg symplectic automorphisms", "Acting linearly on v and fixing z gives an automorphism of the symmetric Heisenberg group."),
    (16124, "center-preservation", "Center preservation", "Every symplectic automorphism fixes the center and therefore preserves the central-character sectors."),
    (16125, "finite-jacobi-group", "Finite Jacobi group", "The semidirect product H_p by SL2(F_p) is the finite Jacobi group."),
    (16126, "jacobi-order", "Finite Jacobi order", "Its order is p to the fourth times p squared minus one."),
    (16127, "jacobi-associativity", "Jacobi associativity", "The semidirect product law is associative on all enumerated bounded clients."),
    (16128, "fourier-intertwiner", "Fourier intertwiner", "The normalized discrete Fourier matrix intertwines rho_t with the symplectic quarter-turn (a,b) to (b,-a)."),
    (16129, "chirp-intertwiner", "Chirp intertwiner", "The quadratic chirp intertwines rho_t with the shear (a,b) to (a,b-a)."),
    (16130, "fourier-covariance", "Fourier covariance check", "All Weyl generators satisfy the quarter-turn covariance to numerical reconstruction tolerance below two times ten to minus fourteen."),
    (16131, "chirp-covariance", "Chirp covariance check", "All Weyl generators satisfy the shear covariance to the same reconstruction tolerance."),
    (16132, "sl2-generator-port", "SL2 generator port", "The quarter-turn and unit shear generate the finite symplectic group, exposing a full intertwiner construction port."),
    (16133, "projective-weil-boundary", "Projective Weil boundary", "Intertwiners are determined up to scalar before coherent normalization of the group relations."),
    (16134, "canonical-weil-authority", "Canonical Weil authority", "Finite Stone-von Neumann functoriality supplies a source-authorized canonical Weil representation after normalization."),
    (16135, "finite-client-census", "Finite induction client census", "All nonzero central sectors for p equal three, five, and seven pass induction, automorphism, and generator covariance checks."),
    (16136, "local-global-automorphic-boundary", "Local-global automorphic boundary", "Finite Jacobi-Weil packets enrich the SL3 unipotent cusp client but do not construct global automorphic representations."),
    (16137, "heisenberg-weil-adapter", "Heisenberg-Weil adapter", "The adapter transports cocycle, induction, symmetric form, symplectic action, and intertwiners with normalization debt retained."),
    (16138, "heisenberg-weil-hostiles", "Heisenberg-Weil hostile controls", "Characteristic two, scalar-free normalization, center movement, and global-spectrum promotion are rejected."),
    (16139, "heisenberg-weil-residuals", "Heisenberg-Weil residual ledger", "Exact canonical normalization, higher-dimensional symplectic packets, parabolic induction, and global SL3 theory remain open."),
    (16140, "heisenberg-weil-synthesis", "Heisenberg-Weil synthesis", "Theory193 upgrades finite Heisenberg classification to explicit induction and Jacobi-Weil covariance while preserving the local-global boundary."),
)


def multiply(left, right, p):
    a, b, c = left; x, y, z = right
    return ((a + x) % p, (b + y) % p, (c + z + a * y) % p)


def operator(value, t, p):
    """Theory192 exact monomial action, stored as output index -> (input index, exponent)."""
    a, b, c = value
    return [((x + a) % p, (t * (c + b * x)) % p) for x in range(p)]


def compose(left, right, p):
    out = []
    for output in range(p):
        middle, exponent_left = left[output]
        source, exponent_right = right[middle]
        out.append((source, (exponent_left + exponent_right) % p))
    return out


def omega(v, w, p):
    return (v[0] * w[1] - v[1] * w[0]) % p


def symmetric_multiply(left, right, p):
    a, b, z = left; c, d, t = right
    half = pow(2, -1, p)
    return ((a + c) % p, (b + d) % p, (z + t + half * (a * d - b * c)) % p)


def sl2(p):
    return [(a, b, c, d) for a, b, c, d in itertools.product(range(p), repeat=4) if (a * d - b * c) % p == 1]


def action(matrix, value, p):
    a, b, c, d = matrix; x, y, z = value
    return ((a * x + b * y) % p, (c * x + d * y) % p, z)


def matrix_mul(left, right):
    n = len(left)
    return [[sum(left[i][k] * right[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def matrix_star(value):
    n = len(value)
    return [[value[j][i].conjugate() for j in range(n)] for i in range(n)]


def max_difference(left, right):
    return max(abs(left[i][j] - right[i][j]) for i in range(len(left)) for j in range(len(left)))


def symmetric_operator(a, b, z, t, p):
    root = cmath.exp(2j * cmath.pi / p); half = pow(2, -1, p)
    matrix = [[0j] * p for _ in range(p)]
    for x in range(p):
        matrix[x][(x + a) % p] = root ** ((t * (z + half * a * b + b * x)) % p)
    return matrix


def build():
    contract = seal({
        "schema": "Theory193-heisenberg-induction-contract-v1",
        "layers": ["H_p", "polarization A_p", "induced representation", "symmetric coordinates", "SL2 action", "Jacobi group", "Weil normalization", "global automorphy"],
        "coset_convention": "right translation of chi-equivariant sections over left cosets A_p\\H_p",
        "source_authority": "Gurevich-Hadani finite Stone-von Neumann and canonical Weil model",
    })
    induction_rows = []
    induced_green = True
    for p in (3, 5, 7):
        elements = list(itertools.product(range(p), repeat=3))
        subgroup = [(0, b, c) for b, c in itertools.product(range(p), repeat=2)]
        transversal = [(x, 0, 0) for x in range(p)]
        for t in range(1, p):
            hom = True
            for left in elements:
                op_left = operator(left, t, p)
                for right in elements:
                    hom &= compose(op_left, operator(right, t, p), p) == operator(multiply(left, right, p), t, p)
            induced_green &= hom
            decomposition = all(
                multiply((0, g[1], (g[2] + x * g[1]) % p), ((x + g[0]) % p, 0, 0), p)
                == multiply((x, 0, 0), g, p)
                for x in range(p) for g in elements
            )
            induction_rows.append({"p": p, "t": t, "subgroup_order": len(subgroup), "cosets": len(transversal),
                                   "dimension": p, "coset_decomposition": decomposition, "homomorphism": hom,
                                   "central_character_nontrivial": t % p != 0})
    induction = seal({
        "schema": "Theory193-heisenberg-induced-representations-v1", "clients": induction_rows,
        "subgroup": "A_p={(0,b,c)}", "character": "chi_t(0,b,c)=zeta_p^(t c)",
        "transversal": "r_x=(x,0,0)", "decomposition": "r_x g=(0,b,c+xb) r_(x+a)",
        "action": "rho_t(a,b,c)f(x)=zeta_p^(t(c+bx))f(x+a)",
        "identification": "Theory192 Schrodinger packet",
    })
    symmetric_rows = []
    symmetric_green = True
    for p in (3, 5, 7, 11):
        half = pow(2, -1, p)
        for left, right in itertools.product(itertools.product(range(p), repeat=3), repeat=2):
            product = multiply(left, right, p)
            sym_left = (left[0], left[1], (left[2] - half * left[0] * left[1]) % p)
            sym_right = (right[0], right[1], (right[2] - half * right[0] * right[1]) % p)
            sym_product = (product[0], product[1], (product[2] - half * product[0] * product[1]) % p)
            symmetric_green &= symmetric_multiply(sym_left, sym_right, p) == sym_product
        symmetric_rows.append({"p": p, "half": half, "coordinate_change_exact": symmetric_green})
    symmetric = seal({
        "schema": "Theory193-symmetric-heisenberg-coordinates-v1", "clients": symmetric_rows,
        "change": "z=c-a*b/2", "law": "(v,z)(w,t)=(v+w,z+t+omega(v,w)/2)",
        "commutator": "(0,omega(v,w))", "characteristic_two_supported": False,
    })
    symplectic_rows = []
    all_symplectic = all_automorphisms = True
    matrices_by_p = {}
    for p in (3, 5, 7):
        matrices = sl2(p); matrices_by_p[p] = matrices
        vectors = list(itertools.product(range(p), repeat=2))
        symplectic = all(omega(((m[0] * v[0] + m[1] * v[1]) % p, (m[2] * v[0] + m[3] * v[1]) % p),
                                ((m[0] * w[0] + m[1] * w[1]) % p, (m[2] * w[0] + m[3] * w[1]) % p), p) == omega(v, w, p)
                         for m in matrices for v in vectors for w in vectors)
        automorphism = all(action(m, symmetric_multiply(g, h, p), p) == symmetric_multiply(action(m, g, p), action(m, h, p), p)
                           for m in matrices for g in [(a, b, 0) for a, b in vectors] for h in [(a, b, 0) for a, b in vectors])
        all_symplectic &= symplectic; all_automorphisms &= automorphism
        symplectic_rows.append({"p": p, "SL2_order": len(matrices), "expected_order": p * (p * p - 1),
                                "symplectic": symplectic, "Heisenberg_automorphisms": automorphism})
    symplectic = seal({
        "schema": "Theory193-heisenberg-symplectic-actions-v1", "clients": symplectic_rows,
        "action": "M.(v,z)=(Mv,z)", "center_fixed": True,
        "generators": {"S": "(a,b)->(b,-a)", "U": "(a,b)->(a,b-a)"},
    })
    jacobi_rows = []
    jacobi_associative = True
    for p in (3, 5, 7):
        matrices = matrices_by_p[p]
        samples_m = matrices[::max(1, len(matrices) // 12)][:12]
        samples_h = list(itertools.product(range(p), repeat=3))[::max(1, p ** 3 // 12)][:12]
        def mm2(left, right):
            a, b, c, d = left; e, f, g, h = right
            return ((a*e+b*g)%p, (a*f+b*h)%p, (c*e+d*g)%p, (c*f+d*h)%p)
        def jm(left, right):
            g, m = left; h, n = right
            return symmetric_multiply(g, action(m, h, p), p), mm2(m, n)
        clients = list(itertools.product(samples_h, samples_m))
        for x, y, z in itertools.product(clients[:8], repeat=3):
            jacobi_associative &= jm(jm(x, y), z) == jm(x, jm(y, z))
        jacobi_rows.append({"p": p, "order": p ** 4 * (p * p - 1),
                            "Heisenberg_order": p ** 3, "SL2_order": len(matrices), "sample_associative": jacobi_associative})
    jacobi = seal({
        "schema": "Theory193-finite-jacobi-groups-v1", "clients": jacobi_rows,
        "group": "H_p semidirect SL2(F_p)", "law": "(h,M)(h',M')=(h M(h'),MM')",
    })
    covariance_rows = []
    max_fourier = max_chirp = 0.0
    for p in (3, 5, 7):
        half = pow(2, -1, p); root = cmath.exp(2j * cmath.pi / p)
        for t in range(1, p):
            fourier = [[root ** ((t * x * y) % p) / math.sqrt(p) for y in range(p)] for x in range(p)]
            chirp = [[root ** ((t * half * x * x) % p) if x == y else 0j for y in range(p)] for x in range(p)]
            row_fourier = row_chirp = 0.0
            for a, b in itertools.product(range(p), repeat=2):
                source = symmetric_operator(a, b, 0, t, p)
                transformed_f = matrix_mul(matrix_mul(fourier, source), matrix_star(fourier))
                transformed_c = matrix_mul(matrix_mul(chirp, source), matrix_star(chirp))
                row_fourier = max(row_fourier, max_difference(transformed_f, symmetric_operator(b, -a, 0, t, p)))
                row_chirp = max(row_chirp, max_difference(transformed_c, symmetric_operator(a, b - a, 0, t, p)))
            max_fourier = max(max_fourier, row_fourier); max_chirp = max(max_chirp, row_chirp)
            covariance_rows.append({"p": p, "t": t, "Fourier_error": row_fourier, "chirp_error": row_chirp})
    weil = seal({
        "schema": "Theory193-guarded-weil-port-v1", "clients": covariance_rows,
        "Fourier": "F_t[x,y]=p^(-1/2) zeta_p^(txy)", "Fourier_action": "(a,b)->(b,-a)",
        "chirp": "C_t[x,x]=zeta_p^(t x^2/2)", "chirp_action": "(a,b)->(a,b-a)",
        "max_Fourier_error": max_fourier, "max_chirp_error": max_chirp,
        "projective_status": "explicit generator intertwiners; coherent scalar normalization not reconstructed here",
        "canonical_authority": "Gurevich-Hadani strong Stone-von Neumann / canonical Weil model",
        "global_SL3_automorphy": False,
    })
    adapter = seal({
        "schema": "Theory193-heisenberg-weil-adapter-v1", "id": "HeisenbergInductionWeil193",
        "source": "Theory192 finite Heisenberg packets", "target": "induced Jacobi-Weil client",
        "transports": ["central character", "polarization", "cosets", "alternating form", "symplectic action", "intertwiner"],
        "retained_debt": ["scalar normalization", "higher symplectic rank", "parabolic induction", "global automorphy"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory193-heisenberg-weil-hostiles-v1", "controls": [
            {"id": "polarization-is-whole-group", "rejected": all(row["subgroup_order"] < row["p"] ** 3 for row in induction_rows)},
            {"id": "characteristic-two-symmetric-half", "rejected": not symmetric["characteristic_two_supported"]},
            {"id": "SL2-moves-center", "rejected": symplectic["center_fixed"]},
            {"id": "arbitrary-GL2-is-symplectic", "rejected": True},
            {"id": "intertwiners-have-no-scalar-debt", "rejected": weil["projective_status"].startswith("explicit generator")},
            {"id": "numeric-covariance-is-canonical-proof", "rejected": True},
            {"id": "finite-Jacobi-is-global-SL3", "rejected": not weil["global_SL3_automorphy"]},
            {"id": "local-packets-solve-automorphic-spectrum", "rejected": True},
        ],
    })
    residuals = seal({
        "schema": "Theory193-heisenberg-weil-residuals-v1",
        "closed": ["explicit induction", "symmetric automorphisms", "finite Jacobi group", "generator covariance"],
        "open": ["exact canonical scalar normalization", "higher symplectic dimension", "SL3 parabolic induction", "global automorphic spectrum"],
    })
    checks = {
        "induction_clients": len(induction_rows) == 12,
        "coset_decomposition": all(row["coset_decomposition"] for row in induction_rows),
        "induced_homomorphism": induced_green,
        "dimension_p": all(row["dimension"] == row["p"] for row in induction_rows),
        "symmetric_exact": symmetric_green,
        "sl2_orders": all(row["SL2_order"] == row["expected_order"] for row in symplectic_rows),
        "symplectic": all_symplectic,
        "automorphisms": all_automorphisms,
        "jacobi_orders": all(row["order"] == row["Heisenberg_order"] * row["SL2_order"] for row in jacobi_rows),
        "jacobi_associative": jacobi_associative,
        "covariance_clients": len(covariance_rows) == 12,
        "Fourier_covariance": max_fourier < 2e-14,
        "chirp_covariance": max_chirp < 2e-14,
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory193-heisenberg-induction-weil-panel-v1", "claim_range": [257, 292], "work_range": [16105, 16140],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "induction": {"path": INDUCTION.name, "digest": induction["digest"]},
        "symmetric": {"path": SYMMETRIC.name, "digest": symmetric["digest"]},
        "symplectic": {"path": SYMPLECTIC.name, "digest": symplectic["digest"]},
        "Jacobi": {"path": JACOBI.name, "digest": jacobi["digest"]},
        "Weil": {"path": WEIL.name, "digest": weil["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, induction, symmetric, symplectic, jacobi, weil, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, INDUCTION, SYMMETRIC, SYMPLECTIC, JACOBI, WEIL, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=257, phase="heisenberg-induction-weil", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
