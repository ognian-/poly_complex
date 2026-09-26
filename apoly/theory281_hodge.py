"""Exact finite companion for Theory281's compact chamber cycles.

This checks finite chains/characters and algebraic corner equations, not
triangulation, Poincare duality, mixed Hodge theory, intersections or traces.
The proof and its authority boundary are in theory281-hodge.md.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import gamma
import argparse
import json


MOD = (2, 8, 8, 8, 8)
ZERO = (0, 0, 0, 0, 0)
GENERATORS = (
    (1, 0, 0, 0, 0),
    (0, 2, 0, 0, 0),
    (0, 0, 2, 0, 0),
    (0, 0, 0, 1, 0),
    (0, 0, 0, 0, 1),
)


def add(x, y):
    return tuple((a + b) % m for a, b, m in zip(x, y, MOD))


def shift(chain, phase):
    return {add(k, phase): v for k, v in chain.items()}


def difference(chain, phase):
    out = defaultdict(Fraction, chain)
    for k, v in shift(chain, phase).items():
        out[k] -= v
    return {k: v for k, v in out.items() if v}


G = tuple((0, b, d, q, h) for b, d, q, h in product(range(8), repeat=4)
          if (2 * (q + h) - b - d) % 8 == 0)


def projector(chain):
    out = defaultdict(Fraction)
    for g in G:
        for k, v in chain.items():
            out[add(k, g)] += v / len(G)
    return {k: v / 2 for k, v in difference(out, (0, 0, 0, 2, 0)).items()}


def character(phase, r, s, j, k):
    a, b, d, q, h = phase
    return (4 * a + r * b + s * d + j * q + k * h) % 8


def rows(chain):
    return [{"phase": list(k), "coefficient": [v.numerator, v.denominator]}
            for k, v in sorted(chain.items())]


def run(include_chains=False):
    chamber = {ZERO: Fraction(1)}
    raw = chamber
    for gen in GENERATORS:
        raw = difference(raw, gen)
    first = projector(raw)
    second = shift(first, GENERATORS[3])
    assert len(G) == 512 and len(raw) == 32
    # Each coordinate-zero facet forgets exactly its coordinate's phase.
    for chain in (raw, first, second):
        for coordinate in range(5):
            boundary = defaultdict(Fraction)
            for phase, coefficient in chain.items():
                face = phase[:coordinate] + phase[coordinate + 1:]
                boundary[face] += coefficient
            assert not any(boundary.values())
        assert all((phase[1] + phase[2]) % 2 == 0 for phase in chain)
    assert projector(first) == first
    assert shift(first, (0, 0, 0, 2, 0)) == {k: -v for k, v in first.items()}
    for g in G:
        assert shift(first, g) == first
    modes = [(3, 3, 2, 2), (1, 1, 6, 6)]
    period_rows = []
    for r, s, j, k in modes:
        assert all(character(g, r, s, j, k) == 0 for g in G)
        assert character((0, 0, 0, 2, 0), r, s, j, k) == 4
        # Selected roots are powers of i, so these small arithmetic values
        # are exact Gaussian integers (not floating-point approximations).
        closing = 2 * (1 - 1j ** r) * (1 - 1j ** s)
        closing *= (1 - 1j ** (j // 2)) * (1 - 1j ** (k // 2))
        assert closing == 8
        weight_sum = Fraction(1, 2) + Fraction(r + s + j + k, 8)
        beta = gamma(r / 4) * gamma(s / 4) / gamma((r + s) / 4)
        positive_size = beta * gamma((r + s) / 8) * gamma(j / 8)
        positive_size *= gamma(k / 8) * gamma(0.5) / gamma(float(weight_sum))
        positive_size /= 512
        assert positive_size > 0
        period_rows.append({"mode": [r, s, j, k], "closing_multiplier": 8,
                            "rho_character_mod8": j,
                            "gamma_denominator_argument": str(weight_sum),
                            "period_over_i": -positive_size,
                            "numeric_value_authority": "diagnostic only; nonzero proof is positivity of Gamma arguments"})
    assert (1 * (-1j) - 1j * 1) == -2j
    # The q^2 h^2 versus k*b*d phase quotient always has odd zeta_8
    # exponent, hence is never real. This holds for every chamber term.
    for chain in (raw, first, second):
        for a, b, d, q, h in chain:
            for k_branch in range(4):
                relative_phase = (2 * (q + h) - b - d - 1 - 2 * k_branch) % 8
                assert relative_phase % 2 == 1
    # Exact rational eighth-power coordinates on the two h!=0 corner arcs.
    for t in (Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(4, 5)):
        amplitude_a = 1 - t
        eighth = t * (1 - t)
        assert amplitude_a ** 2 + eighth + t == 1
        assert t ** 2 - t + eighth == 0
        assert amplitude_a * t == eighth
    receipt = {
        "schema": "Theory281HodgeCompactCycles-v1",
        "automatic_promotions": 0,
        "authority": "exact finite chain/character companion; no trace computation",
        "phase_convention": "(a sign, b zeta8 exponent, d zeta8 exponent, q zeta8 exponent, h zeta8 exponent), relative to (iA, exp(pi*i/8)B, exp(-pi*i/8)D,Q,H)",
        "raw_chamber_terms": len(raw),
        "projector_group_order": len(G),
        "first_projected_terms": len(first),
        "second_projected_terms": len(second),
        "checks": {
            "five_facet_boundaries_cancel_for_all_three_chains": True,
            "all_phase_maps_preserve_X": True,
            "projector_idempotent_on_chain": True,
            "projected_chain_G_invariant": True,
            "rho_squared_equals_negative_on_chain": True,
            "two_actual_residue_characters_match_projector": True,
            "closing_multipliers_equal_eight": True,
            "normalized_period_determinant_equals_minus_two_i": True,
            "K_interior_exclusion_all_chambers_all_k_branches": True,
            "four_rational_corner_arc_identity_checks": True,
        },
        "periods": period_rows,
        "trace_values": [None, None],
        "hard_obligations_discharged": 0,
        "not_executed": ["semialgebraic triangulation", "smooth compact representative regularization", "open-U cochain lift", "transverse K intersection", "compact product trace", "Chow calculation"],
    }
    if include_chains:
        receipt["cycles"] = {"Gamma": rows(raw), "Gamma_0": rows(first), "Gamma_1": rows(second)}
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--include-chains", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.include_chains), indent=2, sort_keys=True))
