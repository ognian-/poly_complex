#!/usr/bin/env python3
"""Absolute-Hodge/relative-cyclic fold packet with an exact Karoubi pilot."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory228_common import ROOT, file_digest, finalize_panel, seal, tree_digest, write_json


DB_SOURCE = "../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex"
CYCLIC_SOURCE = "../poly-assist/sources/arxiv/math-0408389v4/source/main.tex"


def identity(n):
    return [[Fraction(i == j) for j in range(n)] for i in range(n)]


def add(a, b):
    return [[x + y for x, y in zip(left, right)] for left, right in zip(a, b)]


def sub(a, b):
    return [[x - y for x, y in zip(left, right)] for left, right in zip(a, b)]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def equal(a, b):
    return all(x == y for left, right in zip(a, b) for x, y in zip(left, right))


def rank(matrix):
    a = [row[:] for row in matrix]; rows = len(a); cols = len(a[0]); r = 0
    for c in range(cols):
        pivot = next((i for i in range(r, rows) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        v = a[r][c]; a[r] = [x / v for x in a[r]]
        for i in range(rows):
            if i != r and a[i][c]:
                v = a[i][c]; a[i] = [x - v * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def cyclic_harmonic(n):
    I = identity(n)
    kappa = [[Fraction(i == (j + 1) % n) for j in range(n)] for i in range(n)]
    powers = [I]
    for _ in range(1, n):
        powers.append(mul(powers[-1], kappa))
    P = scale(Fraction(1, n), [[sum(power[i][j] for power in powers)
                                for j in range(n)] for i in range(n)])
    # Source formula with n=w+1:
    # G = 1/n sum_i ((n-1)/2-i) kappa^i.
    G = [[sum(Fraction(n - 1 - 2 * i, 2 * n) * powers[i][r][c]
               for i in range(n)) for c in range(n)] for r in range(n)]
    Pperp = sub(I, P); defect = sub(I, kappa)
    return {
        "cycle_length": n, "projector": P, "green": G,
        "projector_rank": rank(P), "complement_rank": rank(Pperp),
        "P_squared_is_P": equal(mul(P, P), P),
        "P_kappa_is_P": equal(mul(P, kappa), P) and equal(mul(kappa, P), P),
        "green_inverse_left": equal(mul(defect, G), Pperp),
        "green_inverse_right": equal(mul(G, defect), Pperp),
        "green_kills_harmonic": equal(mul(G, P), [[Fraction() for _ in range(n)] for _ in range(n)]),
    }


def build(write=False):
    cyclic_tree, cyclic_count = tree_digest("../poly-assist/sources/arxiv/math-0408389v4/source")
    pilots = [cyclic_harmonic(n) for n in range(2, 9)]
    result = seal({
        "schema": "Theory228-absolute-Hodge-Karoubi-fold-packet-v1",
        "source_pins": {
            "absolute_hodge": {"paper": "arXiv:2609.21034v1", "path": DB_SOURCE,
                               "tex_sha256": file_digest(DB_SOURCE)},
            "relative_cyclic": {"paper": "arXiv:math/0408389v4", "path": CYCLIC_SOURCE,
                                "tex_sha256": file_digest(CYCLIC_SOURCE),
                                "source_tree_sha256": cyclic_tree,
                                "source_file_count": cyclic_count},
        },
        "absolute_hodge_witness": {
            "carrier": "X=Bl_{C_tilde}(Bl_{P,Q}(P^3)), for C a smooth non-rational curve and distinct P,Q in C",
            "cycles": ["E_C", "E_P-E_Q"],
            "ordinary_observer": "[E_C]([E_P]-[E_Q])=0 in rational H^(2,2)(X)",
            "counterobserver": "double DB Massey product = AJ(E_C.(E_P-E_Q)) = integral_P^Q in J(C)",
            "scope": "source-backed named codimension-two kernel witness; nonzero for most choices of the distinct points P,Q, exactly as stated by the source",
            "not_a_cycle_producer": True,
        },
        "relative_cyclic_harmonic_carrier": {
            "source_theorem": "For a square-zero extension E=A lt_f M, the relative cyclic mixed complex admits a Karoubi harmonic decomposition ker(kappa-1)^2 plus im(kappa-1)^2, with harmonic projector P and Green operator G.",
            "finite_cyclic_models": pilots,
            "exact_formula": "P=(1/n)sum kappa^i and G=(1/n)sum(((n-1)/2)-i)kappa^i on the cyclic orbit component",
            "authority": "finite cyclic identities exact for n=2..8; general relative-complex decomposition source-scoped",
        },
        "conditional_bridge": {
            "name": "AbsoluteHodgeKaroubiFoldPacket",
            "route": ["DBSquareZeroExtension", "RelativeCyclicMixedComplex",
                      "KaroubiHarmonicProjection", "ObserverRelativeFold"],
            "gain": "ordinary cup-product vanishing and a generically nonzero extension residual coexist in the named smooth projective family; cyclic harmonic projection supplies a canonical receiver for relative square-zero data",
            "missing_inputs": ["graded/Koszul-compatible comparison from the Deligne-Beilinson complex to the relative cyclic complex",
                               "proof that the named DB cocycle lands nontrivially in the harmonic summand",
                               "compatibility with the 24-address categorical Kahler receiver",
                               "star, positivity, and nonlinear moment data"],
            "status": "conditional bridge, not a theorem identifying the two invariants",
        },
        "hostile_controls": [
            "cup-product zero does not force the Abel-Jacobi/DB residual to vanish",
            "a square-zero kernel does not itself supply an algebra splitting",
            "Karoubi harmonic projection does not prove the DB cocycle is harmonic",
            "cyclic harmonic data does not supply categorical-Kahler star, positivity, or moment structure",
        ],
        "automatic_promotions": 0,
    })
    checks = {
        "seven_exact_cycle_sizes": len(pilots) == 7,
        "all_projectors_idempotent": all(row["P_squared_is_P"] for row in pilots),
        "all_projectors_cyclic": all(row["P_kappa_is_P"] for row in pilots),
        "all_green_left_inverses": all(row["green_inverse_left"] for row in pilots),
        "all_green_right_inverses": all(row["green_inverse_right"] for row in pilots),
        "all_green_kill_harmonic": all(row["green_kills_harmonic"] for row in pilots),
        "ranks_one_and_n_minus_one": all(row["projector_rank"] == 1 and row["complement_rank"] == row["cycle_length"] - 1 for row in pilots),
        "bridge_debt_nonempty": len(result["conditional_bridge"]["missing_inputs"]) == 4,
        "no_cycle_producer_claim": result["absolute_hodge_witness"]["not_a_cycle_producer"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory228-Hodge-Karoubi-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory228-hodge-karoubi.json", result)
        write_json(ROOT / "theory228-hodge-karoubi-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "cycle_sizes": [x["cycle_length"] for x in result["relative_cyclic_harmonic_carrier"]["finite_cyclic_models"]],
                      "bridge": result["conditional_bridge"]["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
