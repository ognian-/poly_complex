#!/usr/bin/env python3
"""Reconstruct and publish Theory217 into the append-only grammar and atlas."""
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
from theory217_campaign import PHASES
from theory217_checkers import build as build_checkers
from theory217_common import ROOT, canonical, file_digest, finalize_panel, safe, seal, valid_digest
from theory217_discovery import build as build_discovery
from theory217_fuss import build as build_fuss
from theory217_h4 import build as build_h4
from theory217_recursive import build as build_recursive
from theory217_spectral import build as build_spectral
from theory217_synthesis import build as build_synthesis


PARENT_GRAMMAR = "atlas-deltas/theory216/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory216/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory217"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/ContextualH4Completion217.lean",
    "env-lean/EnvLean/ProjectionTrace217.lean",
    "env-lean/EnvLean/RecursiveSynthesis217.lean",
    "env-lean/EnvLean/Theory217Kernel.lean",
)
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "typed carrier retained", "integer degree retained", "real trace rank retained",
    "orientation retained", "occurrence retained", "quotient fibre retained",
    "kernel projection retained", "coefficient field retained", "authority retained",
    "checker request retained", "search proposes only",
)
SCHEMAS = (
    ("EnumerateThetaFourCycles", 1, "ThetaCycleRegistry", "apoly/theory217_h4.py"),
    ("CloseThetaCycleByCubes", 2, "ContextualDiamond", "apoly/theory217_h4.py"),
    ("ExhaustContextRegistry", 1, "ExhaustiveContextRegistry", "apoly/theory217_h4.py"),
    ("FillRelativeH4", 2, "NativeRelativeFiller", "apoly/theory217_h4.py"),
    ("SeparateGlobalRelift", 2, "DualReliftSeparator", "apoly/theory217_h4.py"),
    ("CheckExactChain", 2, "ChainCheckerVerdict", "apoly/theory217_checkers.py"),
    ("CheckTypedIncidence", 2, "IncidenceCheckerVerdict", "apoly/theory217_checkers.py"),
    ("CheckQuadraticTrace", 1, "TraceCheckerVerdict", "apoly/theory217_checkers.py"),
    ("CheckPositiveSpectrum", 1, "SpectralCheckerVerdict", "apoly/theory217_checkers.py"),
    ("RunRecursiveFeedback", 2, "RecursiveSearchState", "apoly/theory217_recursive.py"),
    ("ActivateValidatedAdapter", 2, "ActiveGrammar", "apoly/theory217_recursive.py"),
    ("DetectSearchCycle", 1, "SearchFixedPoint", "apoly/theory217_recursive.py"),
    ("BuildDiffuseProjectionComplex", 1, "QuadraticTraceComplex", "apoly/theory217_fuss.py"),
    ("ApproximateProjectionTower", 1, "FiniteTraceTower", "apoly/theory217_fuss.py"),
    ("ComputeProjectionSpectrum", 1, "TraceSpectralMeasure", "apoly/theory217_spectral.py"),
    ("LiftProjectionSpectrumToFox", 1, "FoxSectorSum", "apoly/theory217_spectral.py"),
    ("FoldColorTrace", 2, "TraceDimension", "apoly/theory217_discovery.py"),
    ("PublishTheory217Atlas", 2, "AppendOnlyAtlasDelta", "apoly/theory217_publication.py"),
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
        if row.get("record") == "theory217_export_start":
            starts += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory217_export_end":
            ending = row
    if starts != 1 or ending is None or ending["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory217 Lean export")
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
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory217Export.lean"])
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
        "schema": "Theory217-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh build EnvLean",
                     "./lean-env.sh lake env lean Theory217Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build and elaborated environment export",
    })


def completeness():
    panels, receipts = [], []
    for phase, _claim, first, last in phase_bounds():
        path = ("theory217-closure-phase-panel.json" if phase == "closure"
                else f"theory217-{phase}-panel.json")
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
        "schema": "Theory217-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [22369, 22688], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    values = {
        "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
        "atlas_target_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "Theory216_closure_sha256": file_digest("theory216-closure-panel.json"),
        "Theory216_closure_digest": load("theory216-closure-panel.json")["digest"],
        "campaign_contract_sha256": file_digest("theory217-campaign-contract.json"),
        "campaign_contract_digest": load("theory217-campaign-contract.json")["digest"],
    }
    return seal({"schema": "Theory217-parent-pins-v1", "pins": values})


def independent_reconstruction(lean):
    builders = {
        "h4": build_h4, "fuss": build_fuss, "spectral": build_spectral,
        "checkers": build_checkers, "recursive": build_recursive,
        "discovery": build_discovery, "synthesis": build_synthesis,
    }
    paths = {
        name: (f"theory217-{name}-computation-panel.json", f"theory217-{name}.json")
        for name in ("h4", "fuss", "spectral", "checkers", "recursive", "discovery", "synthesis")
    }
    checks, artifacts, reruns = {}, {}, {}
    for name, builder in builders.items():
        panel, result = builder(False); reruns[name] = result
        panel_path, result_path = paths[name]
        checks[name + "_panel"] = canonical(panel) == canonical(load(panel_path))
        checks[name + "_result"] = canonical(result) == canonical(load(result_path))
        checks[name + "_digest"] = valid_digest(load(result_path))
        artifacts[result_path] = load(result_path)["digest"]
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.ContextualH4Completion217.relative_H4_vanishes",
        "EnvLean.ContextualH4Completion217.quotient_relift_difference",
        "EnvLean.ProjectionTrace217.projection_factor",
        "EnvLean.ProjectionTrace217.colorFold_kernel",
        "EnvLean.ProjectionTrace217.same_zero_different_positive_scale",
        "EnvLean.RecursiveSynthesis217.meta_rule_not_native",
        "EnvLean.Theory217Kernel.H4_closed",
    }
    checks["kernel_witnesses_present"] = required <= names
    checks["H4_exhaustive_zero"] = (
        reruns["h4"]["enumeration"]["simple_theta_four_cycles"] == 176
        and reruns["h4"]["rank_ledger"]["H4_after_exhaustive_completion"] == 0)
    checks["two_exact_one_separated_relift"] = (
        sum(row["frozen_global_relift_filled_exactly"]
            for row in reruns["h4"]["residual_class_fillings"]) == 2)
    checks["diffuse_Fuss_control_exact"] = (
        reruns["fuss"]["diffuse_von_Neumann_control"]["kernel_projection"]["trace"]["sqrt5"] == "1/5")
    checks["recursive_fixed_point"] = reruns["recursive"]["fixed_point"]["detected"]
    checks["four_masked_recoveries"] = all(row["recovered"] for row in reruns["recursive"]["masked_recovery"])
    checks["all_clients_no_auto_promotion"] = all(
        result["automatic_promotions"] == 0 for result in reruns.values())
    if not all(checks.values()):
        raise PublicationError(f"independent reconstruction mismatch: {checks}")
    return seal({
        "schema": "Theory217-independent-reconstruction-v1", "checks": checks,
        "artifact_digests": artifacts, "historical_work_replays": 0,
        "automatic_promotions": 0,
        "authority": "fresh constructors plus separate Lean environment export",
    })


def grammar_bundle(pins_packet):
    parent = reconstruct_grammar(PARENT_GRAMMAR); rows = []
    for phase, _claim, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory217Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory217-receipt",
                "status": "receipt-address", "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory217Phase" + phase.title().replace("_", ""), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory217-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, executor in SCHEMAS:
        rows.append({
            "name": "T217" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory217-executable-schema",
            "status": "executable-adjudication", "semantic_executable": True,
            "executor": executor, "residual": "manual theorem promotion required",
            "evidence": expected(22676), "work": 22676,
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
        "delta_path": "atlas-deltas/theory217/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    return parent, rows, raw, manifest


def fibre(**updates):
    return {
        "carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
        "orientation": "retained", "shape": "retained", "residual_family": "retained",
        "kernel_projection": "retained", "quotient_fibre": "retained",
        "authority": "scoped", "registry_version": "Theory217-v1", **updates,
    }


def atlas_additions(lean, ranking):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append({
        "id": "t217-theory", "name": "Theory217 recursive contextual and trace synthesis",
        "rank": 133, "lineage": "theory217", "status": "native-formal-source-separated",
        "carrier": "recursive construction, exhaustive TL7 contexts, and diffuse trace control",
        "features": ["relative H4=0", "quotient-relift separator", "diffuse Fuss control",
                     "projection-factor-Mellin-Fox", "recursive checker feedback"],
        "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({
        "id": "t217-e-parent", "source": "t216-theory", "target": "t217-theory",
        "kind": "recursive-construction-and-exhaustion-extension", "strength": "append-only",
        "lossy": False, "open_frontier": True, "reflects": True,
        "guards": list(GUARDS), "evidence": expected(22688),
    })
    for phase, _claim, first, last in phase_bounds():
        phase_id = "t217-phase-" + phase
        nodes.append({"id": phase_id, "name": f"Theory217 {phase}", "rank": 10,
                      "lineage": "theory217-phase", "status": "panel-backed",
                      "carrier": ("theory217-closure-phase-panel.json" if phase == "closure"
                                  else f"theory217-{phase}-panel.json"),
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t217-e-phase-" + phase, "source": phase_id,
                      "target": "t217-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
    clients = (
        ("h4", "Exhaustive contextual H4", "theory217-h4.json", "native-integral-exact"),
        ("fuss", "Diffuse Fuss trace control", "theory217-fuss.json", "exact-source-separated"),
        ("spectral", "Projection Mellin Fox", "theory217-spectral.json", "exact-control"),
        ("checkers", "Checker adapter foundry", "theory217-checkers.json", "finite-exact"),
        ("recursive", "Recursive synthesis fixed point", "theory217-recursive.json", "proposal-gated"),
        ("discovery", "Cross-lineage discoveries", "theory217-discovery.json", "mixed-adjudicated"),
        ("synthesis", "Campaign synthesis", "theory217-synthesis.json", "manual-exact-separated"),
    )
    for slug, name, evidence, status in clients:
        node = "t217-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 7, "lineage": "theory217-client",
                      "status": status, "carrier": evidence,
                      "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t217-e-client-" + slug, "source": node, "target": "t217-theory",
                      "kind": "client-in-campaign", "strength": status, "lossy": False,
                      "open_frontier": True, "reflects": True, "guards": list(GUARDS),
                      "evidence": evidence})
    coordinates = (
        ("ThetaFourCycleCount", "176", "theory217-h4.json", "finite-exact"),
        ("ContextClosureProfile", "32 without / 144 unique", "theory217-h4.json", "finite-exact"),
        ("ContextDepthProfile", "80 deep / 64 visible", "theory217-h4.json", "finite-exact"),
        ("ContextConstructorProfile", "48 Cartesian / 16 non-Cartesian", "theory217-h4.json", "finite-exact"),
        ("RelativeH4Rank", "0", "theory217-h4.json", "native-integral-exact"),
        ("DeepReliftSeparator", "coordinate 796; value one", "theory217-h4.json", "finite-exact"),
        ("QuadraticKernelTrace", "sqrt(5)/5", "theory217-fuss.json", "exact-control"),
        ("ProjectionSpectrum", "atoms 0,1", "theory217-spectral.json", "exact-control"),
        ("FiniteTowerError", "at most 1/(2n)", "theory217-fuss.json", "exact"),
        ("RecursiveIterationCount", "3", "theory217-recursive.json", "finite-exact"),
        ("MaskedRecoveryCount", "4", "theory217-recursive.json", "finite-exact"),
        ("ColorFoldKernel", "generator (1,-1)", "theory217-discovery.json", "exact"),
    )
    for name, value, evidence, authority in coordinates:
        node = "t217-coordinate-" + safe(name)
        nodes.append({"id": node, "name": name, "rank": 1,
                      "lineage": "theory217-coordinate", "status": authority,
                      "carrier": evidence, "features": [value],
                      "fiber": fibre(receiver="typed-coordinate", authority=authority, values=value)})
        edges.append({"id": "t217-e-coordinate-" + safe(name), "source": node,
                      "target": "t217-theory", "kind": "coordinate-in-registry",
                      "strength": "typed-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": evidence})
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower(); node = "t217-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
                      "lineage": "theory217-formal", "status": "kernel-checked",
                      "carrier": relative, "features": [f"{count} exported declarations"],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=file_digest(relative))})
        edges.append({"id": "t217-e-formal-" + slug, "source": node, "target": "t217-theory",
                      "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory217-lean-build-receipt.json"})
    cells.extend((
        {"id": "t217-cell-context-registry", "name": "exhaustive contextual diamond registry",
         "rank": 14, "status": "finite-exact", "incidence": ["t217-client-h4", "t216-cell-context-lens"],
         "fiber": fibre(receiver="TL7-context-registry")},
        {"id": "t217-cell-H4-closure", "name": "relative H4 native closure",
         "rank": 14, "status": "native-integral-exact", "incidence": ["t217-cell-context-registry", "t217-coordinate-relativeh4rank"],
         "fiber": fibre(receiver="relative-H4")},
        {"id": "t217-cell-relift-separator", "name": "relative/global relift comparison",
         "rank": 14, "status": "exact-with-separator", "incidence": ["t217-cell-H4-closure", "t217-coordinate-deepreliftseparator"],
         "fiber": fibre(receiver="Work2-fold-residual")},
        {"id": "t217-cell-checker-foundry", "name": "recursive checker adapter foundry",
         "rank": 14, "status": "finite-exact-proposal-gated", "incidence": ["t217-client-checkers", "t217-client-recursive"],
         "fiber": fibre(receiver="recursive-search")},
        {"id": "t217-cell-diffuse-Fuss", "name": "diffuse quadratic trace complex",
         "rank": 14, "status": "exact-control-source-separated", "incidence": ["t217-client-fuss", "t216-cell-Fuss-cospan"],
         "fiber": fibre(receiver="Fuss-control")},
        {"id": "t217-cell-projection-Fox", "name": "projection factor Mellin Fox bridge",
         "rank": 14, "status": "exact-control", "incidence": ["t217-cell-diffuse-Fuss", "t217-client-spectral", "t216-cell-operator-Fox"],
         "fiber": fibre(receiver="operator-Fox")},
        {"id": "t217-cell-recursive-discovery", "name": "recursive multiclient discovery",
         "rank": 15, "status": "mixed-adjudicated", "incidence": ["t217-cell-checker-foundry", "t217-cell-relift-separator", "t217-cell-projection-Fox", "t217-client-discovery"],
         "fiber": fibre(receiver="reflective-discovery")},
        {"id": "t217-cell-unified", "name": "Theory217 unified synthesis",
         "rank": 17, "status": "guarded-cross-chart", "incidence": ["t217-cell-recursive-discovery", "t217-client-synthesis"],
         "fiber": fibre(receiver="Theory217-synthesis")},
    ))
    for name, _arity, output, executor in SCHEMAS:
        routes.append({"id": "T217-SCHEMA-" + safe(name).upper(),
                       "role": "executable-construction-schema", "status": "proposal-gated",
                       "evidence": executor, "route": [name, output],
                       "authority": "executable scoped client", "residual": "manual promotion required"})
    for index, proposal in enumerate(load("theory217-recursive.json")["meta_rule_proposals"], 1):
        routes.append({"id": f"T217-META-{index:02d}", "role": "recursive-meta-rule",
                       "status": proposal["status"], "evidence": "theory217-recursive.json",
                       "route": [proposal["name"], proposal["pattern"]],
                       "authority": proposal["status"], "residual": "constituent routes retained"})
    for index, candidate in enumerate(load("theory217-discovery.json")["candidate_adjudications"], 1):
        routes.append({"id": f"T217-CANDIDATE-{index:02d}", "role": "cross-lineage-adjudication",
                       "status": candidate["outcome"], "evidence": "theory217-discovery.json",
                       "route": candidate["lineages"], "authority": candidate["outcome"],
                       "residual": candidate["shape"]})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T217-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": "open",
                       "evidence": "theory217-successor-ranking.json", "route": [candidate["id"]],
                       "authority": "manual synthesis", "residual": candidate["missing"]})
        residuals.append({"id": f"T217-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t217-theory", "observer": "construction/native-realization debt",
                          "kernel": candidate["id"], "zero_means": candidate["missing"] + " is discharged",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="proposal", missing=candidate["missing"])})
    residuals.append({
        "id": "T217-RESIDUAL-DEEP-RELIFT-796", "carrier": "t217-theory",
        "observer": "global lift dual functional", "kernel": "coordinate-796",
        "zero_means": "the frozen third relift lies in the bounded native global image",
        "status": "nonzero-exact", "guards": list(GUARDS),
        "fiber": fibre(authority="finite-exact", value="1"),
    })
    return out


def atlas_bundle(lean, ranking, pins_packet):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(lean, ranking)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory217-recursive-context-trace-atlas/v1",
        "work": 22688, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory217/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", []))
            + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "Exhaustive theta-cycle closure adds the final three independent TL7 relative "
            "rank-five boundaries and proves H4=0 while separating one frozen global relift by "
            "a deep coordinate functional. A diffuse two-color projection complex realizes the "
            "Fuss 1/sqrt(5) trace target as an exact control, admits finite rational towers and a "
            "projection-factor Mellin--Fox lift, and leaves the native planar tube guarded. A "
            "recursive checker-feedback synthesizer reaches a finite fixed point and retains all "
            "refusals, residuals, and proposal-only meta-rules."),
        "authority": "kernel, finite exact, exact control, source-scoped, proposal, and open claims remain separate",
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
        deltas[name] = {"path": f"atlas-deltas/theory217/atlas/{name}.jsonl",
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


def synthesis_document(panel, ranking):
    return f"""# Theory 217 -- recursive contextual completion and quadratic trace control

Theory 217 closes Works 22369--22688 under **freeze evidence, not ontology**.

## Strongest discoveries

1. Two independent enumerations find 176 simple four-cycles in the TL7 theta-transport graph. Exactly 144 have a unique unit three-cube closure: 80 are wholly deep and 64 are relative-visible.
2. The 64 visible cells split into 48 registered Cartesian theta-squares and exactly 16 non-Cartesian contextual diamonds. Theory215--216 had promoted nine; the seven missing diamonds contribute the final three independent boundaries.
3. The resulting relative rank-five image has rank 352 and equals the relative rank-four kernel. Thus the residual TL7 relative H4 is zero.
4. All three former residual classes now have native relative composite fillers. Two frozen global relifts fill exactly; the third differs from its native lift by a nonzero 24-cell deep cycle. A one-coordinate functional at address 796 annihilates the entire bounded native global image and evaluates that frozen relift to one.
5. A native diffuse Hilbert complex over L-infinity([0,1]) realizes the Fuss target zero mass 1/sqrt(5) through two orthogonal color projections. Seven rational projection levels converge with exact mass error at most 1/(2n).
6. The projection identity p(p-1)=0 unifies its homology, two-atom trace spectrum, heat trace, Mellin packet, and exponential Fox H sector. The same zero atom with positive eigenvalue two is an exact spectral-shape hostile.
7. Recursive expression--adapter synthesis reaches a checked fixed point in three iterations, recovers four masked rules, and preserves occurrence, history, and prospective-search projections. It refuses the native Fuss tube and names `PlanarTangleAction` and `SymmetricEnvelope` as its missing sorts.
8. The quotient-relift witness, projection theorem, and two-color fold kernel connect Work2, fold, factorization, object-per-dimension/RDIC, EML/Fox, and spectral semantics without equating their receivers.

## Authority boundary

The contextual enumeration, signed ranks, relative H4 vanishing, global separator, quadratic trace algebra, finite approximation bounds, projection spectrum, and bounded recursive fixed point are exact. The value 1/sqrt(5) as the Bisch--Jones/PSV target remains source-scoped. The diffuse complex is a native von Neumann control, not the native Fuss standard-invariant tube. Planar-tangle action, symmetric envelope, principal-graph/tube comparison, deep global homology classification, and determinant-class operator Fox calculus remain open.

## Next frontier

The leading native target is `{ranking['primary_recommendation']}`. The orthogonal target is `{ranking['orthogonal_recommendation']}`. The reflective target is `{ranking['reflective_recommendation']}`. All {len(ranking['candidates'])} ranked paths remain addressable.

Publication panel digest: `{panel['digest']}`.
"""


def build(write=False):
    pins = parent_pins(); complete = completeness(); lean = lean_receipt()
    reconstruction = independent_reconstruction(lean)
    ranking = load("theory217-successor-ranking.json")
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
        "Lean_build_and_axioms_clean": lean["declaration_count"] >= 150 and not lean["unexpected_axioms"],
        "independent_reconstruction_exact": all(reconstruction["checks"].values()),
        "eighteen_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == 18,
        "twelve_typed_coordinates": sum(row.get("lineage") == "theory217-coordinate"
                                         for row in atlas_new["nodes"]) == 12,
        "eight_cross_chart_cells": len(atlas_new["higher_cells"]) == 8,
        "atlas_referential_integrity": True,
        "H4_exhaustive_zero": reconstruction["checks"]["H4_exhaustive_zero"],
        "two_exact_one_separated_relift": reconstruction["checks"]["two_exact_one_separated_relift"],
        "diffuse_Fuss_control_exact": reconstruction["checks"]["diffuse_Fuss_control_exact"],
        "recursive_fixed_point": reconstruction["checks"]["recursive_fixed_point"],
        "ten_successors_retained": len(ranking["candidates"]) == 10,
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory217-publication-panel-v1", "theory": 217,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory217-parent-pins.json": json_bytes(pins),
        ROOT / "theory217-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory217-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory217-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory217-closure-panel.json": json_bytes(panel),
        ROOT / "theory-217.md": synthesis_document(panel, ranking).encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory217/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory217/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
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
