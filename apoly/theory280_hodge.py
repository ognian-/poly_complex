"""Exact boundary algebra and finite characters, not a cycle-trace evaluator.

Geometry, properness, localization and mixed-Hodge functoriality are manual
arguments in theory280-hodge.md. No old campaign mathematical code is imported.
"""

from fractions import Fraction
from itertools import product
import json

import sympy as sp


def group():
    # A=0 throughout; entries are (B,D,Q,H) modulo 8.
    return [g for g in product(range(8), repeat=4)
            if (2 * (g[2] + g[3]) - g[0] - g[1]) % 8 == 0]


def component_stabilizer():
    return [g for g in group() if g[0] == g[1]]


def boundary_modes():
    stabilizer = component_stabilizer()
    return [(n, j, k) for n, j, k in product(range(1, 8), repeat=3)
            if all((n * b + j * q + k * h) % 8 == 0
                   for b, d, q, h in stabilizer)]


def twist(left, right):
    e, p, weight = left
    f, r, other_weight = right
    alpha = Fraction(e, 8) - 1 if e else Fraction(0)
    beta = Fraction(f, 8) - 1 if f else Fraction(0)
    shift = 0 if not e or not f else 2 if (e + f) % 8 == 0 else 1
    return ((e + f) % 8, p + r + int(alpha + beta <= -1),
            weight + other_weight + shift)


def boundary_hodge(mode):
    value = (4, 0, 0)  # a^2
    for exponent in mode:
        value = twist(value, (exponent, 0, 0))
    e, p, weight = value
    return {"mode_n_j_k": list(mode), "monodromy_exponent": e,
            "hodge_type": [p, weight - p], "weight": weight,
            "tau_q_eigenvalue": -1 if (2 * mode[1]) % 8 == 4 else 1}


def boundary_algebra():
    u, v, a, q = sp.symbols("u v a q")
    c, d = u**4 + v**4, u**4 - v**4
    h8, q8 = 1 + c**2, -4 * u**4 * v**4
    aval = sp.I * (v**8 - u**8)
    # The literal h-chart of Bl_(b,d,h) X contains the closed N embedding.
    assert sp.expand(aval**2 + h8 * d**2 - q8 - h8 + 1) == 0
    u8, v8 = (a + sp.I)**2 / 4, (a - sp.I)**2 / 4
    assert sp.expand(sp.I * (v8 - u8) - a) == 0
    assert sp.expand(16 * u8 * v8 - (a**2 + 1)**2) == 0
    assert sp.expand(u8 + v8 - (a**2 + 1) / 2 + 1) == 0
    assert sp.expand(u8.subs(a, sp.I) + 1) == 0
    assert v8.subs(a, sp.I) == 0
    assert u8.subs(a, -sp.I) == 0
    assert sp.expand(v8.subs(a, -sp.I) + 1) == 0
    # Each of the two displayed local presentations is etale on its chart.
    t = sp.symbols("t")
    assert sp.gcd(t**8 + 1, 8 * t**7) == 1
    assert sp.expand(sp.discriminant(t**8 - (a + sp.I)**2 / 4, t)
                     + 1024 * (a + sp.I)**14) == 0
    assert sp.expand(sp.discriminant(t**8 - (a - sp.I)**2 / 4, t)
                     + 1024 * (a - sp.I)**14) == 0
    return True


def cut_character_controls():
    big, small = group(), component_stabilizer()
    witnesses = {
        "ambient_h_zero": (0, 0, 1, 7),
        "ambient_d_zero": (0, 2, 1, 0),
        "component_d_zero": (1, 1, 1, 0),
        "component_h_zero": (0, 0, 1, 7),
    }
    assert all(g in big for g in witnesses.values())
    assert witnesses["component_d_zero"] in small
    assert witnesses["component_h_zero"] in small
    # On the named strata these maps are q -> zeta_8 q and fix the
    # remaining active coordinates. Every reduced diagonal q mode is nontrivial.
    assert all(j % 8 for j in range(1, 8))
    # tau_q^2 belongs to both averaging groups: the displayed operators
    # are idempotent even though tau_q has ambient order four.
    assert (0, 0, 4, 0) in big and (0, 0, 4, 0) in small
    return witnesses


def run():
    big, small = group(), component_stabilizer()
    assert len(big) == 512 and len(small) == 128
    assert sorted({(b - d) % 8 for b, d, q, h in big}) == [0, 2, 4, 6]
    modes = boundary_modes()
    assert modes == [(2, 6, 6), (4, 4, 4), (6, 2, 2)]
    rows = [boundary_hodge(m) for m in modes]
    selected = [r for r in rows if r["tau_q_eigenvalue"] == -1]
    assert [r["hodge_type"] for r in selected] == [[1, 2], [2, 1]]
    assert all(r["weight"] == 3 for r in selected)
    assert boundary_algebra()
    controls = cut_character_controls()
    assert Fraction(1, 4) * 4 == 1
    assert Fraction(-1, 8) * (4 - (-4)) == -1
    return {
        "schema": "Theory280HodgeExactCompanion-v1",
        "G_order": len(big), "component_stabilizer_order": len(small),
        "component_orbit_size": len(big) // len(small),
        "diagonal_component_character_count": 7**3,
        "G_component_invariant_modes": rows,
        "E_A_boundary_modes": selected,
        "boundary_Hc3_rank": len(selected), "boundary_Hc4_rank": 0,
        "boundary_Hc3_weights": [3, 3],
        "localization_middle_rank": 4, "localization_quotient_rank": 2,
        "rank_and_weight_scope": "character consequences of manual TS, duality and localization arguments",
        "cut_q_character_witnesses": {k: list(v) for k, v in controls.items()},
        "normalization_blowup_chart_identity": True,
        "both_full_boundary_chart_identities": True,
        "q_zero_boundary_fibres": ["a=i: u^8=-1,v=0", "a=-i: u=0,v^8=-1"],
        "full_boundary_cover_degree": 8,
        "product_trace_to_normalization_coefficient": "1/4",
        "signed_cycle_trace_coefficient": "-1/4",
        "trace_value_evaluated": False, "Chow_decision": False,
        "properness_or_MHS_functors_executed": False,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
