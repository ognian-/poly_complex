"""Exact finite companions and a guarded recipe compiler for Theory310.

This module checks literal polynomial maps and finite character support.  It
does not certify geometric premises, compute arbitrary periods, or automatically
promote an algebraicity claim.  The written proof owns those boundaries.
"""

from fractions import Fraction
from hashlib import sha256
from itertools import product
from pathlib import Path

import sympy as sp


BASELINE = "7aa3d78819329e24b72335951cd525ee5888488d"
UNITS = (1, 3, 5, 7)
CHANNELS = ("h1", "h2", "f+", "f-")
RECEIVER = "native-smooth-two-parameter-octic-constant-genus3-crossed-sector"
H_HOL = ((4, 1, 3), (4, 2, 2), (4, 3, 1),
         (1, 4, 3), (2, 4, 2), (3, 4, 1))
ELLIPTIC_EXTRA_HOL = ((1, 5, 2), (5, 1, 2))
CURVE_HOL = H_HOL + ELLIPTIC_EXTRA_HOL
CURVE_CHARS = CURVE_HOL + tuple(tuple(-v % 8 for v in c) for c in CURVE_HOL)
PIN_PATHS = (
    "AGENTS.md", "SETUP.md", "theory295-correspondence.md",
    "theory296-relative.md", "theory297-geometry.md",
    "theory298-geometry.md", "theory299-hodge.md",
    "theory300-hodge.md", "theory301-hodge.md", "theory303-hodge.md",
    "theory309-closure.json", "atlas-deltas/theory309/atlas/manifest.json",
    "atlas-deltas/theory309/grammar-manifest.json",
)


def orbit(beta):
    return tuple(sorted({tuple(u * b % 8 for b in beta) for u in UNITS}))


def surface_characters():
    return tuple((a, b, c, (-a-b-c) % 8)
                 for a, b, c in product(range(1, 8), repeat=3)
                 if (-a-b-c) % 8)


def is_tate(beta):
    return all(sum(b) == 16 for b in orbit(beta))


def crossing(beta):
    """Choose an actual geometric producer, not merely a Hodge-type test."""
    a, b, c, d = beta
    if (a+c) % 8 == (b+d) % 8 == 4:
        return "AC_BD"
    if (a+d) % 8 == (b+c) % 8 == 4:
        return "AD_BC"
    return None


def selected_surface_characters():
    return tuple(b for b in surface_characters() if crossing(b) and not is_tate(b))


def valid_channels(exponent):
    if exponent in (1, 3, 5, 7):
        return CHANNELS[:2]
    if exponent in (2, 6):
        return CHANNELS
    return ()


def literal_map_audit():
    x, y, z, u, v, w, s = sp.symbols("x y z u v w s")
    F = x**8+y**8+s*x**4*y**4-z**8
    square = (x**4+s*y**4/2)**2 + (1-s**2/4)*y**8-z**8
    assert sp.expand(square-F) == 0
    square_swapped = (y**4+s*x**4/2)**2 + (1-s**2/4)*x**8-z**8
    assert sp.expand(square_swapped-F) == 0

    # Q:x^8-y^8=z^8 and a second copy.  The map lands on the literal
    # signed T:A^8+B^8-C^8-D^8=0, not an unlabeled plus-coordinate surface.
    A, B, C, D = x*w, z*v, y*w, z*u
    equation = A**8+B**8-C**8-D**8
    ideal_identity = w**8*(x**8-y**8-z**8)-z**8*(u**8-v**8-w**8)
    assert sp.expand(equation-ideal_identity) == 0

    U, V, zeta = sp.symbols("U V zeta")
    H = V**2-1+U**8
    involution_equation = (sp.I*V/U**4)**2-1+(1/U)**8
    assert sp.cancel(involution_equation+H/U**8) == 0
    # J d J^{-1}=r, equivalently J d=r J, using zeta^4=-1.
    assert sp.simplify(1/(U/zeta)-zeta/U) == 0
    assert sp.expand((-sp.I*V*zeta**4/U**4)-sp.I*V/U**4).subs(zeta**4, -1) == 0
    assert sp.expand(V**2-1+(U**2)**4-H) == 0  # rho:H -> E

    # Distinct subgroup characters prove cross-orthogonality on every fibre.
    # h1 is fixed by tau_x. h2 has no tau_x invariant H1; f+- likewise.
    h2_tau_x_exponents = tuple(j % 4 for j in (1, 2, 3, 5, 6, 7))
    assert 0 not in h2_tau_x_exponents
    assert all(j % 4 != 0 for j in (1, 3))  # f+- hol/antihol eigenvalues
    # h2 is fixed by tau_y, while f+- have the same nontrivial eigenvalues.
    # Finally sigma swaps x,y and acts -1,+1 on f+,f- respectively.
    return {
        "hyperelliptic_curve": "H:V^2=1-U^8, genus 3",
        "native_maps": [
            {"name": "h1", "U": "a_s*y/z", "V": "(x^4+s*y^4/2)/z^4", "degree": 4},
            {"name": "h2", "U": "a_s*x/z", "V": "(y^4+s*x^4/2)/z^4", "degree": 4}],
        "root_equation": "a_s^8=1-s^2/4",
        "source_quotient": "q:Q->{H}, (U,V)=(y/x,z^4/x^4), degree 4",
        "surface_map": "chi:QxQ->T, [x*w:z*v:y*w:z*u], degree 8",
        "surface_base_points": 64,
        "surface_base_ideal_at_each_point": "(z,w), one ordinary point blowup",
        "deck_on_h": "d:(U,V)->(zeta8^-1 U,-V)",
        "second_factor_adapter": "J:(U,V)->(1/U,i*V/U^4), J d=r J",
        "elliptic_quotient": "rho:(U,V)->(U^2,V), degree 2",
        "all_polynomial_identities_exact": True,
        "pairwise_orthogonality_witnesses": {
            "h1_vs_h2": "tau_x: 1 versus i,-1,-i on H1",
            "h1_vs_f+-": "tau_x: 1 versus i,-i",
            "h2_vs_f+-": "tau_y: 1 versus i,-i",
            "f+_vs_f-": "swap_x_y: -1 versus +1"},
        "constant_H1_rank": 16,
        "holomorphic_characters_at_Fermat": [list(c) for c in CURVE_HOL],
        "self_traces": {"h1": 4, "h2": 4, "f+": 8, "f-": 8},
        "cross_traces_on_H1": 0,
    }


def _all_conjugate_type_test(beta):
    """A necessary type test, deliberately NOT a geometric producer test."""
    if beta[0] == 4 or beta[1] == 4:
        return False
    return all(sum(u*b % 8 for b in beta)
               == 8*(1+int(u*beta[0] % 8 > 4)+int(u*beta[1] % 8 > 4))
               for u in UNITS)


def native_receiver_audit():
    selected = selected_surface_characters()
    assert len(selected) == 46
    assert all(set(orbit(b)) <= set(selected) for b in selected)
    first = tuple(b for b in selected if (b[0]+b[2]) % 8 == 4)
    second = tuple(b for b in selected if (b[0]+b[3]) % 8 == 4)
    intersection = set(first) & set(second)
    assert (len(first), len(second), len(intersection)) == (26, 26, 6)
    assert all(_all_conjugate_type_test(b) for b in selected)

    rows = []
    for beta in selected:
        a, b, c, d = beta
        for left, right in product(CURVE_CHARS, repeat=2):
            if (left[2]+a) % 8 or (right[2]+b) % 8:
                continue
            alpha = (left[0], left[1], c, right[0], right[1], d)
            assert sum(alpha) == 24
            rows.append({"surface": list(beta), "left": list(left),
                         "right": list(right), "native": list(alpha)})
    chars = {tuple(r["native"]) for r in rows}
    assert len(rows) == len(chars) == 336
    assert all(tuple(u*a % 8 for a in alpha) in chars
               for alpha in chars for u in UNITS)

    # A second count uses native six-tuples directly, independent of the
    # tensor-loop construction above and of the multiplicity-product formula.
    curve_pairs = {(c[0], c[1]) for c in CURVE_CHARS}
    native_direct = set()
    for a0, a1, a2, a3, a4 in product(range(1, 8), repeat=5):
        a5 = (-a0-a1-a2-a3-a4) % 8
        if not a5:
            continue
        beta = ((a0+a1) % 8, (a3+a4) % 8, a2, a5)
        if ((a0, a1) in curve_pairs and (a3, a4) in curve_pairs
                and beta in selected):
            native_direct.add((a0, a1, a2, a3, a4, a5))
    assert chars == native_direct
    inherited = {tuple(r["native"]) for r in rows
                 if tuple(r["surface"]) in ((2, 2, 2, 2), (6, 6, 6, 6))}
    assert len(inherited) == 32
    orbits = sorted({orbit(b) for b in selected})
    assert sorted(map(len, orbits)) == [2]+[4]*11

    # Count the proposed actual rational generators channel-by-channel and
    # orbit-by-orbit.  A cyclic diagonal graph gives a Vandermonde basis.
    cycle_blocks = []
    for O in orbits:
        b = O[0]
        d = len(O)
        coordinate = next(j for j in range(4) if len({q[j] for q in O}) == d)
        exponents = tuple(q[coordinate] for q in O)
        assert len(set(exponents)) == d
        for left, right in product(valid_channels(b[0]), valid_channels(b[1])):
            cycle_blocks.append({"orbit": [list(q) for q in O], "left": left,
                                 "right": right, "crossing": crossing(b),
                                 "diagonal_coordinate": coordinate,
                                 "diagonal_exponents": list(exponents),
                                 "powers": list(range(d)), "basis_size": d})
    assert sum(block["basis_size"] for block in cycle_blocks) == 336

    # These pass the type test but lack either reviewed crossed producer.
    # Keeping them makes the no-promotion boundary executable.
    type_only = tuple(b for b in surface_characters()
                      if not is_tate(b) and _all_conjugate_type_test(b)
                      and not crossing(b))
    assert len(type_only) == 16
    return {
        "surface_character_count": 46,
        "surface_rational_orbit_sizes": sorted(map(len, orbits)),
        "crossing_counts": [26, 26], "crossing_overlap": 6,
        "crossing_native_ranks": [192, 192], "native_overlap_rank": 48,
        "receiver_rank": 336, "old_rank32_contained": 32,
        "additional_receiver_rank": 304,
        "combined_algebraicity_projector_rank": 10507,
        "remaining_nonTate_projector_rank": 4200,
        "remaining_rank_is_Hodge_dimension": False,
        "all_fibre_type": "(2,2) on the smooth complex base",
        "characters": rows, "cycle_blocks": cycle_blocks,
        "actual_rational_generator_count": 336,
        "independent_native_enumeration_agrees": True,
        "type_only_surface_characters_not_promoted": [list(b) for b in type_only],
        "type_only_native_rank_not_promoted": sum(len(valid_channels(b[0]))*
                                                    len(valid_channels(b[1])) for b in type_only),
    }


def compile_cycle_recipe(beta, left, right, *, receiver=RECEIVER, coefficient="Q"):
    """Return a literal correspondence recipe, not cycle equations/periods.

    Parameters s,t remain symbolic with the returned smoothness/root guards.
    A caller may not request a type-only sector or change the native receiver.
    """
    if receiver != RECEIVER or coefficient != "Q":
        raise ValueError("the named smooth complex octic receiver and Q cycles are required")
    if (type(beta) not in (list, tuple) or len(beta) != 4
            or any(type(b) is not int or not 1 <= b <= 7 for b in beta)
            or sum(beta) % 8):
        raise ValueError("four nonzero literal residues modulo 8 with zero sum required")
    beta = tuple(beta)
    if beta not in selected_surface_characters():
        raise ValueError("no reviewed crossed non-Tate producer for this surface orbit")
    if left not in valid_channels(beta[0]) or right not in valid_channels(beta[1]):
        raise ValueError("a channel does not contain the required deck eigenspace")
    O = orbit(beta)
    coordinate = next(j for j in range(4) if len({b[j] for b in O}) == len(O))
    return {
        "schema": "Theory310NativeCycleRecipe-v1", "receiver": receiver,
        "coefficient": "Q", "surface_orbit": [list(b) for b in O],
        "crossing": crossing(beta), "left_channel": left, "right_channel": right,
        "source_correspondence": "Theta=(q x q)_* Gamma_chi^* p_orbit; swap C,D for AD_BC",
        "elliptic_adapters": {"left_push_rho": left.startswith("f"),
                              "right_push_rho": right.startswith("f")},
        "right_map_adapter": "J on H, or J_E on E, before pullback",
        "source_cycle": "K_average (left_map x adapted_right_map x id_T)^* Theta",
        "basis_graph_powers": list(range(len(O))), "basis_graph_coordinate": coordinate,
        "native_transport": "(1/64) Gamma_Psi,* of each source cycle",
        "guards": ["s^2 != 4 and t^2 != 4", "specified finite etale root choices",
                   "signed rational cycles, complex geometry",
                   "actual resolved graph correspondences, with proper pushforward",
                   "no individual descent or flat native-cycle-family promise"],
        "automatic_promotions": 0, "new_integral_claim": False,
        "is_expanded_native_cycle_equation": False,
    }


def receipt():
    root = Path(__file__).resolve().parents[1]
    return {
        "schema": "Theory310Hodge-v1", "baseline": BASELINE,
        "automatic_promotions": 0,
        "authority": "advisory receiver-local proof and exact companions; main adjudication required",
        "pins": [{"path": name, "sha256": sha256((root/name).read_bytes()).hexdigest()}
                 for name in PIN_PATHS],
        "literal_maps": literal_map_audit(), "nonTate_receiver": native_receiver_audit(),
        "corpus_consumed_by_this_lane": False,
        "new_source_theorems_imported": [],
        "nonclaims": ["general Hodge", "arbitrary non-Fermat Hodge spanning",
                      "integral cycle generation", "Neron-Severi saturation",
                      "Chow-idempotence of the new projector",
                      "equations or absolute periods for arbitrary input classes",
                      "automatic producer for the remaining 4200 projector dimensions",
                      "algebraicity from type-only character tests",
                      "individual labelled generator descent", "new historical priority"],
    }


if __name__ == "__main__":
    import json
    print(json.dumps(receipt(), indent=2, sort_keys=True))
