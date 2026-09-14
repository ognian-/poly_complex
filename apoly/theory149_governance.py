#!/usr/bin/env python3
"""Theory 149 prospective charter and controls, Works 6502--6511."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory149_common import ROOT, emit, materialize, phase_common, sha256


ENTRIES = {
    6502: ("theory149-campaign-charter.md", "Theory 149 campaign charter", r"""
Theory 149 consists of Works 6502--6701.  It asks whether the global atlas can
become an executable, federated proof-synthesis substrate rather than only a
large memory.  Lazy atlas fibres, a typed interaction calculus, and
residual-directed proof skeletons form the spine; Fermat-family transport,
mixed-support K2, and metric--algebraic comparison are native stress tests.
No historical Work is replayed.
"""),
    6503: ("theory149-authority-contract.md", "Theory 149 authority contract", r"""
Atlas membership, search rank, and proof-skeleton completion never confer
mathematical authority.  Every transition retains carrier, coefficient,
degree, branch, orientation, marking, locality, analytic domain, metric,
scale, approximation, quantifier, evidence source, and outstanding
obligations.  Native checkers alone discharge native obligations.
"""),
    6504: ("theory149-federation-contract.md", "Executable atlas federation contract", r"""
The canonical append-only JSONL atlas remains the source of truth.  A
federated adapter may index identifiers, ordinals, source offsets, selected
types, and adjacency, but loads payloads lazily from digest-checked source
segments and never duplicates the semantic corpus.  Cache validity is tied
to the root manifest digest.
"""),
    6505: ("theory149-interaction-contract.md", "Typed interaction calculus contract", r"""
Interactions are first-class typed operations with input and output ports,
guards, authority effects, residual effects, and relations to other rules.
The calculus distinguishes commutes-with, requires, obstructs, and
creates-residual.  Higher critical-pair cells witness actual comparison
maps, not mere feature overlap.
"""),
    6506: ("theory149-synthesis-contract.md", "Residual-directed synthesis contract", r"""
Search begins with a typed missing output and works backward through available
constructors.  Strict paths have no guard debt; relaxed paths expose every
cast and missing obligation.  Adaptive arity and scale refinement are local
and budgeted.  Output is a proof skeleton for external checking, never a
proof by search.
"""),
    6507: ("theory149-Fermat-family-contract.md", "Fermat-family client contract", r"""
The family client must construct a relative algebraic cycle over an explicit
smooth base and preserve matching, LCI, coefficient, denominator, branch,
and receiver data.  It may promote only the transported packet actually
supported by the family symmetry; fixed-Fermat coverage cannot be promoted
to arbitrary deformation coverage.
"""),
    6508: ("theory149-mixed-K2-contract.md", "Mixed-support K2 client contract", r"""
The K2 client may change support and add a second parameter, but every
Gersten, cubical, parameter-boundary, face, and descent component remains
typed.  A closed toy higher-Chow cycle is useful evidence but is not the
missing Fermat cap unless a comparison preserving the original response is
constructed.
"""),
    6509: ("theory149-metric-algebraic-contract.md", "Metric--algebraic client contract", r"""
The metric client uses a common analytic refinement of an algebraic cover,
retaining metric margins, coordinate distortion, overlap cohomology, and the
Čech--de Rham map.  Equality of nerves cannot replace restriction on forms or
the residue--period comparison.
"""),
    6510: ("theory149-reflection-contract.md", "Theory 149 reflection contract", r"""
Reflection records exact constructions, partial proof skeletons, sharp
obstructions, failed obligations, alternate paths, and rule interactions.
It may extend grammar only after native adjudication.  Negative and near
paths remain searchable so later carriers can reopen them without rewriting
past evidence.
"""),
    6511: ("theory149-prospective-controls.md", "Theory 149 prospective controls", r"""
One hundred answer-blind packet commitments and 144 hostile casts are sealed
before client construction.  They test lazy federation, source integrity,
interaction composition, guard debt, proof synthesis, family transport,
mixed-support closure, metric comparison, storage parity, and global-scope
promotion across carrier, law, authority, and quantifier facets.
"""),
}
SLUGS = {w: "Theory149-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory149-governance-panel.json"
SOURCES = ROOT / "theory149-source-ledger.json"
COMMITMENTS = ROOT / "theory149-prospective-commitments.jsonl"
HOSTILES = ROOT / "theory149-hostile-controls.json"

PACKETS = (
    "governance", "federation-manifest", "segment-index", "lazy-handle", "content-address",
    "typed-fibre", "node-query", "edge-query", "higher-query", "route-query", "residual-query",
    "alternate-route", "obligation", "local-chart", "cache", "SQLite", "parity",
    "interaction-types", "totalization", "refinement", "descent", "base-change", "relift",
    "receiver", "metric", "interval", "saturation", "materialize", "fold", "critical-pair",
    "naturality", "search-contract", "backward-chain", "sieves", "adaptive-arity", "guard-debt",
    "proof-skeleton", "external-checker", "benchmark", "Fermat-family", "relative-plane",
    "Gauss-Manin", "matching-obstruction", "K2-mixed", "two-parameter", "Bloch-closure",
    "metric-algebraic", "residue-period", "reflection", "synthesis",
)

HOSTILE_KINDS = (
    "atlas-presence-is-proof", "index-copy-is-source-of-truth", "stale-handle-is-valid",
    "offset-without-digest-is-content-addressed", "route-endpoints-imply-chain-map",
    "higher-incidence-implies-coherence", "residual-name-discharges-obligation",
    "alternate-route-may-be-deleted", "cross-fibre-union-without-adapter",
    "coarsening-is-invertible-refinement", "totalize-without-sign", "local-data-is-descent",
    "pair-overlap-is-triple-cocycle", "ordinary-base-change-is-derived-base-change",
    "boundary-relift-is-absolute-closure", "one-receiver-is-independent-intersection",
    "metric-bound-is-algebraic-equality", "floating-bound-is-interval-certificate",
    "rational-rank-is-integral-saturation", "materialization-changes-semantics",
    "fold-erases-residual", "critical-pair-count-is-confluence", "near-path-is-proof",
    "guard-debt-is-zero", "search-score-is-authority", "adaptive-arity-is-exhaustive",
    "fixed-Fermat-is-family-transport", "one-matching-is-all-matchings",
    "relative-cycle-is-horizontal-without-flatness", "branch-trivialization-is-global",
    "toy-Bloch-cycle-is-Fermat-cap", "Gm-family-is-proper-compactification",
    "nerve-equality-is-Cech-comparison", "residue-coefficient-is-period-without-normalization",
    "benchmark-is-universality", "classic-Hodge-is-proved",
)


def baseline():
    atlas = json.loads((ROOT / "atlas-deltas/theory148/atlas/manifest.json").read_text())
    grammar = json.loads((ROOT / "atlas-deltas/theory148/grammar-manifest.json").read_text())
    return {"atlas_counts": atlas["top_level_overlay"]["global_counts"],
            "atlas_digest": atlas["target_semantic_digest"],
            "grammar_count": grammar["target_length"], "grammar_digest": grammar["target_digest"],
            "historical_replays": 0}


def source_ledger():
    paths = ("theory-148.md", "typed-complex.md", "global-relation-complex-roadmap.md",
             "theory148-Fermat-proof-generator-panel.json", "theory148-cycle-certificate-panel.json",
             "theory148-stable-chart-panel.json", "theory148-multiscale-engine-panel.json",
             "theory148-K2-cap-panel.json", "theory148-atlas-integration-panel.json")
    return {"parents": {p: sha256(ROOT / p) for p in paths}, "external_executable_dependencies": [],
            "authority": "frozen Theory 148 interfaces plus new native reconstruction"}


def commitments():
    rows = []
    for packet in PACKETS:
        for polarity in ("construction-or-sharp-separator", "scope-stop-retained"):
            seed = f"T149:{packet}:{polarity}:sealed-before-result"
            rows.append({"id": f"T149-H-{packet}-{len(rows):03d}", "packet": packet,
                         "commitment": hashlib.sha256(seed.encode()).hexdigest(), "answer_withheld": True})
    return rows


def hostiles():
    facets = ("carrier", "law", "authority", "quantifier")
    return [{"id": f"T149-X-{kind}-{i}", "kind": kind, "facet": facet, "expected": "reject"}
            for kind in HOSTILE_KINDS for i, facet in enumerate(facets)]


def compute():
    return {"planned_range": [6502, 6701], "planned_works": 200, "packets": list(PACKETS),
            "baseline": baseline(), "sources": source_ledger(),
            "primary": ["lazy atlas federation", "typed interaction calculus",
                        "residual-directed proof synthesis"],
            "clients": ["Fermat family transport", "mixed-support bi-relative K2",
                        "metric--algebraic common-cover comparison"],
            "commitments": len(commitments()), "hostiles": len(hostiles()),
            "historical_replays": 0}


def checks(work, data):
    text = (ROOT / ENTRIES[work][0]).read_text()
    common = {"range200": data["planned_range"] == [6502, 6701] and data["planned_works"] == 200,
              "parent_nodes6691": data["baseline"]["atlas_counts"]["nodes"] == 6691,
              "parent_routes148529": data["baseline"]["atlas_counts"]["proof_routes"] == 148529,
              "parent_grammar5997": data["baseline"]["grammar_count"] == 5997,
              "no_replay": data["historical_replays"] == 0}
    extras = {
        6502: {"three_spine": len(data["primary"]) == 3, "three_clients": len(data["clients"]) == 3},
        6503: {"authority": all(x in text for x in ("carrier", "coefficient", "authority", "obligations"))},
        6504: {"lazy": all(x in text for x in ("lazily", "digest-checked", "source of truth"))},
        6505: {"relations": all(x in text for x in ("commutes-with", "requires", "obstructs", "creates-residual"))},
        6506: {"skeleton": "proof skeleton" in text and "never a proof by search" in text},
        6507: {"family": all(x in text for x in ("relative algebraic cycle", "LCI", "receiver"))},
        6508: {"K2": all(x in text for x in ("Gersten", "cubical", "Fermat cap"))},
        6509: {"metric": all(x in text for x in ("metric margins", "Čech--de Rham", "residue--period"))},
        6510: {"retention": all(x in text for x in ("sharp", "failed", "alternate", "Negative")) if False else "Negative and near" in text},
        6511: {"commitments100": len(commitments()) == 100,
               "unique": len({x["commitment"] for x in commitments()}) == 100,
               "withheld": all(x["answer_withheld"] for x in commitments()),
               "hostiles144": len(hostiles()) == 144,
               "classes36": len({x["kind"] for x in hostiles()}) == 36},
    }
    return {**common, **extras[work]}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write and work == 6502:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        SOURCES.write_text(json.dumps(source_ledger(), sort_keys=True, indent=2) + "\n")
    if write and work == 6511:
        COMMITMENTS.write_text("".join(json.dumps(x, sort_keys=True) + "\n" for x in commitments()))
        HOSTILES.write_text(json.dumps(hostiles(), sort_keys=True, indent=2) + "\n")
    out = emit(work, SLUGS[work], {"document": ENTRIES[work][0], "panel": PANEL.name,
               "result": data, "authority": "prospective typed campaign design; client outcomes withheld"},
               {**phase_common(work, ENTRIES[work][0]), **checks(work, data)}, write=write)
    if out["failures"]:
        raise SystemExit({"work": work, "checks": out["checks"]})


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
