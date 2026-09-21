#!/usr/bin/env python3
"""Independently reconstruct and publish the Theory222 grammar/atlas delta."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory222_adjudication import build as build_adjudication
from theory222_automata import build as build_automata
from theory222_bar import build as build_bar
from theory222_benchmarks import build as build_benchmarks
from theory222_calibration import build as build_calibration
from theory222_campaign import PHASES, PHASE_NAMES
from theory222_checkers import build as build_checkers
from theory222_common import (FIRST_WORK, LAST_WORK, ROOT, canonical, file_digest,
                              finalize_panel, load, safe, seal, valid_digest)
from theory222_discovery import build as build_discovery
from theory222_hypergraph import build as build_hypergraph
from theory222_interfaces import build as build_interfaces
from theory222_join import build as build_join
from theory222_markov import build as build_markov
from theory222_residual import build as build_residual
from theory222_shaded import build as build_shaded
from theory222_sketch import build as build_sketch
from theory222_spine import build as build_spine
from theory222_synthesis import build as build_synthesis
from theory222_tube import build as build_tube


PARENT_GRAMMAR = "atlas-deltas/theory221/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory221/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory222"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/MarkovObstruction222.lean",
    "env-lean/EnvLean/JoinGram222.lean",
    "env-lean/EnvLean/BarHistory222.lean",
    "env-lean/EnvLean/ConstructionSketch222.lean",
    "env-lean/EnvLean/Theory222Kernel.lean",
)
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "carrier and coefficient retained", "grading, orientation, and variance retained",
    "branch and occurrence retained", "diagram incidence retained",
    "residual family retained", "native realization debt retained",
    "authority retained", "search proposes only",
)
SCHEMAS = (
    ("ImportConstructionSketch", 1, "ConstructionSketch", "apoly/theory222_sketch.py", "lossless-import"),
    ("ReliftEvidenceFibre", 1, "EvidenceFibre", "apoly/theory222_spine.py", "append-only"),
    ("InferStructuredInterface", 1, "ProvisionalInterface", "apoly/theory222_interfaces.py", "proposal-only"),
    ("UnifyReviewedInterfaces", 2, "TypedSubstitution", "apoly/theory222_interfaces.py", "guarded-exact"),
    ("ComposeTypedResidual", 2, "CompositeResidual", "apoly/theory222_residual.py", "family-exact"),
    ("SynthesizeLatentMap", 2, "ConstructionSketch", "apoly/theory222_hypergraph.py", "proposal-only"),
    ("SynthesizeLatentSpan", 2, "ConstructionSketch", "apoly/theory222_hypergraph.py", "proposal-only"),
    ("SynthesizeLatentCospan", 2, "ConstructionSketch", "apoly/theory222_hypergraph.py", "proposal-only"),
    ("ExtractParetoPortfolio", 1, "ParetoPortfolio", "apoly/theory222_hypergraph.py", "heuristic-order"),
    ("EmitCheckerEvent", 2, "CheckerEvent", "apoly/theory222_automata.py", "checked-event"),
    ("RefineNegativeContract", 1, "NegativeContract", "apoly/theory222_automata.py", "manual-staged"),
    ("StageResidualMetaRule", 2, "StagedMetaRule", "apoly/theory222_automata.py", "staged-only"),
    ("TestMarkovRectangle", 2, "PlanarCorrectionCertificate", "apoly/theory222_markov.py", "finite-exact"),
    ("TestDiagonalGauge", 2, "PlanarCorrectionCertificate", "apoly/theory222_markov.py", "sage-exact"),
    ("ConstructGramAdjoint", 2, "NonlocalAdjointCap", "apoly/theory222_markov.py", "rational-exact"),
    ("JoinEvenNCAllDegrees", 2, "EvenNCJoinSemilattice", "apoly/theory222_join.py", "all-degree-exact"),
    ("MobiusFactorJoinGram", 2, "AllDegreeGramFactorization", "apoly/theory222_join.py", "all-degree-exact"),
    ("BuildCapHistoryNerve", 2, "SquareZeroBarComplex", "apoly/theory222_bar.py", "finite-exact"),
    ("RequestShadedComparison", 2, "TracePreservingComparison", "apoly/theory222_shaded.py", "conditional"),
    ("SeparateDirectedTubeShadow", 2, "AnnularCompletionRequest", "apoly/theory222_tube.py", "all-degree-separator"),
    ("CalibrateMaskedIntermediate", 2, "CalibrationPacket", "apoly/theory222_calibration.py", "calibration"),
    ("AdjudicateConstructionSketch", 1, "TypedOutcome", "apoly/theory222_adjudication.py", "manual-scoped"),
)


class PublicationError(RuntimeError):
    pass


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def run_checked(argv):
    answer = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True, timeout=1800)
    if answer.returncode:
        raise PublicationError(f"command failed: {' '.join(argv)}\n{answer.stdout[-3000:]}{answer.stderr[-3000:]}")
    return answer


def expected(work):
    matches = re.findall(r"\((evidence/[^)]+\.json)\)", (ROOT / f"work-{work}.md").read_text())
    if not matches or not (ROOT / matches[-1]).exists():
        raise PublicationError(f"missing Work/evidence address {work}")
    return matches[-1]


def phase_bounds():
    for name in PHASE_NAMES:
        claim, first, _topics = PHASES[name]
        yield name, claim, first, first + 31


def source_audit(text):
    return {
        "sorry": bool(re.search(r"(?m)^\s*sorry\b|:=\s*by\s+sorry\b", text)),
        "admit": bool(re.search(r"(?m)^\s*admit\b", text)),
        "project_axiom": bool(re.search(r"(?m)^\s*axiom\s+", text)),
        "native_decide": "native_decide" in text,
        "unsafe": bool(re.search(r"(?m)^\s*unsafe\s+", text)),
        "trivial": bool(re.search(r"Prop\s*:=\s*True", text)),
    }


def parse_export(output):
    declarations = []; starts = 0; ending = None
    for line in output.splitlines():
        if not line.startswith("{"): continue
        try: row = json.loads(line)
        except json.JSONDecodeError: continue
        if row.get("record") == "theory222_export_start": starts += 1
        elif row.get("record") == "declaration": declarations.append(row)
        elif row.get("record") == "theory222_export_end": ending = row
    if starts != 1 or ending is None or ending["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory222 Lean export")
    declarations.sort(key=lambda row: row["name"])
    return declarations, ending


def lean_receipt():
    sources = []
    for relative in MODULE_PATHS:
        text = (ROOT / relative).read_text(); audit = source_audit(text)
        if any(audit.values()): raise PublicationError(f"formal source audit failed: {relative}: {audit}")
        sources.append({"path": relative, "sha256": file_digest(relative), "audit": audit})
    run_checked(["./lean-env.sh", "lake", "build"])
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory222Export.lean"])
    status = run_checked(["./lean-env.sh", "status"])
    declarations, summary = parse_export(exported.stdout + "\n" + exported.stderr)
    modules = {"EnvLean." + Path(path).stem for path in MODULE_PATHS}
    if {row["module"] for row in declarations} != modules:
        raise PublicationError("Lean module set mismatch")
    unexpected = sorted({axiom for row in declarations for axiom in row["axioms"]
                         if axiom not in STANDARD_AXIOMS})
    if unexpected: raise PublicationError(f"unexpected Lean axioms: {unexpected}")
    return seal({"schema": "Theory222-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh lake build", "./lean-env.sh lake env lean Theory222Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources, "declarations": declarations,
        "declaration_count": len(declarations), "summary": summary,
        "unexpected_axioms": unexpected, "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build, audited sources, and elaborated environment export"})


def completeness():
    panels = []; receipts = []
    for name, _claim, first, last in phase_bounds():
        path = f"theory222-{name}-phase-panel.json"; panel = load(path)
        if not valid_digest(panel) or panel["failures"]: raise PublicationError(f"invalid phase panel {path}")
        panels.append({"phase": name, "path": path, "digest": panel["digest"],
                       "sha256": file_digest(path), "works": [first, last]})
        for work in range(first, last + 1):
            evidence = expected(work); receipt = load(evidence)
            if receipt.get("work") != work or receipt.get("phase") != name:
                raise PublicationError(f"receipt mismatch {work}")
            if receipt.get("panel_digest") != panel["digest"] or not all(receipt["phase_checks"].values()):
                raise PublicationError(f"failed receipt {work}")
            receipts.append({"work": work, "evidence": evidence, "sha256": file_digest(evidence),
                             "document": receipt["document"]})
    return seal({"schema": "Theory222-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [FIRST_WORK, LAST_WORK], "historical_work_replays": 0,
        "automatic_promotions": 0})


def parent_pins():
    return seal({"schema": "Theory222-parent-pins-v1", "pins": {
        "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
        "atlas_target_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "Theory221_closure_sha256": file_digest("theory221-closure-panel.json"),
        "Theory221_closure_digest": load("theory221-closure-panel.json")["digest"],
        "campaign_contract_sha256": file_digest("theory222-campaign-contract.json"),
        "campaign_contract_digest": load("theory222-campaign-contract.json")["digest"],
    }})


BUILDERS = {
    "construction-sketch": build_sketch, "spine": build_spine, "interfaces": build_interfaces,
    "residual": build_residual, "hypergraph": build_hypergraph, "automata": build_automata,
    "markov": build_markov, "join": build_join, "bar": build_bar, "shaded": build_shaded,
    "tube": build_tube, "calibration": build_calibration, "benchmarks": build_benchmarks,
    "adjudication": build_adjudication, "checkers": build_checkers,
    "discovery": build_discovery, "synthesis": build_synthesis,
}


def independent_reconstruction(lean):
    checks = {}; digests = {}; reruns = {}
    for name, builder in BUILDERS.items():
        panel, result = builder(False); reruns[name] = result
        checks[name + "_panel"] = canonical(panel) == canonical(load(f"theory222-{name}-computation-panel.json"))
        checks[name + "_result"] = canonical(result) == canonical(load(f"theory222-{name}.json"))
        checks[name + "_digest"] = valid_digest(load(f"theory222-{name}.json")); digests[name] = result["digest"]
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.MarkovObstruction222.no_weights_for_native_rectangle",
        "EnvLean.MarkovObstruction222.no_solution_of_linear_certificate",
        "EnvLean.JoinGram222.zetaGram_det",
        "EnvLean.BarHistory222.boundary_square_zero",
        "EnvLean.ConstructionSketch222.no_authority_automatically_promotes",
        "EnvLean.Theory222Kernel.promotion_firewall",
    }
    checks["kernel_witnesses_present"] = required <= names
    checks["full_atlas_scan"] = reruns["spine"]["node_scan_count"] == 25771
    checks["legacy_import_232"] = reruns["construction-sketch"]["legacy_import_count"] == 232
    checks["minimal_gauge_circuit"] = reruns["markov"]["correction_grammar"][4]["certificate"]["circuit_support"] == 12
    checks["discriminant_seven"] = "x^2-7x+7" in reruns["join"]["degree_five_determinant"]
    checks["bar_homology_54"] = reruns["bar"]["homology_dimensions_mod_1000003"]["1"] == 54
    checks["forty_eight_adjudications"] = reruns["adjudication"]["manual_count"] == 48
    checks["all_clients_no_auto_promotion"] = all(row["automatic_promotions"] == 0 for row in reruns.values())
    if not all(checks.values()): raise PublicationError(f"independent reconstruction mismatch: {checks}")
    return seal({"schema": "Theory222-independent-reconstruction-v1", "checks": checks,
        "artifact_digests": digests, "historical_work_replays": 0, "automatic_promotions": 0,
        "authority": "fresh constructors, independent certificate arithmetic, Sage exact checks, and Lean export"})


def ranking_packet(synthesis):
    return seal({"schema": "Theory222-successor-ranking-v1", "parent": synthesis["digest"],
        "candidates": synthesis["successor_ranking"],
        "primary_recommendation": synthesis["successor_ranking"][0]["frontier"],
        "governing_rule": "freeze evidence, not ontology", "automatic_promotions": 0})


def grammar_bundle(pins):
    parent = reconstruct_grammar(PARENT_GRAMMAR); rows = []
    for name, _claim, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({"name": f"Theory222Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory222-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work})
        rows.append({"name": "Theory222Phase" + name.title().replace("_", ""), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory222-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None, "residual": "authority remains claim-local",
            "evidence": expected(last), "work": last})
    for name, arity, output, executor, status in SCHEMAS:
        rows.append({"name": "T222" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory222-construction-schema", "status": status,
            "semantic_executable": True, "executor": executor,
            "residual": "manual theorem promotion required", "evidence": "theory222-synthesis.json",
            "work": 24704})
    for index, row in enumerate(rows, 1): row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    p = pins["pins"]
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": p["grammar_manifest_sha256"], "parent_length": len(parent),
        "parent_target_digest": p["grammar_target_digest"],
        "delta_path": "atlas-deltas/theory222/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows)}
    return parent, rows, raw, manifest


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
        "orientation": "retained", "shape": "retained", "residual_family": "retained",
        "occurrence": "retained", "native_debt": "retained", "authority": "scoped",
        "registry_version": "Theory222-v1", **updates}


def atlas_additions(lean, synthesis, ranking):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append({"id": "t222-theory", "name": "Theory222 Global Construction Sketch Engine v1",
        "rank": 138, "lineage": "theory222", "status": "exact-formal-manual-open-separated",
        "carrier": "semantic spine, typed hypergraph, CEGIS, Markov/join/bar exact clients",
        "features": ["latent diagrams", "residual calculus", "native Markov obstruction",
                     "Mobius Gram factorization", "history bar"],
        "fiber": fibre(receiver="campaign-synthesis")})
    edges.append({"id": "t222-e-parent", "source": "t221-theory", "target": "t222-theory",
        "kind": "global-construction-sketch-extension", "strength": "append-only", "lossy": False,
        "open_frontier": True, "reflects": True, "guards": list(GUARDS), "evidence": expected(LAST_WORK)})
    for name, _claim, _first, last in phase_bounds():
        node = "t222-phase-" + name
        nodes.append({"id": node, "name": f"Theory222 {name}", "rank": 10,
            "lineage": "theory222-phase", "status": "panel-backed",
            "carrier": f"theory222-{name}-phase-panel.json", "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t222-e-phase-" + name, "source": node, "target": "t222-theory",
            "kind": "phase-to-synthesis", "strength": "validated", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
    clients = (
        ("construction-sketch", "ConstructionSketch common IR", "lossless-normalization"),
        ("spine", "Semantic spine and technique registry", "exact-index"),
        ("interfaces", "Structured interface foundry", "reviewed-and-provisional"),
        ("residual", "Compositional residual calculus", "formal-exact"),
        ("hypergraph", "Lazy latent hypergraph search", "proposal-only"),
        ("automata", "Automata-guided CEGIS", "checked-feedback"),
        ("markov", "Native Markov obstruction", "finite-and-rational-exact"),
        ("join", "Even-NC Mobius Gram theorem", "all-degree-exact"),
        ("bar", "Cap-history nerve bar", "finite-exact"),
        ("shaded", "Shaded Bisch-Jones cospan", "conditional"),
        ("tube", "Directed-history tube separator", "all-degree-separator"),
        ("calibration", "Masked and temporal calibration", "calibration"),
        ("benchmarks", "Nine benchmark halos", "manual-scoped"),
        ("adjudication", "Forty-eight manual outcomes", "manual-scoped"),
        ("checkers", "Independent reconstruction", "exact-checker"),
        ("discovery", "Discovery ledger", "mixed-guarded"),
        ("synthesis", "Theory222 synthesis", "manual-exact-separated"),
    )
    for slug, name, status in clients:
        node = "t222-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 7, "lineage": "theory222-client",
            "status": status, "carrier": f"theory222-{slug}.json",
            "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t222-e-client-" + slug, "source": node, "target": "t222-theory",
            "kind": "client-in-campaign", "strength": status, "lossy": False,
            "open_frontier": True, "reflects": True, "guards": list(GUARDS),
            "evidence": f"theory222-{slug}.json"})
    for index, row in enumerate(load("theory222-benchmarks.json")["halos"], 1):
        slug = safe(row["benchmark"]); node = "t222-benchmark-" + slug
        nodes.append({"id": node, "name": row["benchmark"], "rank": 5,
            "lineage": "theory222-benchmark", "status": row["authority"],
            "carrier": "theory222-benchmarks.json", "features": [row["advance"], row["new_input"]],
            "fiber": fibre(receiver="benchmark-halo", missing=row["remaining"])})
        edges.append({"id": f"t222-e-benchmark-{index}", "source": node,
            "target": "t222-client-benchmarks", "kind": "lane-in-halo", "strength": row["advance"],
            "lossy": False, "open_frontier": True, "reflects": True, "guards": list(GUARDS),
            "evidence": "theory222-benchmarks.json"})
    coordinates = (
        ("InterfaceStateProfile", [161, 5077, 20540], "interfaces", "exact-index"),
        ("SemanticSpineCount", 5181, "spine", "exact-index"),
        ("TechniqueSignatureCount", 8063, "spine", "exact-index"),
        ("ActiveConstructionRules", 38, "hypergraph", "finite-exact"),
        ("LegacySketchImportCount", 232, "construction-sketch", "lossless-import"),
        ("AdjudicationOutcomeProfile", load("theory222-adjudication.json")["outcome_histogram"], "adjudication", "manual-scoped"),
        ("MarkovGaugeRank", [71, 72], "markov", "rational-exact"),
        ("MarkovCircuitSupport", 12, "markov", "rational-exact"),
        ("DegreeFiveGramExponents", [273, 572, 112, 20, 2], "join", "sage-exact"),
        ("HistoryBarChains", [17, 439, 549, 180], "bar", "finite-exact"),
        ("HistoryBarRanks", [16, 369, 180], "bar", "modular-exact"),
        ("HistoryBarHomology", [1, 54, 0, 0], "bar", "modular-exact"),
        ("RotationIsotropyLoops", [2, 8, 24, 80, 310], "tube", "finite-exact"),
        ("LeanDeclarationCount", lean["declaration_count"], "formal", "kernel-checked"),
    )
    for name, values, client, authority in coordinates:
        node = "t222-coordinate-" + safe(name)
        evidence = f"theory222-{client}.json" if client != "formal" else "theory222-lean-build-receipt.json"
        nodes.append({"id": node, "name": name, "rank": 1, "lineage": "theory222-coordinate",
            "status": authority, "carrier": evidence, "features": [values],
            "fiber": fibre(receiver="typed-coordinate", authority=authority, values=values)})
        edges.append({"id": "t222-e-coordinate-" + safe(name), "source": node,
            "target": "t222-theory", "kind": "coordinate-in-registry", "strength": "typed-addressed",
            "lossy": False, "open_frontier": False, "reflects": True, "guards": list(GUARDS),
            "evidence": evidence})
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower(); node = "t222-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
            "lineage": "theory222-formal", "status": "kernel-checked", "carrier": relative,
            "features": [f"{count} exported declarations"],
            "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked", source_sha256=file_digest(relative))})
        edges.append({"id": "t222-e-formal-" + slug, "source": node, "target": "t222-theory",
            "kind": "formal-module-of-campaign", "strength": "kernel-checked-build", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS),
            "evidence": "theory222-lean-build-receipt.json"})
    cell_rows = (
        ("IR", "common construction-sketch IR", ["t222-client-construction-sketch"]),
        ("spine", "semantic spine and proof fibres", ["t222-client-spine", "t222-cell-IR"]),
        ("interfaces", "structured interface foundry", ["t222-client-interfaces", "t222-cell-spine"]),
        ("residual", "compositional residual calculus", ["t222-client-residual", "t222-cell-interfaces"]),
        ("hypergraph", "latent hypergraph synthesizer", ["t222-client-hypergraph", "t222-cell-residual"]),
        ("CEGIS", "automata feedback square", ["t222-client-automata", "t222-cell-hypergraph"]),
        ("Markov", "Markov correction obstruction ladder", ["t222-client-markov", "t222-cell-CEGIS"]),
        ("Gram", "all-degree Mobius Gram factorization", ["t222-client-join", "t222-cell-hypergraph"]),
        ("shaded", "shaded comparison cospan", ["t222-client-shaded", "t222-cell-Markov"]),
        ("bar", "addressed history bar", ["t222-client-bar", "t222-cell-residual"]),
        ("tube", "directed-history tube separator", ["t222-client-tube", "t222-cell-bar", "t222-cell-shaded"]),
        ("calibration", "masked temporal calibration", ["t222-client-calibration", "t222-cell-hypergraph"]),
        ("benchmark", "nine-lane benchmark halo", ["t222-client-benchmarks", "t222-cell-calibration"]),
        ("adjudication", "manual candidate adjudication", ["t222-client-adjudication", "t222-cell-CEGIS"]),
        ("formal", "selective formal and independent assurance", ["t222-client-checkers",
            "t222-formal-markovobstruction222", "t222-formal-joingram222", "t222-formal-barhistory222"]),
        ("unified", "Theory222 unified synthesis", ["t222-cell-Markov", "t222-cell-Gram",
            "t222-cell-tube", "t222-cell-adjudication", "t222-cell-formal", "t222-client-synthesis"]),
    )
    for index, (slug, name, incidence) in enumerate(cell_rows):
        cells.append({"id": "t222-cell-" + slug, "name": name, "rank": 15 + min(index, 7),
            "status": "guarded-cross-chart", "incidence": incidence,
            "fiber": fibre(receiver=slug, authority="mixed-guarded")})
    for name, _arity, output, executor, status in SCHEMAS:
        routes.append({"id": "T222-SCHEMA-" + safe(name).upper(), "role": "construction-schema",
            "status": status, "evidence": executor, "route": [name, output], "authority": status,
            "residual": "manual promotion required"})
    for row in load("theory222-adjudication.json")["findings"]:
        routes.append({"id": row["id"], "role": "manual-adjudication", "status": row["outcome"],
            "evidence": "theory222-adjudication.json", "route": [row["candidate"], row["checker"]],
            "authority": row["authority"], "residual": row["missing"]})
    for row in load("theory222-checkers.json")["counterexamples"]:
        routes.append({"id": row["id"], "role": "minimal-counterexample", "status": row["status"],
            "evidence": "theory222-checkers.json", "route": [row["source"], row["target"]],
            "authority": "exact scoped checker", "residual": row["name"]})
    for row in load("theory222-discovery.json")["discoveries"]:
        routes.append({"id": row["id"], "role": "cross-client-discovery", "status": row["kind"],
            "evidence": "theory222-discovery.json", "route": [row["name"], row["statement"]],
            "authority": row["kind"], "residual": "scope guards retained"})
    for index, row in enumerate(load("theory222-calibration.json")["masked_recovery"], 1):
        routes.append({"id": f"T222-CAL-{index:02d}", "role": "masked-calibration",
            "status": "passed" if row["passed"] else "failed", "evidence": "theory222-calibration.json",
            "route": row["hidden_rules"] + [row["target"]], "authority": "calibration",
            "residual": "recovery does not establish novelty"})
    for row in ranking["candidates"]:
        routes.append({"id": f"T222-SEARCH-{row['rank']:02d}", "role": "ranked-manual-successor",
            "status": "open", "evidence": "theory222-successor-ranking.json", "route": [row["frontier"]],
            "authority": "manual synthesis", "residual": row["why"]})
        residuals.append({"id": f"T222-RESIDUAL-{row['rank']:02d}", "carrier": "t222-theory",
            "observer": "construction/native debt", "kernel": row["frontier"],
            "zero_means": row["why"] + " is discharged", "status": "open", "guards": list(GUARDS),
            "fiber": fibre(authority="proposal", guard=row["guard"])})
    for index, row in enumerate(load("theory222-benchmarks.json")["halos"], 1):
        residuals.append({"id": f"T222-RESIDUAL-BENCHMARK-{index}", "carrier": "t222-theory",
            "observer": "benchmark native debt", "kernel": row["remaining"],
            "zero_means": row["benchmark"] + " reaches its named receiver", "status": "open",
            "guards": list(GUARDS), "fiber": fibre(authority="conditional", advance=row["advance"])})
    residuals.extend((
        {"id": "T222-RESIDUAL-MARKOV-LOCAL", "carrier": "t222-theory",
         "observer": "adjoint exponent cocycle", "kernel": "minimal 12-equation circuit",
         "zero_means": "a diagonal local gauge exists", "status": "certified-nonzero-through-degree-three",
         "guards": list(GUARDS), "fiber": fibre(authority="rational-exact")},
        {"id": "T222-RESIDUAL-SHADED-COMPARISON", "carrier": "t222-theory",
         "observer": "native comparison debt", "kernel": load("theory222-shaded.json")["missing_for_native_comparison"],
         "zero_means": "the finite carrier realizes the target standard invariant", "status": "open",
         "guards": list(GUARDS), "fiber": fibre(authority="conditional")},
        {"id": "T222-RESIDUAL-BAR-ANALYTIC", "carrier": "t222-theory",
         "observer": "analytic completion debt", "kernel": load("theory222-bar.json")["not_yet"],
         "zero_means": "the history bar supports the guarded L2 package", "status": "open",
         "guards": list(GUARDS), "fiber": fibre(authority="open")},
        {"id": "T222-RESIDUAL-TUBE-ANNULAR", "carrier": "t222-theory",
         "observer": "annular native debt", "kernel": load("theory222-tube.json")["annular_completion_request"]["required_inputs"],
         "zero_means": "the directed shadow extends to a genuine tube candidate", "status": "open",
         "guards": list(GUARDS), "fiber": fibre(authority="open")},
    ))
    return out


def atlas_bundle(lean, synthesis, ranking, pins):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(lean, synthesis, ranking)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({"format_version": 2,
        "identifier": "Coh_poly/Theory222-global-construction-sketch-engine-atlas/v1",
        "work": LAST_WORK, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory222/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", []))
                            + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": synthesis["aggregate_theorem"],
        "authority": "kernel, exact, analytic, source, manual, conditional, analogy, proposal, and open remain separate"})
    target = dict(overlay); target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raws = {}; collections = {}; deltas = {}
    for name in COLLECTIONS:
        start = len(parent[name]); rows = new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + index, "payload": row}) + "\n"
                      for index, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows),
            "target_length": start + len(rows), "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": f"atlas-deltas/theory222/atlas/{name}.jsonl",
            "file_sha256": hashlib.sha256(raw).hexdigest(), "record_count": len(rows)}
    p = pins["pins"]
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": p["atlas_manifest_sha256"],
        "parent_semantic_digest": p["atlas_target_digest"], "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay, "target_semantic_digest": digest_value(target)}
    return parent, new, target, raws, manifest


def validate_atlas(parent, new, target):
    for name in COLLECTIONS:
        parent_ids = {row["id"] for row in parent[name]}; ids = [row["id"] for row in new[name]]
        if len(ids) != len(set(ids)) or parent_ids.intersection(ids):
            raise PublicationError(f"atlas ID collision: {name}")
    node_ids = {row["id"] for row in target["nodes"]}
    relation_ids = node_ids | {row["id"] for row in target["edges"]} | {row["id"] for row in target["higher_cells"]}
    if any(row["source"] not in node_ids or row["target"] not in node_ids for row in new["edges"]):
        raise PublicationError("dangling atlas edge")
    if any(item not in relation_ids for row in new["higher_cells"] for item in row["incidence"]):
        raise PublicationError("dangling higher incidence")
    if any(row["carrier"] not in node_ids for row in new["residual_signatures"]):
        raise PublicationError("dangling residual carrier")
    if target["global_counts"] != {name: len(target[name]) for name in COLLECTIONS}:
        raise PublicationError("atlas count mismatch")


def install(outputs):
    for path, data in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and path.read_bytes() != data:
            raise PublicationError(f"immutable output differs: {path.relative_to(ROOT)}")
        if not path.exists(): path.write_bytes(data)


def synthesis_document(panel, synthesis, ranking, atlas_manifest):
    discoveries = load("theory222-discovery.json")["discoveries"]
    results = "\n".join(f"{index}. **{row['name']}** — {row['statement']}"
                         for index, row in enumerate(discoveries, 1))
    successors = "\n".join(f"{row['rank']}. **{row['frontier']}** — {row['why']} Guard: {row['guard']}."
                            for row in ranking["candidates"])
    counts = atlas_manifest["top_level_overlay"]["global_counts"]
    metrics = synthesis["engine_metrics"]
    return f"""# Theory 222: Global Construction Sketch Engine v1

Theory222 turns the accumulated relation atlas into an active, typed space of possible
constructions while preserving the governing rule **freeze evidence, not ontology**. Search
exposes diagrams, residuals, latent objects, and missing hypotheses; exact mathematics and manual
adjudication remain authoritative.

## Aggregate theorem

{synthesis['aggregate_theorem']}

## Principal discoveries

{results}

## Engine coverage and adjudication

The engine scans {metrics['atlas_nodes_scanned']:,} parent nodes, searches a semantic spine of
{metrics['semantic_spine_nodes']:,} objects with {metrics['technique_signatures']:,} technique
signatures, and exposes {metrics['reviewed_interfaces']} reviewed plus
{metrics['provisional_interfaces']:,} provisional interfaces. It imports
{metrics['legacy_candidates_imported']} curated candidates losslessly, runs
{metrics['active_rules']} active construction rules, and manually adjudicates
{metrics['manual_adjudications']} diverse candidates. Opaque remains unknown; provisional remains
debt-bearing; no heuristic result self-promotes.

## Global atlas

The append-only atlas now contains {counts['nodes']} nodes, {counts['edges']} edges,
{counts['higher_cells']} higher cells, {counts['proof_routes']} proof routes, and
{counts['residual_signatures']} residual signatures.

## Successor frontier

{successors}

## Closure

Publication panel: `{panel['digest']}`. Five selective Lean modules, fresh constructor replay,
independent certificate arithmetic, grammar reconstruction, and atlas reconstruction pass. The
nonlocal adjoint is not called native; the history bar is not called L2-complete; and the shaded
cospan is not called a standard invariant.
"""


def build(write=False):
    synthesis = load("theory222-synthesis.json")
    pins = parent_pins(); complete = completeness(); lean = lean_receipt()
    reconstruction = independent_reconstruction(lean); ranking = ranking_packet(synthesis)
    _parent_grammar, grammar_rows, grammar_raw, grammar_manifest = grammar_bundle(pins)
    atlas_parent, atlas_new, atlas_target, atlas_raw, atlas_manifest = atlas_bundle(
        lean, synthesis, ranking, pins)
    validate_atlas(atlas_parent, atlas_new, atlas_target)
    checks = {
        "parent_pins_valid": valid_digest(pins),
        "campaign_complete": complete["receipt_count"] == 512 and complete["phase_count"] == 16,
        "default_Lean_build": lean["declaration_count"] >= 100,
        "formal_source_audit_clean": all(not any(row["audit"].values()) for row in lean["sources"]),
        "no_unexpected_Lean_axioms": not lean["unexpected_axioms"],
        "independent_reconstruction_exact": all(reconstruction["checks"].values()),
        "twenty_two_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == len(SCHEMAS) == 22,
        "fourteen_typed_coordinates": sum(row.get("lineage") == "theory222-coordinate" for row in atlas_new["nodes"]) == 14,
        "sixteen_cross_chart_cells": len(atlas_new["higher_cells"]) == 16,
        "atlas_referential_integrity": True,
        "full_parent_atlas_scan": reconstruction["checks"]["full_atlas_scan"],
        "minimal_gauge_circuit": reconstruction["checks"]["minimal_gauge_circuit"],
        "discriminant_seven_retained": reconstruction["checks"]["discriminant_seven"],
        "forty_eight_adjudications": reconstruction["checks"]["forty_eight_adjudications"],
        "seven_successors_retained": len(ranking["candidates"]) == 7,
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory222-publication-panel-v1", "theory": 222,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    if panel["failures"]: raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory222-parent-pins.json": json_bytes(pins),
        ROOT / "theory222-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory222-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory222-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory222-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory222-closure-panel.json": json_bytes(panel),
        ROOT / "theory-222.md": synthesis_document(panel, synthesis, ranking, atlas_manifest).encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items(): outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory222/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory222/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return panel


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
                      "atlas_target": panel["atlas_target_digest"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
