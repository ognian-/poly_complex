#!/usr/bin/env python3
"""Theory 145 construction-first charter, Works 5752--5756."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory145_common import ROOT, emit, materialize, phase_common


ENTRIES = {
  5752: ("theory145-campaign-charter.md", "Theory 145 campaign charter", r"""
Theory 145 consists of Works 5752--5901.  Its primary construction is a
relation-level higher-Chow carrier for the Fermat--node degeneration, with an
explicit Cech cap, specialization ledger, and regulator/nearby receiver.
Coupled Kähler response, marked Picard--Lefschetz coefficients, an explicit
unbounded spectral triple, varying-untilt descent, and harmonic geometry on
the Anosov arc are parallel stress tests.  No historical Work is replayed.
"""),
  5753: ("theory145-construction-authority-contract.md", "Theory 145 construction authority contract", r"""
Every proposed map declares its carrier, coefficient object, degree, marking,
branch, filtration, locality, topology, and analytic domain.  Relation-level
cycle closure does not imply a nonzero regulator; a marked vanishing-cycle
map does not descend automatically; finite sections do not establish a
general reconstruction theorem; and search routes have no proof authority.
Nonzero curvature and failed descent are retained as typed results.
"""),
  5754: ("theory145-six-track-benchmark.md", "Theory 145 six-track benchmark", r"""
The Hodge track must produce an actual relation carrier or a chain-level
separator.  The Kähler track must include off-diagonal differential channels.
The root track must expose marking and braid covariance.  The spectral track
must control domains, resolvents, summability, and commutators.  The untilt
track must exhibit its torsor and cocycle.  The Lie track must separate open
Anosov stability from density, harmonicity, lattice status, and classification.
"""),
  5755: ("theory145-search-promotion-contract.md", "Theory 145 search promotion contract", r"""
Reflection may combine two through five typed objects and perturb weights,
normalizations, coefficient receivers, and residual penalties.  It retains
exact, partial, negative, and unstable routes.  A nominated adapter is
promoted only after an independent native construction reproduces its full
interface and guards; route count and spectral salience remain heuristics.
"""),
  5756: ("theory145-prospective-controls.md", "Theory 145 prospective controls", r"""
Sixty answer-blind packet commitments and eighty hostile casts are sealed
before mathematical outcomes.  They distinguish relation chains from global
Chow classes, local residues from regulators, separated from coupled Kähler
blocks, marked from canonical coefficient functors, strong resolvent from
norm resolvent convergence, fixed-base from varying-untilt descent, and
Anosov openness from density or lattice classification.
"""),
}
SLUGS = {w: "Theory145-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory145-governance-panel.json"
COMMITMENTS = ROOT / "theory145-prospective-commitments.jsonl"
HOSTILES = ROOT / "theory145-hostile-controls.json"

PACKETS = (
 "governance", "cycle-interface", "relation-lattice", "cech-hypercover",
 "higher-chow-carrier", "specialization", "regulator", "nearby-pairing",
 "cycle-verdict", "kahler-coupled-model", "kahler-response", "kahler-krein",
 "kahler-absorption", "kahler-verdict", "picard-lefschetz", "root-marking",
 "root-braid", "root-descent", "spectral-galerkin", "spectral-resolvent",
 "spectral-summability", "spectral-commutator", "spectral-verdict",
 "untilt-torsor", "untilt-descent", "anosov-density", "anosov-harmonic",
 "search-promotion", "assurance-integration", "synthesis",
)
HOSTILE_KINDS = (
 "relation-chain-is-global-Chow", "closed-boundary-is-nonzero-regulator",
 "local-Cech-cap-is-global-class", "one-Fermat-family-is-classic-Hodge",
 "separated-absorption-is-coupled-absorption", "positive-diagonal-is-positive-block",
 "marked-root-map-is-canonical", "braid-covariance-is-braid-invariance",
 "finite-spectrum-is-unbounded-triple", "strong-resolvent-is-norm-resolvent",
 "compact-resolvent-is-summability-all-p", "bounded-generator-is-bounded-algebra",
 "fixed-untilt-is-varying-descent", "torsor-is-canonical-section",
 "Anosov-open-is-density-open", "dense-is-lattice",
 "harmonic-model-is-classification", "spectral-stability-is-proof",
 "grammar-cover-is-theorem", "shared-shape-is-untyped-functor",
)


def baseline():
    atlas = json.loads((ROOT / "atlas-deltas/theory144/atlas/manifest.json").read_text())
    grammar = json.loads((ROOT / "atlas-deltas/theory144/grammar-manifest.json").read_text())
    return {
      "atlas_counts": atlas["top_level_overlay"]["global_counts"],
      "atlas_digest": atlas["target_semantic_digest"],
      "grammar_count": grammar["target_length"],
      "grammar_digest": grammar["target_digest"],
      "historical_replays": 0,
    }


def commitments():
    rows = []
    for packet in PACKETS:
        for polarity in ("construction-or-sharp-separator", "scope-stop-retained"):
            seed = f"T145:{packet}:{polarity}:sealed-before-result"
            rows.append({
              "id": f"T145-H-{packet}-{len(rows):02d}", "packet": packet,
              "commitment": hashlib.sha256(seed.encode()).hexdigest(),
              "answer_withheld": True,
            })
    return rows


def hostiles():
    facets = ("carrier", "law", "observer", "guard")
    return [{"id": f"T145-X-{kind}-{i}", "kind": kind,
             "facet": facets[i], "expected": "reject"}
            for kind in HOSTILE_KINDS for i in range(4)]


def compute():
    return {
      "planned_range": [5752, 5901], "planned_works": 150,
      "packets": list(PACKETS), "baseline": baseline(),
      "primary": "relation-level Fermat higher-Chow carrier with Cech cap and regulator/nearby receiver",
      "parallel": ["coupled Kähler response", "marked Picard-Lefschetz coefficients",
                   "Galerkin unbounded spectral triple", "varying-untilt torsor",
                   "Anosov harmonic and density response", "typed reflective search"],
      "commitments": len(commitments()), "hostiles": len(hostiles()),
      "historical_replays": 0,
    }


def checks(work, panel):
    text = (ROOT / ENTRIES[work][0]).read_text()
    if work == 5752:
        return {"range150": panel["planned_range"] == [5752, 5901],
                "packets30": len(PACKETS) == 30,
                "parent_nodes5626": panel["baseline"]["atlas_counts"]["nodes"] == 5626,
                "parent_routes138492": panel["baseline"]["atlas_counts"]["proof_routes"] == 138492,
                "parent_grammar4928": panel["baseline"]["grammar_count"] == 4928,
                "no_replay": panel["historical_replays"] == 0}
    if work == 5753:
        return {"types": all(x in text for x in ("carrier", "coefficient", "degree", "marking", "filtration")),
                "separators": all(x in text for x in ("does not imply", "does not descend", "do not establish"))}
    if work == 5754:
        return {"tracks6": len(panel["parallel"]) == 6,
                "coupled": "off-diagonal" in text, "resolvent": "resolvents" in text,
                "Lie_stops": all(x in text for x in ("density", "lattice", "classification"))}
    if work == 5755:
        return {"arity5": "two through five" in text,
                "perturb4": all(x in text for x in ("weights", "normalizations", "coefficient", "residual")),
                "native_gate": "independent native construction" in text}
    return {"commitments60": len(commitments()) == 60,
            "commitments_unique": len({x["commitment"] for x in commitments()}) == 60,
            "withheld": all(x["answer_withheld"] for x in commitments()),
            "hostiles80": len(hostiles()) == 80,
            "classes20": len({x["kind"] for x in hostiles()}) == 20,
            "facets4": {x["facet"] for x in hostiles()} == {"carrier", "law", "observer", "guard"}}


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    panel = compute()
    if write and work == 5752:
        PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    if write and work == 5756:
        COMMITMENTS.write_text("".join(json.dumps(x, sort_keys=True) + "\n" for x in commitments()))
        HOSTILES.write_text(json.dumps(hostiles(), sort_keys=True, indent=2) + "\n")
    body = {"document": ENTRIES[work][0], "panel": PANEL.name, "result": panel,
            "authority": "prospective typed campaign design; no mathematical outcome encoded"}
    out = emit(work, SLUGS[work], body,
               {**phase_common(work, ENTRIES[work][0]), **checks(work, panel)}, write=write)
    if out["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
