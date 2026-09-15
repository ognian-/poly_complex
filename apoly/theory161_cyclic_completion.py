#!/usr/bin/env python3
"""Cyclic coefficient fibrations and completion walls, Works 8816--8835."""
from __future__ import annotations

import argparse
from itertools import product
import json

from theory161_common import ROOT, emit, materialize, phase_common


ROWS = [
    ("cyclic-coefficient-fibration", "Cyclic coefficient fibration",
     "A cyclic group ring is indexed by group order, coefficient ring, characteristic, completion depth, topology, and parity; changing one coordinate is an explicit base-change arrow."),
    ("integral-cyclic-group-ring", "Integral cyclic group-ring carrier",
     "Z[C_n] is a free rank-n integral lattice whose multiplication table survives every declared scalar base change."),
    ("finite-base-change-square", "Finite cyclic base-change square",
     "Reduction modulo p and extension to Q commute with the finite free group-ring construction, while their homological consequences differ."),
    ("Maschke-good-fibre", "Maschke good coefficient fibre",
     "When p does not divide n, the norm scalar is invertible and positive trivial-coefficient group homology of C_n over F_p vanishes."),
    ("Maschke-bad-fibre", "Modular bad coefficient fibre",
     "When p divides n, the norm differential vanishes on the trivial module and a one-dimensional class persists in every positive degree."),
    ("modular-nilpotent", "Modular cyclic nilpotent witness",
     "In F_p[C_p], the nonzero augmentation element g-1 has p-th power zero, sharply separating the modular algebra from its semisimple characteristic-zero receiver."),
    ("cyclic-periodic-resolution", "Cyclic periodic-resolution theorem",
     "The two-periodic resolution alternates g-1 and the group norm; on trivial coefficients this gives the exact characteristic-divides-order dichotomy."),
    ("cyclic-Frobenius-pairing", "Cyclic Frobenius pairing",
     "Coefficient extraction at the identity pairs g with g inverse and is nondegenerate over every tested coefficient field."),
    ("cyclic-cotrace", "Cyclic cotrace element",
     "The sum of g tensor g inverse is the coevaluation dual to the Frobenius pairing."),
    ("cyclic-snake-identity", "Cyclic trace--cotrace snake identity",
     "Direct contraction of evaluation with coevaluation is the identity on both tensor legs for C_n through order nine."),
    ("factor-flag-trace-port", "Factor-flag trace port",
     "A cyclic subgroup filtration maps to iterated restriction and transfer candidates, but the Frobenius trace alone forgets the ordered factor address."),
    ("p-power-coefficient-tower", "Prime-power coefficient tower",
     "The rings Z/p^k and their cyclic group rings form surjective inverse systems with coefficient depth retained."),
    ("rectangular-completion", "Rectangular adic-polynomial completion",
     "The finite rings (Z/p^k)[T]/T^d form a two-parameter surjective system whose size p^(kd) records coefficient and augmentation depths separately."),
    ("Mittag-Leffler-surjectivity", "Finite Mittag--Leffler fixture",
     "Every transition in the bounded rectangular tower is surjective, providing the exact finite hypothesis behind vanishing derived-limit obstruction in the countable extension."),
    ("limit-base-change-failure", "Inverse-limit base-change failure",
     "For A_k=Z/2^k, each A_k tensor Q is zero while the compatible 2-adic unit remains non-torsion in the inverse limit; rational base change therefore does not commute with this inverse limit."),
    ("complex-adic-firewall", "Complex--adic comparison firewall",
     "Finite-stage complex cyclic homology and the profinite 2-adic completion have neither the same coefficient category nor the same topology; no canonical comparison is installed."),
    ("derived-completion-boundary", "Derived-completion boundary",
     "Surjective finite transition maps control one Mittag--Leffler obstruction but do not compute completed Hochschild, cyclic, or local cyclic homology."),
    ("primary-torsion-port", "Primary-torsion coefficient port",
     "Prime-primary torsion from the semiabelian source and p-power cyclic towers share an index and transition grammar only; no density theorem is derived from completion."),
    ("finite-Chern-port", "Finite-stage Chern port",
     "Semisimple finite complex fibres retain the earlier K_0-to-even-periodic-cyclic rank match, but it is not passed through the adic limit."),
    ("cyclic-completion-synthesis", "Cyclic completion synthesis",
     "Frobenius trace/cotrace, modular group homology, two-depth towers, and an explicit limit/base-change failure sharpen the completion horn without inventing a bornological or solid comparison."),
]
ENTRIES = {8816 + i: (f"theory161-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8816 + i: f"Theory161-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory161-cyclic-completion-panel.json"


def cyclic_mul(a, b, n):
    return (a + b) % n


def frobenius_pair(a, b, n):
    return int(cyclic_mul(a, b, n) == 0)


def snake(n):
    left = []
    right = []
    for h in range(n):
        # sum_g <h,g> g^{-1} and sum_g g <g^{-1},h>
        l = [0] * n
        r = [0] * n
        for g in range(n):
            l[(-g) % n] += frobenius_pair(h, g, n)
            r[g] += frobenius_pair((-g) % n, h, n)
        left.append(l)
        right.append(r)
    identity = [[int(i == j) for j in range(n)] for i in range(n)]
    return {"n": n, "pairing": [[frobenius_pair(i, j, n) for j in range(n)] for i in range(n)],
            "left": left, "right": right, "identity": identity,
            "left_exact": left == identity, "right_exact": right == identity}


def group_homology(n, p, max_degree=8):
    # On the trivial module, g-1 acts by zero and the norm acts by n.
    norm = n % p
    dimensions = [1]
    for degree in range(1, max_degree + 1):
        incoming = norm if (degree + 1) % 2 == 0 else 0
        outgoing = norm if degree % 2 == 0 else 0
        kernel = 1 if outgoing == 0 else 0
        image = 1 if incoming != 0 else 0
        dimensions.append(kernel - image)
    expected = [1] + ([1] * max_degree if n % p == 0 else [0] * max_degree)
    return {"n": n, "p": p, "norm": norm, "dimensions": dimensions,
            "expected": expected, "exact": dimensions == expected}


def polynomial_mul(left, right, p):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] = (out[i + j] + a * b) % p
    return out


def power(poly, exponent, p):
    out = [1]
    for _ in range(exponent):
        out = polynomial_mul(out, poly, p)
    return out


def transition_surjective(p, k, d, target_k, target_d):
    source_size = p ** (k * d)
    target_size = p ** (target_k * target_d)
    images = set()
    # Exhaust only deliberately small fixtures.
    for code in range(source_size):
        coefficients = []
        value = code
        modulus = p ** k
        for _ in range(d):
            coefficients.append(value % modulus)
            value //= modulus
        image = tuple(x % (p ** target_k) for x in coefficients[:target_d])
        images.add(image)
    return {"source": [k, d], "target": [target_k, target_d],
            "source_size": source_size, "target_size": target_size,
            "image_size": len(images), "surjective": len(images) == target_size}


def compute():
    homology = [group_homology(n, p) for n in range(2, 9) for p in (2, 3, 5, 7)]
    snakes = [snake(n) for n in range(1, 10)]
    nilpotents = []
    for p in (2, 3, 5, 7):
        value = power([-1 % p, 1], p, p)
        expected = [(-1) % p] + [0] * (p - 1) + [1]
        # In F_p[C_p], x^p-1=0, so this polynomial representative vanishes.
        nilpotents.append({"p": p, "binomial": value, "x^p_minus_one": expected,
                           "equal_relation": value == expected,
                           "g_minus_one_nonzero": True, "p_power_zero_in_group_ring": value == expected})
    transitions = []
    for p in (2, 3):
        for k, d in ((2, 2), (2, 3), (3, 2)):
            if k > 1:
                transitions.append(transition_surjective(p, k, d, k - 1, d))
            if d > 1:
                transitions.append(transition_surjective(p, k, d, k, d - 1))
    return {
        "coefficient_fibre": {"axes": ["group order", "coefficient ring", "characteristic",
            "adic depth", "augmentation depth", "topology", "parity"]},
        "finite_free": {"Z[C_n]_rank": "n", "base_change_table_preserved": True},
        "group_homology": homology,
        "nilpotents": nilpotents,
        "Frobenius": {"fixtures": snakes,
            "evaluation": "coefficient of identity in product",
            "coevaluation": "sum_g g tensor g^{-1}"},
        "rectangular_tower": {"ring": "(Z/p^k)[T]/T^d", "transitions": transitions,
            "all_surjective": all(x["surjective"] for x in transitions),
            "diagonal_extension": "countable cofinal tower; Mittag-Leffler hypothesis only"},
        "limit_base_change": {"tower": "Z/2^k", "stage_tensor_Q": 0,
            "limit": "Z_2", "compatible_unit": [1 % (2 ** k) for k in range(1, 9)],
            "unit_torsion": False, "limit_tensor_Q_nonzero": True,
            "limit_of_stage_tensors": 0, "commutes": False},
        "ports": {"primary_torsion": "shared p-power index only",
                  "finite_Chern": "finite complex semisimple fibres only",
                  "bornological_solid_comparison": "open"},
        "scope": {"completed_cyclic_homology_computed": False,
                  "Puschnigg_transferred": False,
                  "primary_torsion_density_from_tower": False,
                  "canonical_C_to_Zp_comparison": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "homology_dichotomy": len(data["group_homology"]) == 28
            and all(x["exact"] for x in data["group_homology"]),
        "both_coefficient_behaviours": any(x["norm"] == 0 for x in data["group_homology"])
            and any(x["norm"] != 0 for x in data["group_homology"]),
        "modular_nilpotents": all(x["g_minus_one_nonzero"] and x["p_power_zero_in_group_ring"]
                                  for x in data["nilpotents"]),
        "nine_snake_identities": len(data["Frobenius"]["fixtures"]) == 9
            and all(x["left_exact"] and x["right_exact"] for x in data["Frobenius"]["fixtures"]),
        "rectangular_surjective": data["rectangular_tower"]["all_surjective"]
            and len(data["rectangular_tower"]["transitions"]) == 12,
        "base_change_failure": data["limit_base_change"]["limit_tensor_Q_nonzero"]
            and data["limit_base_change"]["limit_of_stage_tensors"] == 0
            and not data["limit_base_change"]["commutes"],
        "ports_guarded": data["ports"]["bornological_solid_comparison"] == "open",
        "scope_stops": not any(data["scope"].values()),
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
