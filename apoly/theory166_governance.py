#!/usr/bin/env python3
"""Theory 166 campaign governance, Works 9501--9508."""
from __future__ import annotations

import argparse
import json

from theory166_common import ROOT, digest, emit, materialize, phase_common, serial, sha256


ROWS = [
    ("campaign-charter", "Theory 166 semantic integral-descent charter",
     "The campaign tests whether endpoint orientation, Young quotients, local specialization, thick buildings, and arithmetic dynamics survive the stronger demands of native semantics, integral coefficients, multi-node gluing, thickness, and KMS identities."),
    ("scope-freeze", "Theory 166 scope freeze",
     "Works 9501--9620 are prospectively divided into governance, semantic orientation, integral and modular Young kernels, multi-node nearby descent, thick spherical buildings, finite KMS arithmetic, validation, and publication."),
    ("orientation-authority", "Semantic orientation authority contract",
     "Endpoint cancellation constructs an orientation line only up to sign; source status and incident-edge evidence decide whether that line is exact, guarded, frontier, or separating, and never manufacture the source cell's intended boundary."),
    ("integral-modular-contract", "Integral and modular coefficient contract",
     "Integral augmentation lattices, equivariant splitting, modular extensions, homology, base change, and characteristic-two sign loss are separately typed; rational Specht decomposition is not imported across coefficients."),
    ("nearby-cover-contract", "Multi-node cover and specialization contract",
     "Every cover member, pair overlap, triple overlap, cellular and Cech sign, specialization map, variation line, monodromy action, and Gersten comparison is explicit in a finite graph model without claiming a derived nearby-cycle equivalence."),
    ("building-contract", "Thick building and Langlands firewall",
     "Finite projective-plane incidence buildings, apartments, Steinberg graph homology, and incidence-Hecke identities are exact spherical clients; affine thickness, lattice rigidity, Satake equivalence, and global Langlands remain outside scope."),
    ("KMS-complexity-contract", "KMS and arithmetic complexity firewall",
     "Finite matrix-unit KMS identities and a lazy multiplication-phase schema do not supply a thermodynamic limit, a C-star Bost--Connes completion, Mobius cancellation, prime asymptotics, or a factorization algorithm."),
    ("implementation-map", "Theory 166 implementation and search map",
     "Each Work receives one receipt and one commit; independent and formal shadows validate scoped claims, while current-root multi-input search and prospective ablations remain candidate channels with zero automatic promotion."),
]
ENTRIES = {9501+i: (f"theory166-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9501+i: f"Theory166-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory166-governance-panel.json"


def compute():
    phases = (
        ("governance", 9501, 9508),
        ("semantic-orientation", 9509, 9528),
        ("integral-modular-Young", 9529, 9552),
        ("multi-node-nearby", 9553, 9576),
        ("thick-spherical-building", 9577, 9592),
        ("finite-KMS-arithmetic", 9593, 9608),
        ("validation", 9609, 9616),
        ("publication", 9617, 9620),
    )
    source_files = (
        "theory165-successor-frontier.md",
        "theory165-equivariant-descent-dynamics-synthesis.md",
        "theory165-closure-panel.json",
        "theory165-signed-arithmetic-panel.json",
        "theory165-equivariant-kernel-panel.json",
        "theory165-nodal-specialization-panel.json",
        "theory165-affine-Hecke-panel.json",
    )
    panel = {
        "scope": {"theory": 166, "works": [9501, 9620], "count": 120},
        "phases": [{"name": name, "works": [first, last], "count": last-first+1}
                   for name, first, last in phases],
        "source_pins": {name: sha256(ROOT/name) for name in source_files},
        "authority_classes": [
            "family-proved", "exact-finite-reconstructed", "source-guarded",
            "source-frontier", "separator", "heuristic-candidate", "open-global-target",
        ],
        "contracts": {
            "orientation": ["endpoint-cycle", "orientation-line", "sign-torsor",
                            "source-status", "edge-authority", "semantic-promotion"],
            "coefficients": ["Z-lattice", "Fp-module", "orbit-size", "splitting",
                             "torsion", "base-change", "characteristic-two"],
            "nearby": ["cover", "pair-overlap", "triple-overlap", "total-sign",
                       "specialization", "variation", "monodromy", "Gersten"],
            "building": ["projective-points", "projective-lines", "flags", "apartments",
                         "Steinberg-H1", "incidence-Hecke", "spherical-scope"],
            "arithmetic": ["finite-matrix-algebra", "KMS", "lazy-index", "shift",
                           "phase", "energy", "factor-observer", "complexity"],
        },
        "mandatory_negatives": [
            "orientation-line-not-canonical-sign", "endpoint-cycle-not-source-boundary",
            "integral-not-semisimple", "modular-splitting-not-Maschke",
            "finite-graph-not-derived-nearby", "spherical-not-affine-building",
            "finite-KMS-not-thermodynamic-limit", "lazy-shift-not-factorization",
            "search-not-authority",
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
        "orientation_sign_torsor_retained": "sign-torsor" in panel["contracts"]["orientation"],
        "triple_overlap_retained": "triple-overlap" in panel["contracts"]["nearby"],
        "factor_observer_separate": "factor-observer" in panel["contracts"]["arithmetic"],
        "nine_negatives": len(panel["mandatory_negatives"]) == 9,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    if write:
        PANEL.write_text(json.dumps(serial(panel), sort_keys=True, indent=2)+"\n")
    return emit(work, SLUGS[work], {
        "claim": work-9500, "document": ENTRIES[work][0], "panel": panel,
        "source_files": [ENTRIES[work][0], PANEL.name],
    }, checks, write=write)


def main():
    p=argparse.ArgumentParser(); p.add_argument("work",type=int,choices=sorted(ENTRIES)); p.add_argument("--write",action="store_true")
    a=p.parse_args(); print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
