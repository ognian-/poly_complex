#!/usr/bin/env python3
"""Theory 165 campaign governance, Works 9381--9388."""
from __future__ import annotations

import argparse
import json

from theory165_common import ROOT, digest, emit, materialize, phase_common, serial, sha256


ROWS = [
    ("campaign-charter", "Theory 165 equivariant local-descent charter",
     "The campaign generalizes colour kernels, polynomial-rank descent, nodal specialization, affine Hecke structure, signed sparse incidence, and arithmetic dynamics through native maps while retaining every analytic and algorithmic boundary."),
    ("scope-freeze", "Theory 165 scope freeze",
     "Works 9381--9500 are divided prospectively into governance, equivariant kernels, three-chart descent, nodal specialization, affine Hecke geometry, signed arithmetic dynamics, validation, and publication phases."),
    ("authority-lattice", "Theory 165 authority lattice",
     "Family-level proof, exact finite reconstruction, source-bounded standard comparison, certified bound, heuristic candidate, and open analytic target remain distinct authority classes."),
    ("equivariant-contract", "Equivariant kernel contract",
     "A family claim must identify the Young subgroup, orbit stabilizers, coefficient field, chain map, boundary action, and homology representation; a bounded character census alone is not a family theorem."),
    ("descent-specialization-contract", "Descent and specialization contract",
     "Chart transitions, triple overlaps, specialization maps, monodromy, relative boundaries, and comparison arrows are separately typed; matching ranks or branch counts do not create an equivalence."),
    ("analytic-algorithmic-firewall", "Analytic and algorithmic firewall",
     "Finite Dirichlet identities and algebraic time evolution do not imply analytic continuation, KMS classification, prime cancellation, or efficient bit-complexity factorization."),
    ("search-sidecar-contract", "Search and signed-sidecar contract",
     "Only endpoint-cycle-verified incidence enters signed operators; masks precede ablation; sparse spectra and recursive search remain proposal channels under external adjudication."),
    ("implementation-map", "Theory 165 implementation map",
     "Every Work receives one exact evidence receipt and one commit; common implementations are phase-local, independently reconstructed, and integrated append-only without historical replay."),
]
ENTRIES = {9381+i: (f"theory165-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9381+i: f"Theory165-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory165-governance-panel.json"


def compute():
    phases = (
        ("governance", 9381, 9388),
        ("equivariant-kernel", 9389, 9408),
        ("three-chart-descent", 9409, 9428),
        ("nodal-specialization", 9429, 9444),
        ("affine-Hecke", 9445, 9460),
        ("signed-arithmetic-dynamics", 9461, 9484),
        ("validation", 9485, 9496),
        ("publication", 9497, 9500),
    )
    source_files = (
        "theory164-successor-frontier.md",
        "theory164-native-isotypic-gluing-synthesis.md",
        "theory164-closure-panel.json",
        "theory159-completion-synthesis.md",
        "theory160-completion-synthesis.md",
        "theory163-multiplicity-moment-synthesis.md",
    )
    panel = {
        "scope": {"theory": 165, "works": [9381, 9500], "count": 120},
        "phases": [{"name": name, "works": [first, last], "count": last-first+1}
                   for name, first, last in phases],
        "source_pins": {name: sha256(ROOT/name) for name in source_files},
        "authority_classes": [
            "family-proved", "exact-finite-reconstructed", "source-bounded-standard",
            "certified-bound", "heuristic-candidate", "open-analytic-target",
        ],
        "contracts": {
            "equivariant": ["Young-subgroup", "orbit-stabilizer", "coefficient",
                            "chain-map", "boundary-action", "homology-character"],
            "descent": ["chart", "transition", "pair-overlap", "triple-overlap",
                        "degree-budget", "coefficient"],
            "specialization": ["generic-fibre", "special-fibre", "normalization",
                               "specialization-map", "monodromy", "residual"],
            "arithmetic": ["finite-support-domain", "energy", "shift", "cyclotomic-phase",
                           "completion", "analytic-domain", "bit-complexity"],
        },
        "mandatory_negatives": [
            "family-not-census", "bounded-Cech-not-unrestricted-sheaf",
            "relative-cycle-not-derived-nearby-equivalence", "thin-apartment-not-building",
            "algebraic-time-evolution-not-full-Bost-Connes", "Dirichlet-series-not-asymptotics",
            "explicit-n-port-carrier-not-efficient-factorization", "search-not-authority",
        ],
        "phase_count_exact": sum(last-first+1 for _, first, last in phases) == 120,
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    panel["digest"] = digest(panel)
    return panel


def run(work: int, write=False):
    if work not in ENTRIES:
        raise ValueError(work)
    if write:
        materialize(work, ENTRIES, SLUGS)
    panel = compute()
    checks = {
        **phase_common(work, ENTRIES[work][0]),
        "one_hundred_twenty_works": panel["phase_count_exact"],
        "contiguous_phases": all(panel["phases"][i]["works"][1]+1 == panel["phases"][i+1]["works"][0]
                                  for i in range(len(panel["phases"])-1)),
        "sources_pinned": all(len(v) == 64 for v in panel["source_pins"].values()),
        "six_equivariant_fields": len(panel["contracts"]["equivariant"]) == 6,
        "triple_overlap_retained": "triple-overlap" in panel["contracts"]["descent"],
        "analytic_domain_retained": "analytic-domain" in panel["contracts"]["arithmetic"],
        "bit_complexity_retained": "bit-complexity" in panel["contracts"]["arithmetic"],
        "eight_negatives": len(panel["mandatory_negatives"]) == 8,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    if write:
        PANEL.write_text(json.dumps(serial(panel), sort_keys=True, indent=2)+"\n")
    return emit(work, SLUGS[work], {
        "claim": work-9380, "document": ENTRIES[work][0], "panel": panel,
        "source_files": [ENTRIES[work][0], PANEL.name],
    }, checks, write=write)


def main():
    p=argparse.ArgumentParser(); p.add_argument("work",type=int,choices=sorted(ENTRIES)); p.add_argument("--write",action="store_true")
    a=p.parse_args(); print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
