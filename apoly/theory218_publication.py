#!/usr/bin/env python3
"""Reconstruct and publish Theory218 into the append-only grammar and atlas."""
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
from theory218_adapter import build as build_adapter
from theory218_atlas_search import build as build_atlas_search
from theory218_automata import build as build_automata
from theory218_campaign import PHASES
from theory218_checkers import build as build_checkers
from theory218_common import ROOT, canonical, file_digest, finalize_panel, safe, seal, valid_digest
from theory218_discovery import build as build_discovery
from theory218_fuss import build as build_fuss
from theory218_language import build as build_language
from theory218_meta import build as build_meta
from theory218_parameters import build as build_parameters
from theory218_relift import build as build_relift
from theory218_spectral import build as build_spectral
from theory218_synthesis import build as build_synthesis


PARENT_GRAMMAR = "atlas-deltas/theory217/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory217/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory218"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/ConstructionSynthesis218.lean",
    "env-lean/EnvLean/DeepRelift218.lean",
    "env-lean/EnvLean/EMLFoxFit218.lean",
    "env-lean/EnvLean/FussOperad218.lean",
    "env-lean/EnvLean/Theory218Kernel.lean",
)
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "typed ports retained", "coefficient and receiver retained", "occurrences retained",
    "branch and contour retained", "orientation and chain degree retained",
    "multiplicity retained", "native-realization debt retained", "authority retained",
    "counterexamples retained", "search proposes only",
)
SCHEMAS = (
    ("FitPowerJet", 1, "PowerLawParameter", "apoly/theory218_parameters.py", "exact-client"),
    ("FitGammaPoleLattice", 1, "GammaFactorParameters", "apoly/theory218_parameters.py", "exact-client"),
    ("AssembleFoxParameters", 3, "FoxParameterPacket", "apoly/theory218_adapter.py", "exact-client"),
    ("EnumerateOperationSubsets", 1, "RawCandidateCellFamily", "apoly/theory218_relift.py", "exact-client"),
    ("FilterCommutingCells", 2, "CandidateCellFamily", "apoly/theory218_relift.py", "exact-client"),
    ("OrientCandidateBoundaries", 2, "OrientedCellFamily", "apoly/theory218_relift.py", "exact-client"),
    ("SelectFullyDeepCells", 1, "DeepFiveCellRegistry", "apoly/theory218_relift.py", "exact-client"),
    ("SolveDeepBoundary", 2, "NativeFillerCertificate", "apoly/theory218_relift.py", "exact-client"),
    ("ColourAlternatingTrees", 1, "ColoredPlanarBasis", "apoly/theory218_fuss.py", "exact-client"),
    ("GenerateInsertionAction", 1, "PlanarInsertionLaw", "apoly/theory218_fuss.py", "exact-bound"),
    ("CompletePlanarTangleAction", 4, "PlanarTangleAction", "apoly/theory218_adapter.py", "conditional"),
    ("BuildSymmetricEnvelope", 3, "SymmetricEnvelope", "apoly/theory218_adapter.py", "conditional"),
    ("AssembleNativeFussTube", 2, "NativeFussTube", "apoly/theory218_adapter.py", "open"),
    ("CheckCandidateBody", 2, "CheckerVerdict", "apoly/theory218_checkers.py", "exact-client"),
    ("RunCounterexampleFeedback", 2, "CounterexamplePacket", "apoly/theory218_checkers.py", "exact-client"),
    ("ProjectOccurrenceAutomaton", 1, "OccurrenceRegistry", "apoly/theory218_automata.py", "finite-exact"),
    ("ProjectHistoryAutomaton", 1, "DerivationHistory", "apoly/theory218_automata.py", "finite-exact"),
    ("ProjectProspectiveAutomaton", 1, "CheckerRequest", "apoly/theory218_automata.py", "finite-exact"),
    ("AntiUnifyCheckedTraces", 2, "MetaRuleProposal", "apoly/theory218_meta.py", "proposal-only"),
    ("SearchDisconnectedPairs", 2, "DisconnectedAtlasPair", "apoly/theory218_atlas_search.py", "proposal-only"),
    ("SearchTwoAxisRelaxed", 2, "DisconnectedAtlasPair", "apoly/theory218_atlas_search.py", "proposal-only"),
    ("AtomicSpectrumToFoxSectors", 1, "FoxSectorSum", "apoly/theory218_spectral.py", "exact-finite"),
    ("AdjudicateCandidate", 2, "TypedOutcome", "apoly/theory218_discovery.py", "manual-scoped"),
    ("RefineVirtualIndexedFamily", 1, "VirtualConstruction", "apoly/theory218_adapter.py", "formal-exact"),
    ("PublishTheory218Atlas", 2, "AppendOnlyAtlasDelta", "apoly/theory218_publication.py", "closure"),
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
        if row.get("record") == "theory218_export_start":
            starts += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory218_export_end":
            ending = row
    if starts != 1 or ending is None or ending["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory218 Lean export")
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
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory218Export.lean"])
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
        "schema": "Theory218-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh lake build",
                     "./lean-env.sh lake env lean Theory218Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build and elaborated environment export",
    })


def completeness():
    panels, receipts = [], []
    for phase, _claim, first, last in phase_bounds():
        path = ("theory218-closure-phase-panel.json" if phase == "closure"
                else f"theory218-{phase}-panel.json")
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
        "schema": "Theory218-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [22689, 23072], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    values = {
        "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
        "atlas_target_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "Theory217_closure_sha256": file_digest("theory217-closure-panel.json"),
        "Theory217_closure_digest": load("theory217-closure-panel.json")["digest"],
        "campaign_contract_sha256": file_digest("theory218-campaign-contract.json"),
        "campaign_contract_digest": load("theory218-campaign-contract.json")["digest"],
    }
    return seal({"schema": "Theory218-parent-pins-v1", "pins": values})


def independent_reconstruction(lean):
    builders = {
        "language": build_language, "parameters": build_parameters,
        "relift": build_relift, "fuss": build_fuss, "adapter": build_adapter,
        "checkers": build_checkers, "automata": build_automata, "meta": build_meta,
        "atlas-search": build_atlas_search, "spectral": build_spectral,
        "discovery": build_discovery, "synthesis": build_synthesis,
    }
    checks, artifacts, reruns = {}, {}, {}
    for name, builder in builders.items():
        panel, result = builder(False); reruns[name] = result
        panel_path = f"theory218-{name}-computation-panel.json"
        result_path = f"theory218-{name}.json"
        checks[name + "_panel"] = canonical(panel) == canonical(load(panel_path))
        checks[name + "_result"] = canonical(result) == canonical(load(result_path))
        checks[name + "_digest"] = valid_digest(load(result_path))
        artifacts[result_path] = load(result_path)["digest"]
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.ConstructionSynthesis218.proposal_cannot_self_promote",
        "EnvLean.DeepRelift218.added_boundary_kills_separator",
        "EnvLean.DeepRelift218.global_H4_rank",
        "EnvLean.EMLFoxFit218.power_second_consistency",
        "EnvLean.EMLFoxFit218.equal_zero_mass_does_not_fix_zeta",
        "EnvLean.FussOperad218.leaves_eq_two_internal_add_one",
        "EnvLean.Theory218Kernel.promotion_firewall",
    }
    checks["kernel_witnesses_present"] = required <= names
    checks["six_cell_deep_filler"] = (
        reruns["relift"]["coordinate_796_classification"]["filler_cell_count"] == 6
        and reruns["relift"]["coordinate_796_classification"]["full_deep_fill_exists"])
    checks["all_planar_bounded_coherences"] = (
        reruns["fuss"]["bounded_planar_insertion_action"]["coherence"]["nested_failures"] == []
        and reruns["fuss"]["bounded_planar_insertion_action"]["coherence"]["disjoint_failures"] == [])
    checks["three_automata_live"] = all(
        value == 4 for value in reruns["automata"]["projection_counts"].values())
    checks["full_parent_atlas_scanned"] = reruns["atlas-search"]["scan"]["nodes"] == 25581
    checks["four_validated_discoveries"] = (
        reruns["discovery"]["outcome_counts"]["validated-bridge"] == 4)
    checks["all_clients_no_auto_promotion"] = all(
        result["automatic_promotions"] == 0 for result in reruns.values())
    if not all(checks.values()):
        raise PublicationError(f"independent reconstruction mismatch: {checks}")
    return seal({
        "schema": "Theory218-independent-reconstruction-v1", "checks": checks,
        "artifact_digests": artifacts, "historical_work_replays": 0,
        "automatic_promotions": 0,
        "authority": "fresh constructors plus separate Lean environment export",
    })


def ranking_packet(synthesis):
    return seal({
        "schema": "Theory218-successor-ranking-v1",
        "parent": synthesis["digest"],
        "candidates": synthesis["successor_ranking"],
        "primary_recommendation": synthesis["successor_ranking"][0]["frontier"],
        "governing_rule": "freeze evidence, not ontology",
        "automatic_promotions": 0,
    })


def grammar_bundle(pins_packet):
    parent = reconstruct_grammar(PARENT_GRAMMAR); rows = []
    for phase, _claim, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory218Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory218-receipt",
                "status": "receipt-address", "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory218Phase" + phase.title().replace("_", ""), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory218-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, executor, status in SCHEMAS:
        rows.append({
            "name": "T218" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory218-construction-schema",
            "status": status, "semantic_executable": True, "executor": executor,
            "residual": "manual theorem promotion required", "evidence": expected(23060), "work": 23060,
        })
    for proposal in load("theory218-meta.json")["proposals"]:
        rows.append({
            "name": "T218Meta" + proposal["name"], "arity": 1,
            "input_sorts": ["CheckedConstructionTrace"], "output_sort": "MetaRuleProposal",
            "guards": list(GUARDS), "lane": "theory218-meta-proposal",
            "status": "quarantined-proposal", "semantic_executable": False, "executor": None,
            "residual": "external client validation required", "evidence": "theory218-meta.json",
            "work": 23060,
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
        "delta_path": "atlas-deltas/theory218/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    return parent, rows, raw, manifest


def fibre(**updates):
    return {
        "carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
        "orientation": "retained", "shape": "retained", "residual_family": "retained",
        "branch": "retained", "multiplicity": "retained", "history": "retained",
        "authority": "scoped", "registry_version": "Theory218-v1", **updates,
    }


def atlas_additions(lean, synthesis, ranking):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append({
        "id": "t218-theory", "name": "Theory218 bounded abductive construction synthesis",
        "rank": 134, "lineage": "theory218", "status": "native-formal-source-separated",
        "carrier": "three-level synthesis, coupled automata, deep completion, planar and spectral clients",
        "features": ["six-cube deep filler", "typed CEGIS", "two-axis atlas search",
                     "two-colour operad action", "finite EML-Fox spectrum"],
        "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({
        "id": "t218-e-parent", "source": "t217-theory", "target": "t218-theory",
        "kind": "constructive-synthesis-and-deep-completion-extension", "strength": "append-only",
        "lossy": False, "open_frontier": True, "reflects": True,
        "guards": list(GUARDS), "evidence": expected(23072),
    })
    for phase, _claim, _first, last in phase_bounds():
        phase_id = "t218-phase-" + phase
        nodes.append({"id": phase_id, "name": f"Theory218 {phase}", "rank": 10,
                      "lineage": "theory218-phase", "status": "panel-backed",
                      "carrier": ("theory218-closure-phase-panel.json" if phase == "closure"
                                  else f"theory218-{phase}-panel.json"),
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t218-e-phase-" + phase, "source": phase_id,
                      "target": "t218-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
    clients = (
        ("language", "Bounded construction language", "theory218-language.json", "formal-exact"),
        ("parameters", "Exact parameter recovery", "theory218-parameters.json", "finite-exact"),
        ("adapter", "Constructive adapter synthesis", "theory218-adapter.json", "mixed-scoped"),
        ("checkers", "Exact CEGIS checkers", "theory218-checkers.json", "finite-exact"),
        ("automata", "Coupled search automata", "theory218-automata.json", "finite-exact"),
        ("meta", "Quarantined meta-rule synthesis", "theory218-meta.json", "proposal-only"),
        ("atlas-search", "Atlas-wide disconnected search", "theory218-atlas-search.json", "proposal-only"),
        ("relift", "Deep global relift", "theory218-relift.json", "finite-exact"),
        ("fuss", "Two-colour Fuss operad", "theory218-fuss.json", "exact-bound"),
        ("spectral", "Finite spectral EML--Fox", "theory218-spectral.json", "exact-finite"),
        ("discovery", "Manual candidate adjudication", "theory218-discovery.json", "mixed-adjudicated"),
        ("synthesis", "Campaign synthesis", "theory218-synthesis.json", "manual-exact-separated"),
    )
    for slug, name, evidence, status in clients:
        node = "t218-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 7, "lineage": "theory218-client",
                      "status": status, "carrier": evidence,
                      "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t218-e-client-" + slug, "source": node, "target": "t218-theory",
                      "kind": "client-in-campaign", "strength": status, "lossy": False,
                      "open_frontier": True, "reflects": True, "guards": list(GUARDS),
                      "evidence": evidence})
    coordinates = (
        ("DiagramKindCount", 11, "theory218-language.json", "formal-exact"),
        ("TypedPortCount", 85, "theory218-language.json", "formal-exact"),
        ("PowerJetRecoveryCount", 6, "theory218-parameters.json", "finite-exact"),
        ("FoxParameterRecoveryCount", 4, "theory218-parameters.json", "finite-exact"),
        ("GlobalChainProfile", [2121, 1565, 556, 580, 524, 32, 56], "theory218-relift.json", "finite-exact"),
        ("DeepChainProfile", [724, 520, 204, 204, 184, 20, 20], "theory218-relift.json", "finite-exact"),
        ("DeepFillerAddresses", [192, 199, 209, 210, 217, 218], "theory218-relift.json", "finite-exact"),
        ("FussCatalanPrefix", [1, 1, 3, 12, 55, 273], "theory218-fuss.json", "finite-exact"),
        ("PlanarCoherenceChecks", [5208, 6312], "theory218-fuss.json", "finite-exact"),
        ("AtlasScanProfile", [25581, 27252, 5417, 166436, 4330], "theory218-atlas-search.json", "finite-exact"),
        ("SearchCandidateProfile", [2230, 3683], "theory218-atlas-search.json", "heuristic-count"),
        ("AdjudicationOutcomeVector", [4, 3, 1, 1, 1], "theory218-discovery.json", "manual-scoped"),
        ("SpectralPacketA", ["1/6@0", "1/3@1", "1/2@4"], "theory218-spectral.json", "exact-finite"),
        ("SpectralPacketB", ["1/6@0", "5/6@2"], "theory218-spectral.json", "exact-finite"),
        ("AutomataProjectionCounts", [4, 4, 4], "theory218-automata.json", "finite-exact"),
    )
    for name, values, evidence, authority in coordinates:
        node = "t218-coordinate-" + safe(name)
        nodes.append({"id": node, "name": name, "rank": 1,
                      "lineage": "theory218-coordinate", "status": authority,
                      "carrier": evidence, "features": [values],
                      "fiber": fibre(receiver="typed-coordinate", authority=authority, values=values)})
        edges.append({"id": "t218-e-coordinate-" + safe(name), "source": node,
                      "target": "t218-theory", "kind": "coordinate-in-registry",
                      "strength": "typed-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": evidence})
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower(); node = "t218-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
                      "lineage": "theory218-formal", "status": "kernel-checked",
                      "carrier": relative, "features": [f"{count} exported declarations"],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=file_digest(relative))})
        edges.append({"id": "t218-e-formal-" + slug, "source": node, "target": "t218-theory",
                      "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory218-lean-build-receipt.json"})
    cells.extend((
        {"id": "t218-cell-language", "name": "typed construction language", "rank": 14,
         "status": "formal-exact", "incidence": ["t218-client-language", "t218-client-adapter"],
         "fiber": fibre(receiver="construction-language")},
        {"id": "t218-cell-feedback", "name": "CEGIS feedback square", "rank": 14,
         "status": "finite-exact", "incidence": ["t218-client-adapter", "t218-client-checkers"],
         "fiber": fibre(receiver="counterexample-feedback")},
        {"id": "t218-cell-automata", "name": "coupled occurrence history prospective automata", "rank": 15,
         "status": "finite-exact", "incidence": ["t218-cell-feedback", "t218-client-automata"],
         "fiber": fibre(receiver="recursive-search")},
        {"id": "t218-cell-meta", "name": "quarantined meta-rule reflector", "rank": 16,
         "status": "proposal-only", "incidence": ["t218-cell-automata", "t218-client-meta"],
         "fiber": fibre(receiver="meta-grammar")},
        {"id": "t218-cell-atlas-search", "name": "strict and relaxed atlas search", "rank": 16,
         "status": "proposal-only", "incidence": ["t218-cell-language", "t218-client-atlas-search"],
         "fiber": fibre(receiver="global-relation-complex")},
        {"id": "t218-cell-deep-fill", "name": "six-cube deep completion", "rank": 15,
         "status": "finite-exact", "incidence": ["t218-client-relift", "t217-cell-relift-separator"],
         "fiber": fibre(receiver="deep-global-relift")},
        {"id": "t218-cell-planar-operad", "name": "bounded two-colour planar insertion action", "rank": 15,
         "status": "exact-bound", "incidence": ["t218-client-fuss", "t217-cell-diffuse-Fuss"],
         "fiber": fibre(receiver="Fuss-planar")},
        {"id": "t218-cell-spectral-Fox", "name": "finite atomic EML Mellin Fox bridge", "rank": 15,
         "status": "exact-finite", "incidence": ["t218-client-spectral", "t217-cell-projection-Fox"],
         "fiber": fibre(receiver="spectral-Fox")},
        {"id": "t218-cell-adjudication", "name": "five-outcome candidate adjudication", "rank": 17,
         "status": "mixed-adjudicated", "incidence": ["t218-cell-meta", "t218-cell-atlas-search",
             "t218-cell-deep-fill", "t218-cell-planar-operad", "t218-cell-spectral-Fox", "t218-client-discovery"],
         "fiber": fibre(receiver="manual-discovery")},
        {"id": "t218-cell-unified", "name": "Theory218 unified synthesis", "rank": 18,
         "status": "guarded-cross-chart", "incidence": ["t218-cell-adjudication", "t218-client-synthesis"],
         "fiber": fibre(receiver="Theory218-synthesis")},
    ))
    for name, _arity, output, executor, status in SCHEMAS:
        routes.append({"id": "T218-SCHEMA-" + safe(name).upper(),
                       "role": "construction-schema", "status": status,
                       "evidence": executor, "route": [name, output],
                       "authority": status, "residual": "manual promotion required"})
    for index, proposal in enumerate(load("theory218-meta.json")["proposals"], 1):
        routes.append({"id": f"T218-META-{index:02d}", "role": "meta-rule-proposal",
                       "status": "quarantined-proposal", "evidence": "theory218-meta.json",
                       "route": [proposal["name"]] + proposal["body"],
                       "authority": "proposal-only", "residual": "external client validation"})
    for index, finding in enumerate(load("theory218-discovery.json")["findings"], 1):
        routes.append({"id": f"T218-CANDIDATE-{index:02d}", "role": "manual-adjudication",
                       "status": finding["outcome"], "evidence": "theory218-discovery.json",
                       "route": [finding["candidate"], finding["consequence"]],
                       "authority": finding["authority"], "residual": finding.get("missing", [])})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T218-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": "open",
                       "evidence": "theory218-successor-ranking.json",
                       "route": [candidate["frontier"]], "authority": "manual synthesis",
                       "residual": candidate["why"]})
        residuals.append({"id": f"T218-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t218-theory", "observer": "construction/native debt",
                          "kernel": candidate["frontier"], "zero_means": candidate["why"] + " is discharged",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="proposal", guard=candidate["guard"])})
    residuals.extend((
        {"id": "T218-RESIDUAL-NATIVE-FUSS", "carrier": "t218-theory",
         "observer": "missing native planar/tube sorts",
         "kernel": ["CapCupAction", "AnnularRotation", "TraceCompatibility", "VonNeumannCompletion"],
         "zero_means": "the native planar action and symmetric envelope are constructed",
         "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="open")},
        {"id": "T218-RESIDUAL-COORDINATE-796", "carrier": "t218-theory",
         "observer": "extension stability of the Theory217 coordinate functional",
         "kernel": "new fully deep five-cell boundaries",
         "zero_means": "the old separator descends after deep completion",
         "status": "nonzero-kills-old-separator", "guards": list(GUARDS),
         "fiber": fibre(authority="finite-exact", old_scope="Theory217 smaller registry")},
    ))
    return out


def atlas_bundle(lean, synthesis, ranking, pins_packet):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(lean, synthesis, ranking)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory218-bounded-construction-synthesis-atlas/v1",
        "work": 23072, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory218/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", []))
            + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "A bounded typed construction synthesizer now operates at expression, adapter, and meta-rule "
            "levels with coupled occurrence/history/prospective automata, exact checker feedback, strict and "
            "two-axis atlas search, and a manual authority firewall. It discovers an exact six-five-cube "
            "deep filler that corrects the scope of the Theory217 coordinate-796 obstruction, constructs a "
            "bounded two-colour Fuss operad action, and realizes finite trace spectra as local EML factors "
            "and global Fox H sectors while refusing the unresolved native Fuss tube."),
        "authority": "kernel, finite exact, exact bound, heuristic proposal, manual adjudication, conditional, and open remain separate",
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
        deltas[name] = {"path": f"atlas-deltas/theory218/atlas/{name}.jsonl",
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
        parent_ids = {row["id"] for row in parent[name]}; ids = [row["id"] for row in new[name]]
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
    return f"""# Theory 218 -- bounded abductive construction synthesis

Theory 218 closes Works 22689--23072 under **freeze evidence, not ontology**.

## What became operational

The original EML/Fox-H symbolic-regression vision is now implemented as a bounded typed construction synthesizer. It supports eleven diagram shapes, exact parameter fitting, constructive adapter bodies, six-axis Pareto pruning, exact counterexample feedback, coupled occurrence/history/prospective automata, quarantined meta-rule synthesis, strict and two-axis relaxed search over all 25,581 parent-atlas nodes, and manual five-way adjudication. Search has no theorem-promotion interface.

## Strongest discoveries

1. The former Theory217 24-cell deep relift difference is the signed boundary of six fully deep five-cubes at global addresses 192, 199, 209, 210, 217, and 218. The coordinate-796 functional was exact on its stated smaller registry but does not descend after full deep completion.
2. Exact masked fitting recovers six EML power jets and four Fox gamma/pole packets, while wrong Hessians, irregular pole lattices, erased multiplicities, missing branches, and contours on poles fail visibly.
3. A two-colour full-ternary-tree operad reproduces the Fuss--Catalan prefix and passes 5,208 nested-associativity plus 6,312 disjoint-interchange checks through four total internal nodes. This is a genuine bounded insertion action, not yet a full planar algebra.
4. Finite atomic trace spectra decompose into local branch-aware EML factors and global exponential Fox H sectors. Two packets with the same zero mass 1/6 and positive mass 5/6 have different moments, zeta samples, and determinant expressions.
5. Manual review classifies four validated bridges, three conditional bridges, one observer-only analogy, one certified separator, and one bounded result corrected by extension.

## Authority boundary

The deep filler, finite ranks, bounded planar coherences, rational jet and pole fits, and finite spectral identities are exact within their stated carriers. The native Fuss tube remains open on cap/cup action, annular rotation, trace compatibility, and von Neumann completion. A general non-atomic spectral measure is not one finite Fox packet. Meta-rules and relaxed atlas hits remain proposal-only until independent clients and exact checkers validate them.

## Next frontier

The primary successor is **{ranking['primary_recommendation']}**. The other five retained frontiers are structural atlas interfaces, deep-registry stability, non-atomic spectral/Fox integration, external meta-rule validation, and richer Pareto latent-object synthesis.

Publication panel digest: `{panel['digest']}`.
"""


def build(write=False):
    pins = parent_pins(); complete = completeness(); lean = lean_receipt()
    reconstruction = independent_reconstruction(lean)
    synthesis = load("theory218-synthesis.json"); ranking = ranking_packet(synthesis)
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
        "twelve_phases_384_receipts": complete["phase_count"] == 12 and complete["receipt_count"] == 384,
        "five_formal_modules_exported": lean["summary"]["module_count"] == 5,
        "Lean_build_and_axioms_clean": lean["declaration_count"] >= 250 and not lean["unexpected_axioms"],
        "independent_reconstruction_exact": all(reconstruction["checks"].values()),
        "twenty_five_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == 25,
        "fifteen_typed_coordinates": sum(row.get("lineage") == "theory218-coordinate"
                                         for row in atlas_new["nodes"]) == 15,
        "ten_cross_chart_cells": len(atlas_new["higher_cells"]) == 10,
        "atlas_referential_integrity": True,
        "six_cell_deep_filler": reconstruction["checks"]["six_cell_deep_filler"],
        "all_planar_bounded_coherences": reconstruction["checks"]["all_planar_bounded_coherences"],
        "three_automata_live": reconstruction["checks"]["three_automata_live"],
        "full_parent_atlas_scanned": reconstruction["checks"]["full_parent_atlas_scanned"],
        "six_successors_retained": len(ranking["candidates"]) == 6,
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory218-publication-panel-v1", "theory": 218,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory218-parent-pins.json": json_bytes(pins),
        ROOT / "theory218-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory218-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory218-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory218-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory218-closure-panel.json": json_bytes(panel),
        ROOT / "theory-218.md": synthesis_document(panel, synthesis, ranking).encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory218/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory218/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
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
