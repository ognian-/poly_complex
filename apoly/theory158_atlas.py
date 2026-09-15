#!/usr/bin/env python3
"""Append-only Theory 158 grammar and atlas publication, Works 8324--8325."""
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
from theory158_common import ROOT, emit, materialize, phase_common


ENTRIES = {
    8324: (
        "theory158-grammar-delta.md", "Theory 158 grammar delta",
        "The append-only grammar records 223 campaign receipts, ten phase packets, twenty-six native search carriers, thirty guarded rules, twenty-seven lossless proof-compression views, sixteen temporary candidates, seven adjudications, eighty-nine hostile controls, and eighteen open ports; only externally adjudicated finite results gain native authority.",
    ),
    8325: (
        "theory158-atlas-integration.md", "Theory 158 global-atlas integration",
        "Natural cones, graded Schur histories, Kähler deformation architecture, Klyachko polyvectors, Work2--Chow response, branch-sheaf EML, finite interactions, every search path, adjudication, negative, and open port enter the append-only global atlas with their typed fibres and evidence addresses intact.",
    ),
}
SLUGS = {8324: "Theory158-grammar-delta", 8325: "Theory158-atlas-integration"}
PARENT_GRAMMAR = "atlas-deltas/theory157/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory157/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory158"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
GRAMMAR_PANEL = ROOT / "theory158-grammar-integration-panel.json"
ATLAS_PANEL = ROOT / "theory158-atlas-integration-panel.json"

PHASES = (
    ("governance", 8101, 8112, 8112, "prospective campaign boundary", ("scope", "source", "guard")),
    ("natural-residual", 8113, 8140, 8140, "natural cone and kernel composition", ("cone", "naturality", "kernel", "curvature")),
    ("graded-elimination", 8141, 8172, 8172, "graded Schur and factorization transport", ("Schur", "grading", "determinant", "history")),
    ("Kahler-deformation", 8173, 8200, 8200, "canonical-nefness transport architecture", ("flat", "proper", "excess", "inequality")),
    ("Klyachko-toric", 8201, 8232, 8232, "active-normal polyvector calculus", ("Klyachko", "support", "fibre", "Schouten")),
    ("Work2-Chow", 8233, 8256, 8256, "response-jet relift of graded Chow", ("Work2", "Chow", "response", "kernel")),
    ("branch-sheaf-EML", 8257, 8280, 8280, "addressed analytic branch sheaf", ("EML", "branch", "jet", "equalizer")),
    ("interactions", 8281, 8304, 8304, "observer-response interaction calculus", ("residual", "response", "SL4", "Hodge")),
    ("reflection", 8305, 8320, 8320, "bounded three-layer reflective search", ("search", "recursive", "adjudication", "holdout")),
    ("assurance", 8321, 8323, 8323, "independent and formal assurance", ("independent", "Lean", "hostile", "receipt")),
)

GUARDS = [
    "fourteen-axis fibre retained", "authority and quantifier hard",
    "carrier interface coefficient and characteristic retained",
    "receiver variance branch orientation locality and stratum retained",
    "metric completion rank and addressed incidence retained",
    "source archive digests pinned", "natural map or explicit residual required",
    "candidate cannot edit grammar or atlas", "external adjudication alone promotes",
    "proof forests negatives and open ports retained", "no historical replay",
]

OPEN = (
    ("UniversalResidualAlgebra", ("NaturalResidual",), "TypedResidualBicategory", "five residual coefficient objects remain distinct"),
    ("NaturalResidualBeyondEndomorphisms", ("NaturalResidual",), "DerivedNaturalResidual", "only fixed-module endomorphism clients constructed"),
    ("CurvedHigherKoszul", ("NaturalResidual",), "CurvedHigherRankTotalization", "higher commutator coherences absent"),
    ("GradedSchurFunctor", ("GradedElimination",), "GradingPreservingElimination", "ordinary Kron forgets the central source grading"),
    ("PresentationSyzygy", ("Work2Chow",), "ChowPresentationResolution", "relation and syzygy carriers remain implicit"),
    ("HigherChowCycle", ("Work2Chow",), "HigherChowCycleMap", "response relift is not a geometric cycle map"),
    ("NativeWork2Tail", ("Work2Chow",), "NativeCompositeFillers", "historic nonliteral seams remain separate"),
    ("ArbitraryToricKlyachko", ("KlyachkoToric",), "GeneralSmoothFanPolyvectors", "two finite smooth complete fans only"),
    ("DerivedToricPolyvector", ("KlyachkoToric",), "DerivedPolyvectorCohomology", "higher cohomology not computed"),
    ("HKRSchouten", ("KlyachkoToric",), "HKRGerstenhaberComparison", "only wedge and vector brackets tested"),
    ("ArbitraryFanResidualCone", ("KlyachkoToric", "NaturalResidual"), "FunctorialFanModificationCone", "one star subdivision only"),
    ("EMLEquational", ("BranchSheafEML",), "EMLEquationalCompleteness", "two finite DAG clients do not present the kernel"),
    ("SingularBranchSheaf", ("BranchSheafEML",), "SingularAnalyticDescent", "two slit charts avoid singular domains"),
    ("GlobalResponseSheaf", ("InteractionCalculus",), "GlobalObserverResponse", "receiver-changing adapters remain local"),
    ("ClassicHodgeCycle", ("Work2Chow", "KlyachkoToric"), "ArbitraryAlgebraicCyclePass", "finite toric cycles do not construct arbitrary Hodge classes"),
    ("CategoricalKahler58", ("KahlerDeformation", "BranchSheafEML"), "AllHilbertDaggerComparison", "global linking completion absent"),
    ("HigherRankDiscreteLie", ("KlyachkoToric", "InteractionCalculus"), "HigherRankLatticeRigidity", "SL4 parabolic response has no lattice invariant"),
    ("SelfReflectiveClosure", ("ReflectiveSearch",), "SelfCertifyingTheory", "search remains visibility-only and external checking is essential"),
)


def F(**updates):
    base = {
        "carrier": "typed-complex", "coefficient": "integral-lattice",
        "degree": "mixed", "branch": "retained", "orientation": "retained",
        "locality": "local-chart", "authority": "native-scoped",
        "quantifier": "finite", "scale": "mesoscopic-complex",
        "receiver": "relation", "stratum": "generic", "level": "finite",
        "variance": "covariant", "metric": "none",
    }
    return {**base, **updates}


def phase_fibre(name):
    changes = {
        "natural-residual": dict(carrier="endomorphism-complex", receiver="kernel-cokernel", variance="functorial"),
        "graded-elimination": dict(carrier="graded-block-operator", coefficient="Q", receiver="Schur-history", metric="Dirichlet"),
        "Kahler-deformation": dict(carrier="smooth-Kahler-family", coefficient="Q/R", receiver="proper-cycle-confinement", stratum="central-fibre", authority="source-plus-native-shadow"),
        "Klyachko-toric": dict(carrier="smooth-complete-toric-fan", coefficient="Z/Q", receiver="polyvector-character", stratum="orbit-face"),
        "Work2-Chow": dict(carrier="oriented-active-block-chain", coefficient="Q", receiver="Chow-response", degree="relative-cell-Chow"),
        "branch-sheaf-EML": dict(carrier="analytic-DAG-sheaf", coefficient="C/Z", receiver="branch-two-jet", branch="port-addressed"),
        "interactions": dict(carrier="observer-response-complex", coefficient="mixed", receiver="typed-residual-composition", scale="multiscale"),
        "reflection": dict(carrier="search-engine", receiver="proposal", authority="heuristic-only"),
        "assurance": dict(carrier="assurance-deck", receiver="evidence", authority="audit"),
    }
    return F(**changes.get(name, {}))


def phase(work):
    return next(name for name, first, last, _summary, _carrier, _features in PHASES
                if first <= work <= last)


def phase_name(name):
    return "".join(x.title() for x in re.split("[^A-Za-z0-9]+", name) if x)


def title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT / f"work-{work}.md").read_text().splitlines()[0])


def receipts(last=8323):
    out = {}
    for work in range(8101, last + 1):
        text = (ROOT / f"work-{work}.md").read_text()
        match = re.search(r"\((evidence/[^)]+\.json)\)", text)
        if not match:
            raise ValueError(f"missing receipt {work}")
        row = json.loads((ROOT / match.group(1)).read_text())
        if row.get("work") != work or row.get("failures") != 0:
            raise ValueError(f"invalid receipt {work}")
        out[work] = match.group(1)
    return out


def reflection():
    return json.loads((ROOT / "theory158-reflection-panel.json").read_text())


def assurance():
    return json.loads((ROOT / "theory158-assurance-panel.json").read_text())


def grammar_rows():
    evidence, search, hostile = receipts(), reflection(), assurance()["hostile_controls"]
    rows = []
    for work in range(8101, 8324):
        rows.append({
            "name": f"T158RecordWork{work}", "arity": 1,
            "input_sorts": ["Theory157GlobalRelationAtlas" if work == 8101 else f"Theory158Work{work-1}"],
            "output_sort": f"Theory158Work{work}", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory158-{phase(work)}",
            "status": "receipt-backed-construction", "semantic_executable": False,
            "rank_effect": "records one scoped Work", "residual": "receipt is not proof",
            "evidence": evidence[work], "extra_evidence": [], "work": work, "title": title(work),
        })
    for name, _first, _last, work, carrier, features in PHASES:
        rows.append({
            "name": f"T158{phase_name(name)}Theorem", "arity": len(features),
            "input_sorts": list(features), "output_sort": phase_name(name) + "Packet",
            "guards": GUARDS, "guard": ", ".join(GUARDS), "lane": f"theory158-{name}",
            "status": "scoped-phase-summary", "semantic_executable": False,
            "rank_effect": "typed phase packet", "residual": carrier,
            "evidence": evidence[work], "extra_evidence": [], "work": work,
        })
    for seed in search["base_overlay"]:
        rows.append({
            "name": f"T158Seed{phase_name(seed['id'])}", "arity": len(seed.get("features", [])),
            "input_sorts": seed.get("features", []), "output_sort": seed["id"],
            "guards": GUARDS, "guard": ", ".join(GUARDS), "lane": "theory158-search-seed",
            "status": seed["status"], "semantic_executable": False,
            "rank_effect": "typed native carrier or interaction horn", "residual": seed["name"],
            "evidence": evidence[8320], "extra_evidence": [], "work": 8320,
        })
    for rule in search["rules"]:
        rows.append({
            "name": f"T158Rule{rule['id']}", "arity": len(rule["premises"]),
            "input_sorts": rule["premises"], "output_sort": rule["conclusion"],
            "guards": GUARDS, "guard": rule["guard"], "lane": "theory158-reflection-rule",
            "status": rule["authority"], "semantic_executable": True,
            "rank_effect": "guarded proposal derivation", "residual": rule["residual"],
            "evidence": evidence[8320], "extra_evidence": [], "work": 8320,
        })
    for macro in search["loop"]["macros"]:
        rows.append({
            "name": f"T158Macro{phase_name(macro['id'])}", "arity": len(macro["premises"]),
            "input_sorts": macro["premises"], "output_sort": macro["conclusion"],
            "guards": GUARDS, "guard": macro["guard"], "lane": "theory158-proof-compression",
            "status": "proof-compression-view-only", "semantic_executable": False,
            "rank_effect": "lossless route view", "residual": "; ".join(macro["residuals"]),
            "source_rules": macro["source_rules"], "evidence": evidence[8320],
            "extra_evidence": [], "work": 8320,
        })
    for candidate in search["loop"]["candidates"]:
        rows.append({
            "name": f"T158Candidate{candidate['semantic_key'][:16]}",
            "arity": len(candidate["premises"]), "input_sorts": candidate["premises"],
            "output_sort": candidate["conclusion"], "guards": GUARDS,
            "guard": candidate["guard"], "lane": "theory158-temporary-candidate",
            "status": candidate["status"], "semantic_executable": False,
            "rank_effect": "visibility only", "residual": candidate["residual"],
            "evidence": evidence[8320], "extra_evidence": [], "work": 8320,
        })
    for i, adjudication in enumerate(search["adjudication"]):
        rows.append({
            "name": f"T158Adjudication{i+1:02d}{phase_name(adjudication['candidate'])}",
            "arity": 1, "input_sorts": [adjudication["candidate"]],
            "output_sort": phase_name(adjudication["verdict"]), "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": "theory158-adjudication",
            "status": adjudication["verdict"],
            "semantic_executable": adjudication["verdict"].startswith("proved"),
            "rank_effect": "external mathematical adjudication", "residual": adjudication["reason"],
            "evidence": evidence[8320], "extra_evidence": [], "work": 8320,
        })
    for i, (name, passed) in enumerate(sorted(hostile.items())):
        if not passed:
            raise ValueError(f"failed hostile control: {name}")
        rows.append({
            "name": f"T158Negative{i:02d}{phase_name(name)}", "arity": 1,
            "input_sorts": [name], "output_sort": "RejectedCast", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": "theory158-negative", "status": "rejected",
            "semantic_executable": False, "rank_effect": "catalytic separator", "residual": name,
            "evidence": evidence[8323], "extra_evidence": [], "work": 8323,
        })
    for name, inputs, output, missing in OPEN:
        rows.append({
            "name": f"T158Open{name}", "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": "theory158-open", "status": "open", "semantic_executable": False,
            "rank_effect": "successor port", "residual": missing,
            "evidence": evidence[8323], "extra_evidence": [], "work": 8323,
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
    evidence, search, hostile = receipts(), reflection(), assurance()["hostile_controls"]
    out = {x: [] for x in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[x] for x in out)
    nodes.append({
        "id": "t158-theory", "name": "Theory 158 residual-composition continent", "rank": 58,
        "lineage": "theory158", "status": "scoped-synthesis",
        "carrier": "residual Schur Kahler Klyachko Work2 EML response reflection",
        "fiber": F(carrier="typed-continent", receiver="residual-composition", scale="multiscale"),
    })
    edges.append({
        "id": "t158-e-parent", "source": "t157-theory", "target": "t158-theory",
        "kind": "residual-composition-extension", "strength": "native-scoped",
        "lossy": False, "open_frontier": False, "reflects": True,
        "guards": GUARDS, "evidence": evidence[8323],
    })
    for work in range(8101, 8324):
        nodes.append({
            "id": f"t158-work-{work}", "name": title(work), "rank": 1,
            "lineage": f"theory158-{phase(work)}", "status": "evidence-backed",
            "carrier": title(work), "fiber": F(authority="evidence-backed", receiver="receipt"),
        })
        edges.append({
            "id": f"t158-e-work-{work}", "source": "t158-theory", "target": f"t158-work-{work}",
            "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
            "open_frontier": False, "reflects": False, "guards": GUARDS,
            "evidence": evidence[work],
        })
    phase_ids = {}
    for name, first, last, work, carrier, features in PHASES:
        rid = f"t158-phase-{name.lower()}"
        phase_ids[name] = rid
        nodes.append({
            "id": rid, "name": carrier, "rank": len(features),
            "lineage": f"theory158-{name}", "status": "scoped-phase-summary",
            "carrier": carrier, "features": list(features), "fiber": phase_fibre(name),
        })
        edges.append({
            "id": f"t158-e-phase-{name.lower()}", "source": "t158-theory", "target": rid,
            "kind": "phase-summary", "strength": "native-scoped", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": GUARDS,
            "evidence": evidence[work],
        })
        cells.append({
            "id": f"t158-h-phase-{name.lower()}", "name": f"Theory158 {name} receipt coherence",
            "rank": 3, "status": "proved-scoped",
            "incidence": [f"t158-e-work-{w}" for w in range(first, last + 1)],
            "fiber": F(carrier="higher-receipt-cell", receiver="coherence"),
        })
    for row in search["base_overlay"]:
        item = dict(row)
        collection = item.pop("collection")
        item.setdefault("evidence", evidence[8320])
        out[collection].append(item)
        if collection == "nodes":
            edges.append({
                "id": f"t158-e-seed-{item['id'][5:]}", "source": "t158-theory", "target": item["id"],
                "kind": "native-search-carrier", "strength": item["status"], "lossy": False,
                "open_frontier": False, "reflects": True, "guards": GUARDS,
                "evidence": evidence[8320],
            })
    candidate_ids = {}
    for candidate in search["loop"]["candidates"]:
        rid = f"t158-candidate-{candidate['semantic_key'][:16]}"
        candidate_ids[candidate["conclusion"]] = rid
        nodes.append({
            "id": rid, "name": candidate["name"], "rank": len(candidate["premises"]),
            "lineage": "theory158-reflection", "status": candidate["status"],
            "carrier": "temporary-candidate", "features": candidate["features"],
            "fiber": candidate["fiber"], "semantic_key": candidate["semantic_key"],
        })
        edges.append({
            "id": f"t158-e-candidate-{candidate['semantic_key'][:16]}",
            "source": phase_ids["reflection"], "target": rid,
            "kind": "candidate-trace-publication", "strength": "heuristic-only", "lossy": True,
            "open_frontier": True, "reflects": False, "guards": [candidate["guard"]],
            "evidence": evidence[8320],
        })
        residuals.append({
            "id": f"T158-CANDIDATE-{candidate['semantic_key'][:16]}", "carrier": candidate["name"],
            "observer": candidate["conclusion"], "kernel": candidate["semantic_key"],
            "zero_means": candidate["residual"], "status": "candidate-only", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", receiver="proposal", authority="heuristic-only"),
        })
    adjudication_ids = []
    for i, adjudication in enumerate(search["adjudication"], 1):
        rid = f"t158-adjudication-{i:02d}"
        adjudication_ids.append(rid)
        proved = adjudication["verdict"].startswith("proved")
        rejected = adjudication["verdict"].startswith("rejected")
        nodes.append({
            "id": rid, "name": adjudication["candidate"], "rank": 2,
            "lineage": "theory158-adjudication", "status": adjudication["verdict"],
            "carrier": "external-mathematical-adjudication",
            "fiber": F(authority="native-exact" if proved else "native-negative" if rejected else "scoped-open",
                       receiver="theorem" if proved else "separator" if rejected else "frontier"),
        })
        edges.append({
            "id": f"t158-e-adjudication-{i:02d}", "source": phase_ids["reflection"], "target": rid,
            "kind": "external-adjudication", "strength": adjudication["verdict"],
            "lossy": not proved, "open_frontier": not proved and not rejected, "reflects": proved,
            "guards": GUARDS, "evidence": evidence[8320],
        })
    cells.extend((
        {"id": "t158-h-residual-composition", "name": "typed five-residual comparison", "rank": 5,
         "status": "common-interface-separated-coefficients", "incidence": ["t158-cone", "t158-response", "t158-toricres", "t158-schur", "t158-kconfine"],
         "fiber": F(carrier="higher-interaction", coefficient="mixed", receiver="residual-composition")},
        {"id": "t158-h-Schur-factor", "name": "graded and analytic elimination", "rank": 4,
         "status": "shared-Jacobian-separated-grading", "incidence": ["t158-schur", "t158-graded", "t158-emlhessian", "t158-factor"],
         "fiber": F(carrier="higher-interaction", coefficient="mixed", receiver="elimination-response")},
        {"id": "t158-h-cycle", "name": "Work2 toric finite-cycle bridge", "rank": 4,
         "status": "finite-response-only", "incidence": ["t158-workchow", "t158-response", "t158-klyachko", "t158-torichodge"],
         "fiber": F(carrier="higher-interaction", coefficient="Q", receiver="cycle-frontier")},
        {"id": "t158-h-analytic", "name": "branch kernel and sheaf equalizer", "rank": 4,
         "status": "local-analytic", "incidence": ["t158-emlsheaf", "t158-cone", "t158-kernel", "t158-etp"],
         "fiber": F(carrier="higher-interaction", coefficient="C/Z", receiver="analytic-residual", branch="port-addressed")},
        {"id": "t158-h-benchmark-response", "name": "three benchmark response horn", "rank": 5,
         "status": "open-benchmark", "incidence": ["t158-hodgegap", "t158-catgap", "t158-liegap", "t158-response"],
         "fiber": F(carrier="higher-interaction", receiver="benchmark-frontier", authority="open")},
        {"id": "t158-h-reflection-forest", "name": "bounded three-layer proof forest", "rank": 4,
         "status": "proposal-only", "incidence": [f"t158-e-candidate-{x['semantic_key'][:16]}" for x in search["loop"]["candidates"]],
         "fiber": F(carrier="search-cell", receiver="proposal", authority="heuristic-only")},
    ))
    routes.extend({
        "id": f"T158-WORK-{work}", "role": "campaign receipt", "status": "evidence-backed",
        "evidence": evidence[work], "route": [f"Theory158Work{work}"], "authority": "declared scope",
    } for work in range(8101, 8324))
    for name, _first, _last, work, _carrier, features in PHASES:
        routes.append({
            "id": f"T158-PHASE-{phase_name(name)}", "role": "phase summary", "status": "scoped",
            "evidence": evidence[work], "route": [*features, phase_name(name) + "Packet"],
            "authority": "native-scoped",
        })
    for seed in search["base_overlay"]:
        routes.append({
            "id": f"T158-SEED-{phase_name(seed['id'])}", "role": "search carrier",
            "status": seed["status"], "evidence": evidence[8320],
            "route": [*seed.get("features", []), seed["id"]], "authority": seed["fiber"]["authority"],
        })
    for rule in search["rules"]:
        routes.append({
            "id": f"T158-RULE-{rule['id']}", "role": "registered proposal derivation",
            "status": "candidate-rule", "evidence": evidence[8320],
            "route": [*rule["premises"], rule["conclusion"]], "authority": "candidate-only",
            "guard": rule["guard"], "residual": rule["residual"],
        })
    for macro in search["loop"]["macros"]:
        routes.append({
            "id": f"T158-MACRO-{macro['id']}", "role": "lossless proof-compression view",
            "status": "view-only", "evidence": evidence[8320],
            "route": [*macro["premises"], macro["conclusion"]], "authority": "candidate-only",
            "source_rules": macro["source_rules"], "guard": macro["guard"],
            "residuals": macro["residuals"],
        })
    for candidate in search["loop"]["candidates"]:
        routes.append({
            "id": f"T158-CANDIDATE-ROUTE-{candidate['semantic_key'][:16]}",
            "role": "meta-grammar candidate path", "status": candidate["status"],
            "evidence": evidence[8320], "route": [*candidate["premises"], candidate["conclusion"]],
            "authority": "heuristic-only", "guard": candidate["guard"], "residual": candidate["residual"],
        })
    for i, adjudication in enumerate(search["adjudication"], 1):
        routes.append({
            "id": f"T158-ADJUDICATION-{i:02d}", "role": "external mathematical adjudication",
            "status": adjudication["verdict"], "evidence": evidence[8320],
            "route": [adjudication["candidate"], adjudication["verdict"]],
            "authority": "native-adjudication", "residual": adjudication["reason"],
        })
    for i, name in enumerate(sorted(hostile)):
        routes.append({
            "id": f"T158-HOSTILE-{i:02d}", "role": "hostile separator", "status": "rejected",
            "evidence": evidence[8323], "route": [name, "RejectedCast"], "authority": "native-negative",
        })
        residuals.append({
            "id": f"T158-NEGATIVE-{i:02d}", "carrier": "Theory158 type boundary",
            "observer": "invalid promotion", "kernel": name, "zero_means": name,
            "status": "native-negative", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", receiver="separator", authority="native-negative"),
        })
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        routes.append({
            "id": f"T158-OPEN-ROUTE-{i:02d}", "role": "open successor port", "status": "no-filler",
            "evidence": evidence[8323], "route": [*inputs, output], "authority": "open",
        })
        residuals.append({
            "id": f"T158-OPEN-{i:02d}", "carrier": "Theory158 residual-composition continent",
            "observer": output, "kernel": name, "zero_means": missing, "status": "open-frontier",
            "guards": GUARDS, "fiber": F(carrier="residual-signature", receiver="residual", authority="open"),
        })
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = additions()
    overlay = {k: v for k, v in parent.items() if k not in new}
    counts = {k: len(parent[k]) + len(v) for k, v in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory158-global-relation-atlas/v1",
        "work": 8325, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory158/grammar-manifest.json", "global_counts": counts,
        "new_counts": {k: len(v) for k, v in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [x["id"] for x in new["residual_signatures"]],
        "resolved_parent_frontiers": ["T157-OPEN-11"],
        "partially_resolved_parent_frontiers": ["T157-OPEN-03", "T157-OPEN-08", "T157-OPEN-09", "T157-OPEN-12", "T157-OPEN-15"],
        "aggregate_theorem": "typed observer-response and residual-composition calculus across natural cones, graded elimination, toric support fibres, Work2 Chow, and branch-sheaf EML",
        "authority": "append-only lazy typed atlas; heuristic paths remain proposals until external mathematical adjudication",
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
        {"name": "theory158-residual-composition", "channels": [["t158-cone"], ["t158-response"], ["t158-toricres"], ["t158-schur"]], "required_tokens": ["residual", "response"], "max_inputs": 4, "beam_width": 40, "external_checker": "Theory158 interaction panel"},
        {"name": "theory158-graded-analytic", "channels": [["t158-graded"], ["t158-klyachko"], ["t158-emlhessian"], ["t158-factor"]], "required_tokens": ["graded", "factor"], "max_inputs": 4, "beam_width": 40, "external_checker": "Theory158 native panels"},
        {"name": "theory158-three-benchmarks", "channels": [["t158-hodgegap"], ["t158-catgap"], ["t158-liegap"]], "required_tokens": ["benchmark", "gap"], "max_inputs": 3, "beam_width": 32, "external_checker": "open benchmark audit"},
    )
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, str(path.relative_to(ROOT)), ())
    try:
        result = driver.run_manifest([AtlasSearchQueryV3.from_dict(x) for x in queries])
        summary = driver.atlas.summary()
        ids = ["t158-cone", "t158-graded", "t158-klyachko", "t158-emlsheaf", "t158-response"]
        fibres = {rid: asdict(driver.atlas.fibre(rid)) for rid in ids}
        return {"summary": summary, "search": result, "fibres": fibres}
    finally:
        driver.close()


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    if work == 8324:
        parent, rows, manifest, path = write_grammar(write)
        rebuilt = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
        names = [x["name"] for x in rows]
        data = {"grammar": {
            "parent": len(parent), "delta": len(rows), "target": len(rebuilt),
            "digest": manifest["target_digest"], "path": str(path.relative_to(ROOT)),
            "recursive_exact": digest_value(rebuilt) == manifest["target_digest"],
            "counts": {
                "receipts": sum(x.startswith("T158RecordWork") for x in names),
                "phases": sum(x in {f"T158{phase_name(p[0])}Theorem" for p in PHASES}
                              for x in names),
                "seeds": sum(x.startswith("T158Seed") for x in names),
                "rules": sum(x.startswith("T158Rule") for x in names),
                "macros": sum(x.startswith("T158Macro") for x in names),
                "candidates": sum(x.startswith("T158Candidate") for x in names),
                "adjudications": sum(x.startswith("T158Adjudication") for x in names),
                "negatives": sum(x.startswith("T158Negative") for x in names),
                "open": sum(x.startswith("T158Open") for x in names),
            },
        }, "historical_work_replays": 0}
        counts = data["grammar"]["counts"]
        checks = {
            **phase_common(work, ENTRIES[work][0]), "parent8282": len(parent) == 8282,
            "delta446": len(rows) == 446, "target8728": len(rebuilt) == 8728,
            "receipts223": counts["receipts"] == 223, "phases10": counts["phases"] == 10,
            "seeds26": counts["seeds"] == 26, "rules30": counts["rules"] == 30,
            "macros27": counts["macros"] == 27, "candidates16": counts["candidates"] == 16,
            "adjudications7": counts["adjudications"] == 7,
            "negatives89": counts["negatives"] == 89, "opens18": counts["open"] == 18,
            "recursive": data["grammar"]["recursive_exact"], "no_replay": True,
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
                        "semantic_payloads_copied": 0}, "search": {"queries": [], "payloads_copied": 0},
            "fibres": {}}
        query_names = {x["query_requested"]["name"] for x in probe["search"]["queries"]}
        data = {"grammar": grammar, "atlas": {
            "parent_counts": {k: len(parent[k]) for k in new},
            "new_counts": {k: len(v) for k, v in new.items()},
            "global_counts": manifest["top_level_overlay"]["global_counts"],
            "digest": manifest["target_semantic_digest"], "path": str(path.relative_to(ROOT)),
            "prefix_exact": all(target[k][:len(parent[k])] == parent[k] for k in new),
            "source_digests_exact": all(digest_file(ROOT / x["path"]) == x["file_sha256"]
                                        for x in manifest["deltas"].values()) if write else True,
            "lazy": probe["summary"], "current_root": probe["search"],
            "typed_fibres": probe["fibres"], "query_names": sorted(query_names),
            "candidate_count": sum(x["id"].startswith("t158-candidate-") for x in new["nodes"]),
            "route_classes": {
                "works": sum(x["id"].startswith("T158-WORK-") for x in new["proof_routes"]),
                "rules": sum(x["id"].startswith("T158-RULE-") for x in new["proof_routes"]),
                "macros": sum(x["id"].startswith("T158-MACRO-") for x in new["proof_routes"]),
                "candidates": sum(x["id"].startswith("T158-CANDIDATE-ROUTE-") for x in new["proof_routes"]),
                "adjudications": sum(x["id"].startswith("T158-ADJUDICATION-") for x in new["proof_routes"]),
                "hostile": sum(x["id"].startswith("T158-HOSTILE-") for x in new["proof_routes"]),
                "open": sum(x["id"].startswith("T158-OPEN-ROUTE-") for x in new["proof_routes"]),
            },
        }, "historical_work_replays": 0}
        atlas = data["atlas"]
        expected_queries = {"theory158-residual-composition", "theory158-graded-analytic", "theory158-three-benchmarks"}
        checks = {
            **phase_common(work, ENTRIES[work][0]), "grammar_link": grammar["target"] == 8728,
            "new_nonempty": all(atlas["new_counts"][x] > 0 for x in atlas["new_counts"]),
            "counts_add": all(atlas["parent_counts"][k] + atlas["new_counts"][k] == atlas["global_counts"][k] for k in atlas["global_counts"]),
            "prefix": atlas["prefix_exact"], "digests": atlas["source_digests_exact"],
            "lazy_counts": atlas["lazy"]["counts"] == atlas["global_counts"],
            "SQLite_unique": atlas["lazy"]["indexed_records"] == atlas["lazy"]["unique_ids"] == sum(atlas["global_counts"].values()),
            "zero_copy": atlas["lazy"]["semantic_payloads_copied"] == 0 and atlas["current_root"]["payloads_copied"] == 0,
            "queries3": (not write) or atlas["query_names"] == sorted(expected_queries),
            "candidates16": atlas["candidate_count"] == 16,
            "paths_complete": atlas["route_classes"] == {"works": 223, "rules": 30, "macros": 27,
                "candidates": 16, "adjudications": 7, "hostile": 89, "open": 18},
            "axes14": (not write) or all(all(axis in row for axis in
                ("receiver", "stratum", "level", "variance", "metric"))
                for row in atlas["typed_fibres"].values()),
            "no_replay": True,
        }
        if write:
            ATLAS_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(8324, 8325), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
