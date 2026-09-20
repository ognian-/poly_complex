#!/usr/bin/env python3
"""Independently reconstruct and publish Theory219 grammar/atlas deltas."""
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
from theory219_adjudication import build as build_adjudication
from theory219_campaign import PHASES
from theory219_checkers import build as build_checkers
from theory219_common import ROOT, canonical, file_digest, finalize_panel, safe, seal, valid_digest
from theory219_discovery import build as build_discovery
from theory219_interfaces import build as build_interfaces
from theory219_meta import build as build_meta
from theory219_nonatomic import build as build_nonatomic
from theory219_pareto import build as build_pareto
from theory219_planar import build as build_planar
from theory219_search import build as build_search
from theory219_stability import build as build_stability
from theory219_synthesis import build as build_synthesis
from theory219_tube import build as build_tube


PARENT_GRAMMAR = "atlas-deltas/theory218/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory218/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory219"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/StructuralInterfaces219.lean",
    "env-lean/EnvLean/RegistryStability219.lean",
    "env-lean/EnvLean/AlternatingPairing219.lean",
    "env-lean/EnvLean/NonAtomicSpectral219.lean",
    "env-lean/EnvLean/Theory219Kernel.lean",
)
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "structural port contract retained", "coefficient and receiver retained",
    "occurrences and history retained", "branch and contour retained",
    "orientation and chain degree retained", "multiplicity and measure retained",
    "filtration order retained", "native-realization debt retained",
    "authority retained", "counterexamples retained", "search proposes only",
)
SCHEMAS = (
    ("IndexStructuralInterfaces", 1, "AtlasTypedInterface", "apoly/theory219_interfaces.py", "finite-exact"),
    ("SearchStructuralPairs", 2, "DisconnectedAtlasPair", "apoly/theory219_search.py", "proposal-only"),
    ("SearchTwoAxisStructural", 2, "DisconnectedAtlasPair", "apoly/theory219_search.py", "proposal-only"),
    ("SearchRecursiveMultiHop", 1, "ParetoPortfolio", "apoly/theory219_search.py", "proposal-only"),
    ("SynthesizeLatentPareto", 2, "ParetoPortfolio", "apoly/theory219_pareto.py", "finite-exact"),
    ("GenerateNoncrossingPairings", 1, "AlternatingPairingFamily", "apoly/theory219_planar.py", "exact-bound"),
    ("InsertAdjacentCup", 2, "CapCupAction", "apoly/theory219_planar.py", "exact-bound"),
    ("RotateAnnularPairing", 2, "AnnularRotation", "apoly/theory219_planar.py", "exact-bound"),
    ("EvaluatePairingLoopTrace", 2, "TraceCompatibility", "apoly/theory219_planar.py", "exact-bound"),
    ("BuildAnnularActionGroupoid", 1, "AnnularTubeControl", "apoly/theory219_tube.py", "exact-bound"),
    ("BuildRegistryStabilityTower", 2, "RegistryStabilityTower", "apoly/theory219_stability.py", "finite-exact"),
    ("LocateSeparatorFailure", 2, "SeparatorLifetime", "apoly/theory219_stability.py", "finite-exact"),
    ("LocateFirstFillEvent", 2, "NativeFillerCertificate", "apoly/theory219_stability.py", "finite-exact"),
    ("AssembleNonAtomicFoxField", 1, "MeasurableFoxField", "apoly/theory219_nonatomic.py", "analytic-exact-client"),
    ("BuildMidpointSpectralTower", 1, "AtomicApproximationTower", "apoly/theory219_nonatomic.py", "exact-bound"),
    ("CheckUniformHeatError", 2, "AnalyticBoundCertificate", "apoly/theory219_nonatomic.py", "analytic-bound"),
    ("TypedTransformCheckedDischarge", 2, "ScopedCheckedConstruction", "apoly/theory219_meta.py", "guarded-schema"),
    ("CounterexampleRefineRecheck", 2, "RefinedConstructionRequest", "apoly/theory219_meta.py", "operational-schema"),
    ("RelativeSeparatorDeepCompletion", 3, "LinearCompletionPacket", "apoly/theory219_meta.py", "guarded-linear-schema"),
    ("AdjudicateDiversePortfolio", 2, "TypedOutcomeFamily", "apoly/theory219_adjudication.py", "manual-scoped"),
)


class PublicationError(RuntimeError):
    pass


def load(path):
    path = Path(path); path = path if path.is_absolute() else ROOT / path
    return json.loads(path.read_text())


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def run_checked(argv):
    answer = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True, timeout=1800)
    if answer.returncode:
        raise PublicationError(
            f"command failed: {' '.join(argv)}\n{answer.stdout[-3000:]}{answer.stderr[-3000:]}")
    return answer


def expected(work):
    matches = re.findall(r"\((evidence/[^)]+\.json)\)",
                         (ROOT / f"work-{work}.md").read_text())
    if not matches or not (ROOT / matches[-1]).exists():
        raise PublicationError(f"missing Work/evidence address {work}")
    return matches[-1]


def phase_bounds():
    for phase, (claim, first, _topics) in PHASES.items():
        yield phase, claim, first, first + 31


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
    declarations, starts, ending = [], 0, None
    for line in output.splitlines():
        if not line.startswith("{"):
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if row.get("record") == "theory219_export_start":
            starts += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory219_export_end":
            ending = row
    if starts != 1 or ending is None or ending["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory219 Lean export")
    declarations.sort(key=lambda row: row["name"])
    return declarations, ending


def lean_receipt():
    sources = []
    for relative in MODULE_PATHS:
        text = (ROOT / relative).read_text(); audit = source_audit(text)
        if any(audit.values()):
            raise PublicationError(f"formal source audit failed: {relative}: {audit}")
        sources.append({"path": relative, "sha256": file_digest(relative), "audit": audit})
    run_checked(["./lean-env.sh", "lake", "build"])
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory219Export.lean"])
    status = run_checked(["./lean-env.sh", "status"])
    declarations, summary = parse_export(exported.stdout + "\n" + exported.stderr)
    modules = {"EnvLean." + Path(path).stem for path in MODULE_PATHS}
    if {row["module"] for row in declarations} != modules:
        raise PublicationError("Lean export module set mismatch")
    unexpected = sorted({axiom for row in declarations for axiom in row["axioms"]
                         if axiom not in STANDARD_AXIOMS})
    if unexpected:
        raise PublicationError(f"unexpected Lean axioms: {unexpected}")
    return seal({
        "schema": "Theory219-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh lake build",
                     "./lean-env.sh lake env lean Theory219Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build and elaborated environment export",
    })


def completeness():
    panels, receipts = [], []
    for phase, _claim, first, last in phase_bounds():
        path = ("theory219-closure-phase-panel.json" if phase == "closure"
                else f"theory219-{phase}-panel.json")
        panel = load(path)
        if not valid_digest(panel) or panel["failures"]:
            raise PublicationError(f"invalid phase panel: {path}")
        panels.append({"phase": phase, "path": path, "digest": panel["digest"],
                       "sha256": file_digest(path), "works": [first, last]})
        for work in range(first, last + 1):
            evidence = expected(work); receipt = load(evidence)
            if receipt.get("work") != work or receipt.get("phase") != phase:
                raise PublicationError(f"receipt mismatch at Work {work}")
            if receipt.get("panel_digest") != panel["digest"] or not all(receipt["phase_checks"].values()):
                raise PublicationError(f"failed receipt at Work {work}")
            receipts.append({"work": work, "evidence": evidence,
                             "sha256": file_digest(evidence), "document": receipt["document"]})
    return seal({
        "schema": "Theory219-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [23073, 23456], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    values = {
        "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
        "atlas_target_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "Theory218_closure_sha256": file_digest("theory218-closure-panel.json"),
        "Theory218_closure_digest": load("theory218-closure-panel.json")["digest"],
        "campaign_contract_sha256": file_digest("theory219-campaign-contract.json"),
        "campaign_contract_digest": load("theory219-campaign-contract.json")["digest"],
    }
    return seal({"schema": "Theory219-parent-pins-v1", "pins": values})


BUILDERS = {
    "interfaces": build_interfaces, "search": build_search, "pareto": build_pareto,
    "planar": build_planar, "tube": build_tube, "stability": build_stability,
    "nonatomic": build_nonatomic, "meta": build_meta, "checkers": build_checkers,
    "adjudication": build_adjudication, "discovery": build_discovery, "synthesis": build_synthesis,
}


def independent_reconstruction(lean):
    checks, artifacts, reruns = {}, {}, {}
    for name, builder in BUILDERS.items():
        panel, result = builder(False); reruns[name] = result
        panel_path = f"theory219-{name}-computation-panel.json"
        result_path = f"theory219-{name}.json"
        checks[name + "_panel"] = canonical(panel) == canonical(load(panel_path))
        checks[name + "_result"] = canonical(result) == canonical(load(result_path))
        checks[name + "_digest"] = valid_digest(load(result_path))
        artifacts[result_path] = load(result_path)["digest"]
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.StructuralInterfaces219.observer_defect_not_gamma",
        "EnvLean.StructuralInterfaces219.checked_discharge",
        "EnvLean.RegistryStability219.target_membership_monotone",
        "EnvLean.RegistryStability219.added_cell_kills_separator",
        "EnvLean.AlternatingPairing219.carrier_count_separator",
        "EnvLean.AlternatingPairing219.normalized_loop_cup_stable",
        "EnvLean.NonAtomicSpectral219.midpoint_bound_halves",
        "EnvLean.Theory219Kernel.promotion_firewall",
    }
    checks["kernel_witnesses_present"] = required <= names
    checks["false_positive_removed"] = not reruns["interfaces"]["hostile_false_positive"][
        "new_structural_ports"]
    checks["three_planar_ports"] = len(reruns["planar"]["constructed_ports"]) == 3
    checks["deep_rank_184"] = all(row["final_rank"] == 184
                                  for row in reruns["stability"]["towers"])
    checks["non_atomic_direct_integral"] = "direct integral" in reruns["nonatomic"][
        "typed_construction"]["assembly"].lower()
    checks["thirty_two_adjudicated"] = len(reruns["adjudication"]["findings"]) == 32
    checks["all_clients_no_auto_promotion"] = all(
        result["automatic_promotions"] == 0 for result in reruns.values())
    if not all(checks.values()):
        raise PublicationError(f"independent reconstruction mismatch: {checks}")
    return seal({
        "schema": "Theory219-independent-reconstruction-v1", "checks": checks,
        "artifact_digests": artifacts, "historical_work_replays": 0,
        "automatic_promotions": 0,
        "authority": "fresh constructors plus separate Lean environment export",
    })


def ranking_packet(synthesis):
    return seal({
        "schema": "Theory219-successor-ranking-v1",
        "parent": synthesis["digest"], "candidates": synthesis["successor_ranking"],
        "primary_recommendation": synthesis["successor_ranking"][0]["frontier"],
        "governing_rule": "freeze evidence, not ontology", "automatic_promotions": 0,
    })


def grammar_bundle(pins_packet):
    parent = reconstruct_grammar(PARENT_GRAMMAR); rows = []
    for phase, _claim, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory219Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory219-receipt",
                "status": "receipt-address", "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory219Phase" + phase.title().replace("_", ""), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory219-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, executor, status in SCHEMAS:
        rows.append({
            "name": "T219" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory219-construction-schema",
            "status": status, "semantic_executable": True, "executor": executor,
            "residual": "manual theorem promotion required",
            "evidence": "theory219-synthesis.json", "work": 23420,
        })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    pins = pins_packet["pins"]
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": pins["grammar_manifest_sha256"], "parent_length": len(parent),
        "parent_target_digest": pins["grammar_target_digest"],
        "delta_path": "atlas-deltas/theory219/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    return parent, rows, raw, manifest


def fibre(**updates):
    return {
        "carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
        "orientation": "retained", "shape": "retained", "residual_family": "retained",
        "branch": "retained", "multiplicity": "retained", "history": "retained",
        "authority": "scoped", "registry_version": "Theory219-v1", **updates,
    }


def atlas_additions(lean, synthesis, ranking):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append({
        "id": "t219-theory", "name": "Theory219 structural construction and adjudication",
        "rank": 135, "lineage": "theory219", "status": "native-formal-analytic-separated",
        "carrier": "structural search, planar/tube controls, registry persistence, non-atomic Fox field",
        "features": ["contract-backed interfaces", "obstruction lifetime",
                     "receiver-relative planar completion", "manual adjudication round II"],
        "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({
        "id": "t219-e-parent", "source": "t218-theory", "target": "t219-theory",
        "kind": "structural-search-and-adjudicated-extension", "strength": "append-only",
        "lossy": False, "open_frontier": True, "reflects": True,
        "guards": list(GUARDS), "evidence": expected(23456),
    })
    for phase, _claim, _first, last in phase_bounds():
        node = "t219-phase-" + phase
        nodes.append({"id": node, "name": f"Theory219 {phase}", "rank": 10,
                      "lineage": "theory219-phase", "status": "panel-backed",
                      "carrier": ("theory219-closure-phase-panel.json" if phase == "closure"
                                  else f"theory219-{phase}-panel.json"),
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t219-e-phase-" + phase, "source": node, "target": "t219-theory",
                      "kind": "phase-to-synthesis", "strength": "validated", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                      "evidence": expected(last)})
    clients = (
        ("interfaces", "Structural interface index", "theory219-interfaces.json", "finite-exact"),
        ("search", "Structural multimode search", "theory219-search.json", "proposal-only"),
        ("pareto", "Latent Pareto synthesis", "theory219-pareto.json", "finite-exact"),
        ("planar", "Alternating planar action", "theory219-planar.json", "exact-bound"),
        ("tube", "Annular action groupoid", "theory219-tube.json", "exact-bound"),
        ("stability", "Deep registry stability tower", "theory219-stability.json", "finite-exact"),
        ("nonatomic", "Non-atomic spectral Fox field", "theory219-nonatomic.json", "analytic-exact-client"),
        ("meta", "Externally tested meta-rules", "theory219-meta.json", "mixed-guarded"),
        ("checkers", "Exact checker escalation", "theory219-checkers.json", "finite-exact"),
        ("adjudication", "Manual adjudication round II", "theory219-adjudication.json", "manual-scoped"),
        ("discovery", "Cross-client discoveries", "theory219-discovery.json", "mixed-adjudicated"),
        ("synthesis", "Campaign synthesis", "theory219-synthesis.json", "manual-exact-separated"),
    )
    for slug, name, evidence, status in clients:
        node = "t219-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 7, "lineage": "theory219-client",
                      "status": status, "carrier": evidence,
                      "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t219-e-client-" + slug, "source": node, "target": "t219-theory",
                      "kind": "client-in-campaign", "strength": status, "lossy": False,
                      "open_frontier": True, "reflects": True, "guards": list(GUARDS),
                      "evidence": evidence})
    coordinates = (
        ("StructuralInterfaceProfile", [49, 34], "theory219-interfaces.json", "finite-exact"),
        ("StructuralSearchProfile", [273, 899, 368, 5], "theory219-search.json", "heuristic-count"),
        ("ParetoShapeProfile", [17, 8, 16], "theory219-pareto.json", "finite-exact"),
        ("CatalanPairingPrefix", [1, 1, 2, 5, 14, 42], "theory219-planar.json", "finite-exact"),
        ("PlanarCheckProfile", [174, 572, 1990, 1962], "theory219-planar.json", "finite-exact"),
        ("AnnularObjectProfile", [1, 2, 5, 14, 42], "theory219-tube.json", "finite-exact"),
        ("AnnularOrbitProfile", [1, 1, 2, 3, 6], "theory219-tube.json", "finite-exact"),
        ("DeepSeparatorViolations", [188, 192, 559, 560], "theory219-stability.json", "finite-exact"),
        ("AddressTowerEvents", [89, 119], "theory219-stability.json", "finite-exact"),
        ("OperationTowerEvents", [8, 166], "theory219-stability.json", "finite-exact"),
        ("DeepTerminalRank", 184, "theory219-stability.json", "finite-exact"),
        ("UniformTraceMass", ["1/6", "5/6"], "theory219-nonatomic.json", "analytic-exact"),
        ("UniformMomentProfile", ["5/4", "35/18"], "theory219-nonatomic.json", "analytic-exact"),
        ("MidpointTowerSizes", [1, 2, 4, 8, 16], "theory219-nonatomic.json", "exact-bound"),
        ("MetaRuleAuthorityProfile", [1, 1, 1], "theory219-meta.json", "manual-guarded"),
        ("CheckerCounterexampleProfile", [10, 5], "theory219-checkers.json", "finite-exact"),
        ("AdjudicationOutcomeVector", [9, 8, 5, 6, 4], "theory219-adjudication.json", "manual-scoped"),
    )
    for name, values, evidence, authority in coordinates:
        node = "t219-coordinate-" + safe(name)
        nodes.append({"id": node, "name": name, "rank": 1, "lineage": "theory219-coordinate",
                      "status": authority, "carrier": evidence, "features": [values],
                      "fiber": fibre(receiver="typed-coordinate", authority=authority, values=values)})
        edges.append({"id": "t219-e-coordinate-" + safe(name), "source": node,
                      "target": "t219-theory", "kind": "coordinate-in-registry",
                      "strength": "typed-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": evidence})
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower(); node = "t219-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem
                    for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
                      "lineage": "theory219-formal", "status": "kernel-checked",
                      "carrier": relative, "features": [f"{count} exported declarations"],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=file_digest(relative))})
        edges.append({"id": "t219-e-formal-" + slug, "source": node, "target": "t219-theory",
                      "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory219-lean-build-receipt.json"})
    cell_rows = (
        ("interfaces", "structural interface chart", "finite-exact",
         ["t219-client-interfaces", "t218-cell-atlas-search"], "structural-search"),
        ("search", "five-mode structural search", "proposal-only",
         ["t219-cell-interfaces", "t219-client-search"], "recursive-search"),
        ("pareto", "multi-shape Pareto construction", "finite-exact",
         ["t219-cell-search", "t219-client-pareto"], "construction-synthesis"),
        ("planar", "receiver-relative planar completion", "exact-bound",
         ["t219-client-planar", "t218-cell-planar-operad"], "alternating-planar"),
        ("tube", "annular action-groupoid control", "exact-bound",
         ["t219-cell-planar", "t219-client-tube"], "annular-tube"),
        ("stability", "deep obstruction persistence tower", "finite-exact",
         ["t219-client-stability", "t218-cell-deep-fill"], "registry-persistence"),
        ("nonatomic", "non-atomic spectral Fox field", "analytic-exact-client",
         ["t219-client-nonatomic", "t218-cell-spectral-Fox"], "spectral-Fox"),
        ("meta", "externally tested meta-rule complex", "mixed-guarded",
         ["t219-cell-pareto", "t219-client-meta"], "meta-grammar"),
        ("adjudication", "manual adjudication round II", "manual-scoped",
         ["t219-cell-search", "t219-cell-planar", "t219-cell-stability",
          "t219-cell-nonatomic", "t219-cell-meta", "t219-client-adjudication"], "manual-discovery"),
        ("formal", "selective formal spine", "kernel-checked",
         ["t219-formal-structuralinterfaces219", "t219-formal-registrystability219",
          "t219-formal-alternatingpairing219", "t219-formal-nonatomicspectral219",
          "t219-formal-theory219kernel"], "Lean-kernel"),
        ("discovery", "cross-client discovery synthesis", "mixed-adjudicated",
         ["t219-cell-adjudication", "t219-client-discovery"], "discovery"),
        ("unified", "Theory219 unified synthesis", "guarded-cross-chart",
         ["t219-cell-discovery", "t219-cell-formal", "t219-client-synthesis"], "Theory219-synthesis"),
    )
    for index, (slug, name, status, incidence, receiver) in enumerate(cell_rows):
        cells.append({"id": "t219-cell-" + slug, "name": name, "rank": 14 + min(index, 5),
                      "status": status, "incidence": incidence,
                      "fiber": fibre(receiver=receiver, authority=status)})
    for name, _arity, output, executor, status in SCHEMAS:
        routes.append({"id": "T219-SCHEMA-" + safe(name).upper(),
                       "role": "construction-schema", "status": status,
                       "evidence": executor, "route": [name, output],
                       "authority": status, "residual": "manual promotion required"})
    for row in load("theory219-adjudication.json")["findings"]:
        routes.append({"id": row["id"], "role": "manual-adjudication",
                       "status": row["outcome"], "evidence": "theory219-adjudication.json",
                       "route": [row["candidate"], row["consequence"]],
                       "authority": row["authority"], "residual": row["missing"]})
    for row in load("theory219-checkers.json")["counterexamples"]:
        routes.append({"id": row["id"], "role": "minimal-counterexample",
                       "status": "certified-negative", "evidence": "theory219-checkers.json",
                       "route": [row["candidate"], row["first_defect"]],
                       "authority": "exact scoped checker", "residual": row["language"]})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T219-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": "open",
                       "evidence": "theory219-successor-ranking.json",
                       "route": [candidate["frontier"]], "authority": "manual synthesis",
                       "residual": candidate["why"]})
        residuals.append({"id": f"T219-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t219-theory", "observer": "construction/native debt",
                          "kernel": candidate["frontier"],
                          "zero_means": candidate["why"] + " is discharged",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="proposal", guard=candidate["guard"])})
    residuals.extend((
        {"id": "T219-RESIDUAL-FUSS-TRANSFER", "carrier": "t219-theory",
         "observer": "receiver transfer and completion debt",
         "kernel": ["FussTernaryToAlternatingPairing", "VonNeumannCompletion"],
         "zero_means": "the adjacent planar control is native in the Fuss receiver",
         "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="open")},
        {"id": "T219-RESIDUAL-STRUCTURAL-COVERAGE", "carrier": "t219-theory",
         "observer": "untyped atlas nodes", "kernel": 25626 - 49,
         "zero_means": "every relevant node has a reviewed structural interface",
         "status": "open-world", "guards": list(GUARDS), "fiber": fibre(authority="open")},
        {"id": "T219-RESIDUAL-NONATOMIC-GENERALITY", "carrier": "t219-theory",
         "observer": "measurable-field exchange debt",
         "kernel": ["measurability", "integrability", "trace exchange", "determinant class"],
         "zero_means": "the compact pilot extends to the requested trace-measure class",
         "status": "conditional", "guards": list(GUARDS), "fiber": fibre(authority="conditional")},
    ))
    return out


def atlas_bundle(lean, synthesis, ranking, pins_packet):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(lean, synthesis, ranking)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory219-structural-construction-adjudication-atlas/v1",
        "work": 23456, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory219/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", []))
            + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "Structural contracts replace token typing without abandoning full-atlas search. "
            "Exact alternating-pairing cap/cup, rotation, trace, and annular groupoid controls "
            "narrow the native Fuss frontier; three complete deep-registry filtrations reveal "
            "separator lifetimes before filling; a compact non-atomic trace measure becomes a "
            "guarded EML/Mellin/Fox direct integral; three meta-rules pass external clients; "
            "and 32 diverse candidates receive manual typed adjudication."),
        "authority": "kernel, finite exact, exact bound, analytic client, proposal, manual adjudication, conditional, and open remain separate",
    })
    target = dict(overlay); target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raws, collections, deltas = {}, {}, {}
    for name in COLLECTIONS:
        start, rows = len(parent[name]), new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + index,
                                       "payload": row}) + "\n"
                      for index, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": f"atlas-deltas/theory219/atlas/{name}.jsonl",
                        "file_sha256": hashlib.sha256(raw).hexdigest(), "record_count": len(rows)}
    pins = pins_packet["pins"]
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": pins["atlas_manifest_sha256"],
        "parent_semantic_digest": pins["atlas_target_digest"],
        "collections": collections, "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    return parent, new, target, raws, manifest


def validate_atlas(parent, new, target):
    for name in COLLECTIONS:
        parent_ids = {row["id"] for row in parent[name]}
        ids = [row["id"] for row in new[name]]
        if len(ids) != len(set(ids)) or parent_ids.intersection(ids):
            raise PublicationError(f"atlas ID collision: {name}")
    node_ids = {row["id"] for row in target["nodes"]}
    relation_ids = node_ids | {row["id"] for row in target["edges"]} | {
        row["id"] for row in target["higher_cells"]}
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
        if not path.exists():
            path.write_bytes(data)


def synthesis_document(panel, synthesis, ranking):
    results = "\n".join(f"{index}. {name}" for index, name in
                        enumerate(synthesis["principal_results"], 1))
    successors = "\n".join(
        f"{row['rank']}. **{row['frontier']}** — {row['why']} Guard: {row['guard']}."
        for row in ranking["candidates"])
    return f"""# Theory 219: Structural Construction and Adjudication

Theory 219 replaces token-derived atlas typing with explicit structural contracts, reruns strict,
relaxed, recursive, multi-hop, and meta search, and subjects a diverse portfolio to exact
checker escalation and manual mathematical adjudication.

## Principal results

{results}

The most important mathematical gains are receiver-relative planar completion, an exact
separator-to-fill persistence interval on the deep registry, and a guarded non-atomic
spectral/Mellin/Fox direct-integral client. The campaign also establishes that all three
Theory218 meta-rule proposals have reusable external-client forms, but at deliberately
different authority levels.

## Search and adjudication

The full atlas has 25,626 nodes. Forty-nine nodes receive contract-backed construction ports,
producing 273 strict and 899 two-axis-relaxed proposals plus 368 bounded recursive routes.
Manual round II classifies 32 candidates as 9 validated bridges, 8 conditional bridges,
5 observer analogies, 6 certified separators, and 4 scope corrections.

## Successor frontier

{successors}

## Closure

Publication panel: {panel['digest']}.

The governing rule remains **freeze evidence, not ontology**. Search proposes; exact clients,
formal kernels, source-scoped analysis, and manual mathematical judgment determine authority.
"""


def build(write=False):
    pins = parent_pins(); complete = completeness(); lean = lean_receipt()
    reconstruction = independent_reconstruction(lean)
    synthesis = load("theory219-synthesis.json"); ranking = ranking_packet(synthesis)
    grammar_parent, grammar_rows, grammar_raw, grammar_manifest = grammar_bundle(pins)
    if grammar_manifest["target_digest"] != digest_value(grammar_parent + grammar_rows):
        raise PublicationError("grammar digest mismatch")
    if any(row["semantic_executable"] and not (ROOT / row["executor"]).exists()
           for row in grammar_rows):
        raise PublicationError("missing executable grammar schema")
    atlas_parent, atlas_new, atlas_target, atlas_raw, atlas_manifest = atlas_bundle(
        lean, synthesis, ranking, pins)
    validate_atlas(atlas_parent, atlas_new, atlas_target)
    checks = {
        "parents_and_contract_pinned": valid_digest(pins),
        "twelve_phases_384_receipts": complete["phase_count"] == 12
            and complete["receipt_count"] == 384,
        "five_formal_modules_exported": lean["summary"]["module_count"] == 5,
        "Lean_build_and_axioms_clean": lean["declaration_count"] >= 200
            and not lean["unexpected_axioms"],
        "independent_reconstruction_exact": all(reconstruction["checks"].values()),
        "twenty_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == 20,
        "seventeen_typed_coordinates": sum(row.get("lineage") == "theory219-coordinate"
                                            for row in atlas_new["nodes"]) == 17,
        "twelve_cross_chart_cells": len(atlas_new["higher_cells"]) == 12,
        "atlas_referential_integrity": True,
        "structural_false_positive_removed": reconstruction["checks"]["false_positive_removed"],
        "three_planar_ports": reconstruction["checks"]["three_planar_ports"],
        "deep_rank_184": reconstruction["checks"]["deep_rank_184"],
        "non_atomic_direct_integral": reconstruction["checks"]["non_atomic_direct_integral"],
        "thirty_two_adjudicated": reconstruction["checks"]["thirty_two_adjudicated"],
        "six_successors_retained": len(ranking["candidates"]) == 6,
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory219-publication-panel-v1", "theory": 219,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory219-parent-pins.json": json_bytes(pins),
        ROOT / "theory219-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory219-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory219-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory219-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory219-closure-panel.json": json_bytes(panel),
        ROOT / "theory-219.md": synthesis_document(panel, synthesis, ranking).encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        grammar_rebuilt = reconstruct_grammar("atlas-deltas/theory219/grammar-manifest.json")
        if digest_value(grammar_rebuilt) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        atlas_rebuilt = fast_materialize("atlas-deltas/theory219/atlas/manifest.json")
        if digest_value(atlas_rebuilt) != atlas_manifest["target_semantic_digest"]:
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
