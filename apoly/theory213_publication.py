#!/usr/bin/env python3
"""Publish Theory213 into the append-only grammar and global relation atlas."""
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
from theory213_campaign import PHASES
from theory213_common import ROOT, canonical, file_digest, finalize_panel, safe, seal, valid_digest
from theory213_contour import build as build_contour
from theory213_mellin import build as build_mellin
from theory213_rankfive import build as build_rankfive
from theory213_shell import build as build_shell
from theory213_spectral import build as build_spectral


PARENT_GRAMMAR = "atlas-deltas/theory212/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory212/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory213"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/RelativeRankFive.lean",
    "env-lean/EnvLean/MellinPacket.lean",
    "env-lean/EnvLean/Theory213Kernel.lean",
)
PINNED = {
    "grammar_sha256": "d383408b1dc68938ccdfaaee399b3b5db92ccb3e21bfcdb2df64b2a2d6d13d4b",
    "grammar_digest": "8d03746d87648ebcaa3091647e81662782831d3be4fb3750f90a769766d08ed7",
    "atlas_sha256": "67fc6f1a1ecb332988f803ba86e458b71954ee3d831e4246ef98c5383059ed7a",
    "atlas_digest": "2d8c196e0627eae1c105e75ddcb4dfd815e3caf56c5901e3667f93d2aa676578",
    "contract_sha256": "ec5ba7a6ea21e0b4de40f9b4a0849a6d952b6ad34f5b752ba02ab4f78b763649",
    "contract_digest": "d5be0d10be8bd3832e8af53ea81db359f09e74a9a52be2939c6ca45093463e0a",
    "parent_panel_sha256": "ad77823f338d167ac39738fc7fd5b2ba5e05fa5d03b6db24760657c2e7185091",
    "parent_panel_digest": "ec0e4f0b785f4089129528c1ff9f9e14814fc9a002a5ed36ab5ed79fa0a8ac4e",
}
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "carrier retained", "coefficient retained", "orientation retained",
    "occurrence multiplicity retained", "convention retained", "Log branch retained",
    "contour chamber retained", "receiver retained", "authority retained",
    "first information loss retained", "search proposes only",
)
SCHEMAS = (
    ("ConstructRelativeFiveCompletion", 2, "RelativeFiveCellRegistry", "apoly/theory213_rankfive.py"),
    ("EnumerateFiveCubes", 2, "FiveCubeFamily", "apoly/theory213_rankfive.py"),
    ("EnumerateThetaSquares", 2, "ThetaSquareFamily", "apoly/theory213_rankfive.py"),
    ("ComputePrimitiveH4", 2, "IntegralH4Representatives", "apoly/theory213_rankfive.py"),
    ("ClassifyThetaTetrahedron", 2, "SplitShellIncidence", "apoly/theory213_shell.py"),
    ("AuditNativeShellFiller", 3, "FillerProvenanceState", "apoly/theory213_shell.py"),
    ("BuildFoxHPacket", 2, "FoxHPacket", "apoly/theory213_mellin.py"),
    ("SpecializeMeijerG", 2, "MeijerGPacket", "apoly/theory213_mellin.py"),
    ("EnumeratePoleIncidence", 2, "PoleIncidenceRegistry", "apoly/theory213_mellin.py"),
    ("EvaluateMellinBarnes", 3, "NumericalEvaluationReceipt", "apoly/theory213_mellin.py"),
    ("BuildContourComplex", 2, "ContourDeformationComplex", "apoly/theory213_contour.py"),
    ("TransferContourResidues", 3, "SignedResidueTransfer", "apoly/theory213_contour.py"),
    ("FoldGammaOccurrences", 2, "MultiplicityPreservingFold", "apoly/theory213_contour.py"),
    ("ComputeResidueJet", 2, "HigherPoleJet", "apoly/theory213_contour.py"),
    ("GlueMellinConvolution", 2, "MellinProductPacket", "apoly/theory213_contour.py"),
    ("AttachHeatAtom", 2, "HeatMellinClient", "apoly/theory213_spectral.py"),
    ("ComputeReducedHeatMellin", 3, "SpectralZetaBridge", "apoly/theory213_spectral.py"),
    ("QueryMellinCoordinates", 2, "GuardedCoordinateCandidate", "apoly/theory213_spectral.py"),
    ("RankTheory213Successor", 2, "RankedFrontier", "apoly/theory213_publication.py"),
)


class PublicationError(RuntimeError):
    pass


def load(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    return json.loads(path.read_text())


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def run_checked(argv):
    result = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True, timeout=1800)
    if result.returncode:
        raise PublicationError(
            f"command failed: {' '.join(argv)}\n{result.stdout[-3000:]}{result.stderr[-3000:]}")
    return result


def expected(work):
    text = (ROOT / f"work-{work}.md").read_text()
    matches = re.findall(r"\((evidence/[^)]+\.json)\)", text)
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
    declarations, start, end = [], 0, None
    for line in output.splitlines():
        if not line.startswith("{"):
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if row.get("record") == "theory213_export_start":
            start += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory213_export_end":
            end = row
    if start != 1 or end is None or end["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory213 Lean export")
    declarations.sort(key=lambda row: row["name"])
    return declarations, end


def lean_receipt():
    sources = []
    for relative in MODULE_PATHS:
        text = (ROOT / relative).read_text()
        audit = source_audit(text)
        if any(audit.values()):
            raise PublicationError(f"formal source audit failed: {relative}: {audit}")
        sources.append({"path": relative, "sha256": file_digest(relative), "audit": audit})
    run_checked(["./lean-env.sh", "build", "EnvLean"])
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory213Export.lean"])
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
        "schema": "Theory213-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh build EnvLean",
                     "./lean-env.sh lake env lean Theory213Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build and elaborated environment export",
    })


def completeness():
    panels, receipts = [], []
    for phase, _claim, first, last in phase_bounds():
        path = f"theory213-{phase}-panel.json"
        panel = load(path)
        if not valid_digest(panel) or panel["failures"]:
            raise PublicationError(f"invalid phase panel: {path}")
        panels.append({"phase": phase, "path": path, "digest": panel["digest"],
                       "sha256": file_digest(path), "works": [first, last]})
        for work in range(first, last + 1):
            evidence = expected(work)
            receipt = load(evidence)
            if receipt.get("work") != work or receipt.get("phase") != phase:
                raise PublicationError(f"receipt mismatch at Work {work}")
            if receipt.get("panel_digest") != panel["digest"] or not all(receipt["phase_checks"].values()):
                raise PublicationError(f"failed receipt at Work {work}")
            if not (ROOT / receipt["document"]).exists():
                raise PublicationError(f"missing claim document at Work {work}")
            receipts.append({"work": work, "evidence": evidence,
                             "sha256": file_digest(evidence), "document": receipt["document"]})
    return seal({
        "schema": "Theory213-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [21345, 21568], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    actual = {
        "grammar_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_sha256": file_digest(PARENT_ATLAS),
        "atlas_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "contract_sha256": file_digest("theory213-campaign-contract.json"),
        "contract_digest": load("theory213-campaign-contract.json")["digest"],
        "parent_panel_sha256": file_digest("theory212-publication-panel.json"),
        "parent_panel_digest": load("theory212-publication-panel.json")["digest"],
    }
    if actual != PINNED:
        raise PublicationError(f"parent pin mismatch: {actual}")
    return seal({"schema": "Theory213-parent-pins-v1", "pins": actual})


def independent_reconstruction(lean):
    reruns = {
        "rankfive": build_rankfive(False), "shell": build_shell(False),
        "mellin": build_mellin(False), "contour": build_contour(False),
        "spectral": build_spectral(False),
    }
    paths = {
        "rankfive": ("theory213-rank-five-computation-panel.json", "theory213-rank-five.json"),
        "shell": ("theory213-shell-computation-panel.json", "theory213-shell.json"),
        "mellin": ("theory213-mellin-computation-panel.json", "theory213-mellin.json"),
        "contour": ("theory213-contour-computation-panel.json", "theory213-contour.json"),
        "spectral": ("theory213-spectral-computation-panel.json", "theory213-spectral.json"),
    }
    checks = {}
    for name, result in reruns.items():
        panel_path, result_path = paths[name]
        checks[name + "_panel"] = canonical(result[0]) == canonical(load(panel_path))
        checks[name + "_result"] = canonical(result[1]) == canonical(load(result_path))
        checks[name + "_digest"] = valid_digest(load(result_path))
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.RelativeRankFive.project_cycle",
        "EnvLean.RelativeRankFive.tl6_hAfter",
        "EnvLean.RelativeRankFive.tl7_hNext",
        "EnvLean.RelativeRankFive.tl7_strict_misses_224",
        "EnvLean.MellinPacket.requiredJetOrder_succ",
        "EnvLean.MellinPacket.product_factor_count",
        "EnvLean.MellinPacket.twoVertex_guard",
        "EnvLean.Theory213Kernel.tl7_dependency_count",
        "EnvLean.Theory213Kernel.search_does_not_promote",
    }
    checks["kernel_witnesses_present"] = required <= names
    rank = reruns["rankfive"][1]
    checks["rank_five_profiles_exact"] = [row["betti_H4_H5"] for row in rank["clients"]] == [
        [0, 0], [8, 0], [12, 36]]
    checks["theta_tetrahedron_S4_exact"] = reruns["shell"][1]["shell"]["split_automorphism_order"] == 24
    checks["analytic_pilots_within_tolerance"] = (
        max(row["absolute_error"] for row in reruns["mellin"][1]["pilots"]["exponential"]) < 1e-8 and
        max(row["absolute_error"] for row in reruns["contour"][1]["Mellin_convolution"]["pilots"]) < 1e-10)
    checks["spectral_zero_mode_guard"] = reruns["spectral"][1]["zero_mode_guard"]["global_zero_mass"] == 1
    checks["search_keeps_manual_authority"] = all(
        result[1]["automatic_promotions"] == 0 for result in reruns.values())
    if not all(checks.values()):
        raise PublicationError(f"independent reconstruction mismatch: {checks}")
    return seal({
        "schema": "Theory213-independent-reconstruction-v1", "checks": checks,
        "artifact_digests": {path: load(path)["digest"] for _panel, path in paths.values()},
        "historical_work_replays": 0, "automatic_promotions": 0,
        "authority": "fresh exact/numerical constructors plus a separate Lean environment export",
    })


def successor_ranking():
    rows = (
        (1, "native-rank-six-syzygies", "Construct native six-cells for the TL7 H5 rank thirty-six."),
        (2, "theta-tetrahedron-filler", "Find a native constructor or obstruction for the eight-facet shell."),
        (3, "all-rank-relative-completion", "Promote global-then-relative attachment to a parameterized theorem."),
        (4, "general-FoxH-chambers", "Prove convergence and analytic continuation on nontrivial slope chambers."),
        (5, "residue-jet-all-orders", "Construct multiplicity-aware residue jets at arbitrary pole order."),
        (6, "trace-spectral-Fox-integrals", "Integrate Fox packets against non-atomic trace spectral measures."),
        (7, "primitive-H4-context-action", "Construct planar-operadic context maps on residual H4."),
        (8, "Mittag-Leffler-RDIC-evolution", "Test fractional evolution, positivity, and long-time asymptotics."),
        (9, "automated-pole-wall-search", "Use exact collision walls in abductive multiscale search."),
        (10, "path-integral-kernel-pilot", "Build one externally checked Mellin--Barnes path-kernel receiver."),
        (11, "FoxH-approximation-authority", "Add certified quadrature and interval-error packets."),
        (12, "Mellin-sheaf-monodromy", "Globalize branch and contour chambers as a constructible sheaf."),
    )
    return seal({
        "schema": "Theory213-successor-ranking-v1",
        "candidates": [{"rank": rank, "id": identifier, "missing": missing,
                        "authority": "manual synthesis", "automatic_promotion": False}
                       for rank, identifier, missing in rows],
        "primary_recommendation": rows[0][1], "alternative_paths_retained": len(rows) - 1,
        "automatic_promotions": 0,
    })


def grammar_bundle():
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = []
    for phase, _claim, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory213Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory213-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory213Phase" + phase.title(), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory213-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, executor in SCHEMAS:
        rows.append({
            "name": "T213" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory213-executable-schema",
            "status": "executable-adjudication", "semantic_executable": True,
            "executor": executor, "residual": "manual theorem promotion required",
            "evidence": expected(21564), "work": 21564,
        })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": PINNED["grammar_sha256"], "parent_length": len(parent),
        "parent_target_digest": PINNED["grammar_digest"],
        "delta_path": "atlas-deltas/theory213/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    return parent, rows, raw, manifest


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained", "degree": "retained",
            "orientation": "retained", "authority": "scoped", "receiver": "retained",
            "convention": "retained", "branch": "retained", "multiplicity": "retained",
            "registry_version": "retained", **updates}


def atlas_additions(lean, ranking):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append({
        "id": "t213-theory", "name": "Theory213 relative rank-five and Mellin--Barnes receiver",
        "rank": 129, "lineage": "theory213", "status": "finite-exact-numerical-analytic-scoped",
        "carrier": "typed higher relation complex",
        "features": ["relative rank-five", "theta-tetrahedron", "Fox H", "contour transfer",
                     "residue jets", "Mellin convolution", "trace spectral bridge"],
        "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({"id": "t213-e-parent", "source": "t212-theory", "target": "t213-theory",
                  "kind": "rank-five-Mellin-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": expected(21568)})
    for phase, _claim, first, last in phase_bounds():
        phase_id = "t213-phase-" + phase
        nodes.append({"id": phase_id, "name": f"Theory213 {phase}", "rank": 10,
                      "lineage": "theory213-phase", "status": "panel-backed",
                      "carrier": f"theory213-{phase}-panel.json",
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t213-e-phase-" + phase, "source": phase_id,
                      "target": "t213-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
        for work in range(first, last + 1):
            work_id = f"t213-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory213-work", "status": "receipt-address",
                          "carrier": expected(work),
                          "fiber": fibre(receiver="claim-receipt", authority="receipt-scoped")})
            edges.append({"id": f"t213-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                          "evidence": expected(work)})
    clients = (
        ("rankfive", "Relative native rank-five completion", "theory213-rank-five.json", "finite-exact-open-H4-H5"),
        ("shell", "Theta-tetrahedron shell", "theory213-shell.json", "finite-exact-filler-open"),
        ("mellin", "Fox H Mellin--Barnes packets", "theory213-mellin.json", "structural-exact-numerical"),
        ("contour", "Contour-residue and jet complex", "theory213-contour.json", "exact-numerical-source-scoped"),
        ("spectral", "Trace-spectral Mellin adapter", "theory213-spectral.json", "finite-exact-numerical"),
    )
    for slug, name, evidence, status in clients:
        node = "t213-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 5, "lineage": "theory213-client",
                      "status": status, "carrier": evidence,
                      "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t213-e-client-" + slug, "source": node, "target": "t213-theory",
                      "kind": "client-in-campaign", "strength": status, "lossy": False,
                      "open_frontier": True, "reflects": True, "guards": list(GUARDS),
                      "evidence": evidence})
    for record in load("theory213-spectral.json")["typed_coordinates"]:
        node = "t213-coordinate-" + safe(record["id"])
        nodes.append({
            "id": node, "name": record["id"], "rank": 1,
            "lineage": "theory213-coordinate", "status": record["authority"],
            "carrier": record["carrier"], "features": [record["kind"]],
            "fiber": {"receiver": "typed-coordinate", "coordinate_type": record["kind"],
                      "values": record["values"], "guards": record["guards"],
                      "registry_version": record["registry_version"],
                      "authority": record["authority"]},
        })
        edges.append({"id": "t213-e-" + safe(record["id"]), "source": node,
                      "target": "t213-client-spectral", "kind": "coordinate-in-registry",
                      "strength": "typed-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": "theory213-spectral.json"})
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower()
        node = "t213-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
                      "lineage": "theory213-formal", "status": "kernel-checked",
                      "carrier": relative, "features": [f"{count} exported declarations"],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=file_digest(relative))})
        edges.append({"id": "t213-e-formal-" + slug, "source": node, "target": "t213-theory",
                      "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory213-lean-build-receipt.json"})
    cells.extend((
        {"id": "t213-cell-relative-d5", "name": "global-certified relative five-cell family", "rank": 10,
         "status": "finite-exact", "incidence": ["t213-client-rankfive", "t212-cell-horizontal-H4"],
         "fiber": fibre(receiver="relative-rank-five")},
        {"id": "t213-cell-theta-tetrahedron", "name": "theta-tetrahedron boundary candidate", "rank": 9,
         "status": "boundary-exact-filler-open", "incidence": ["t213-client-shell", "t212-client-shells"],
         "fiber": fibre(receiver="mixed-shell", authority="boundary-only")},
        {"id": "t213-cell-foxh", "name": "Fox H factor-pole-contour packet", "rank": 10,
         "status": "structural-exact-analytic-scoped", "incidence": ["t213-client-mellin"],
         "fiber": fibre(receiver="Mellin-Barnes")},
        {"id": "t213-cell-contour", "name": "signed contour-deformation coherence", "rank": 11,
         "status": "exact-residue-numerical-transfer", "incidence": ["t213-client-mellin", "t213-client-contour"],
         "fiber": fibre(receiver="contour-transfer")},
        {"id": "t213-cell-residue-jet", "name": "multiplicity fold to residue jet", "rank": 12,
         "status": "order-two-constructed", "incidence": ["t213-cell-foxh", "t213-cell-contour"],
         "fiber": fibre(receiver="higher-pole-jet")},
        {"id": "t213-cell-spectral", "name": "reduced heat Mellin to spectral zeta", "rank": 12,
         "status": "finite-client-constructed", "incidence": ["t213-client-contour", "t213-client-spectral"],
         "fiber": fibre(receiver="trace-spectral-Mellin")},
        {"id": "t213-cell-unified", "name": "relative incidence and Mellin semantic cross-chart", "rank": 13,
         "status": "guarded-cross-chart", "incidence": ["t213-cell-relative-d5", "t213-cell-residue-jet",
                                                            "t213-cell-spectral"],
         "fiber": fibre(receiver="Theory213-synthesis")},
    ))
    for name, _arity, output, executor in SCHEMAS:
        routes.append({"id": "T213-SCHEMA-" + safe(name).upper(),
                       "role": "executable-search-schema", "status": "proposal-gated",
                       "evidence": executor, "route": [name, output],
                       "authority": "executable scoped client", "residual": "manual promotion required"})
    for adapter in load("theory213-spectral.json")["cross_lineage_adapters"]:
        routes.append({"id": "T213-ADAPTER-" + safe(adapter["source"] + "-" + adapter["target"]).upper(),
                       "role": "cross-lineage-adapter", "status": adapter["status"],
                       "evidence": "theory213-spectral.json", "route": [adapter["source"], adapter["target"]],
                       "authority": adapter["status"], "residual": adapter["law"]})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T213-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": "open",
                       "evidence": "theory213-successor-ranking.json", "route": [candidate["id"]],
                       "authority": "manual synthesis", "residual": candidate["missing"]})
        residuals.append({"id": f"T213-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t213-theory", "observer": "remaining rank/analytic horn",
                          "kernel": candidate["id"], "zero_means": candidate["missing"] + " is discharged",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="proposal", missing=candidate["missing"])})
    return out


def atlas_bundle(lean, ranking):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions(lean, ranking)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory213-relative-rank-five-Mellin-Barnes-atlas/v1",
        "work": 21568, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory213/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "Global-before-relative incidence constructs native rank-five cells reducing TL6/TL7 H4 "
            "to ranks eight/twelve and exposes TL7 H5 rank thirty-six.  The TL5 mixed shell has an "
            "explicit theta-tetrahedron S4 incidence but no registered filler.  A convention-, branch-, "
            "contour-, and multiplicity-aware Fox H receiver verifies exponential, Mittag--Leffler, "
            "residue-transfer, Mellin-convolution, heat, and reduced spectral-zeta clients while retaining "
            "analytic authority boundaries."),
        "authority": "finite exact, kernel checked, numerical, source-scoped, proposal, and open claims remain separate",
    })
    target = dict(overlay)
    target.update({name: parent[name] + new[name] for name in COLLECTIONS})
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
        deltas[name] = {"path": f"atlas-deltas/theory213/atlas/{name}.jsonl",
                        "file_sha256": hashlib.sha256(raw).hexdigest(), "record_count": len(rows)}
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": PINNED["atlas_sha256"],
        "parent_semantic_digest": PINNED["atlas_digest"],
        "collections": collections, "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    return parent, new, target, raws, manifest


def validate_atlas(parent, new, target):
    for name in COLLECTIONS:
        parent_ids = {row["id"] for row in parent[name]}
        new_ids = [row["id"] for row in new[name]]
        if len(new_ids) != len(set(new_ids)) or parent_ids.intersection(new_ids):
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


def synthesis(panel, ranking):
    return f"""# Theory 213 -- relative incidence and Mellin--Barnes semantics

Theory 213 closes Works 21345--21568 under the governing rule **freeze evidence, not ontology**.

## Strongest discoveries

1. Native five-cubes and theta-by-square cells must be certified in the global incidence carrier before deep facets vanish in the relative quotient.  They reduce TL6/TL7 horizontal H4 from 22/352 to 8/12; TL7 also exposes H5 rank 36.
2. The eight-facet TL5 shell is a theta--tetrahedron: cubes form K4, theta facets form an independent set, and complementary incidence realizes an explicit S4 action.  It is boundary-admissible but has no registered native filler.
3. Fox H belongs as a global Mellin--Barnes macrocell, not an EML primitive.  The packet retains factor occurrences, cancellations, rational pole lattices, multiplicity, contour, branch, sector, and convention.
4. Pole multiplicity is higher-jet demand: an order-r pole consumes the regular (r-1)-jet.  The Gamma(s)^2 witness makes multiplicity erasure observable through the residue -2 gamma - Log(z).
5. Heat-to-zeta transport requires zero-mode subtraction.  General trace spectral measures remain indexed integrals of heat atoms rather than single finite Fox H packets.

## Authority boundary

Finite incidence, rational pole bookkeeping, and formal packet laws are exact.  Listed contour values are numerical with explicit tolerances.  Global Fox H convergence, unrestricted deformation, and analytic continuation remain source-scoped.  Path-integral use is proposal-only.  No search result or boundary-shape test is automatically promoted.

## Next frontier

The leading target is `{ranking['primary_recommendation']}`; all {ranking['alternative_paths_retained']} alternatives remain addressable in `theory213-successor-ranking.json`.

Publication panel digest: `{panel['digest']}`.
"""


def build(write=False):
    pins = parent_pins()
    complete = completeness()
    lean = lean_receipt()
    reconstruction = independent_reconstruction(lean)
    ranking = successor_ranking()
    grammar_parent, grammar_rows, grammar_raw, grammar_manifest = grammar_bundle()
    if (grammar_manifest["target_digest"] != digest_value(grammar_parent + grammar_rows)
            or any(row["semantic_executable"] and not (ROOT / row["executor"]).exists()
                   for row in grammar_rows)):
        raise PublicationError("grammar validation failed")
    atlas_parent, atlas_new, atlas_target, atlas_raw, atlas_manifest = atlas_bundle(lean, ranking)
    validate_atlas(atlas_parent, atlas_new, atlas_target)
    checks = {
        "parent_contract_and_publication_pinned": valid_digest(pins),
        "seven_phases_224_receipts": complete["phase_count"] == 7 and complete["receipt_count"] == 224,
        "three_formal_modules_exported": lean["summary"]["module_count"] == 3,
        "Lean_build_and_axioms_clean": lean["declaration_count"] >= 100 and not lean["unexpected_axioms"],
        "independent_reconstruction_exact": all(reconstruction["checks"].values()),
        "nineteen_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == 19,
        "twenty_typed_coordinates_first_class": sum(
            row.get("lineage") == "theory213-coordinate" for row in atlas_new["nodes"]) == 20,
        "seven_cross_chart_higher_cells": len(atlas_new["higher_cells"]) == 7,
        "atlas_referential_integrity": True,
        "successor_alternatives_retained": ranking["alternative_paths_retained"] == 11,
        "rank_five_profiles_retained": reconstruction["checks"]["rank_five_profiles_exact"],
        "theta_tetrahedron_retained": reconstruction["checks"]["theta_tetrahedron_S4_exact"],
        "spectral_zero_mode_guard_retained": reconstruction["checks"]["spectral_zero_mode_guard"],
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory213-publication-panel-v1", "theory": 213,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory213-parent-pins.json": json_bytes(pins),
        ROOT / "theory213-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory213-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory213-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory213-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory213-closure-panel.json": json_bytes(panel),
        ROOT / "theory-213.md": synthesis(panel, ranking).encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory213/grammar-manifest.json")) != \
                grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory213/atlas/manifest.json")) != \
                atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return panel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
                      "atlas_target": panel["atlas_target_digest"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
