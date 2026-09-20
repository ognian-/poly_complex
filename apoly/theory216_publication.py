#!/usr/bin/env python3
"""Reconstruct and publish Theory216 into the append-only grammar and atlas."""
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
from theory216_automata import build as build_automata
from theory216_calibration import build as build_calibration
from theory216_campaign import PHASES
from theory216_common import ROOT, canonical, file_digest, finalize_panel, safe, seal, valid_digest
from theory216_disconnected import build as build_disconnected
from theory216_grammar import build as build_grammar
from theory216_h4 import build as build_h4
from theory216_language import build as build_language
from theory216_mellin import build as build_mellin
from theory216_planar import build as build_planar
from theory216_synthesis import build as build_synthesis


PARENT_GRAMMAR = "atlas-deltas/theory215/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory215/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory216"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/TypedConstruction216.lean",
    "env-lean/EnvLean/ContextLensH4.lean",
    "env-lean/EnvLean/PlanarMellin216.lean",
    "env-lean/EnvLean/Theory216Kernel.lean",
)
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "full typed port retained", "construction shape retained", "coefficient retained",
    "orientation retained", "occurrence and multiplicity retained", "branch retained",
    "contour chamber retained", "residual family retained", "authority retained",
    "first information loss retained", "search proposes only",
)
SCHEMAS = (
    ("ApplyTypedProduction", 2, "TypedConstructionTerm", "apoly/theory216_core.py"),
    ("SaturateConstructionGrammar", 2, "ParetoConstructionFront", "apoly/theory216_synthesis.py"),
    ("InferLatentConstruction", 2, "NamedConstructionHole", "apoly/theory216_synthesis.py"),
    ("RefineByCounterexample", 2, "GuardedConstructionTerm", "apoly/theory216_synthesis.py"),
    ("RecoverMaskedRoute", 2, "CalibratedConstructionPath", "apoly/theory216_calibration.py"),
    ("RejectHostileAblation", 2, "NamedInformationLoss", "apoly/theory216_calibration.py"),
    ("SynthesizeDisconnectedShape", 2, "AdjudicatedDiagram", "apoly/theory216_disconnected.py"),
    ("AdvanceOccurrenceAutomaton", 2, "OccurrenceState", "apoly/theory216_automata.py"),
    ("AdvanceHistoryAutomaton", 2, "HistoryState", "apoly/theory216_automata.py"),
    ("AdvanceProspectiveAutomaton", 2, "ProspectiveState", "apoly/theory216_automata.py"),
    ("AntiUnifyConstructionPaths", 3, "ProposalScopedMacroRule", "apoly/theory216_automata.py"),
    ("IndexSignedThetaPairs", 2, "ThetaPairBoundaryIndex", "apoly/theory216_h4.py"),
    ("DecomposeCompositeShell", 2, "ContextLensFiller", "apoly/theory216_h4.py"),
    ("ReliftDeepBoundaryDefect", 2, "FormalGlobalCycle", "apoly/theory216_h4.py"),
    ("BuildFussTraceSkeleton", 2, "QuadraticTraceComplex", "apoly/theory216_planar.py"),
    ("SeparateFiniteRationalTrace", 2, "RealizationSeparator", "apoly/theory216_planar.py"),
    ("BuildPrincipalTubeCospan", 2, "StandardInvariantCospan", "apoly/theory216_planar.py"),
    ("ComputeFiniteOperatorMellin", 2, "OperatorMellinPacket", "apoly/theory216_mellin.py"),
    ("LiftFiniteSpectrumToFox", 2, "FoxSectorSum", "apoly/theory216_mellin.py"),
    ("PublishTheory216Atlas", 2, "AppendOnlyAtlasDelta", "apoly/theory216_publication.py"),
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
        raise PublicationError(f"command failed: {' '.join(argv)}\n{answer.stdout[-3000:]}{answer.stderr[-3000:]}")
    return answer


def expected(work):
    matches = re.findall(r"\((evidence/[^)]+\.json)\)", (ROOT / f"work-{work}.md").read_text())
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
        if row.get("record") == "theory216_export_start": starts += 1
        elif row.get("record") == "declaration": declarations.append(row)
        elif row.get("record") == "theory216_export_end": ending = row
    if starts != 1 or ending is None or ending["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory216 Lean export")
    declarations.sort(key=lambda row: row["name"])
    return declarations, ending


def lean_receipt():
    sources = []
    for relative in MODULE_PATHS:
        text = (ROOT / relative).read_text(); audit = source_audit(text)
        if any(audit.values()):
            raise PublicationError(f"formal source audit failed: {relative}: {audit}")
        sources.append({"path": relative, "sha256": file_digest(relative), "audit": audit})
    run_checked(["./lean-env.sh", "build", "EnvLean"])
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory216Export.lean"])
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
        "schema": "Theory216-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh build EnvLean",
                     "./lean-env.sh lake env lean Theory216Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build and elaborated environment export",
    })


def completeness():
    panels, receipts = [], []
    for phase, _claim, first, last in phase_bounds():
        path = ("theory216-closure-phase-panel.json" if phase == "closure"
                else f"theory216-{phase}-panel.json")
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
        "schema": "Theory216-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [22049, 22368], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    values = {
        "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
        "atlas_target_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "Theory215_closure_sha256": file_digest("theory215-closure-panel.json"),
        "Theory215_closure_digest": load("theory215-closure-panel.json")["digest"],
        "campaign_contract_sha256": file_digest("theory216-campaign-contract.json"),
        "campaign_contract_digest": load("theory216-campaign-contract.json")["digest"],
    }
    return seal({"schema": "Theory216-parent-pins-v1", "pins": values})


def independent_reconstruction(lean):
    builders = {
        "language": build_language, "grammar": build_grammar, "synthesis": build_synthesis,
        "calibration": build_calibration, "disconnected": build_disconnected,
        "automata": build_automata, "h4": build_h4, "planar": build_planar,
        "mellin": build_mellin,
    }
    paths = {
        "language": ("theory216-language-computation-panel.json", "theory216-language.json"),
        "grammar": ("theory216-grammar-computation-panel.json", "theory216-grammar.json"),
        "synthesis": ("theory216-synthesis-computation-panel.json", "theory216-synthesis.json"),
        "calibration": ("theory216-calibration-computation-panel.json", "theory216-calibration.json"),
        "disconnected": ("theory216-disconnected-computation-panel.json", "theory216-disconnected.json"),
        "automata": ("theory216-automata-computation-panel.json", "theory216-automata.json"),
        "h4": ("theory216-h4-computation-panel.json", "theory216-h4.json"),
        "planar": ("theory216-planar-computation-panel.json", "theory216-planar.json"),
        "mellin": ("theory216-mellin-computation-panel.json", "theory216-mellin.json"),
    }
    checks, artifacts = {}, {}
    reruns = {}
    for name, builder in builders.items():
        panel, result = builder(False); reruns[name] = result
        panel_path, result_path = paths[name]
        checks[name + "_panel"] = canonical(panel) == canonical(load(panel_path))
        checks[name + "_result"] = canonical(result) == canonical(load(result_path))
        checks[name + "_digest"] = valid_digest(load(result_path))
        artifacts[result_path] = load(result_path)["digest"]
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.TypedConstruction216.composeAllowed_iff",
        "EnvLean.TypedConstruction216.Pareto_incomparable",
        "EnvLean.ContextLensH4.composite_support",
        "EnvLean.ContextLensH4.rank_reduction",
        "EnvLean.PlanarMellin216.alpha_minimal_polynomial",
        "EnvLean.PlanarMellin216.beta_square",
        "EnvLean.PlanarMellin216.pointed_moments",
        "EnvLean.Theory216Kernel.learned_rule_not_native",
    }
    checks["kernel_witnesses_present"] = required <= names
    checks["calibration_six_and_eight"] = (
        sum(row["recovered"] for row in reruns["calibration"]["blinded_routes"]) == 6 and
        sum(row["fires"] for row in reruns["calibration"]["hostile_ablations"]) == 8)
    checks["H4_seven_to_three"] = reruns["h4"]["rank_ledger"]["H4_after_Theory216"] == 3
    checks["all_deep_relifts_close"] = all(row["globally_closed"]
                                            for row in reruns["h4"]["relative_defect_relifts"])
    checks["Fuss_quadratic_exact"] = reruns["planar"]["skeleton"]["identities"][
        "beta1_square_minus_one_fifth"]["rational"] == "0"
    checks["finite_operator_Mellin_exact"] = all(
        all(item["equal"] for item in model["Mellin_checks"])
        for model in reruns["mellin"]["finite_models"])
    checks["search_keeps_manual_authority"] = all(result["automatic_promotions"] == 0
                                                   for result in reruns.values())
    if not all(checks.values()):
        raise PublicationError(f"independent reconstruction mismatch: {checks}")
    return seal({
        "schema": "Theory216-independent-reconstruction-v1", "checks": checks,
        "artifact_digests": artifacts, "historical_work_replays": 0,
        "automatic_promotions": 0,
        "authority": "fresh constructors plus separate Lean environment export",
    })


def successor_ranking():
    rows = (
        (1, "native-fillers-for-three-relifted-H4-classes", "Construct or obstruct rank-five cells for the three exact deep-corrected global cycles."),
        (2, "native-Fuss-tube-spectrum", "Build the symmetric-enveloping complex, canonical trace, and positive spectral measure realizing beta1=1/sqrt(5)."),
        (3, "recursive-construction-synthesis", "Run expression, adapter, and grammar-rule synthesis recursively with independent checker feedback."),
        (4, "principal-graph-tube-comparison", "Realize the source-scoped standard-invariant cospan as guarded native comparison functors."),
        (5, "operator-Fox-von-Neumann-lift", "Extend finite Fox sector sums to determinant-class von Neumann functional calculus."),
        (6, "context-lens-all-rank-theorem", "Parameterize the contextual diamond enumeration and shell-decomposition theorem beyond TL7."),
        (7, "latent-span-and-cone-search", "Increase bounded latent-object search while preserving residual-family separation."),
        (8, "construction-CEGIS-checker-library", "Add exact chain, sheaf, factorization, and analytic counterexample checkers."),
        (9, "planar-triple-information-profile", "Measure joint information loss of Markov, root-state, and tube observers."),
        (10, "Fox-collision-higher-jet-macros", "Generalize occurrence-defect-response to arbitrary collision orders and contour walls."),
        (11, "virtual-indexed-construction-search", "Search Map/Reduce/Iter schemas without materializing indexed families."),
        (12, "approximate-construction-semantics", "Add certified error residuals without weakening exact equivalence guards."),
    )
    return seal({
        "schema": "Theory216-successor-ranking-v1",
        "candidates": [{"rank": rank, "id": name, "missing": missing,
                        "authority": "manual synthesis", "automatic_promotion": False}
                       for rank, name, missing in rows],
        "primary_recommendation": rows[0][1],
        "search_recommendation": rows[2][1],
        "alternative_paths_retained": len(rows) - 1, "automatic_promotions": 0,
    })


def grammar_bundle(parent_pins_packet):
    parent = reconstruct_grammar(PARENT_GRAMMAR); rows = []
    for phase, _claim, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory216Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory216-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory216Phase" + phase.title(), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory216-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, executor in SCHEMAS:
        rows.append({
            "name": "T216" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory216-executable-schema",
            "status": "executable-adjudication", "semantic_executable": True,
            "executor": executor, "residual": "manual theorem promotion required",
            "evidence": expected(22356), "work": 22356,
        })
    for index, row in enumerate(rows, 1): row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    pins = parent_pins_packet["pins"]
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": pins["grammar_manifest_sha256"], "parent_length": len(parent),
        "parent_target_digest": pins["grammar_target_digest"],
        "delta_path": "atlas-deltas/theory216/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    return parent, rows, raw, manifest


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "shape": "retained", "residual_family": "retained",
            "branch": "retained", "multiplicity": "retained", "authority": "scoped",
            "registry_version": "Theory216-v1", **updates}


def atlas_additions(lean, ranking):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append({
        "id": "t216-theory", "name": "Theory216 typed abductive construction synthesis",
        "rank": 132, "lineage": "theory216", "status": "native-formal-source-separated",
        "carrier": "typed construction and relation complex",
        "features": ["three-layer EML/Fox/atlas grammar", "Pareto construction synthesis",
                     "three automata", "context-lens H4 completion", "Fuss trace skeleton",
                     "finite operator Fox lift"], "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({"id": "t216-e-parent", "source": "t215-theory", "target": "t216-theory",
                  "kind": "abductive-construction-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": expected(22368)})
    for phase, _claim, first, last in phase_bounds():
        phase_id = "t216-phase-" + phase
        nodes.append({"id": phase_id, "name": f"Theory216 {phase}", "rank": 10,
                      "lineage": "theory216-phase", "status": "panel-backed",
                      "carrier": f"theory216-{phase}-panel.json",
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t216-e-phase-" + phase, "source": phase_id,
                      "target": "t216-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
        for work in range(first, last + 1):
            node = f"t216-work-{work}"
            nodes.append({"id": node, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory216-work", "status": "receipt-address",
                          "carrier": expected(work),
                          "fiber": fibre(receiver="claim-receipt", authority="receipt-scoped")})
            edges.append({"id": f"t216-e-work-{work}", "source": node, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed",
                          "lossy": False, "open_frontier": False, "reflects": True,
                          "guards": list(GUARDS), "evidence": expected(work)})
    clients = (
        ("language", "Typed construction language", "theory216-language.json", "finite-exact"),
        ("grammar", "Three-layer construction grammar", "theory216-grammar.json", "finite-exact"),
        ("synthesis", "Bounded Pareto synthesizer", "theory216-synthesis.json", "finite-exact"),
        ("calibration", "Masked and hostile calibration", "theory216-calibration.json", "finite-exact"),
        ("disconnected", "Disconnected-pair diagrams", "theory216-disconnected.json", "mixed-adjudicated"),
        ("automata", "Three construction automata", "theory216-automata.json", "proposal-gated"),
        ("h4", "Context-lens H4 completion", "theory216-h4.json", "native-integral-exact"),
        ("planar", "Fuss quadratic trace skeleton", "theory216-planar.json", "exact-source-separated"),
        ("mellin", "Finite operator Mellin Fox lift", "theory216-mellin.json", "finite-exact"),
    )
    for slug, name, evidence, status in clients:
        node = "t216-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 6, "lineage": "theory216-client",
                      "status": status, "carrier": evidence,
                      "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t216-e-client-" + slug, "source": node, "target": "t216-theory",
                      "kind": "client-in-campaign", "strength": status, "lossy": False,
                      "open_frontier": True, "reflects": True, "guards": list(GUARDS),
                      "evidence": evidence})
    coordinates = (
        ("ConstructionShape", "ten typed diagram shapes", "theory216-language.json", "native-exact"),
        ("ResidualFamily", "nine disjoint residual languages", "theory216-language.json", "native-exact"),
        ("ProductionRegistry", "36 frozen productions", "theory216-grammar.json", "finite-exact"),
        ("ParetoConstructionFront", "nondominated typed AST routes", "theory216-synthesis.json", "finite-exact"),
        ("MaskedRecoveryProfile", "six positive and eight hostile controls", "theory216-calibration.json", "finite-exact"),
        ("AutomatonProductState", "occurrence/history/prospective product", "theory216-automata.json", "finite-exact"),
        ("ContextLensBoundary", "four seven-facet contextual cells", "theory216-h4.json", "native-integral-exact"),
        ("DeepReliftProfile", "correction supports 6,1,18", "theory216-h4.json", "formal-exact"),
        ("QuadraticTraceDimension", "beta1=sqrt(5)/5", "theory216-planar.json", "exact-source-separated"),
        ("AtomicOperatorMellin", "pointed and TL3 exact moments", "theory216-mellin.json", "native-exact"),
    )
    for name, value, evidence, authority in coordinates:
        node = "t216-coordinate-" + safe(name)
        nodes.append({"id": node, "name": name, "rank": 1,
                      "lineage": "theory216-coordinate", "status": authority,
                      "carrier": evidence, "features": [value],
                      "fiber": fibre(receiver="typed-coordinate", authority=authority, values=value)})
        edges.append({"id": "t216-e-coordinate-" + safe(name), "source": node,
                      "target": "t216-theory", "kind": "coordinate-in-registry",
                      "strength": "typed-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": evidence})
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower(); node = "t216-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
                      "lineage": "theory216-formal", "status": "kernel-checked",
                      "carrier": relative, "features": [f"{count} exported declarations"],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=file_digest(relative))})
        edges.append({"id": "t216-e-formal-" + slug, "source": node, "target": "t216-theory",
                      "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory216-lean-build-receipt.json"})
    cells.extend((
        {"id": "t216-cell-construction-search", "name": "typed grammar and Pareto synthesis",
         "rank": 13, "status": "finite-exact-proposal-gated",
         "incidence": ["t216-client-language", "t216-client-grammar", "t216-client-synthesis"],
         "fiber": fibre(receiver="construction-search")},
        {"id": "t216-cell-calibration", "name": "masked and hostile construction calibration",
         "rank": 12, "status": "finite-exact", "incidence": ["t216-client-synthesis", "t216-client-calibration"],
         "fiber": fibre(receiver="calibration")},
        {"id": "t216-cell-automata", "name": "three-automata construction reflector",
         "rank": 13, "status": "proposal-gated", "incidence": ["t216-client-automata", "t216-cell-construction-search"],
         "fiber": fibre(receiver="meta-grammar")},
        {"id": "t216-cell-context-lens", "name": "context-lens H4 completion",
         "rank": 13, "status": "native-integral-exact", "incidence": ["t216-client-h4", "t215-cell-context-H4"],
         "fiber": fibre(receiver="TL7-H4")},
        {"id": "t216-cell-deep-relift", "name": "deep-corrected residual H4 cycles",
         "rank": 12, "status": "formal-exact-native-open", "incidence": ["t216-client-h4", "t216-cell-context-lens"],
         "fiber": fibre(receiver="relative-relift")},
        {"id": "t216-cell-Fuss-cospan", "name": "principal standard-invariant tube cospan",
         "rank": 13, "status": "exact-source-separated", "incidence": ["t216-client-planar", "t215-cell-Fuss-port"],
         "fiber": fibre(receiver="Fuss-standard-invariant")},
        {"id": "t216-cell-operator-Fox", "name": "finite operator Mellin Fox sectors",
         "rank": 13, "status": "native-finite-exact", "incidence": ["t216-client-mellin", "t215-cell-Fox-tail", "t215-cell-Jones-dual"],
         "fiber": fibre(receiver="operator-Fox")},
        {"id": "t216-cell-unified", "name": "construction synthesis and mathematical clients",
         "rank": 16, "status": "guarded-cross-chart", "incidence": ["t216-cell-automata", "t216-cell-context-lens", "t216-cell-Fuss-cospan", "t216-cell-operator-Fox", "t216-client-disconnected"],
         "fiber": fibre(receiver="Theory216-synthesis")},
    ))
    for name, _arity, output, executor in SCHEMAS:
        routes.append({"id": "T216-SCHEMA-" + safe(name).upper(),
                       "role": "executable-construction-schema", "status": "proposal-gated",
                       "evidence": executor, "route": [name, output],
                       "authority": "executable scoped client", "residual": "manual promotion required"})
    macro = load("theory216-automata.json")["anti_unified_macro"]
    routes.append({"id": "T216-MACRO-OCCURRENCE-DEFECT-RESPONSE",
                   "role": "anti-unified-meta-rule", "status": macro["authority"],
                   "evidence": "theory216-automata.json", "route": macro["schema"],
                   "authority": macro["authority"], "residual": "constituent routes retained"})
    for index, pair in enumerate(load("theory216-disconnected.json")["pairs"], 1):
        routes.append({"id": f"T216-PAIR-{index:02d}", "role": "disconnected-pair-diagram",
                       "status": pair["status"], "evidence": "theory216-disconnected.json",
                       "route": pair["pair"] + [pair["best_shape"]],
                       "authority": pair["status"], "residual": "; ".join(pair["checker_request"])})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T216-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": "open",
                       "evidence": "theory216-successor-ranking.json", "route": [candidate["id"]],
                       "authority": "manual synthesis", "residual": candidate["missing"]})
        residuals.append({"id": f"T216-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t216-theory", "observer": "construction/native-realization debt",
                          "kernel": candidate["id"], "zero_means": candidate["missing"] + " is discharged",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="proposal", missing=candidate["missing"])})
    return out


def atlas_bundle(lean, ranking, pins_packet):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(lean, ranking)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory216-typed-construction-synthesis-atlas/v1",
        "work": 22368, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory216/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "A guarded three-layer construction grammar supports bounded Pareto synthesis, masked "
            "recovery, hostile rejection, named latent sorts, and proposal-scoped meta-rule induction. "
            "Its first mathematical use decomposes all four residual composite TL7 H4 shells into "
            "native context-lens fillers, lowering H4 from seven to three; the remaining three classes "
            "have exact deep relifts but no native fillers. A quadratic Fuss trace skeleton separates "
            "finite rational traces from the required 1/sqrt(5) atom, while pointed and TL3 finite "
            "spectra admit exact operator Mellin and Fox-sector lifts."),
        "authority": "kernel, finite exact, source-scoped, proposal, and open claims remain separate",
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
        deltas[name] = {"path": f"atlas-deltas/theory216/atlas/{name}.jsonl",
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
        if not path.exists(): path.write_bytes(data)


def synthesis(panel, ranking):
    return f"""# Theory 216 -- typed abductive construction synthesis

Theory 216 closes Works 22049--22368 under **freeze evidence, not ontology**.

## Strongest discoveries

1. A finite construction IR now treats maps, spans, cospans, corrected maps, cones, fibres, folds, traces, totalizers, and higher diagrams as distinct typed shapes.  Nine residual families cannot be silently scalarized.
2. Thirty-six productions join local EML syntax, global Mellin--Fox macrocells, and atlas constructors.  Bounded hypergraph saturation retains Pareto-incomparable proof routes, names one- and two-object holes, and refines guards from checker counterexamples.
3. Blinded calibration recovered six known constructions; eight hostile erasures were all rejected with the first missing guard exposed.  Four disconnected atlas pairs now have explicit validated, conditional, analogy, or separator outcomes.
4. Occurrence, history, and prospective automata synchronize without collapsing.  Four independent clients anti-unify the proposal-scoped pattern “retain occurrence, expose local defect, apply typed response.”
5. Each of the four unresolved ten-facet TL7 H4 shells is the signed sum of one registered theta-square and one new contextual seven-facet diamond, with two shared transport facets canceling.  The four new boundaries are independent and lower residual H4 from seven to three.
6. The remaining three H4 classes admit exact integral deep-cell relifts of supports 6, 1, and 18.  They are globally closed but remain without native rank-five fillers.
7. The Fuss--Catalan target has an exact Q(sqrt(5)) two-vertex/one-edge trace skeleton with Euler defect -1/sqrt(5).  Rational-weight finite matrix traces cannot realize that zero-atom mass; irrational weights or von Neumann completion are necessary possibilities.
8. The pointed tube and TL3 two-atom witnesses now have exact finite operator Mellin moments and Fox H exponential sector lifts.  Equal zero atoms still fail to determine their distinct positive spectral shapes.

## Authority boundary

The construction engine generates and ranks candidates but has no theorem-promotion operation.  H4 rank changes use independently checked signed boundary matrices.  The Fuss beta value remains source-scoped while its algebraic consequences are exact.  The full symmetric-enveloping tube spectrum, general operator-valued Mellin--Barnes interchange, and native fillers for the three deep relifts remain open.

## Next frontier

The leading mathematical target is `{ranking['primary_recommendation']}`.  The leading reflective target is `{ranking['search_recommendation']}`.  All {ranking['alternative_paths_retained']} alternatives remain addressable.

Publication panel digest: `{panel['digest']}`.
"""


def build(write=False):
    pins = parent_pins(); complete = completeness(); lean = lean_receipt()
    reconstruction = independent_reconstruction(lean); ranking = successor_ranking()
    grammar_parent, grammar_rows, grammar_raw, grammar_manifest = grammar_bundle(pins)
    if grammar_manifest["target_digest"] != digest_value(grammar_parent + grammar_rows):
        raise PublicationError("grammar digest mismatch")
    if any(row["semantic_executable"] and not (ROOT / row["executor"]).exists()
           for row in grammar_rows):
        raise PublicationError("missing executable grammar schema")
    atlas_parent, atlas_new, atlas_target, atlas_raw, atlas_manifest = atlas_bundle(lean, ranking, pins)
    validate_atlas(atlas_parent, atlas_new, atlas_target)
    checks = {
        "parents_and_contract_pinned": valid_digest(pins),
        "ten_phases_320_receipts": complete["phase_count"] == 10 and complete["receipt_count"] == 320,
        "four_formal_modules_exported": lean["summary"]["module_count"] == 4,
        "Lean_build_and_axioms_clean": lean["declaration_count"] >= 100 and not lean["unexpected_axioms"],
        "independent_reconstruction_exact": all(reconstruction["checks"].values()),
        "twenty_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == 20,
        "ten_typed_coordinates": sum(row.get("lineage") == "theory216-coordinate"
                                     for row in atlas_new["nodes"]) == 10,
        "eight_cross_chart_cells": len(atlas_new["higher_cells"]) == 8,
        "atlas_referential_integrity": True,
        "H4_seven_to_three": reconstruction["checks"]["H4_seven_to_three"],
        "calibration_six_and_eight": reconstruction["checks"]["calibration_six_and_eight"],
        "Fuss_exactness_retained": reconstruction["checks"]["Fuss_quadratic_exact"],
        "operator_Mellin_retained": reconstruction["checks"]["finite_operator_Mellin_exact"],
        "successor_alternatives_retained": ranking["alternative_paths_retained"] == 11,
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory216-publication-panel-v1", "theory": 216,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory216-parent-pins.json": json_bytes(pins),
        ROOT / "theory216-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory216-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory216-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory216-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory216-closure-panel.json": json_bytes(panel),
        ROOT / "theory-216.md": synthesis(panel, ranking).encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items(): outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory216/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory216/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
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
