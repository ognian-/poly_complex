"""Literal correspondences and finite support for Theory311's Hodge lane.

The numerical checks are companions to the written proof, not geometric
promotion engines.  In particular no type-only test is a producer predicate.
"""

from hashlib import sha256
from itertools import product
from pathlib import Path

import sympy as sp

from theory310_hodge import (CURVE_CHARS, CHANNELS, orbit, is_tate,
                            selected_surface_characters, valid_channels)


BASELINE = "c07f455c2de5c5134b34cfaa85930a87b0232fbb"
RECEIVER = "native-smooth-octic-diagonal-Fermat-constant-sector"
PIN_PATHS = ("AGENTS.md", "SETUP.md", "theory310-hodge.md",
             "theory310-successor-hodge-note.md", "theory310-successor-seed.md",
             "theory295-correspondence.md", "theory296-relative.md",
             "theory297-geometry.md", "theory298-geometry.md",
             "theory299-hodge.md", "theory310-closure.json",
             "atlas-deltas/theory310/atlas/manifest.json",
             "atlas-deltas/theory310/grammar-manifest.json")


def new_surface_characters():
    """Support of the literal diagonal/coordinate-four quotient maps."""
    out = set()
    for a in (1, 3, 5, 7):
        b = (-2*a-4) % 8
        for swap_ab, swap_cd in product((False, True), repeat=2):
            row = [a, b, a, 4]
            if swap_ab:
                row[0], row[1] = row[1], row[0]
            if swap_cd:
                row[2], row[3] = row[3], row[2]
            out.add(tuple(row))
    return tuple(sorted(out))


def quotient_choice(beta):
    if tuple(beta) not in new_surface_characters():
        raise ValueError("no reviewed diagonal/coordinate-four graph producer")
    odd_slot = 0 if beta[0] % 2 else 1
    odd = beta[odd_slot]
    return {"odd_curve_slot": odd_slot, "even_curve_slot": 1-odd_slot,
            "swap_A_B": bool(odd_slot), "swap_C_D": beta[3] != 4,
            "odd_surface_exponent": odd,
            "first_Q_character": [odd, odd, (-2*odd) % 8],
            "second_Q_character": [4, beta[1-odd_slot],
                                   (-4-beta[1-odd_slot]) % 8]}


def literal_map_audit():
    x, y, z, u, v, w, X, Y, s, c = sp.symbols("x y z u v w X Y s c")
    F = x**8-y**8-z**8
    assert sp.expand((x**8+y**8)**2-z**16-4*x**8*y**8
                     -F*(x**8-y**8+z**8)) == 0
    assert sp.cancel((u**4/v**4)**2-1-(w/v)**8
                     -(u**8-v**8-w**8)/v**8) == 0
    H = Y**2-1-X**8
    assert sp.cancel((Y/X**4)**2-1-(1/X)**8-H/X**8) == 0
    zeta = sp.symbols("zeta")
    Jstar = sp.Matrix([[0, 0, -1], [0, -1, 0], [-1, 0, 0]])
    dstar = sp.diag(zeta**3, zeta**2, zeta)
    rstar = sp.diag(zeta, zeta**2, zeta**3)
    assert dstar*Jstar == Jstar*rstar
    assert all(sp.cancel(sp.diff(1/X, X)*X**4/X**(j-1)+X**(3-j)) == 0
               for j in (1, 2, 3))

    # pi+ and pi- genuinely map to the two elliptic quartics.
    for sign in (1, -1):
        q = X+sign/X
        Z = Y/X**2
        assert sp.cancel((Z**2-(q**4-4*sign*q**2+2))-H/X**4) == 0
        assert sp.cancel(sp.diff(q, X)*X**2-(X**2-sign)) == 0
    differential_matrix = sp.Matrix([[-1, 0, 1], [1, 0, 1], [0, 2, 0]])
    assert abs(differential_matrix.det()) == 4
    q, Z = sp.symbols("q Z")
    xi, eta = 2*(Z+q**2)-4, 2*q*(2*(Z+q**2)-4)
    remainder = sp.rem(eta**2-xi*(xi**2+8*xi+8),
                       Z**2-q**4+4*q**2-2, Z)
    assert sp.expand(remainder) == 0

    # Native variable diagonal quotient, retaining the exact denominator.
    W = x**4/y**4-y**4/x**4
    vv = z**2/(x*y)
    variable_numerator = sp.together(W**2-(vv**8-2*s*vv**4+s**2-4))
    native_F = x**8+y**8+s*x**4*y**4-z**8
    assert sp.expand(variable_numerator*x**8*y**8
                     -native_F*(x**8+y**8-s*x**4*y**4+z**8)) == 0
    # Quotient quartics reduce modulo c^4=s^2-4.
    vv, WW = sp.symbols("v W")
    poly = vv**8-2*s*vv**4+s**2-4
    qplus, qminus = vv+c/vv, sp.I*(vv-c/vv)
    for qmap in (qplus, qminus):
        residue = sp.together(poly/vv**4-(qmap**4-4*c*qmap**2+2*c**2-2*s))
        assert sp.rem(sp.expand(residue*vv**4), c**4-s**2+4, c) == 0
    # Deck pullback on the actual two elliptic differential images.
    alpha_plus, alpha_minus = vv**2-c, sp.I*(vv**2+c)
    assert sp.expand(sp.I*alpha_plus.subs(vv, sp.I*vv)+alpha_minus) == 0
    assert sp.expand(sp.I*alpha_minus.subs(vv, sp.I*vv)-alpha_plus) == 0
    uu = sp.symbols("u")
    j = 64*(5-3*uu)**3/((1-uu)*(1+uu)**2)
    assert sp.factor(j-1728) == -128*(9*uu-7)**2/((uu-1)*(uu+1)**2)
    special_cubic = X**3+8*X**2+sp.Rational(128, 9)*X
    assert sp.expand(special_cubic.subs(X, X-sp.Rational(8, 3))) == X**3-sp.Rational(64, 9)*X
    return {
        "all_literal_polynomial_checks_pass": True,
        "q_diag": {"X": "2^(1/4)*x*y/z^2", "Y": "(x^8+y^8)/z^8", "degree": 8,
                   "target": "Hplus:Y^2=1+X^8", "A_deck": "r:(X,Y)->(zeta8*X,Y)"},
        "q_u": {"X": "w/v", "Y": "u^4/v^4", "degree": 4,
                "target": "Hplus:Y^2=1+X^8", "B_deck": "d:(X,Y)->(zeta8^-1*X,-Y)"},
        "native_to_Hplus": "k:(U,V)->(U/zeta16,V)",
        "odd_adapter": "Jplus:(X,Y)->(1/X,Y/X^4); Jplus*d=r*Jplus",
        "even_adapter": "identity on Hplus; rho:(X,Y)->(X^2,Y) for elliptic channels",
        "elliptic_refinement_determinant_absolute": 4,
        "j8000_cubic": "eta^2=xi*(xi^2+8*xi+8)",
        "surface_graph_degree": 8, "curve_product_quotient_degree": 32,
        "native_graph_degree": 64,
        "separate_pi_plus_is_deck_stable": False,
        "omitted_J_hostile_K_exponents": [(4+2*a) % 8 for a in (1, 3, 5, 7)],
    }


def native_receiver_audit():
    selected = new_surface_characters()
    old = set(selected_surface_characters())
    assert len(selected) == 16 and not (set(selected) & old)
    assert all(not is_tate(b) and b[0] and b[1] for b in selected)
    orbits = sorted({orbit(b) for b in selected})
    assert len(orbits) == 4 and all(len(O) == 4 for O in orbits)
    rows = []
    for beta in selected:
        choice = quotient_choice(beta)
        assert sum(choice["first_Q_character"]) % 8 == 0
        assert sum(choice["second_Q_character"]) % 8 == 0
        for left, right in product(CURVE_CHARS, repeat=2):
            if (left[2]+beta[0]) % 8 or (right[2]+beta[1]) % 8:
                continue
            alpha = (left[0], left[1], beta[2], right[0], right[1], beta[3])
            assert sum(alpha) == 24
            rows.append({"surface": list(beta), "left": list(left), "right": list(right),
                         "native": list(alpha)})
    addresses = {tuple(r["native"]) for r in rows}
    assert len(addresses) == len(rows) == 128
    assert all(tuple(u*a % 8 for a in alpha) in addresses for u in (1, 3, 5, 7)
               for alpha in addresses)
    pairs = {(c[0], c[1]) for c in CURVE_CHARS}
    independent = set()
    for a in product(range(1, 8), repeat=5):
        tail = -sum(a) % 8
        if not tail:
            continue
        b = ((a[0]+a[1]) % 8, (a[3]+a[4]) % 8, a[2], tail)
        if b in selected and a[:2] in pairs and a[3:5] in pairs:
            independent.add(a+(tail,))
    assert addresses == independent
    blocks = []
    for O in orbits:
        beta = O[0]
        coordinate = next(i for i in range(4) if len({b[i] for b in O}) == 4)
        for left, right in product(valid_channels(beta[0]), valid_channels(beta[1])):
            blocks.append({"orbit": [list(b) for b in O], "left": left, "right": right,
                           "graph_coordinate": coordinate, "graph_powers": [0, 1, 2, 3],
                           "basis_size": 4, **quotient_choice(beta)})
    assert len(blocks) == 32 and sum(b["basis_size"] for b in blocks) == 128
    return {"new_surface_characters": [list(b) for b in selected],
            "new_rational_surface_orbits": [[list(b) for b in O] for O in orbits],
            "surface_character_count": 16, "actual_generator_count": 128,
            "cycle_blocks": blocks, "characters": rows,
            "independent_native_enumeration_agrees": True,
            "new_constant_receiver_rank": 128, "inherited_constant_receiver_rank": 336,
            "inherited_old32_contained_in_336": True, "combined_constant_receiver_rank": 464,
            "inherited_algebraicity_projector_rank": 10507,
            "combined_algebraicity_projector_rank": 10635,
            "remaining_projector_rank": 4072, "remaining_rank_is_Hodge_dimension": False,
            "new_sector_disjoint_from_old336_Tate_and_zero_pair": True}


def compile_cycle_recipe(beta, left, right, *, receiver=RECEIVER, coefficient="Q"):
    if receiver != RECEIVER or coefficient != "Q":
        raise ValueError("the exact named complex receiver and Q coefficients are required")
    if (type(beta) not in (list, tuple) or len(beta) != 4
            or any(type(a) is not int or not 1 <= a <= 7 for a in beta)
            or sum(beta) % 8):
        raise ValueError("four nonzero literal residues mod8 with zero sum required")
    choice = quotient_choice(beta)
    if left not in valid_channels(beta[0]) or right not in valid_channels(beta[1]):
        raise ValueError("the selected native channel lacks the deck eigenspace")
    O = orbit(beta)
    coordinate = next(i for i in range(4) if len({b[i] for b in O}) == 4)
    return {"schema": "Theory311DiagonalFermatCycleRecipe-v1", "receiver": receiver,
            "coefficient": "Q", "surface_orbit": [list(b) for b in O],
            "left_channel": left, "right_channel": right, "quotient_choice": choice,
            "surface_source": "Theta=(q_diag x q_u)_* Gamma_chi^* p_orbit, after specified coordinate swaps",
            "native_curve_adapters": "odd slot: Jplus*k*h_i; even slot: k*h_i or k_E*f_pm",
            "elliptic_pushforward": {"left_rho": left.startswith("f"), "right_rho": right.startswith("f")},
            "source_cycle": "K_average of native-curve pullback of Theta (transpose factors after A/B swap)",
            "basis_graph_coordinate": coordinate, "basis_graph_powers": [0, 1, 2, 3],
            "native_transport": "(1/64) Gamma_Psi,* of each rational source cycle",
            "guards": ["s^2 != 4 and t^2 != 4", "specified finite etale roots",
                       "smooth projective curves over C; rational signed cycle coefficients",
                       "degree8 resolved surface graph; degree32 quotient; degree64 native graph",
                       "no individual elliptic summand is silently assumed deck-stable"],
            "automatic_promotions": 0, "is_expanded_native_cycle_equation": False}


def varying_factor_audit():
    # These diagonal characters are not in the fixed rank16 source.
    diagonal = {(j, j, -2*j % 8) for j in (1, 3, 5, 7)}
    assert not (diagonal & set(CURVE_CHARS))
    M = sp.Matrix([[0, 1], [-1, 0]])
    assert M*M == -sp.eye(2)
    return {"curve_quotient": "v=z^2/(xy), W=x^4/y^4-y^4/x^4; degree8",
            "hyperelliptic_family": "H_s:W^2=v^8-2s*v^4+s^2-4",
            "rank4_projector": "diagonal-mu8 average times (1-delta_s^2)/2 on H1",
            "rank4_elliptic_isogeny": "V_s ~= H1(J_s) tensor Q^2",
            "deck_multiplicity_matrix": [[0, 1], [-1, 0]],
            "orthogonal_to_fixed_rank16": True,
            "rank4_native_block": "K_average(V_s x one fixed E_i channel on C_t x T_NT)",
            "Hodge_identification": "H1(J_s) tensor H1(E_i)(-1)",
            "hodge_profile_31_22_13": [1, 2, 1],
            "rational_Hodge_rank_outside_isogeny_loci": 0,
            "rational_Hodge_rank_on_Js_isogenous_Ei": 2,
            "generic_means": "outside a countable union of proper algebraic loci, not one Zariski open",
            "origin_s0": "rank0: j8000 CM Q(sqrt(-2)) is not isogenous to j1728 CM Q(i)",
            "explicit_special_locus": "u=s/c^2=7/9, c^4=s^2-4; equivalently s^2=-49/8 with correct root branch",
            "special_normalized_cubic": "y^2=x^3+8x^2+(128/9)x; x=X-8/3 gives y^2=X^3-(64/9)X",
            "special_cycle_producer": "actual isomorphism J_s~E_i, its graph and i-transform, inherited T_NT correspondence, K average, degree64 pushforward",
            "special_directions_included_in_uniform10635": False,
            "no_all_fibre_Hodge_promotion": True}


def receipt():
    root = Path(__file__).resolve().parents[1]
    return {"schema": "Theory311Hodge-v1", "baseline": BASELINE,
            "authority": "advisory receiver-local proof plus exact companions; main adjudication required",
            "automatic_promotions": 0,
            "pins": [{"path": name, "sha256": sha256((root/name).read_bytes()).hexdigest()}
                     for name in PIN_PATHS],
            "literal_maps": literal_map_audit(), "constant_receiver": native_receiver_audit(),
            "varying_receiver": varying_factor_audit(),
            "corpus_consumed_by_this_lane": False, "new_source_theorems_imported": [],
            "nonclaims": ["general Hodge", "integral cycle generation", "NS saturation",
                          "Chow-idempotence", "absolute periods or arbitrary input cycle equations",
                          "remaining4072 are rational Hodge dimensions", "individual generator descent",
                          "generic means Zariski-open", "uniform algebraicity of the varying rank4 block"]}


if __name__ == "__main__":
    import json
    print(json.dumps(receipt(), indent=2, sort_keys=True))
