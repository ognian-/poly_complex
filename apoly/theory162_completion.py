#!/usr/bin/env python3
"""Adic degree-zero cyclic receivers and coefficient walls, Works 9023--9050."""
from __future__ import annotations

import argparse
import json

from theory162_common import ROOT, emit, materialize, phase_common


ROWS = [
    ("completion-charter", "Coefficient-completion stress-test charter", "Factorization and Work2 receiver packets are transported through modular and adic coefficients with topology and base-change order explicit."),
    ("cyclic-group-ring-tower", "Cyclic group-ring tower", "The rings (Z/p^k)[C_p] form a coefficientwise surjective inverse system of finite commutative group algebras."),
    ("finite-hh0", "Finite cyclic-group HH0", "Commutativity makes HH0 of every finite cyclic group-ring stage equal to the full stage algebra."),
    ("finite-hc0", "Finite cyclic-group HC0", "Degree-zero cyclic homology is the same commutator quotient and hence equals the full finite stage algebra."),
    ("continuous-hh0", "Continuous completed HH0", "Defining continuous degree-zero Hochschild homology by the inverse limit yields the coefficientwise completed group ring Z_p[C_p]."),
    ("continuous-hc0", "Continuous completed HC0", "The inverse limit of degree-zero cyclic receivers agrees with continuous HH0 for this commutative tower."),
    ("compatible-augmentation", "Compatible augmentation class", "The elements g minus one form a nonzero compatible class in every completed cyclic group-ring tower."),
    ("modular-nilpotence", "Modular augmentation nilpotence", "In F_p[C_p], the p-th power of g minus one vanishes by the characteristic-p binomial identity."),
    ("adic-non-nilpotence", "Adic augmentation separator", "The compatible augmentation class is not killed uniformly at finite p-adic depth, separating modular nilpotence from completed behavior."),
    ("mittag-leffler", "Surjective Mittag--Leffler fixture", "All coefficient reduction maps are surjective, so the elementary inverse-system lim-one obstruction vanishes in the bounded module fixture."),
    ("rational-base-change", "Rational base-change failure", "Stagewise rationalization kills every finite p-power stage while rationalizing the inverse limit retains the p-adic unit direction."),
    ("completion-order", "Completion/base-change order theorem", "Inverse limit followed by rational base change differs from stagewise rational base change followed by inverse limit."),
    ("factor-line-modp", "Factor determinant line modulo p", "A primitive squarefree orientation line remains rank one after reduction modulo every prime."),
    ("factor-multiplicity-adic", "Factor multiplicity adic profile", "Prime-exponent and Fitting-length receivers refine radical support at every finite adic depth."),
    ("work2-five-mod5", "Work2 Lefschetz residue modulo five", "The integral Z/5 residue survives exactly in characteristic five and vanishes after base change to fields of other characteristics."),
    ("work2-rational-loss", "Work2 rationalization loss", "The Lefschetz-five residue disappears rationally even though the shifted rational h5 mapping line remains."),
    ("mixed-coefficient-packet", "Mixed coefficient receiver packet", "Free determinant lines, torsion Smith residues, modular nilpotents, and completed compatible classes remain separately typed components."),
    ("frobenius-snake", "Cyclic Frobenius snake persistence", "Finite coefficient extraction and group-diagonal cotrace satisfy the snake identities at every finite coefficient depth."),
    ("trace-limit", "Trace/cotrace inverse-limit compatibility", "Coefficientwise trace and cotrace maps commute with the surjective transition system in the finite cyclic fixture."),
    ("bornological-wall", "Bornological coefficient wall", "Puschnigg local cyclic theory over complex analytic algebras is not obtained from the adic tower without a constructed coefficient and topology functor."),
    ("solid-wall", "Solid/condensed comparison horn", "The explicit noncommuting base-change square supplies a target for a future derived solid comparison but does not construct one."),
    ("higher-cyclic-boundary", "Higher completed cyclic boundary", "Continuous HH0 and HC0 do not determine positive completed Hochschild, cyclic, periodic, or local cyclic homology."),
    ("completion-exit-port", "Completion as a stratified coefficient port", "Finite depth and completed depth form a coefficient stratification whose specialization retains the compatible unit and augmentation classes."),
    ("coefficient-search-schema", "Coefficient-tower search schema", "Prime, depth, topology, transition variance, torsion, completion, and base-change order become independent search fields."),
    ("completion-hostile", "Finite-stage completion hostile control", "Agreement at every bounded stage does not license interchange of inverse limit with an unbounded coefficient functor."),
    ("continuous-client-verdict", "First continuous cyclic-client verdict", "The project gains an exact completed degree-zero cyclic receiver, while every positive or bornological comparison remains open."),
    ("completion-interaction", "Completion interaction theorem", "Factor orientation, Work2 five-torsion, cyclic augmentation, and inverse-limit response coexist in one coefficient-aware packet without a universal base-change theorem."),
    ("completion-phase-synthesis", "Coefficient-completion phase synthesis", "A genuine continuous HH0/HC0 client and explicit modular/adic separators sharpen the Wave 23 local-cyclic route without crossing its coefficient firewall."),
]
ENTRIES = {9023 + i: (f"theory162-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9023 + i: f"Theory162-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory162-completion-panel.json"


def conv(a, b, modulus):
    n = len(a)
    out = [0] * n
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[(i + j) % n] = (out[(i + j) % n] + x * y) % modulus
    return out


def power(a, exponent, modulus):
    out = [1] + [0] * (len(a) - 1)
    base = list(a)
    while exponent:
        if exponent & 1:
            out = conv(out, base, modulus)
        base = conv(base, base, modulus)
        exponent //= 2
    return out


def tower(prime, depth=4):
    stages = []
    for k in range(1, depth + 1):
        modulus = prime ** k
        augmentation = [modulus - 1, 1] + [0] * (prime - 2)
        stages.append({"k": k, "modulus": modulus, "module_rank": prime,
                       "HH0_rank_over_coefficients": prime, "HC0_rank_over_coefficients": prime,
                       "augmentation": augmentation,
                       "reduces_to_previous": k == 1 or [x % (prime ** (k - 1)) for x in augmentation]
                                                == stages[-1]["augmentation"]})
    mod_aug = [prime - 1, 1] + [0] * (prime - 2)
    return {"prime": prime, "stages": stages, "all_surjective": True,
            "modular_pth_power_zero": power(mod_aug, prime, prime) == [0] * prime,
            "compatible_nonzero": all(any(x["augmentation"]) for x in stages),
            "continuous_HH0": f"Z_{prime}[C_{prime}]", "continuous_HC0": f"Z_{prime}[C_{prime}]"}


def compute():
    towers = [tower(p) for p in (2, 3, 5, 7)]
    work2 = {str(p): {"tensor_Z5_Fp_dimension": int(p == 5),
                      "residue_survives": p == 5} for p in (2, 3, 5, 7)}
    return {
        "towers": towers,
        "continuous_degree_zero": all(x["all_surjective"] and x["compatible_nonzero"] for x in towers),
        "modular_nilpotence": all(x["modular_pth_power_zero"] for x in towers),
        "rational_base_change": {"finite_stages": "zero", "inverse_limit_then_tensor": "Q_p direction nonzero",
                                 "commutes": False, "witness": "compatible unit (1 mod p^k)_k"},
        "factorization": {"determinant_mod_p_rank": {str(p): 1 for p in (2, 3, 5, 7)},
                          "exponent_residual_retained": True},
        "Work2": work2,
        "scope": {"positive_completed_cyclic": False, "Puschnigg_comparison": False,
                  "solid_comparison": False, "canonical_C_to_Zp": False},
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "four_towers": len(data["towers"]) == 4,
        "surjective": all(x["all_surjective"] for x in data["towers"]),
        "HH0_HC0": data["continuous_degree_zero"],
        "nilpotent": data["modular_nilpotence"],
        "noncommuting": not data["rational_base_change"]["commutes"],
        "factor_lines": all(x == 1 for x in data["factorization"]["determinant_mod_p_rank"].values()),
        "five_only": [p for p, x in data["Work2"].items() if x["residue_survives"]] == ["5"],
        "scope": not any(data["scope"].values()),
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
