#!/usr/bin/env python3
"""Theory 164 campaign governance, Works 9261--9268."""
from __future__ import annotations

import argparse
import json

from theory164_common import ROOT, digest, emit, materialize, phase_common, serial, sha256


ROWS = [
    ("campaign-charter", "Theory 164 native-client charter",
     "The campaign replaces the synthetic occurrence fixture with native finite clients, then tests isotypic, Cech, sparse signed, and guarded bridge constructions without changing proof authority."),
    ("scope-freeze", "Theory 164 scope freeze",
     "Works 9261--9380 are divided prospectively into governance, native clients, isotypic kernel, Cech rank geometry, sparse signed atlas, guarded bridges, validation, and publication phases."),
    ("authority-lattice", "Theory 164 authority lattice",
     "Native proved, exact finite computation, source-reconstructed comparison, heuristic candidate, and open target remain distinct authority classes throughout every adapter and search result."),
    ("native-client-contract", "Native diagnostic-client contract",
     "A native client must derive its cells, signed boundaries, weights, addresses, and gradings from the proved carrier; re-labelled synthetic paths do not satisfy the contract."),
    ("prospective-mask-contract", "Prospective native-mask contract",
     "Targets and confounders are digest-frozen before ablation, direct answer labels are excluded from seeds, and all four modes use the same charts, budgets, and external-only promotion rule."),
    ("coefficient-branch-guards", "Coefficient and branch governance",
     "Integral, rational, modular, branch-addressed, and completed coefficient channels are recorded explicitly; forgetting one channel is a typed quotient with a residual, not an equality."),
    ("nonpromotion-no-replay", "No-promotion and no-replay boundary",
     "The campaign reuses proved interfaces but does not replay historical work, and neither retrieval, spectra, nor grammar proposals can promote a theorem without new reconstruction."),
    ("implementation-map", "Theory 164 implementation map",
     "Every work receives one exact evidence receipt and one commit; shared kernels are introduced at phase boundaries and independently cross-checked before synthesis."),
]
ENTRIES = {9261 + i: (f"theory164-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9261 + i: f"Theory164-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory164-governance-panel.json"


def compute():
    phases = (
        ("governance", 9261, 9268),
        ("native-clients", 9269, 9292),
        ("isotypic-kernel", 9293, 9316),
        ("Cech-rank-geometry", 9317, 9334),
        ("sparse-signed-atlas", 9335, 9352),
        ("guarded-bridges", 9353, 9368),
        ("validation", 9369, 9376),
        ("publication", 9377, 9380),
    )
    source_files = (
        "theory163-successor-frontier.md",
        "theory163-mobius-panel.json",
        "theory163-chow-panel.json",
        "theory163-adaptive-panel.json",
        "theory163-multiplicity-moment-synthesis.md",
    )
    pins = {name: sha256(ROOT / name) for name in source_files}
    panel = {
        "scope": {"theory": 164, "works": [9261, 9380], "count": 120},
        "phases": [{"name": name, "works": [first, last], "count": last-first+1}
                   for name, first, last in phases],
        "source_pins": pins,
        "authority_classes": [
            "native-proved", "exact-finite-computed", "source-reconstructed",
            "heuristic-candidate", "open-target",
        ],
        "native_contract": {
            "required": ["carrier-derived-cells", "verified-signed-boundaries",
                         "native-weights", "native-addresses", "native-gradings"],
            "forbidden_substitution": "renamed-synthetic-fixture",
        },
        "mask_contract": {
            "frozen_before_ablation": True,
            "direct_answer_labels_in_seeds": False,
            "modes": ["v3", "static-spectral", "active-recomputation", "full-adaptive"],
            "promotion": "external-only",
        },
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
        "contiguous_phases": all(panel["phases"][i]["works"][1] + 1 == panel["phases"][i+1]["works"][0]
                                  for i in range(len(panel["phases"])-1)),
        "sources_pinned": all(len(value) == 64 for value in panel["source_pins"].values()),
        "native_contract_nonempty": len(panel["native_contract"]["required"]) == 5,
        "four_ablation_modes": len(panel["mask_contract"]["modes"]) == 4,
        "direct_labels_excluded": not panel["mask_contract"]["direct_answer_labels_in_seeds"],
        "external_only": panel["mask_contract"]["promotion"] == "external-only",
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    if write:
        PANEL.write_text(json.dumps(serial(panel), sort_keys=True, indent=2) + "\n")
    body = {
        "claim": work - 9260,
        "document": ENTRIES[work][0],
        "panel": panel,
        "source_files": [ENTRIES[work][0], PANEL.name],
    }
    return emit(work, SLUGS[work], body, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=sorted(ENTRIES))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, write=args.write)), sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
