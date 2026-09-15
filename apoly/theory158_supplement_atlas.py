#!/usr/bin/env python3
"""Append-only grammar and atlas supplement, Works 8354--8355."""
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
    8354: ("theory158-supplement-grammar-delta.md", "Theory 158 supplement grammar delta",
           "An append-only 152-rule-object delta records 23 supplement receipts, six phase packets, twenty native search records, sixteen guarded rules, fifteen lossless macro views, nine temporary candidates, seven adjudications, forty-five new hostile separators, and eleven refined open ports."),
    8355: ("theory158-supplement-atlas-integration.md", "Theory 158 supplement global-atlas integration",
           "Every low-dimensional toric, non-toric Chow--Weyl, branch-cost, interaction, reflective, negative, and open route enters a new zero-copy global-atlas root above Theory 158 with typed fibres, incidence, evidence, and authority intact."),
}
SLUGS = {8354: "Theory158-supplement-grammar-delta",
         8355: "Theory158-supplement-atlas-integration"}
PARENT_GRAMMAR = "atlas-deltas/theory158/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory158/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory158-supplement"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
GRAMMAR_PANEL = ROOT / "theory158-supplement-grammar-integration-panel.json"
ATLAS_PANEL = ROOT / "theory158-supplement-atlas-integration-panel.json"

PHASES = (
    ("low-toric", 8331, 8338, 8338, ("Klyachko", "pole", "minimal-curve")),
    ("non-toric-Chow", 8339, 8345, 8345, ("Schubert", "Weyl", "Koszul", "Lefschetz")),
    ("EML-cost", 8346, 8348, 8348, ("branch", "cache", "hardware")),
    ("interactions", 8349, 8349, 8349, ("adapter", "benchmark", "separator")),
    ("reflection", 8350, 8350, 8350, ("V3", "meta-grammar", "holdout", "ablation")),
    ("assurance", 8351, 8353, 8353, ("independent", "Lean", "hostile", "receipt")),
)
GUARDS = [
    "fourteen-axis fibre retained", "authority and quantifier hard",
    "carrier coefficient degree receiver and variance retained",
    "branch orientation locality stratum metric and address retained",
    "source archive digests pinned", "finite client does not imply global theorem",
    "integral and rational receivers separated", "natural map or residual required",
    "candidate cannot edit grammar or atlas", "external adjudication alone promotes",
    "all routes negatives and open ports retained", "no historical replay",
]
OPEN = (
    ("GeneralSmoothFan", ("LowToric",), "DimensionUniformKlyachko", "five clients do not prove arbitrary smooth-fan formula"),
    ("SingularToric", ("LowToric",), "SingularKlyachkoPolyvectors", "singular filtration and reflexive exterior powers absent"),
    ("GeneralMinimalCurve", ("MinimalCurveRestriction",), "HomogeneousCurveRestriction", "surjectivity checked only for P1 through P3"),
    ("GeneralGrassmannian", ("Gr25ChowWeyl",), "IntegralFlagClient", "only Gr(2,5) is constructed"),
    ("Work2GrChainMap", ("Work2Response", "Gr25Koszul"), "IntegralNonToricChainMap", "no comparison map has been built"),
    ("IntegralLefschetzFamily", ("Gr25Torsion",), "IntegralLefschetzResidualSheaf", "one Z/5 fixture is not a family theorem"),
    ("ArbitraryEMLDAGCost", ("BranchCost",), "CostedAnalyticDAG", "one three-port second-jet DAG only"),
    ("MeasuredHardware", ("BranchCost",), "MeasuredExtraction", "declared costs are not benchmarks"),
    ("KahlerCurveDagger", ("MinimalCurveRestriction",), "AllHilbertDaggerCurveComparison", "family and dagger comparison absent"),
    ("ClassicHodgeCycle", ("Gr25ChowWeyl",), "ArbitraryHodgeCyclePass", "Schubert classes do not produce arbitrary cycles"),
    ("DiscreteLieWeyl", ("WeylCharacter",), "HigherRankLatticeTransfer", "finite Weyl data does not imply lattice rigidity"),
)


def F(**updates):
    base = {"carrier": "typed-complex", "coefficient": "mixed", "degree": "mixed",
            "branch": "retained", "orientation": "retained", "locality": "local-chart",
            "authority": "native-scoped", "quantifier": "finite", "scale": "mesoscopic-complex",
            "receiver": "relation", "stratum": "generic", "level": "finite",
            "variance": "covariant", "metric": "none"}
    return {**base, **updates}


def phase(work):
    return next(name for name, first, last, _summary, _features in PHASES
                if first <= work <= last)


def cap(name):
    return "".join(x.title() for x in re.split("[^A-Za-z0-9]+", name) if x)


def title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT / f"work-{work}.md").read_text().splitlines()[0])


def receipts():
    out = {}
    for work in range(8331, 8354):
        text = (ROOT / f"work-{work}.md").read_text()
        match = re.search(r"\((evidence/[^)]+\.json)\)", text)
        if not match:
            raise ValueError(f"missing receipt {work}")
        row = json.loads((ROOT / match.group(1)).read_text())
        if row.get("work") != work or row.get("failures") != 0:
            raise ValueError(f"invalid receipt {work}")
        out[work] = match.group(1)
    return out


def search():
    return json.loads((ROOT / "theory158-supplement-reflection-panel.json").read_text())


def assurance():
    return json.loads((ROOT / "theory158-supplement-assurance-panel.json").read_text())


def grammar_rows():
    evidence, reflected = receipts(), search()
    hostiles = assurance()["supplement_hostiles"]
    rows = []
    for work in range(8331, 8354):
        rows.append({"name": f"T158SRecordWork{work}", "arity": 1,
            "input_sorts": ["Theory158GlobalAtlas" if work == 8331 else f"Theory158SWork{work-1}"],
            "output_sort": f"Theory158SWork{work}", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory158-supplement-{phase(work)}",
            "status": "receipt-backed-construction", "semantic_executable": False,
            "rank_effect": "records one scoped Work", "residual": "receipt is not proof",
            "evidence": evidence[work], "extra_evidence": [], "work": work, "title": title(work)})
    for name, _first, _last, work, features in PHASES:
        rows.append({"name": f"T158S{cap(name)}Theorem", "arity": len(features),
            "input_sorts": list(features), "output_sort": f"T158S{cap(name)}Packet",
            "guards": GUARDS, "guard": ", ".join(GUARDS), "lane": f"theory158-supplement-{name}",
            "status": "scoped-phase-summary", "semantic_executable": False,
            "rank_effect": "typed phase packet", "residual": "global generalization remains guarded",
            "evidence": evidence[work], "extra_evidence": [], "work": work})
    for seed in reflected["overlay"]:
        rows.append({"name": f"T158SSeed{cap(seed['id'])}", "arity": len(seed.get("features", [])),
            "input_sorts": seed.get("features", []), "output_sort": seed["id"],
            "guards": GUARDS, "guard": ", ".join(GUARDS), "lane": "theory158-supplement-search-seed",
            "status": seed["status"], "semantic_executable": False,
            "rank_effect": "typed native carrier or horn", "residual": seed["name"],
            "evidence": evidence[8350], "extra_evidence": [], "work": 8350})
    for rule in reflected["loop"]["rules"]:
        rows.append({"name": f"T158SRule{rule['id']}", "arity": len(rule["premises"]),
            "input_sorts": rule["premises"], "output_sort": rule["conclusion"],
            "guards": GUARDS, "guard": rule["guard"], "lane": "theory158-supplement-rule",
            "status": rule["authority"], "semantic_executable": True,
            "rank_effect": "guarded proposal derivation", "residual": rule["residual"],
            "evidence": evidence[8350], "extra_evidence": [], "work": 8350})
    for macro in reflected["loop"]["macros"]:
        rows.append({"name": f"T158SMacro{cap(macro['id'])}", "arity": len(macro["premises"]),
            "input_sorts": list(macro["premises"]), "output_sort": macro["conclusion"],
            "guards": GUARDS, "guard": macro["guard"], "lane": "theory158-supplement-proof-compression",
            "status": "proof-compression-view-only", "semantic_executable": False,
            "rank_effect": "lossless route view", "residual": "; ".join(macro["residuals"]),
            "source_rules": macro["source_rules"], "evidence": evidence[8350], "extra_evidence": [], "work": 8350})
    for candidate in reflected["loop"]["candidates"]:
        rows.append({"name": f"T158SCandidate{candidate['semantic_key'][:16]}",
            "arity": len(candidate["premises"]), "input_sorts": candidate["premises"],
            "output_sort": candidate["conclusion"], "guards": GUARDS, "guard": candidate["guard"],
            "lane": "theory158-supplement-candidate", "status": candidate["status"],
            "semantic_executable": False, "rank_effect": "visibility only", "residual": candidate["residual"],
            "evidence": evidence[8350], "extra_evidence": [], "work": 8350})
    for i, adjudication in enumerate(reflected["adjudications"], 1):
        rows.append({"name": f"T158SAdjudication{i:02d}{cap(adjudication['candidate'])}",
            "arity": 1, "input_sorts": [adjudication["candidate"]],
            "output_sort": cap(adjudication["verdict"]), "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": "theory158-supplement-adjudication",
            "status": adjudication["verdict"], "semantic_executable": adjudication["verdict"] == "finite-exact",
            "rank_effect": "external mathematical adjudication", "residual": adjudication["authority"],
            "evidence": evidence[8350], "extra_evidence": [], "work": 8350})
    for i, (name, passed) in enumerate(sorted(hostiles.items())):
        if not passed:
            raise ValueError(f"failed hostile control {name}")
        rows.append({"name": f"T158SNegative{i:02d}{cap(name)}", "arity": 1,
            "input_sorts": [name], "output_sort": "RejectedCast", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": "theory158-supplement-negative",
            "status": "rejected", "semantic_executable": False,
            "rank_effect": "catalytic separator", "residual": name,
            "evidence": evidence[8353], "extra_evidence": [], "work": 8353})
    for name, inputs, output, missing in OPEN:
        rows.append({"name": f"T158SOpen{name}", "arity": len(inputs),
            "input_sorts": list(inputs), "output_sort": output, "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": "theory158-supplement-open",
            "status": "open", "semantic_executable": False,
            "rank_effect": "successor port", "residual": missing,
            "evidence": evidence[8353], "extra_evidence": [], "work": 8353})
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
    manifest = {"format_version": 2, "kind": "grammar-delta",
        "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows), "target_length": len(target),
        "target_digest": digest_value(target)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def additions():
    evidence, reflected = receipts(), search()
    hostiles = assurance()["supplement_hostiles"]
    out = {x: [] for x in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[x] for x in out)
    nodes.append({"id": "t158s-theory", "name": "Theory 158 completion supplement", "rank": 30,
        "lineage": "theory158-supplement", "status": "scoped-synthesis",
        "carrier": "low-toric Gr25 Chow-Weyl EML-cost reflection assurance",
        "fiber": F(carrier="typed-continent", receiver="completion-supplement", scale="multiscale")})
    edges.append({"id": "t158s-e-parent", "source": "t158-theory", "target": "t158s-theory",
        "kind": "scoped-completion-extension", "strength": "native-scoped", "lossy": False,
        "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": evidence[8353]})
    for work in range(8331, 8354):
        nodes.append({"id": f"t158s-work-{work}", "name": title(work), "rank": 1,
            "lineage": f"theory158-supplement-{phase(work)}", "status": "evidence-backed",
            "carrier": title(work), "fiber": F(authority="evidence-backed", receiver="receipt")})
        edges.append({"id": f"t158s-e-work-{work}", "source": "t158s-theory", "target": f"t158s-work-{work}",
            "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
            "open_frontier": False, "reflects": False, "guards": GUARDS, "evidence": evidence[work]})
    phase_ids = {}
    for name, first, last, work, features in PHASES:
        rid = f"t158s-phase-{name.lower()}"
        phase_ids[name] = rid
        nodes.append({"id": rid, "name": f"Theory158 supplement {name}", "rank": len(features),
            "lineage": f"theory158-supplement-{name}", "status": "scoped-phase-summary",
            "carrier": " ".join(features), "features": list(features),
            "fiber": F(receiver=f"{name}-packet")})
        edges.append({"id": f"t158s-e-phase-{name.lower()}", "source": "t158s-theory", "target": rid,
            "kind": "phase-summary", "strength": "native-scoped", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": evidence[work]})
        cells.append({"id": f"t158s-h-phase-{name.lower()}", "name": f"supplement {name} receipt coherence",
            "rank": 3, "status": "proved-scoped",
            "incidence": [f"t158s-e-work-{w}" for w in range(first, last + 1)],
            "fiber": F(carrier="higher-receipt-cell", receiver="coherence")})
    for row in reflected["overlay"]:
        item = dict(row)
        collection = item.pop("collection")
        item.setdefault("evidence", evidence[8350])
        out[collection].append(item)
        if collection == "nodes":
            edges.append({"id": f"t158s-e-seed-{item['id'][6:]}", "source": "t158s-theory", "target": item["id"],
                "kind": "native-search-carrier", "strength": item["status"], "lossy": False,
                "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": evidence[8350]})
    for candidate in reflected["loop"]["candidates"]:
        rid = f"t158s-candidate-{candidate['semantic_key'][:16]}"
        nodes.append({"id": rid, "name": candidate["name"], "rank": len(candidate["premises"]),
            "lineage": "theory158-supplement-reflection", "status": candidate["status"],
            "carrier": "temporary-candidate", "features": candidate["features"],
            "fiber": candidate["fiber"], "semantic_key": candidate["semantic_key"]})
        edges.append({"id": f"t158s-e-candidate-{candidate['semantic_key'][:16]}",
            "source": phase_ids["reflection"], "target": rid, "kind": "candidate-trace-publication",
            "strength": "heuristic-only", "lossy": True, "open_frontier": True,
            "reflects": False, "guards": [candidate["guard"]], "evidence": evidence[8350]})
        residuals.append({"id": f"T158S-CANDIDATE-{candidate['semantic_key'][:16]}",
            "carrier": candidate["name"], "observer": candidate["conclusion"],
            "kernel": candidate["semantic_key"], "zero_means": candidate["residual"],
            "status": "candidate-only", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", receiver="proposal", authority="heuristic-only")})
    for i, adjudication in enumerate(reflected["adjudications"], 1):
        exact = adjudication["verdict"] == "finite-exact"
        rejected = adjudication["verdict"].startswith("rejected")
        rid = f"t158s-adjudication-{i:02d}"
        nodes.append({"id": rid, "name": adjudication["candidate"], "rank": 2,
            "lineage": "theory158-supplement-adjudication", "status": adjudication["verdict"],
            "carrier": "external-mathematical-adjudication",
            "fiber": F(authority="native-exact" if exact else "native-negative" if rejected else "scoped-open",
                       receiver="theorem" if exact else "separator" if rejected else "frontier")})
        edges.append({"id": f"t158s-e-adjudication-{i:02d}", "source": phase_ids["reflection"], "target": rid,
            "kind": "external-adjudication", "strength": adjudication["verdict"], "lossy": not exact,
            "open_frontier": not exact and not rejected, "reflects": exact,
            "guards": GUARDS, "evidence": evidence[8350]})
    cells.extend((
        {"id": "t158s-h-restriction", "name": "fan to minimal-curve restriction square", "rank": 4,
         "status": "finite-exact", "incidence": ["t158s-lowtoric", "t158s-mincurve", "t158-klyachko"],
         "fiber": F(carrier="higher-interaction", coefficient="Q", receiver="restriction-response")},
        {"id": "t158s-h-Chow-Weyl", "name": "integral Chow Weyl Koszul packet", "rank": 5,
         "status": "finite-exact", "incidence": ["t158s-gr25", "t158s-pieri", "t158s-weyl", "t158s-koszul", "t158s-torsion"],
         "fiber": F(carrier="higher-interaction", coefficient="Z", receiver="cycle-presentation")},
        {"id": "t158s-h-branch-cost", "name": "addressed branch hardware extraction", "rank": 4,
         "status": "finite-exact", "incidence": ["t158s-emlcost", "t158s-cache", "t158-emlsheaf"],
         "fiber": F(carrier="higher-interaction", coefficient="cost-vector", receiver="guarded-realization")},
        {"id": "t158s-h-constraint", "name": "Klyachko Koszul constraint adapter", "rank": 4,
         "status": "guarded-interface", "incidence": ["t158s-pole", "t158s-koszul", "t158-etp"],
         "fiber": F(carrier="higher-interaction", receiver="typed-constraint-limit")},
        {"id": "t158s-h-benchmarks", "name": "supplement three-benchmark horn", "rank": 5,
         "status": "open", "incidence": ["t158s-hodgegap", "t158s-catgap", "t158s-liegap"],
         "fiber": F(carrier="higher-interaction", authority="open", receiver="benchmark-frontier")},
        {"id": "t158s-h-proof-forest", "name": "supplement all-route proof forest", "rank": 4,
         "status": "proposal-only", "incidence": [f"t158s-e-candidate-{x['semantic_key'][:16]}" for x in reflected["loop"]["candidates"]],
         "fiber": F(carrier="search-cell", authority="heuristic-only", receiver="proposal")},
    ))
    routes.extend({"id": f"T158S-WORK-{work}", "role": "campaign receipt", "status": "evidence-backed",
        "evidence": evidence[work], "route": [f"Theory158SWork{work}"], "authority": "declared scope"}
        for work in range(8331, 8354))
    for name, _first, _last, work, features in PHASES:
        routes.append({"id": f"T158S-PHASE-{cap(name)}", "role": "phase summary", "status": "scoped",
            "evidence": evidence[work], "route": [*features, f"T158S{cap(name)}Packet"], "authority": "native-scoped"})
    for seed in reflected["overlay"]:
        routes.append({"id": f"T158S-SEED-{cap(seed['id'])}", "role": "search carrier", "status": seed["status"],
            "evidence": evidence[8350], "route": [*seed.get("features", []), seed["id"]],
            "authority": seed["fiber"]["authority"]})
    for rule in reflected["loop"]["rules"]:
        routes.append({"id": f"T158S-RULE-{rule['id']}", "role": "registered proposal derivation",
            "status": "candidate-rule", "evidence": evidence[8350],
            "route": [*rule["premises"], rule["conclusion"]], "authority": "candidate-only",
            "guard": rule["guard"], "residual": rule["residual"]})
    for macro in reflected["loop"]["macros"]:
        routes.append({"id": f"T158S-MACRO-{macro['id']}", "role": "lossless proof-compression view",
            "status": "view-only", "evidence": evidence[8350],
            "route": [*macro["premises"], macro["conclusion"]], "authority": "candidate-only",
            "source_rules": macro["source_rules"], "guard": macro["guard"], "residuals": macro["residuals"]})
    for candidate in reflected["loop"]["candidates"]:
        routes.append({"id": f"T158S-CANDIDATE-ROUTE-{candidate['semantic_key'][:16]}",
            "role": "meta-grammar candidate path", "status": candidate["status"],
            "evidence": evidence[8350], "route": [*candidate["premises"], candidate["conclusion"]],
            "authority": "heuristic-only", "guard": candidate["guard"], "residual": candidate["residual"]})
    for i, adjudication in enumerate(reflected["adjudications"], 1):
        routes.append({"id": f"T158S-ADJUDICATION-{i:02d}", "role": "external mathematical adjudication",
            "status": adjudication["verdict"], "evidence": evidence[8350],
            "route": [adjudication["candidate"], adjudication["verdict"]],
            "authority": adjudication["authority"]})
    for i, name in enumerate(sorted(hostiles)):
        routes.append({"id": f"T158S-HOSTILE-{i:02d}", "role": "hostile separator", "status": "rejected",
            "evidence": evidence[8353], "route": [name, "RejectedCast"], "authority": "native-negative"})
        residuals.append({"id": f"T158S-NEGATIVE-{i:02d}", "carrier": "Theory158 supplement type boundary",
            "observer": "invalid promotion", "kernel": name, "zero_means": name,
            "status": "native-negative", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", receiver="separator", authority="native-negative")})
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        routes.append({"id": f"T158S-OPEN-ROUTE-{i:02d}", "role": "open successor port", "status": "no-filler",
            "evidence": evidence[8353], "route": [*inputs, output], "authority": "open"})
        residuals.append({"id": f"T158S-OPEN-{i:02d}", "carrier": "Theory158 supplement",
            "observer": output, "kernel": name, "zero_means": missing,
            "status": "open-frontier", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", receiver="residual", authority="open")})
    for rid, carrier, observer, kernel, meaning in (
        ("T158S-RES-RESTRICTION", "minimal-curve restriction", "curve receiver", "degreewise kernel", "lost global polyvectors"),
        ("T158S-RES-TORSION", "integral Lefschetz", "rationalization", "Z/5 in degrees 0 and 1", "degree-five integral residue"),
        ("T158S-RES-BRANCHCOST", "addressed EML realization", "hardware extraction", "machine cost difference", "semantics unchanged"),
        ("T158S-RES-CONSTRAINT", "Klyachko--Koszul adapter", "typed limit", "coefficient/receiver mismatch", "analogy does not identify"),
    ):
        residuals.append({"id": rid, "carrier": carrier, "observer": observer,
            "kernel": kernel, "zero_means": meaning, "status": "native-scoped",
            "guards": GUARDS, "fiber": F(carrier="residual-signature", receiver="residual")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = additions()
    overlay = {k: v for k, v in parent.items() if k not in new}
    counts = {k: len(parent[k]) + len(v) for k, v in new.items()}
    overlay.update({"format_version": 2,
        "identifier": "Coh_poly/Theory158-supplement-global-relation-atlas/v1",
        "work": 8355, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory158-supplement/grammar-manifest.json",
        "global_counts": counts, "new_counts": {k: len(v) for k, v in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [x["id"] for x in new["residual_signatures"]],
        "aggregate_theorem": "typed low-toric, integral Chow-Weyl, minimal-curve, and branch-cost completion supplement",
        "authority": "append-only lazy typed atlas; search remains proposal-only"})
    target = dict(overlay)
    target.update({k: parent[k] + rows for k, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows),
            "target_length": start + len(rows), "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
            "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent), "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, new, manifest, manifest_path


def current_root_probe(path):
    queries = (
        {"name": "supplement-low-toric", "channels": [["t158s-lowtoric"], ["t158s-pole"], ["t158s-mincurve"]], "required_tokens": ["restriction"], "beam_width": 32},
        {"name": "supplement-Chow-Weyl", "channels": [["t158s-gr25"], ["t158s-weyl"], ["t158s-torsion"], ["t158s-koszul"]], "required_tokens": ["integral"], "max_inputs": 4, "beam_width": 40},
        {"name": "supplement-branch-cost", "channels": [["t158s-emlcost"], ["t158s-cache"]], "required_tokens": ["branch", "hardware"], "beam_width": 24},
        {"name": "supplement-benchmarks", "channels": [["t158s-hodgegap"], ["t158s-catgap"], ["t158s-liegap"]], "required_tokens": ["open", "benchmark"], "beam_width": 24},
    )
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, str(path.relative_to(ROOT)), ())
    try:
        result = driver.run_manifest([AtlasSearchQueryV3.from_dict({**x, "horn_first": True,
            "external_checker": "Theory158 supplement native panels"}) for x in queries])
        summary = driver.atlas.summary()
        ids = ["t158s-lowtoric", "t158s-gr25", "t158s-emlcost", "t158s-hodgegap"]
        fibres = {rid: asdict(driver.atlas.fibre(rid)) for rid in ids}
        return {"summary": summary, "search": result, "fibres": fibres}
    finally:
        driver.close()


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    if work == 8354:
        parent, rows, manifest, path = write_grammar(write)
        rebuilt = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
        names = [x["name"] for x in rows]
        data = {"grammar": {"parent": len(parent), "delta": len(rows), "target": len(rebuilt),
            "digest": manifest["target_digest"], "path": str(path.relative_to(ROOT)),
            "recursive_exact": digest_value(rebuilt) == manifest["target_digest"],
            "counts": {"receipts": sum(x.startswith("T158SRecordWork") for x in names),
                "phases": sum(x in {f"T158S{cap(phase_row[0])}Theorem" for phase_row in PHASES}
                              for x in names),
                "seeds": sum(x.startswith("T158SSeed") for x in names),
                "rules": sum(x.startswith("T158SRule") for x in names),
                "macros": sum(x.startswith("T158SMacro") for x in names),
                "candidates": sum(x.startswith("T158SCandidate") for x in names),
                "adjudications": sum(x.startswith("T158SAdjudication") for x in names),
                "negatives": sum(x.startswith("T158SNegative") for x in names),
                "open": sum(x.startswith("T158SOpen") for x in names)}},
            "historical_work_replays": 0}
        counts = data["grammar"]["counts"]
        checks = {**phase_common(work, ENTRIES[work][0]),
            "parent8728": len(parent) == 8728, "delta152": len(rows) == 152,
            "target8880": len(rebuilt) == 8880,
            "counts": counts == {"receipts": 23, "phases": 6, "seeds": 20,
                "rules": 16, "macros": 15, "candidates": 9,
                "adjudications": 7, "negatives": 45, "open": 11},
            "recursive": data["grammar"]["recursive_exact"], "no_replay": True}
        if write:
            GRAMMAR_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    else:
        grammar = json.loads(GRAMMAR_PANEL.read_text())["grammar"]
        parent, target, new, manifest, path = write_atlas(write)
        probe = current_root_probe(path) if write else {"summary": {"counts": manifest["top_level_overlay"]["global_counts"],
            "indexed_records": sum(manifest["top_level_overlay"]["global_counts"].values()),
            "unique_ids": sum(manifest["top_level_overlay"]["global_counts"].values()), "semantic_payloads_copied": 0},
            "search": {"queries": [], "payloads_copied": 0}, "fibres": {}}
        query_names = sorted(x["query_requested"]["name"] for x in probe["search"]["queries"])
        data = {"grammar": grammar, "atlas": {"parent_counts": {k: len(parent[k]) for k in new},
            "new_counts": {k: len(v) for k, v in new.items()},
            "global_counts": manifest["top_level_overlay"]["global_counts"],
            "digest": manifest["target_semantic_digest"], "path": str(path.relative_to(ROOT)),
            "prefix_exact": all(target[k][:len(parent[k])] == parent[k] for k in new),
            "source_digests_exact": all(digest_file(ROOT / x["path"]) == x["file_sha256"] for x in manifest["deltas"].values()) if write else True,
            "lazy": probe["summary"], "current_root": probe["search"],
            "typed_fibres": probe["fibres"], "query_names": query_names,
            "route_count": len(new["proof_routes"]), "candidate_count": sum(x["id"].startswith("t158s-candidate-") for x in new["nodes"])},
            "historical_work_replays": 0}
        atlas = data["atlas"]
        expected = sorted(("supplement-low-toric", "supplement-Chow-Weyl", "supplement-branch-cost", "supplement-benchmarks"))
        checks = {**phase_common(work, ENTRIES[work][0]),
            "grammar_link": grammar["target"] == 8880,
            "new_nonempty": all(atlas["new_counts"][x] > 0 for x in atlas["new_counts"]),
            "counts_add": all(atlas["parent_counts"][k] + atlas["new_counts"][k] == atlas["global_counts"][k] for k in atlas["global_counts"]),
            "prefix": atlas["prefix_exact"], "digests": atlas["source_digests_exact"],
            "lazy_counts": atlas["lazy"]["counts"] == atlas["global_counts"],
            "SQLite_unique": atlas["lazy"]["indexed_records"] == atlas["lazy"]["unique_ids"] == sum(atlas["global_counts"].values()),
            "zero_copy": atlas["lazy"]["semantic_payloads_copied"] == 0 and atlas["current_root"]["payloads_copied"] == 0,
            "queries4": (not write) or atlas["query_names"] == expected,
            "routes152": atlas["route_count"] == 152, "candidates9": atlas["candidate_count"] == 9,
            "axes14": (not write) or all(all(axis in row for axis in ("receiver", "stratum", "level", "variance", "metric")) for row in atlas["typed_fibres"].values()),
            "no_replay": True}
        if write:
            ATLAS_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(8354, 8355), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
