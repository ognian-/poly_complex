#!/usr/bin/env python3
"""Prospective charter and immutable inputs, Works 8901--8912."""
from __future__ import annotations

import argparse
import json

from theory162_common import ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("campaign-charter", "Theory 162 receiver-valued descent charter",
     "The campaign constructs receiver packets for lossy quotients and tests them on factorization, Work2, exit strata, coefficient towers, bounded rewriting, and reflective search."),
    ("work-map", "Theory 162 prospective work map",
     "Nine contiguous phases cover governance, rich Mobius coherence, shifted Work2 conormal response, exit-path variation, completed coefficients, bounded Lawvere--Anick structure, orthogonal Wave 23 probes, recursive feedback, and proof-bearing publication."),
    ("inheritance", "Theory 161 immutable inheritance",
     "Theory 161's 220 receipts, five reusable schemas, relative-fibre calculus, receiver-valued Mobius comparisons, fifth EML jet, coefficient wall, and 182659-record atlas are immutable inputs and are not replayed."),
    ("receiver-packet", "Relative receiver packet contract",
     "Every quotient declares total carrier, quotient, kernel, cokernel, attachment response, obstruction object, determinant line, descent predicate, coefficient category, reconstruction witness, and residual."),
    ("mobius-holdouts", "Rich Mobius prospective holdouts",
     "Recurrence-to-divisor, recurrence-to-cyclic, and unordered orientation coherence are hidden before search. Scalar Mobius equality is insufficient to recover a chain or determinant receiver."),
    ("work2-holdout", "Work2 fifth-order prospective holdout",
     "The shifted conormal receiver and its map capacity are hidden before search. Polynomial jet order and cellular chain degree remain independent axes."),
    ("exit-holdout", "Exit-path prospective holdout",
     "Factor collision, Work2 rank drop, and EML branch descent are presented as separately typed stratified clients before any common constructible schema is proposed."),
    ("completion-holdout", "Completion prospective holdout",
     "Continuous degree-zero Hochschild and cyclic receivers, rational base change, modular torsion, and bornological local cyclic theory remain distinct coefficient and topology fields."),
    ("lawvere-holdout", "Bounded Lawvere--Anick prospective holdout",
     "A finite Boolean ringoid and fixed-arity confluent normalizer may be constructed without claiming a presentation or Anick resolution for the full polynomial Lawvere theory."),
    ("wave23-contract", "Wave 23 adapter authority contract",
     "Wave 23 supplies proposals and pinned source boundaries. Each selected probe executes its first separator and cheapest falsifier; unselected proposals and all no-go records remain available."),
    ("search-contract", "Theory 162 feedback authority contract",
     "V3 retrieval, recursive saturation, meta-rule synthesis, overlay re-entry, homological ranking, and multiscale relaxation nominate candidates only. Independent construction or counterexample alone changes mathematical status."),
    ("governance-theorem", "Theory 162 governance theorem",
     "The 240-work range, nine phases, twelve prospective masks, hard authority and quantifier axes, immutable source hashes, zero replay, retained negatives, and five standing benchmark nonclaims govern the campaign."),
]
ENTRIES = {8901 + i: (f"theory162-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8901 + i: f"Theory162-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory162-governance-panel.json"


def compute():
    phases = (
        ("governance", 8901, 8912),
        ("rich-Mobius", 8913, 8950),
        ("Work2-conormal", 8951, 8992),
        ("exit-path", 8993, 9022),
        ("completion", 9023, 9050),
        ("Lawvere-Anick", 9051, 9074),
        ("Wave23-probes", 9075, 9100),
        ("feedback", 9101, 9124),
        ("assurance-publication", 9125, 9140),
    )
    inputs = (
        "evidence/Theory161-actual-closure-v1.json",
        "theory161-mobius-receivers-panel.json",
        "theory159-work2-gr25-panel.json",
        "theory158-work2-chow-panel.json",
        "theory161-cyclic-completion-panel.json",
        "theory161-EML-Lawvere-panel.json",
        "atlas-deltas/theory161/atlas/manifest.json",
        "/home/ogi-agent/github/poly-assist/wave-23.md",
    )
    hashes = {}
    for raw in inputs:
        path = ROOT / raw if not raw.startswith("/") else __import__("pathlib").Path(raw)
        hashes[raw] = {"exists": path.exists(), "sha256": sha256(path) if path.exists() else ""}
    masks = (
        "recurrence-divisor-chain", "recurrence-cyclic-chain", "orientation-descent",
        "Work2-shifted-h5-channel", "Work2-conormal-map", "factorization-Work2-packet",
        "factor-collision-exit", "Work2-rank-exit", "EML-branch-exit",
        "continuous-HH0", "bounded-Anick-face", "Palm-Lip-kernel",
    )
    return {
        "range": [8901, 9140], "work_count": 240, "phases": phases,
        "inputs": hashes, "prospective_masks": masks,
        "hard_axes": ["authority", "quantifier"],
        "relaxable_axes": ["carrier", "coefficient", "degree", "branch", "orientation",
                            "locality", "scale", "receiver", "stratum", "level",
                            "variance", "metric", "address"],
        "automatic_promotion": False,
        "benchmarks": {x: "open" for x in (
            "classic_Hodge", "categorical_Kahler_5_8", "higher_rank_discrete_Lie",
            "global_Langlands_FS", "prime_asymptotics")},
        "historical_work_replays": 0,
    }


def checks(work, data):
    phases = data["phases"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "range240": data["range"] == [8901, 9140] and data["work_count"] == 240,
        "nine_contiguous_phases": len(phases) == 9 and phases[0][1] == 8901
            and phases[-1][2] == 9140
            and all(phases[i][2] + 1 == phases[i + 1][1] for i in range(8)),
        "inputs_exact": all(x["exists"] and x["sha256"] for x in data["inputs"].values()),
        "twelve_masks": len(data["prospective_masks"]) == 12,
        "hard_axes": data["hard_axes"] == ["authority", "quantifier"],
        "zero_auto": not data["automatic_promotion"],
        "five_open": len(data["benchmarks"]) == 5 and all(x == "open" for x in data["benchmarks"].values()),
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
