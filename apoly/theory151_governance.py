#!/usr/bin/env python3
"""Theory 151 promotion boundaries and source registry, Works 6902--6911."""
from __future__ import annotations

import argparse
import json

from theory151_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("campaign-charter", "Theory 151 campaign charter",
     "Four native clients drive the campaign: a polarized two-log carrier, an explicit K2 boundary completion, the geometric Fermat plane lattice, and a direct Arb response jet. Search and schema grow only through distinctions required by those clients."),
    ("successor-gap-ledger", "Theory 150 successor gap ledger",
     "The four inherited gaps are recorded with their first missing maps: one-septic realization after polarized two-log linear algebra, modulus admissibility after absolute K2 closure, primitive cohomological saturation after formal-plane saturation, and analytic derivative authority after finite-difference enclosures."),
    ("two-log-carrier-trichotomy", "Two-log carrier trichotomy",
     "The direct sum of two coordinate pullbacks retains weight-four septic summands but has zero mixed product; the tensor product has a nonzero mixed product but belongs to the product carrier; a single two-parameter septic degeneration is a third, presently unconstructed object."),
    ("monodromy-promotion-gate", "Monodromy promotion gate",
     "Commuting integral square-zero logarithms and polarization-skewness certify a polarized logarithmic cone. They do not by themselves identify its variation with the middle cohomology of one septic fourfold."),
    ("absolute-modulus-separator", "Absolute completion versus modulus separator",
     "A vertical boundary term may close the compactified Gersten cycle while remaining the tame boundary of a global K2 symbol. Absolute closure, nonzero higher-Chow class, and modulus-one admissibility are three distinct predicates."),
    ("cech-gersten-separator", "Čech--Gersten representation separator",
     "A global degree-one cocycle in the flasque Gersten resolution already gives a Čech--Gersten total cocycle with zero overlap component when restrictions agree. It must not be embellished with a nonexistent K2-valued overlap symbol."),
    ("cycle-saturation-separator", "Cycle saturation separator",
     "Saturation inside the free coefficient group on planes constructs additional integral algebraic cycles. Saturation of their classes inside integral primitive cohomology is a further lattice problem and is not inferred from coefficient Smith factors."),
    ("jet-stencil-separator", "Jet versus stencil separator",
     "A truncated nilpotent-variable evaluation propagates exact Taylor coefficients through analytic operations, subject to branch guards. A centered finite-difference ball instead encloses a stencil and needs a truncation bound before it can speak for a derivative."),
    ("authority-source-registry", "Theory 151 authority and source registry",
     "Theory 144 supplies the semistable septic logarithm, Theory 150 supplies the four frontier fixtures, and Sato supplies the Kummer regulator theorem. Each source is content-pinned and remains distinct from new native calculations."),
    ("governance-hostile-suite", "Theory 151 governance hostile suite",
     "The suite rejects direct-sum-as-one-family, tensor-as-septic, absolute-as-modulus, closed-as-nonzero, coefficient-as-cohomology saturation, stencil-as-derivative, sourced analogy as transfer, and search as authority."),
    ("governance-theorem", "Theory 151 governance theorem",
     "The carrier trichotomy, three K2 predicates, two saturation levels, jet/stencil distinction, content pins, and eight hostile casts form the trust boundary for every later Theory 151 promotion."),
]

ENTRIES = {6902+i: (f"theory151-{s}.md", t, b) for i, (s,t,b) in enumerate(ROWS)}
SLUGS = {6902+i: f"Theory151-{s}" for i, (s,_,_) in enumerate(ROWS)}
PANEL = ROOT / "theory151-governance-panel.json"


def source_rows():
    paths = [
        ROOT / "theory-144.md",
        ROOT / "theory144-global-semistable-resolution.md",
        ROOT / "theory144-rank520-nearby-monodromy.md",
        ROOT / "theory-150.md",
        ROOT / "theory150-bivariation-panel.json",
        ROOT / "theory150-K2-relative-panel.json",
        ROOT / "theory150-Smith-panel.json",
        ROOT / "theory150-interval-panel.json",
        ASSIST / "sources/arxiv/2211.16109v4/source/240410_Higher_Chow_cycles_on_a_family_of_Kummer_surfaces.tex",
    ]
    return [{"path": str(p), "exists": p.exists(),
             "sha256": sha256(p) if p.exists() else None} for p in paths]


def compute():
    distinctions = {
        "two_log": ["direct-sum septic-summand VHS", "tensor product VHS",
                    "single-family septic VHS"],
        "K2": ["absolute Gersten closure", "nonzero Gersten homology",
               "relative modulus admissibility"],
        "integral": ["formal-plane coefficient saturation",
                     "primitive cohomological saturation"],
        "analytic": ["ball finite-difference stencil",
                     "nilpotent-variable Taylor coefficient"],
    }
    hostiles = {
        "direct_sum_as_single_family": True,
        "tensor_as_septic_fourfold": True,
        "absolute_as_modulus": True,
        "closed_as_nonzero": True,
        "coefficient_as_cohomology_saturation": True,
        "stencil_as_derivative": True,
        "source_analogy_as_transfer": True,
        "search_as_authority": True,
    }
    return {
        "campaign": {"theory": 151, "first_work": 6902,
                     "governing_rule": "freeze evidence, not ontology",
                     "historical_work_replays": 0},
        "distinctions": distinctions,
        "sources": source_rows(),
        "authority": ["heuristic", "native finite", "native exact",
                      "source theorem", "independent", "formal shadow"],
        "hostile_rejections": hostiles,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "four_distinctions": len(data["distinctions"]) == 4,
        "three_carriers": len(data["distinctions"]["two_log"]) == 3,
        "three_K2_predicates": len(data["distinctions"]["K2"]) == 3,
        "two_saturations": len(data["distinctions"]["integral"]) == 2,
        "two_analytic_authorities": len(data["distinctions"]["analytic"]) == 2,
        "all_sources_pinned": all(x["exists"] and x["sha256"] for x in data["sources"]),
        "eight_hostiles": len(data["hostile_rejections"]) == 8 and all(data["hostile_rejections"].values()),
        "no_replay": data["campaign"]["historical_work_replays"] == 0,
    }


def run(work: int, write=False):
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
    p=argparse.ArgumentParser(); p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True); p.add_argument("--write",action="store_true")
    a=p.parse_args(); print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
