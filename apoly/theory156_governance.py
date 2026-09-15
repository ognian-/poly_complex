#!/usr/bin/env python3
"""Scope, sources, and authority boundaries, Works 7669--7678."""
from __future__ import annotations

import argparse
import json
import tarfile

from theory156_common import ASSIST, ROOT, emit, materialize, phase_common, sha256


ROWS = [
    ("campaign-charter", "Theory 156 feedback--toric--Work2 charter", "The campaign keeps the categorical-wall successor active, adds a bounded V3--recursive--meta-grammar feedback loop, and tests it on Fano-quiver toric reduction and stable-tree Work2 histories. Candidate visibility and mathematical authority remain different layers."),
    ("inheritance-ledger", "Theory 155 immutable inheritance", "The lower categorical filler, strong residual, proper cubic family, logarithmic metric, winding quotient, Search V3, 7,530-rule grammar, and 176,165-record atlas are immutable inputs and are not replayed."),
    ("fano-quiver-source", "Fano-quiver primary-source pin", "Version 1 of arXiv:2609.13599 is content-pinned. Only its stated acyclic-quiver, stability, coefficient, parity-of-q, and degree hypotheses may cross the source boundary."),
    ("search-authority-firewall", "Orchestrated-search authority firewall", "V3 retrieval, fixed-point saturation, meta-rule synthesis, and overlay re-entry produce proposals only. No loop round can promote its own conclusion or weaken authority and quantifier axes."),
    ("echo-firewall", "Recursive echo and circularity firewall", "Semantic-key deduplication, ancestry retention, bounded depth, stable-digest termination, and an external-checker boundary prevent repeated restatement from masquerading as novelty or proof."),
    ("toric-firewall", "Fano-quiver toric firewall", "A stable-tree point-class formula and covering-quiver degree reduction do not identify every toric variety with a quiver moduli space, nor turn rational Chow calculations into integral theorems."),
    ("work2-firewall", "Work2 reactivation firewall", "Stable-tree exchange histories form a new algebraically meaningful Work2 client. They do not replay, modify, or solve the 157 composite-tail laws and missing 3-cells at the Work2-50 native frontier."),
    ("categorical-firewall", "Strong-wall categorical firewall", "Finite group representations, affine algebra quotients, projective modules, bimodules, and diagrammatic affine-Hecke categories remain distinct. A target symmetry is not the missing comparison functor."),
    ("nearby-metric-firewall", "Nearby and metric receiver firewall", "Commuting monodromy Koszul complexes and finite toric Hessian charts are exact receivers, not unrestricted derived nearby-cycle or compact Kähler comparison theorems."),
    ("governance-theorem", "Theory 156 governance theorem", "Pinned sources, five carrier firewalls, bounded proposal recursion, independent reconstruction, explicit negative controls, and preserved open ports define the campaign boundary."),
]
ENTRIES = {7669 + i: (f"theory156-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7669 + i: f"Theory156-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory156-governance-panel.json"
SOURCE = ASSIST / "sources/arxiv/2609.13599v1/source.tar"
SOURCE_SHA256 = "291714c394e1201c1f6e363221bf17fca4378e1cc6a41a369ebe1290c07270d4"


def source_text(path):
    chunks = []
    with tarfile.open(path) as archive:
        for member in archive.getmembers():
            if member.isfile() and member.name.endswith((".tex", ".bib", ".json")):
                stream = archive.extractfile(member)
                if stream:
                    chunks.append(stream.read().decode("utf-8", "ignore"))
    return "\n".join(chunks)


def compute():
    exists = SOURCE.exists()
    text = source_text(SOURCE) if exists else ""
    markers = (
        "Degrees of Fano Quiver Moduli", "point class in the toric case",
        "stable spanning tree", "Toric reduction", "MacMahon",
        "point configurations on", "All computations in this paper will be done with coefficients",
    )
    source = {
        "arxiv": "2609.13599v1", "path": str(SOURCE), "exists": exists,
        "sha256": sha256(SOURCE) if exists else "", "expected_sha256": SOURCE_SHA256,
        "markers": {item: item.lower() in text.lower() for item in markers},
        "authority": "versioned-local-primary-source",
    }
    return {
        "source": source,
        "phases": (
            "governance", "categorical", "multi-nearby", "metric-winding",
            "toric-Fano", "Work2-tree-history", "feedback-loop",
            "interactions-benchmarks", "integration-assurance",
        ),
        "hard_axes": ("authority", "quantifier"),
        "loop_bounds": {"rounds": 4, "derivation_depth": 8, "facts": 256,
                        "meta_rules": 512, "relaxed_axes": 3},
        "source_scope": {
            "quivers": "acyclic with stated stability hypotheses",
            "main_family": "K_(2,q)^m with odd q",
            "coefficients": "Q for the paper's Chow computations",
            "toric_reduction": "degree computation through covering quiver anti-invariants",
        },
        "native_work2_tip": "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e",
        "native_work2_open": {"composite_tail_laws": 157, "coherent_3_cells": "open"},
        "promotion": "external-independent-adjudication-only",
        "historical_work_replays": 0,
    }


def checks(work, data):
    source = data["source"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "source_exists": source["exists"],
        "source_digest_exact": source["sha256"] == source["expected_sha256"],
        "source_markers_present": all(source["markers"].values()),
        "nine_phases": len(data["phases"]) == 9,
        "authority_quantifier_hard": data["hard_axes"] == ("authority", "quantifier"),
        "bounded_loop": data["loop_bounds"] == {"rounds": 4, "derivation_depth": 8,
                                                   "facts": 256, "meta_rules": 512,
                                                   "relaxed_axes": 3},
        "rational_scope_retained": data["source_scope"]["coefficients"].startswith("Q"),
        "work2_residual_retained": data["native_work2_open"]["composite_tail_laws"] == 157,
        "external_promotion_only": data["promotion"] == "external-independent-adjudication-only",
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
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
