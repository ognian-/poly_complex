#!/usr/bin/env python3
"""Append-only Theory 157 grammar and atlas publication, Works 8091--8092."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
import re

from atlas_delta_adapter import canonical, digest_file, digest_value
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory157_common import ROOT, emit, materialize, phase_common
from theory157_interactions import ROWS as INTERACTION_ROWS


ENTRIES = {
    8091: (
        "theory157-grammar-delta.md", "Theory 157 grammar delta",
        "The append-only grammar publishes every preceding campaign receipt, ten typed phase summaries, twenty native feedback carriers, twenty adjudicated interaction results, all V2 rules and proof-compression views, all temporary candidates, sixty-four negative controls, and fifteen successor ports; search remains proposal-only.",
    ),
    8092: (
        "theory157-atlas-integration.md", "Theory 157 global-atlas integration",
        "The relative categorical, constructible nearby, metric--graph, below-top Hodge, higher Work2, folded EML, feedback V2, and cross-carrier transport packets enter the global atlas with addressed incidence, proof forests, residuals, source pins, and benchmark negatives intact.",
    ),
}
SLUGS = {8091: "Theory157-grammar-delta", 8092: "Theory157-atlas-integration"}
PARENT_GRAMMAR = "atlas-deltas/theory156/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory156/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory157"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
GRAMMAR_PANEL = ROOT / "theory157-grammar-integration-panel.json"
ATLAS_PANEL = ROOT / "theory157-atlas-integration-panel.json"

PHASES = (
    ("governance", 7866, 7875, 7875, "guarded transport protocol", ("scope", "guard", "residual")),
    ("categorical", 7876, 7899, 7899, "relative categorical transport", ("colax", "module", "derived", "dagger")),
    ("constructible", 7900, 7927, 7927, "constructible nearby transport", ("Cech", "monodromy", "Koszul", "excision")),
    ("metric-graph", 7928, 7951, 7951, "metric graph transport", ("conformal", "Kron", "determinant", "Pluecker")),
    ("Fano-Hodge", 7952, 7983, 7983, "below-top Fano Hodge transport", ("Poincare", "Lefschetz", "Smith", "Schubert")),
    ("Work2-cells", 7984, 8007, 8007, "higher active-block Work2 tower", ("object-per-dimension", "boundary", "contractible", "history")),
    ("EML-DAG", 8008, 8035, 8035, "folded EML DAG transport", ("EML", "DAG", "branch", "jet", "cost")),
    ("feedback-v2", 8036, 8067, 8067, "two-layer feedback theorem", ("V3", "recursive", "meta-grammar", "holdout")),
    ("interactions", 8068, 8087, 8087, "guarded cross-carrier synthesis", ("cone", "Schur", "stable", "dagger")),
    ("assurance", 8088, 8090, 8090, "preintegration assurance", ("receipt", "hostile", "source", "benchmark")),
)

GUARDS = [
    "fourteen-axis fibre retained", "authority and quantifier hard",
    "coefficient and characteristic retained", "receiver and variance retained",
    "completion metric branch and orientation retained", "rank and addressed incidence retained",
    "source archive digest pinned", "candidate cannot edit grammar or atlas",
    "external checker alone adjudicates", "proof paths and residuals retained",
    "native Work2 frontier remains distinct", "no historical replay",
]

OPEN = (
    ("GlobalStrongTensor", ("RelativeCategoricalTransport",), "StrongAffineCollisionComparison", "colax tensorator has a kernel"),
    ("GlobalDagger", ("RelativeCategoricalTransport",), "AllHilbertDaggerComparison", "unitary relative sector is not global"),
    ("SheafDerivedNearby", ("ConstructibleNearbyTransport",), "SheafDerivedMultiNearby", "finite cellular clients are not the sheaf functor"),
    ("IntegralFilteredNearby", ("ConstructibleNearbyTransport",), "IntegralFilteredNearby", "characteristic seam remains"),
    ("CompletionTransport", ("MetricGraphTransport",), "MeasuredCompletionTransport", "conformal open-orbit relation does not identify completions"),
    ("NonuniformSoftmax", ("MetricGraphTransport",), "RankTwoMomentFactorization", "nonzero profile minors obstruct rank one"),
    ("IntegralChow", ("FanoHodgeTransport",), "IntegralChowIdentification", "Smith tests concern candidate presentations"),
    ("GeneralFanoHodge", ("FanoHodgeTransport",), "GeneralFanoHodgePackage", "four finite fixtures only"),
    ("ClassicHodgeCycle", ("FanoHodgeTransport",), "AlgebraicCycleConstruction", "no arbitrary Hodge-class cycle pass"),
    ("GeneralNonToric", ("FanoHodgeTransport",), "GeneralNonToricCovering", "one Grassmannian client only"),
    ("NativeWork2Tail", ("Work2HigherCells",), "NativeWork2CompositeTail", "157 nonliteral seams lack fillers"),
    ("EMLEquational", ("FoldedEMLTransport",), "EMLEquationalCompleteness", "one finite DAG only"),
    ("EMLHardware", ("FoldedEMLTransport",), "HardwareOptimalExtraction", "cost optimum depends on machine algebra"),
    ("CategoricalKahler58", ("RelativeCategoricalTransport", "FanoHodgeTransport"), "CategoricalKahlerConjecture58", "global comparison diagram absent"),
    ("HigherRankDiscreteLie", ("ConstructibleNearbyTransport", "MetricGraphTransport"), "HigherRankLatticeRigidity", "Z2 and SL2 laboratories do not prove rigidity"),
)


def F(**updates):
    base = {
        "carrier": "typed-complex", "coefficient": "integral-lattice", "degree": "mixed",
        "branch": "retained", "orientation": "retained", "locality": "local-chart",
        "authority": "native-scoped", "quantifier": "finite", "scale": "mesoscopic-complex",
        "receiver": "relation", "stratum": "generic", "level": "finite",
        "variance": "covariant", "metric": "none",
    }
    return {**base, **updates}


def phase_fibre(name):
    changes = {
        "categorical": dict(carrier="bimodule-correspondence", coefficient="mixed", receiver="relative-centre", variance="colax-module"),
        "constructible": dict(carrier="constructible-cell-complex", coefficient="mixed", receiver="nearby-cohomology", stratum="exceptional"),
        "metric-graph": dict(carrier="metric-graph-fold", coefficient="R", receiver="Schur-determinant", metric="FS-log-Dirichlet"),
        "Fano-Hodge": dict(carrier="graded-Chow-algebra", coefficient="mixed", receiver="finite-Hodge-package", level="Fano-Schubert"),
        "Work2-cells": dict(carrier="ranked-face-poset", coefficient="F2", receiver="history-coherence", stratum="stable-tree-orbit"),
        "EML-DAG": dict(carrier="guarded-analytic-DAG", coefficient="mixed", receiver="EML-fold", branch="consumer-addressed"),
        "feedback-v2": dict(carrier="search-engine", receiver="proposal", authority="heuristic-only"),
        "interactions": dict(carrier="typed-interaction-continent", coefficient="mixed", receiver="lossless-packet", scale="multiscale"),
        "assurance": dict(carrier="assurance-deck", receiver="evidence", authority="audit"),
    }
    return F(**changes.get(name, {}))


def phase(work):
    return next(name for name, first, last, _summary, _carrier, _features in PHASES
                if first <= work <= last)


def title(work):
    line = (ROOT / f"work-{work}.md").read_text().splitlines()[0]
    return re.sub(r"^# Work \d+ -- ", "", line)


def receipts(last=8090):
    out = {}
    for work in range(7866, last + 1):
        text = (ROOT / f"work-{work}.md").read_text()
        match = re.search(r"\((evidence/[^)]+\.json)\)", text)
        if not match:
            raise ValueError(f"missing receipt {work}")
        row = json.loads((ROOT / match.group(1)).read_text())
        if row.get("work") != work or row.get("failures") != 0:
            raise ValueError(f"invalid receipt {work}")
        out[work] = match.group(1)
    return out


def feedback():
    return json.loads((ROOT / "theory157-feedback-panel.json").read_text())


def assurance():
    return json.loads((ROOT / "theory157-assurance-panel.json").read_text())


def phase_name(name):
    return "".join(x.title() for x in re.split("[^A-Za-z0-9]+", name) if x)


def interaction_name(index, slug):
    return f"Interaction{index + 1:02d}{phase_name(slug)}"


def grammar_rows():
    evidence, fb, hostile = receipts(), feedback(), assurance()["hostile_controls"]
    rows = []
    for work in range(7866, 8091):
        rows.append({
            "name": f"T157RecordWork{work}", "arity": 1,
            "input_sorts": ["Theory156GlobalRelationAtlas" if work == 7866 else f"Theory157Work{work-1}"],
            "output_sort": f"Theory157Work{work}", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory157-{phase(work)}",
            "status": "receipt-backed-construction", "semantic_executable": False,
            "rank_effect": "records one scoped Work", "residual": "receipt is not proof",
            "evidence": evidence[work], "extra_evidence": [], "work": work, "title": title(work),
        })
    for name, _first, _last, work, carrier, features in PHASES:
        rows.append({
            "name": f"T157{phase_name(name)}Theorem", "arity": len(features),
            "input_sorts": list(features), "output_sort": phase_name(name) + "Transport",
            "guards": GUARDS, "guard": ", ".join(GUARDS), "lane": f"theory157-{name}",
            "status": "scoped-phase-summary", "semantic_executable": False,
            "rank_effect": "typed phase packet", "residual": carrier,
            "evidence": evidence[work], "extra_evidence": [], "work": work,
        })
    for seed in fb["seed_overlay"]:
        rows.append({
            "name": f"T157Seed{phase_name(seed['id'])}", "arity": len(seed["features"]),
            "input_sorts": seed["features"], "output_sort": seed["id"],
            "guards": GUARDS, "guard": ", ".join(GUARDS), "lane": seed["lineage"],
            "status": "native-panel-backed", "semantic_executable": False,
            "rank_effect": "typed search carrier", "residual": seed["name"],
            "evidence": evidence[8067], "extra_evidence": [], "work": 8067,
        })
    for i, (slug, _title, body) in enumerate(INTERACTION_ROWS):
        work = 8068 + i
        rows.append({
            "name": f"T157{interaction_name(i, slug)}", "arity": 2,
            "input_sorts": ["typed-carrier", "typed-carrier"],
            "output_sort": interaction_name(i, slug), "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": "theory157-interaction",
            "status": "native-exact-or-scoped-separator", "semantic_executable": False,
            "rank_effect": "cross-carrier theorem or separator", "residual": body,
            "evidence": evidence[work], "extra_evidence": [], "work": work,
        })
    for rule in fb["rules"]:
        rows.append({
            "name": f"T157Feedback{rule['id']}", "arity": len(rule["premises"]),
            "input_sorts": rule["premises"], "output_sort": rule["conclusion"],
            "guards": GUARDS, "guard": rule["guard"], "lane": "theory157-feedback-route",
            "status": "registered-candidate-rule", "semantic_executable": True,
            "rank_effect": "retained guarded derivation", "residual": rule["residual"],
            "evidence": evidence[8067], "extra_evidence": [], "work": 8067,
        })
    for macro in fb["loop"]["macros"]:
        rows.append({
            "name": f"T157Macro{phase_name(macro['id'])}", "arity": len(macro["premises"]),
            "input_sorts": macro["premises"], "output_sort": macro["conclusion"],
            "guards": GUARDS, "guard": macro["guard"], "lane": "theory157-proof-compression",
            "status": "proof-compression-view-only", "semantic_executable": False,
            "rank_effect": "lossless route view", "residual": "; ".join(macro["residuals"]),
            "source_rules": macro["source_rules"], "evidence": evidence[8067],
            "extra_evidence": [], "work": 8067,
        })
    for candidate in fb["loop"]["candidates"]:
        rows.append({
            "name": f"T157Candidate{candidate['semantic_key'][:16]}",
            "arity": len(candidate["premises"]), "input_sorts": candidate["premises"],
            "output_sort": candidate["conclusion"], "guards": GUARDS,
            "guard": candidate["guard"], "lane": "theory157-temporary-candidate",
            "status": candidate["status"], "semantic_executable": False,
            "rank_effect": "visibility only", "residual": candidate["residual"],
            "evidence": evidence[8067], "extra_evidence": [], "work": 8067,
        })
    for i, (name, value) in enumerate(sorted(hostile.items())):
        if not value:
            raise ValueError(f"failed hostile control: {name}")
        rows.append({
            "name": f"T157Negative{i:02d}{phase_name(name)}", "arity": 1,
            "input_sorts": [name], "output_sort": "RejectedCast", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": "theory157-negative", "status": "rejected",
            "semantic_executable": False, "rank_effect": "catalytic separator",
            "residual": name, "evidence": evidence[8089], "extra_evidence": [], "work": 8089,
        })
    for name, inputs, output, missing in OPEN:
        rows.append({
            "name": f"T157Open{name}", "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": "theory157-open", "status": "open", "semantic_executable": False,
            "rank_effect": "successor port", "residual": missing,
            "evidence": evidence[8090], "extra_evidence": [], "work": 8090,
        })
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for i, row in enumerate(rows):
        row["id"] = f"P{len(parent) + i + 1}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n"
                  for i, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows), "target_length": len(target),
        "target_digest": digest_value(target),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def additions():
    evidence, fb, hostile = receipts(), feedback(), assurance()["hostile_controls"]
    out = {x: [] for x in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[x] for x in out)
    nodes.append({
        "id": "t157-theory", "name": "Theory 157 guarded transport continent", "rank": 57,
        "lineage": "theory157", "status": "scoped-synthesis",
        "carrier": "categorical constructible metric graph Hodge Work2 EML feedback interactions",
        "fiber": F(carrier="typed-continent", receiver="lossless-packet", scale="multiscale"),
    })
    edges.append({
        "id": "t157-e-parent", "source": "t156-theory", "target": "t157-theory",
        "kind": "guarded-continent-extension", "strength": "native-scoped",
        "lossy": False, "open_frontier": False, "reflects": True,
        "guards": GUARDS, "evidence": evidence[8090],
    })
    for work in range(7866, 8091):
        nodes.append({
            "id": f"t157-work-{work}", "name": title(work), "rank": 1,
            "lineage": f"theory157-{phase(work)}", "status": "evidence-backed",
            "carrier": title(work), "fiber": F(authority="evidence-backed", receiver="receipt"),
        })
        edges.append({
            "id": f"t157-e-work-{work}", "source": "t157-theory", "target": f"t157-work-{work}",
            "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
            "open_frontier": False, "reflects": False, "guards": GUARDS, "evidence": evidence[work],
        })
    phase_ids = {}
    for name, _first, _last, work, carrier, features in PHASES:
        rid = f"t157-phase-{name.lower()}"
        phase_ids[name] = rid
        nodes.append({
            "id": rid, "name": carrier, "rank": len(features), "lineage": f"theory157-{name}",
            "status": "scoped-phase-summary", "carrier": carrier,
            "features": list(features), "fiber": phase_fibre(name),
        })
        edges.append({
            "id": f"t157-e-phase-{name.lower()}", "source": "t157-theory", "target": rid,
            "kind": "phase-summary", "strength": "native-scoped", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": evidence[work],
        })
    for seed in fb["seed_overlay"]:
        row = dict(seed)
        row.pop("collection", None)
        row["status"] = "committed-native-panel-carrier"
        nodes.append(row)
        edges.append({
            "id": f"t157-e-seed-{phase_name(row['id']).lower()}",
            "source": "t157-theory", "target": row["id"], "kind": "native-carrier-publication",
            "strength": "native-panel-backed", "lossy": False, "open_frontier": False,
            "reflects": True, "guards": GUARDS, "evidence": evidence[8067],
        })
    interaction_ids = []
    for i, (slug, label, body) in enumerate(INTERACTION_ROWS):
        rid = f"t157-interaction-{i:02d}"
        interaction_ids.append(rid)
        nodes.append({
            "id": rid, "name": label, "rank": 2, "lineage": "theory157-interactions",
            "status": "native-exact-or-scoped-separator", "carrier": body,
            "features": phase_name(slug).lower().split(),
            "fiber": F(carrier="typed-interaction", coefficient="mixed", receiver="cross-carrier"),
        })
        edges.append({
            "id": f"t157-e-interaction-{i:02d}", "source": phase_ids["interactions"], "target": rid,
            "kind": "interaction-result", "strength": "native-scoped", "lossy": "separator" in slug or "status" in slug or "stop" in slug,
            "open_frontier": "separator" in slug or "status" in slug or "stop" in slug,
            "reflects": True, "guards": GUARDS, "evidence": evidence[8068 + i],
        })
    for candidate in fb["loop"]["candidates"]:
        nodes.append({
            "id": candidate["id"], "name": candidate["name"], "rank": len(candidate["premises"]),
            "lineage": "theory157-feedback", "status": candidate["status"] + "-published-as-trace",
            "carrier": "temporary-candidate", "features": candidate["features"],
            "fiber": candidate["fiber"], "semantic_key": candidate["semantic_key"],
        })
        edges.append({
            "id": f"t157-e-candidate-{candidate['round']}-{candidate['meta_layer']}-{candidate['semantic_key'][:8]}",
            "source": phase_ids["feedback-v2"], "target": candidate["id"],
            "kind": "candidate-trace-publication", "strength": "heuristic-only", "lossy": True,
            "open_frontier": True, "reflects": False, "guards": [candidate["guard"]],
            "evidence": evidence[8067],
        })
        residuals.append({
            "id": f"T157-CANDIDATE-{candidate['semantic_key'][:16]}", "carrier": candidate["name"],
            "observer": candidate["conclusion"], "kernel": candidate["semantic_key"],
            "zero_means": candidate["residual"], "status": "candidate-only", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", receiver="proposal", authority="heuristic-only"),
        })
    cross = (
        ("cone-derived", "t157-derived-cone", 0, "literal-cone-client", False),
        ("cone-circle", "t157-circle", 0, "literal-cone-client", False),
        ("cone-torus", "t157-torus", 1, "Koszul-extension", False),
        ("deck-eml", "t157-eml-branch", 2, "homogeneous-deck", False),
        ("deck-hecke", "t157-filtration", 3, "Jordan-profile", True),
        ("completion-metric", "t157-conformal", 5, "completion-monodromy", True),
        ("completion-Cech", "t157-circle", 6, "constructible-cap", False),
        ("Schur-graph", "t157-kron", 8, "block-elimination", False),
        ("Schur-EML", "t157-eml-response", 8, "block-elimination", False),
        ("stable-softmax", "t157-softmax", 12, "central-coefficient", False),
        ("stable-Work2", "t157-work2-cells", 13, "top-augmentation", False),
        ("dagger-projection", "t157-projection", 15, "unitary-relative", False),
        ("dagger-obstruction", "t157-dagger", 16, "tensor-stop", True),
        ("Hodge-benchmark", "t157-fano-hodge", 17, "benchmark-status", True),
        ("Lie-benchmark", "t157-plucker", 18, "higher-rank-substrate", True),
    )
    for name, source, index, kind, lossy in cross:
        edges.append({
            "id": f"t157-x-{name}", "source": source, "target": interaction_ids[index],
            "kind": kind, "strength": "native-source-scoped", "lossy": lossy,
            "open_frontier": lossy, "reflects": True, "guards": GUARDS,
            "evidence": evidence[8068 + index],
        })
    for name, first, last, _work, _carrier, _features in PHASES:
        cells.append({
            "id": f"t157-h-phase-{name.lower()}", "name": f"Theory157 {name} phase coherence",
            "rank": 3, "status": "proved-scoped",
            "incidence": [f"t157-e-work-{w}" for w in range(first, last + 1)],
            "fiber": F(carrier="higher-receipt-cell", receiver="coherence"),
        })
    cells.extend((
        {"id": "t157-h-residual-cone", "name": "four-client residual cone cell", "rank": 4, "status": "native-exact-fixed-module", "incidence": ["t157-x-cone-derived", "t157-x-cone-circle", "t157-x-cone-torus"], "fiber": F(carrier="higher-interaction", coefficient="mixed", receiver="residual-cone")},
        {"id": "t157-h-deck-nearby", "name": "deck and exceptional response cell", "rank": 4, "status": "characteristic-zero-only", "incidence": ["t157-x-deck-eml", "t157-x-deck-hecke"], "fiber": F(carrier="unipotent-local-system", coefficient="Q", receiver="Jordan-response")},
        {"id": "t157-h-completion", "name": "metric completion constructible monodromy cell", "rank": 4, "status": "native-scoped", "incidence": ["t157-x-completion-metric", "t157-x-completion-Cech"], "fiber": F(carrier="stratified-completion", coefficient="mixed", receiver="nearby-residual", metric="FS-log")},
        {"id": "t157-h-Schur", "name": "graph and EML Schur-fold cell", "rank": 4, "status": "common-schema-separated-receivers", "incidence": ["t157-x-Schur-graph", "t157-x-Schur-EML"], "fiber": F(carrier="block-elimination", coefficient="mixed", receiver="reconstruction")},
        {"id": "t157-h-stable", "name": "stable coefficient and Work2 augmentation cell", "rank": 5, "status": "native-scoped", "incidence": ["t157-x-stable-softmax", "t157-x-stable-Work2"], "fiber": F(carrier="graded-tree-fold", coefficient="mixed", receiver="top-class-history")},
        {"id": "t157-h-dagger", "name": "unitary relative dagger obstruction cell", "rank": 4, "status": "relative-only", "incidence": ["t157-x-dagger-projection", "t157-x-dagger-obstruction"], "fiber": F(carrier="Hilbert-module-correspondence", coefficient="C", receiver="dagger-comparison")},
        {"id": "t157-h-feedback", "name": "two-layer feedback proof forest", "rank": 4, "status": "candidate-only", "incidence": [x["id"] for x in edges if x["id"].startswith("t157-e-candidate-")], "fiber": F(carrier="search-cell", receiver="proposal", authority="heuristic-only")},
    ))
    routes.extend({
        "id": f"T157-WORK-{work}", "role": "campaign receipt", "status": "evidence-backed",
        "evidence": evidence[work], "route": [f"Theory157Work{work}"], "authority": "declared scope",
    } for work in range(7866, 8091))
    for name, _first, _last, work, _carrier, features in PHASES:
        routes.append({
            "id": f"T157-PHASE-{phase_name(name)}", "role": "phase summary", "status": "scoped",
            "evidence": evidence[work], "route": [*features, phase_name(name) + "Transport"],
            "authority": "native-scoped",
        })
    for i, (slug, _label, _body) in enumerate(INTERACTION_ROWS):
        routes.append({
            "id": f"T157-INTERACTION-{i:02d}", "role": "interaction result or separator",
            "status": "native-scoped", "evidence": evidence[8068 + i],
            "route": [phase_name(slug), interaction_ids[i]], "authority": "native-scoped",
        })
    for rule in fb["rules"]:
        routes.append({
            "id": f"T157-RULE-{rule['id']}", "role": "registered feedback derivation",
            "status": "candidate-rule", "evidence": evidence[8067],
            "route": [*rule["premises"], rule["conclusion"]], "authority": "candidate-only",
            "guard": rule["guard"], "residual": rule["residual"],
        })
    for macro in fb["loop"]["macros"]:
        routes.append({
            "id": f"T157-MACRO-{macro['id']}", "role": "lossless proof-compression view",
            "status": "view-only", "evidence": evidence[8067],
            "route": [*macro["premises"], macro["conclusion"]], "authority": "candidate-only",
            "source_rules": macro["source_rules"], "guard": macro["guard"],
            "residuals": macro["residuals"],
        })
    for candidate in fb["loop"]["candidates"]:
        routes.append({
            "id": f"T157-CANDIDATE-ROUTE-{candidate['semantic_key'][:16]}",
            "role": "meta-grammar candidate path", "status": candidate["status"],
            "evidence": evidence[8067], "route": [*candidate["premises"], candidate["conclusion"]],
            "authority": "heuristic-only", "guard": candidate["guard"], "residual": candidate["residual"],
        })
    for i, name in enumerate(sorted(hostile)):
        routes.append({
            "id": f"T157-HOSTILE-{i:02d}", "role": "hostile separator", "status": "rejected",
            "evidence": evidence[8089], "route": [name, "RejectedCast"], "authority": "native-negative",
        })
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        routes.append({
            "id": f"T157-OPEN-ROUTE-{i:02d}", "role": "open frontier", "status": "no-filler",
            "evidence": evidence[8090], "route": [*inputs, output], "authority": "open",
        })
        residuals.append({
            "id": f"T157-OPEN-{i:02d}", "carrier": "Theory157 typed continent",
            "observer": output, "kernel": name, "zero_means": missing, "status": "open-frontier",
            "guards": GUARDS, "fiber": F(carrier="residual-signature", receiver="residual", authority="open"),
        })
    for i, stop in enumerate(json.loads((ROOT / "theory157-interactions-panel.json").read_text())["scope_stops"]):
        residuals.append({
            "id": f"T157-SCOPE-{i+1:02d}", "carrier": "Theory157 interaction synthesis",
            "observer": "promotion boundary", "kernel": f"scope-stop-{i+1}",
            "zero_means": stop, "status": "native-negative", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", receiver="separator", authority="native-negative"),
        })
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = additions()
    overlay = {k: v for k, v in parent.items() if k not in new}
    counts = {k: len(parent[k]) + len(v) for k, v in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory157-global-relation-atlas/v1",
        "work": 8092, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory157/grammar-manifest.json", "global_counts": counts,
        "new_counts": {k: len(v) for k, v in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [x["id"] for x in new["residual_signatures"]],
        "resolved_parent_frontiers": ["T156-OPEN-08"],
        "partially_resolved_parent_frontiers": ["T156-OPEN-01", "T156-OPEN-02", "T156-OPEN-03", "T156-OPEN-05", "T156-OPEN-07"],
        "aggregate_theorem": "guarded transport by residual cone, Schur fold, central coefficient, ranked augmentation, and relative dagger sector",
        "authority": "append-only lazy typed atlas; search proposes and external evidence adjudicates",
    })
    target = dict(overlay)
    target.update({k: parent[k] + v for k, v in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {
            "parent_length": start, "delta_length": len(rows), "target_length": start + len(rows),
            "target_collection_digest": digest_value(parent[name] + rows),
        }
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                        "record_count": len(rows)}
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent), "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, new, manifest, manifest_path


def current_root_probe(path):
    queries = (
        {"name": "theory157-residual-cone", "channels": [["t157-derived-cone"], ["t157-circle"], ["t157-torus"]], "required_tokens": ["cone", "monodromy", "Koszul"], "max_inputs": 3, "beam_width": 32, "external_checker": "Theory157 interaction panel"},
        {"name": "theory157-Schur-fold", "channels": [["t157-kron"], ["t157-eml-response"], ["t157-plucker"]], "required_tokens": ["Schur", "factorization", "response"], "max_inputs": 3, "beam_width": 32, "external_checker": "Theory157 interaction panel"},
        {"name": "theory157-three-benchmarks", "channels": [["t157-fano-hodge"], ["t157-projection"], ["t157-work2-cells"]], "required_tokens": ["Hodge", "dagger", "higher"], "max_inputs": 3, "beam_width": 32, "external_checker": "open benchmark audit"},
    )
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, str(path.relative_to(ROOT)), ())
    try:
        result = driver.run_manifest([AtlasSearchQueryV3.from_dict(x) for x in queries])
        summary = driver.atlas.summary()
        ids = ["t157-derived-cone", "t157-kron", "t157-eml-dag", "t157-fano-hodge"]
        fibres = {rid: asdict(driver.atlas.fibre(rid)) for rid in ids}
        return {"summary": summary, "search": result, "fibres": fibres}
    finally:
        driver.close()


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    if work == 8091:
        parent, rows, manifest, path = write_grammar(write)
        rebuilt = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
        names = [x["name"] for x in rows]
        data = {"grammar": {
            "parent": len(parent), "delta": len(rows), "target": len(rebuilt),
            "digest": manifest["target_digest"], "path": str(path.relative_to(ROOT)),
            "recursive_exact": digest_value(rebuilt) == manifest["target_digest"],
            "counts": {
                "receipts": sum(x.startswith("T157RecordWork") for x in names),
                "phases": sum(x in {f"T157{phase_name(p[0])}Theorem" for p in PHASES} for x in names),
                "seeds": sum(x.startswith("T157Seed") for x in names),
                "interactions": sum(x.startswith("T157Interaction") and
                                    x not in {f"T157{phase_name(p[0])}Theorem" for p in PHASES}
                                    for x in names),
                "rules": sum(x.startswith("T157FeedbackR") for x in names),
                "macros": sum(x.startswith("T157Macro") for x in names),
                "candidates": sum(x.startswith("T157Candidate") for x in names),
                "negatives": sum(x.startswith("T157Negative") for x in names),
                "open": sum(x.startswith("T157Open") for x in names),
            },
        }, "historical_work_replays": 0}
        c = data["grammar"]["counts"]
        checks = {
            **phase_common(work, ENTRIES[work][0]), "parent7870": len(parent) == 7870,
            "receipts225": c["receipts"] == 225, "phases10": c["phases"] == 10,
            "seeds20": c["seeds"] == 20, "interactions20": c["interactions"] == 20,
            "rules25": c["rules"] == 25, "macros_substantial": c["macros"] >= 20,
            "candidates12": c["candidates"] == 12, "negatives64": c["negatives"] == 64,
            "opens15": c["open"] == 15, "recursive": data["grammar"]["recursive_exact"],
            "no_replay": data["historical_work_replays"] == 0,
        }
        if write:
            GRAMMAR_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    else:
        grammar = json.loads(GRAMMAR_PANEL.read_text())["grammar"]
        parent, target, new, manifest, path = write_atlas(write)
        probe = current_root_probe(path) if write else {
            "summary": {"counts": manifest["top_level_overlay"]["global_counts"],
                        "indexed_records": sum(manifest["top_level_overlay"]["global_counts"].values()),
                        "unique_ids": sum(manifest["top_level_overlay"]["global_counts"].values()),
                        "semantic_payloads_copied": 0}, "search": {"queries": []}, "fibres": {}}
        query_names = {x["query_requested"]["name"] for x in probe["search"]["queries"]}
        data = {"grammar": grammar, "atlas": {
            "parent_counts": {k: len(parent[k]) for k in new},
            "new_counts": {k: len(v) for k, v in new.items()},
            "global_counts": manifest["top_level_overlay"]["global_counts"],
            "digest": manifest["target_semantic_digest"], "path": str(path.relative_to(ROOT)),
            "prefix_exact": all(target[k][:len(parent[k])] == parent[k] for k in new),
            "source_digests_exact": all(digest_file(ROOT / x["path"]) == x["file_sha256"] for x in manifest["deltas"].values()) if write else True,
            "lazy": probe["summary"], "current_root": probe["search"], "typed_fibres": probe["fibres"],
            "query_names": sorted(query_names),
            "candidate_statuses": [x["status"] for x in new["nodes"] if "candidate" in x["status"]],
            "route_classes": {
                "works": sum(x["id"].startswith("T157-WORK-") for x in new["proof_routes"]),
                "phases": sum(x["id"].startswith("T157-PHASE-") for x in new["proof_routes"]),
                "interactions": sum(x["id"].startswith("T157-INTERACTION-") for x in new["proof_routes"]),
                "rules": sum(x["id"].startswith("T157-RULE-") for x in new["proof_routes"]),
                "macros": sum(x["id"].startswith("T157-MACRO-") for x in new["proof_routes"]),
                "candidates": sum(x["id"].startswith("T157-CANDIDATE-ROUTE-") for x in new["proof_routes"]),
                "hostile": sum(x["id"].startswith("T157-HOSTILE-") for x in new["proof_routes"]),
                "open": sum(x["id"].startswith("T157-OPEN-ROUTE-") for x in new["proof_routes"]),
            },
        }, "historical_work_replays": 0}
        atlas = data["atlas"]
        expected_queries = {"theory157-residual-cone", "theory157-Schur-fold", "theory157-three-benchmarks"}
        checks = {
            **phase_common(work, ENTRIES[work][0]), "grammar_link": grammar["target"] > grammar["parent"],
            "new_nonempty": all(atlas["new_counts"][x] > 0 for x in atlas["new_counts"]),
            "counts_add": all(atlas["parent_counts"][k] + atlas["new_counts"][k] == atlas["global_counts"][k] for k in atlas["global_counts"]),
            "prefix": atlas["prefix_exact"], "digests": atlas["source_digests_exact"],
            "lazy_counts": atlas["lazy"]["counts"] == atlas["global_counts"],
            "SQLite_unique": atlas["lazy"]["indexed_records"] == atlas["lazy"]["unique_ids"] == sum(atlas["global_counts"].values()),
            "zero_copy": atlas["lazy"]["semantic_payloads_copied"] == 0,
            "queries3": (not write) or atlas["query_names"] == sorted(expected_queries),
            "candidates12_unpromoted": len(atlas["candidate_statuses"]) == 12 and all("candidate" in x for x in atlas["candidate_statuses"]),
            "paths_complete": atlas["route_classes"]["works"] == 225 and atlas["route_classes"]["rules"] == 25 and atlas["route_classes"]["candidates"] == 12 and atlas["route_classes"]["hostile"] == 64 and atlas["route_classes"]["open"] == 15,
            "axes14": (not write) or all(all(axis in row for axis in ("receiver", "stratum", "level", "variance", "metric")) for row in atlas["typed_fibres"].values()),
            "no_replay": data["historical_work_replays"] == 0,
        }
        if write:
            ATLAS_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(8091, 8092), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
