#!/usr/bin/env python3
"""Theory 188, Claims 1--16: response/condensed junction governance."""
from __future__ import annotations

import argparse

from theory188_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory188-governance-panel.json"
CHARTER = ROOT / "theory188-campaign-charter.json"
BASELINE = ROOT / "theory188-baseline-commitment.json"
SOURCE = ROOT / "theory188-source-ledger.json"
AUTHORITY = ROOT / "theory188-authority-contract.json"
PARENT_HEAD = "3439ec530fd0c30a1d2ce760462c593632484352"

ROWS = (
    (14321, "campaign-charter", "Theory 188 campaign charter", "The campaign develops the fifth-cyclic and condensed-comparison junctions, their completed bridge, and a guarded three-axis reflector."),
    (14322, "baseline-freeze", "Theory 188 baseline freeze", "Theory 187 remains the immutable append-only parent and no historical Work is replayed."),
    (14323, "fifth-cyclic-source-scope", "Fifth-cyclic response source scope", "External tensor cycles and oriented fundamental classes are developed without identifying their native categorical receivers."),
    (14324, "associahedral-transport-scope", "Associahedral transport scope", "Oriented PL transport compares boundary fundamental classes but not the native face lattices of the simplex and K7."),
    (14325, "condensed-coefficient-scope", "Condensed coefficient source scope", "Finite presentation, dualizability, and perfectness are explicit hypotheses for tensor–limit comparison."),
    (14326, "completed-cyclic-scope", "Completed cyclic-solid source scope", "The u-adic negative-cyclic product is compared with strict-pro and solid receivers only for perfect mixed complexes."),
    (14327, "relaxation-source-scope", "Three-axis relaxation source scope", "Only soft representation, scale, completion, and receiver axes may be relaxed; theorem guards remain frozen."),
    (14328, "benchmark-source-scope", "Benchmark-native source scope", "Every benchmark proposal retains its missing native regulator, geometric, equivariant, or limit-comparison arrow."),
    (14329, "fifth-cyclic-success-gate", "Fifth-cyclic success gate", "Success requires an exact tensor-cycle theorem, representative invariance, filler sensitivity, and an honest K7 comparison residual."),
    (14330, "condensed-success-gate", "Condensed comparison success gate", "Success requires finite-presentation and perfect-complex theorems plus an explicit noncompact coefficient counterexample."),
    (14331, "completed-bridge-success-gate", "Completed bridge success gate", "Success requires a nontrivial mixed-complex client, square-zero truncations, inverse-limit continuity, and solid scope control."),
    (14332, "relaxation-success-gate", "Three-axis reflection success gate", "Success requires debt vectors, blinded ranking, manual adjudication, ablations, and zero hard-axis relaxation."),
    (14333, "native-probe-success-gate", "Native receiver probe success gate", "Success requires exact small clients and explicit refusal to promote local analogues to benchmark theorems."),
    (14334, "halo-success-gate", "Successor halo success gate", "Success requires paired Theory 187/Theory 188 passes, attributed deltas, and unchanged external theorem guards."),
    (14335, "phase-plan", "Theory 188 phase plan", "Two hundred fifty-six Works are partitioned into ten mathematical, discovery, publication, and closure phases."),
    (14336, "governance-synthesis", "Theory 188 governance synthesis", "The campaign tests whether two high-connectivity junctions can produce an exact common bridge and better manual discovery inputs."),
)

PHASES = (
    ("governance", 14321, 14336, 16),
    ("fifth-cyclic-response", 14337, 14376, 40),
    ("condensed-perfect-coefficients", 14377, 14416, 40),
    ("completed-cyclic-solid", 14417, 14448, 32),
    ("three-axis-reflection", 14449, 14480, 32),
    ("native-receiver-probes", 14481, 14512, 32),
    ("successor-benchmark-halo", 14513, 14528, 16),
    ("integration", 14529, 14544, 16),
    ("publication", 14545, 14552, 8),
    ("independent-closure", 14553, 14576, 24),
)


def build():
    parent = load("theory187-actual-closure-panel.json")
    baseline = seal({"schema": "Theory188-baseline-commitment-v1", "parent_theory": 187,
                     "parent_work_range": [14065, 14320], "parent_claims": 256,
                     "parent_head": PARENT_HEAD, "parent_closure_digest": parent["digest"],
                     "historical_work_replays": 0, "append_only": True})
    sources = seal({"schema": "Theory188-source-ledger-v1", "sources": [
        {"id": "Theory173-175-K7", "authority": ["addressed K7 face lattice", "support subcomplexes", "native Work2 incidence"]},
        {"id": "Theory187-five-simplex", "authority": ["oriented 5-simplex", "boundary H4 generator", "native/free/observer filler test"]},
        {"id": "Theory187-negative-cyclic", "authority": ["source negative-cyclic class", "explicit Connes support", "representative debt"]},
        {"id": "CKK-2109.14372", "url": "https://arxiv.org/abs/2109.14372", "authority": ["mixed-complex comparison", "negative-cyclic u-adic product"]},
        {"id": "Loday-associahedra", "url": "https://arxiv.org/abs/math/0212126", "authority": ["convex associahedron realizations"]},
        {"id": "Theory187-solid", "authority": ["profinite free-solid receiver", "finite-free strict-pro comparison", "unbounded-stage obstruction"]},
        {"id": "Clausen-Scholze-Analytic", "url": "https://people.mpim-bonn.mpg.de/scholze/Analytic.pdf", "authority": ["free solid object on profinite sets", "solid tensor receiver"]},
        {"id": "dualizable-tensor-lemma", "authority": ["tensor by a dualizable object preserves limits and colimits"]},
        {"id": "Theory187-halo", "authority": ["blind/conditioned search", "hard-guard freeze", "manual triage"]},
    ], "not_claimed": [
        "a homology generator comparison is a native categorical arrow", "simplex and associahedron face lattices are identical",
        "orientation transport is canonical without a chosen PL map", "the fifth-cyclic tensor class solves categorical Kahler",
        "tensor commutes with products for arbitrary coefficients", "finite-stage truth implies an unbounded perfectoid limit",
        "every mixed complex is perfect", "the cusp bar complex is already proved perfect over the required receiver",
        "solid completion and u-adic completion coincide without hypotheses", "three-axis similarity is proof",
        "a relaxed axis may discharge a hard guard", "any external benchmark conjecture is solved",
    ]})
    authority = seal({"schema": "Theory188-authority-contract-v1",
                      "levels": ["native-exact", "exact-scoped", "source-authorized", "conditional-theorem", "checker-certified", "exact-negative", "proposal-only", "external-open"],
                      "soft_axes": ["representation", "scale", "completion model", "non-native receiver"],
                      "hard_axes": ["algebraicity", "native geometry", "same-object identity", "equivariance", "finite covolume", "arithmeticity", "global tensor-limit validity"],
                      "maximum_soft_relaxations": 3,
                      "promotion_rule": "candidate plus fully discharged debt vector plus receiver-local exact checker",
                      "automatic_promotions": 0,
                      "forbidden": ["homology-is-native", "PL-map-is-face-map", "finite-free-is-arbitrary", "perfect-is-unbounded",
                                    "completion-models-identical", "similarity-is-proof", "soft-debt-hidden", "hard-axis-relaxed",
                                    "local-client-is-global", "external-conjecture-solved"]})
    charter = seal({"schema": "Theory188-campaign-charter-v1", "theory": 188,
                    "work_range": [14321, 14576], "claim_range": [1, 256],
                    "governing_rule": "freeze evidence, not ontology",
                    "fronts": ["fifth-cyclic external response", "K7/simplex orientation transport", "finitely presented condensed coefficients",
                               "perfect and dualizable tensor-limit comparison", "completed negative-cyclic solid bridge",
                               "three-soft-axis recursive reflection", "benchmark-native probes", "paired successor halos"],
                    "phases": [{"name": name, "work_range": [first, last], "claims": claims}
                               for name, first, last, claims in PHASES]})
    checks = {"parent_closed": baseline["parent_work_range"] == [14065, 14320],
              "parent_head_pinned": baseline["parent_head"] == PARENT_HEAD,
              "parent_digest_pinned": len(baseline["parent_closure_digest"]) == 64,
              "work_range_256": charter["work_range"][1] - charter["work_range"][0] + 1 == 256,
              "claim_total_256": sum(row[3] for row in PHASES) == 256, "ten_phases": len(PHASES) == 10,
              "eight_fronts": len(charter["fronts"]) == 8, "nine_sources": len(sources["sources"]) == 9,
              "twelve_nonclaims": len(sources["not_claimed"]) == 12, "four_soft_axes": len(authority["soft_axes"]) == 4,
              "seven_hard_axes": len(authority["hard_axes"]) == 7, "zero_replays": baseline["historical_work_replays"] == 0,
              "zero_promotions": authority["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": "Theory188-governance-panel-v1", "theory": 188,
                            "claim_range": [1, 16], "work_range": [14321, 14336],
                            "charter": {"path": CHARTER.name, "digest": charter["digest"]},
                            "baseline": {"path": BASELINE.name, "digest": baseline["digest"]},
                            "source": {"path": SOURCE.name, "digest": sources["digest"]},
                            "authority": {"path": AUTHORITY.name, "digest": authority["digest"]},
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    return panel, charter, baseline, sources, authority


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write:
        for path, value in zip((PANEL, CHARTER, BASELINE, SOURCE, AUTHORITY), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=1, phase="governance", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
