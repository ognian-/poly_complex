"""Exact companions for the Theory313 special varying-varying/non-Tate pilot.

The arithmetic model checks the written geometric proof; it does not infer an
algebraic cycle from Hodge types, a j invariant, or an abstract matrix model.
"""

from fractions import Fraction
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

import sympy as sp


BASELINE = "7c3180e319b03915b24ea2b0dbb0f32ff07733f0"
RECEIVER = "native-varying-varying-nonTate-N2222-special"
SURFACE_ORBIT = ((2, 2, 2, 2), (6, 6, 6, 6))
SPECIAL_U = Fraction(7, 9)
PIN_PATHS = (
    "AGENTS.md", "theory312-graph-arithmetic.md", "theory311-hodge.md",
    "theory310-hodge.md", "theory297-geometry.md", "theory298-geometry.md",
    "atlas-deltas/theory312/atlas/manifest.json",
    "atlas-deltas/theory312/grammar-manifest.json",
)


def strict_character(beta):
    if not isinstance(beta, (tuple, list)) or len(beta) != 4:
        raise ValueError("four exact nonzero surface residues required")
    if any(type(x) is not int or x not in range(1, 8) for x in beta):
        raise ValueError("exact integer residues 1 through 7 required")
    result = tuple(beta)
    if sum(result) % 8:
        raise ValueError("surface residues must sum to zero modulo eight")
    return result


def surface_audit():
    chars = [b for b in product(range(1, 8), repeat=4) if sum(b) % 8 == 0]
    orbits = {tuple(sorted({tuple(u*x % 8 for x in b) for u in (1, 3, 5, 7)}))
              for b in chars}
    non_tate = [o for o in orbits if any(sum(b) != 16 for b in o)]
    assert min(map(len, non_tate)) == len(SURFACE_ORBIT) == 2
    pullback = []
    for a, b, c, d in SURFACE_ORBIT:
        first, second = (a, c, (-a-c) % 8), (d, b, (-d-b) % 8)
        assert first == second and first in ((2, 2, 4), (6, 6, 4))
        assert (a+c) % 8 == (b+d) % 8 == 4
        pullback.append([list(first), list(second)])
    return {
        "surface_orbit": SURFACE_ORBIT, "rational_surface_rank": 2,
        "minimal_nonTate_orbit_size": 2,
        "surface_hodge_types": [[2, 0], [0, 2]],
        "Fermat_curve_pullback_characters": pullback,
        "exceptional_pair_sums": [4, 4],
        "native_nonzero_first_entries": True,
    }


def literal_map_audit():
    x, y, z, u, v, w, a, q, r = sp.symbols("x y z u v w a q r")
    Q = x**8-y**8-z**8
    Qp = u**8-v**8-w**8
    A, B, C, D = x*w, z*v, y*w, z*u
    assert sp.expand(A**8+B**8-C**8-D**8-w**8*Q+z**8*Qp) == 0
    # q=a^2*x^2*y^2/z^4, r=(x^8+y^8)/z^8, a^8=4.
    quartic_numerator = (x**8+y**8)**2-z**16-a**8*x**8*y**8
    residue = sp.rem(quartic_numerator-Q*(x**8-y**8+z**8), a**8-4, a)
    assert sp.expand(residue) == 0
    xi, eta = 2*(r+q*q), 4*q*(r+q*q)
    assert sp.rem(sp.expand(eta**2-xi**3+4*xi), r*r-1-q**4, r) == 0
    # Special normalized J cubic, followed by the literal shift and scaling.
    X, Y, X0, Y0, c, s = sp.symbols("X Y X0 Y0 c s")
    translated = sp.expand((X-sp.Rational(8, 3))**3
                           +8*(X-sp.Rational(8, 3))**2
                           +sp.Rational(128, 9)*(X-sp.Rational(8, 3)))
    assert translated == X**3-sp.Rational(64, 9)*X
    k = sp.Rational(8, 3)
    assert sp.expand(((k*X0)**3-sp.Rational(64, 9)*k*X0)/k**3) == X0**3-X0
    # Standard cubic -> quartic inverse, including the necessary sqrt(2).
    inverse_q, inverse_r = Y0/(sp.sqrt(2)*X0), X0-Y0**2/(2*X0**2)
    numerator = sp.fraction(sp.cancel(inverse_r**2-1-inverse_q**4))[0]
    assert sp.rem(numerator, Y0**2-X0**3+X0, Y0) == 0
    # Normalize original J by X=c*x,Y=c^(3/2)*y.
    normalized = sp.expand((c*x)*((c*x)**2+8*c*(c*x)+8*(c*c+s))/c**3)
    assert sp.expand(normalized-(x**3+8*x*x+8*(1+s/c**2)*x)) == 0
    assert sp.expand((sp.Rational(9, 7)*s)**2-(s*s-4)) == 32*s*s/49+4
    assert (32*s*s/49+4).subs(s*s, -sp.Rational(49, 8)) == 0
    wrong_branch_j = sp.cancel(64*(5-3*u)**3/((1-u)*(1+u)**2)).subs(u, -sp.Rational(7, 9))
    assert wrong_branch_j != 1728
    return {
        "literal_containment_and_adapters": True,
        "Fermat_curve_to_Ei_degree": 16,
        "Fermat_product_degree": 256,
        "resolved_surface_map_degree": 8,
        "native_varying_curve_degrees": [16, 16],
        "native_varying_total_ramification": [40, 40],
        "special_parameter_square": "-49/8",
        "special_branch": "c_s^2=9s/7; c_t^2=9t/7",
        "special_u": "7/9", "wrong_root_branch_j": int(wrong_branch_j),
    }


def cup_and_deck_audit():
    """Exact rational realization of the trace and deck normalization proof.

    G_N=I is a model normalization, not a claimed period-calibrated native
    surface lattice. L^dagger L=2048 I is the separately proved geometric
    input; every finite-group averaging, sign and tensor factor is checked.
    """
    M = sp.Matrix([[0, 1], [-1, 0]])
    I2, I4 = sp.eye(2), sp.eye(4)
    curve_pairing = 16*sp.kronecker_product(M, I2)
    total_pairing = -sp.kronecker_product(curve_pairing, curve_pairing, I2)
    Epairing = -sp.kronecker_product(M, M)
    W = sp.Matrix([[1, 0], [0, 1], [0, 1], [-1, 0]])
    L = 32*W
    assert L.T*Epairing*L == 2048*I2
    theta_square = sp.trace(L.T*Epairing*L)
    Ds = sp.kronecker_product(I2, M)
    Ks = sp.kronecker_product(Ds, I4, M)
    Kt = sp.kronecker_product(I4, Ds, M)
    I32 = sp.eye(32)
    Ps = sum((Ks**j for j in range(4)), sp.zeros(32))/4
    Pt = sum((Kt**j for j in range(4)), sp.zeros(32))/4
    P = Ps*Pt
    assert Ks*Kt == Kt*Ks and P*P == P and P.rank() == 8
    assert P.T*total_pairing == total_pairing*P
    g = sp.kronecker_product(I4, I4, M)

    def seed(left_channel, right_channel):
        result = sp.zeros(32, 1)
        for h1, h2, n in product(range(2), repeat=3):
            index = ((2*h1+left_channel)*4+(2*h2+right_channel))*2+n
            result[index] = L[2*h1+h2, n]
        return result

    vectors = {(i, j): P*seed(i, j) for i, j in product(range(2), repeat=2)}
    Z = vectors[0, 0]
    basis = sp.Matrix.hstack(Z, g*Z)
    gram = basis.T*total_pairing*basis
    assert gram == 262144*I2
    assert vectors[1, 0] == g*Z and vectors[0, 1] == g*Z
    assert vectors[1, 1] == -Z
    all_eight = sp.Matrix.hstack(*(v for p in vectors.values() for v in (p, g*p)))
    assert all_eight.rank() == 2
    native_gram = gram/64
    assert native_gram == 4096*I2
    return {
        "deck_matrix": M.tolist(), "K_projector_rank": P.rank(),
        "K_projector_idempotent_and_self_adjoint": True,
        "surface_correspondence_adjoint_square": 2048,
        "surface_correspondence_self_pairing": int(theta_square),
        "projected_native_curve_pairing_factor": 64,
        "source_cycle_gram": gram.tolist(), "native_cycle_gram": native_gram.tolist(),
        "native_transport_degree": 64, "native_cup_dual_multiplier": "1/4096",
        "normalized_native_cycles": "C/64 and g^*C/64 have Gram I_2",
        "eight_channel_translates_rank": all_eight.rank(),
        "channel_relations": ["Z_-+=g^*Z_++", "Z_+-=g^*Z_++", "Z_--=-Z_++"],
    }


def native_recipe(beta=(2, 2, 2, 2), *, left_channel="plus", right_channel="plus",
                  left_u=SPECIAL_U, right_u=SPECIAL_U,
                  map_kind="literal-u7over9-J-to-Ei", coefficient="Q",
                  receiver=RECEIVER, native_degree=64):
    if coefficient != "Q" or receiver != RECEIVER:
        raise ValueError("literal rational native receiver required")
    beta = strict_character(beta)
    if beta not in SURFACE_ORBIT:
        raise ValueError("this producer is scoped to the N2222 rational orbit")
    if left_channel not in ("plus", "minus") or right_channel not in ("plus", "minus"):
        raise ValueError("an actual varying plus/minus channel is required")
    for value in (left_u, right_u):
        if type(value) not in (int, Fraction) or value != SPECIAL_U:
            raise ValueError("exact u=7/9 branch invariant required on both curves")
    if map_kind != "literal-u7over9-J-to-Ei":
        raise ValueError("the named literal branch maps, not equal j, are required")
    if type(native_degree) is not int or native_degree != 64:
        raise ValueError("native degree is 64, not a curve or surface degree")
    return {
        "receiver": receiver, "coefficient": coefficient,
        "surface_orbit": SURFACE_ORBIT,
        "map_kind": map_kind, "channels": [left_channel, right_channel],
        "parameter_scope": "s^2=t^2=-49/8; c_s^2=9s/7; c_t^2=9t/7",
        "additional_roots": "square roots of c_s,c_t,8/3,2 and a^8=4 fixed",
        "status": "symbolic family recipe; no supplied complex parameter validation",
        "cycle": "C=(1/64) Gamma_Psi,* K_average (e_s x e_t x id_T)^* Theta_N",
        "surface_correspondence": "Theta_N=(p x p)_* Gamma_chi^* p_N, pi1-sandwiched",
        "curve_deck_exponents": [(-beta[0]) % 8, (-beta[1]) % 8],
        "receiver_rank": 8, "hodge_numbers_h40_through_h04": [1, 2, 2, 2, 1],
        "special_rational_Hodge_rank": 2, "actual_special_cycle_rank": 2,
        "new_uniform_rank": 0, "unchanged_uniform_algebraicity_rank": 10635,
        "unchanged_uniform_complement_rank": 4072,
        "guards": ["Q signed cycles over C", "nonzero first two surface residues",
                   "retain both varying deck channels", "labelled finite root cover",
                   "no integral saturation or labelled descent", "not divisor-product across E^2|T"],
        "automatic_promotions": 0,
    }


def evidence(root=None):
    root = Path(root) if root is not None else Path(__file__).resolve().parents[1]
    pins = [{"path": p, "sha256": sha256((root/p).read_bytes()).hexdigest()} for p in PIN_PATHS]
    artifacts = ("theory313-hodge.md", "apoly/theory313_hodge.py", "tests/test_theory313_hodge.py")
    return {
        "baseline": BASELINE, "automatic_promotions": 0,
        "authority": "receiver-local written proof plus exact companion; advisory for main review",
        "dependency_pins": pins,
        "artifact_pins": [{"path": p, "sha256": sha256((root/p).read_bytes()).hexdigest()} for p in artifacts],
        "surface": surface_audit(), "literal_maps": literal_map_audit(),
        "normalization": cup_and_deck_audit(), "recipe": native_recipe(),
        "nonclaims": ["no all-fibre increment", "no arbitrary nonTate correspondence",
                      "no equal-j map inference", "no absolute period calibration",
                      "no Chow-idempotence or integral cycle claim"],
        "external_sources_accessed": [],
    }


if __name__ == "__main__":
    print(json.dumps(evidence(), indent=2, default=lambda x: int(x) if isinstance(x, sp.Integer) else str(x)))
