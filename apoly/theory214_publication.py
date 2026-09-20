#!/usr/bin/env python3
"""Publish Theory214 into the append-only grammar and global relation atlas."""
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
from theory214_campaign import PHASES
from theory214_common import ROOT, canonical, file_digest, finalize_panel, safe, seal, valid_digest
from theory214_product import build as build_product
from theory214_propagation import build as build_propagation
from theory214_ranksix import build as build_ranksix
from theory214_residue import build as build_residue
from theory214_spectral import build as build_spectral


PARENT_GRAMMAR = "atlas-deltas/theory213/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory213/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory214"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/RelativeRankSix.lean",
    "env-lean/EnvLean/ResidueJetFinite.lean",
    "env-lean/EnvLean/CircleMellin.lean",
    "env-lean/EnvLean/Theory214Kernel.lean",
)
PINNED = {
    "grammar_sha256": "85a13b15ee26ac9ab3b65efa0d5bab7861c997a05d212956ed8a69a46ef1e37a",
    "grammar_digest": "a4cb912bc4bf760f07ad9c02bc05cf01b38e82c8874b3344307b4d679856a22e",
    "atlas_sha256": "42fbd9935d7488c02190c876c0e417f347f71b0a8b02c20b131017dbce29dfb3",
    "atlas_digest": "4445267d527a9366578861613ebfe66d7c98610a50b810702fe2ce6f1b85e30c",
    "contract_sha256": "83578d994239216c800a35c5871e3dda5618faedc902d2099d923a100c0676e3",
    "contract_digest": "b5ce08eacd820ae866d4e9ddde060c0426fbe5264c1e23e7f3b0684bc7c57a03",
    "parent_panel_sha256": "975478417e966434c93408de28189b798be3c01ad488ad7446c4af5079613d6f",
    "parent_panel_digest": "30dea1f6370a8c92fe940387681c8caf2530912e82c3d1d98a50e39fce03e5de",
}
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "carrier retained", "coefficient retained", "orientation retained",
    "occurrence multiplicity retained", "convention retained", "Log branch retained",
    "contour chamber retained", "receiver retained", "authority retained",
    "first information loss retained", "search proposes only",
)
SCHEMAS = (
    ("ConstructGlobalRankFive", 2, "GlobalRankFiveRegistry", "apoly/theory214_ranksix.py"),
    ("EnumerateSixCubes", 2, "SixCubeFamily", "apoly/theory214_ranksix.py"),
    ("EnumerateThetaCubes", 2, "ThetaCubeFamily", "apoly/theory214_ranksix.py"),
    ("ComputeRelativeD6", 2, "RelativeRankSixFamily", "apoly/theory214_ranksix.py"),
    ("ComputeH5Representatives", 2, "IntegralH5Representatives", "apoly/theory214_ranksix.py"),
    ("BuildThetaProduct", 2, "ThetaProductProfile", "apoly/theory214_product.py"),
    ("AuditTetraTotalizer", 3, "TetrahedralTotalizerState", "apoly/theory214_product.py"),
    ("ComputeGammaPowerResidue", 2, "FiniteResidueJet", "apoly/theory214_residue.py"),
    ("ConvolveResidueJets", 2, "ResidueJetConvolution", "apoly/theory214_residue.py"),
    ("StratifyPoleWalls", 2, "PoleWallArrangement", "apoly/theory214_residue.py"),
    ("TransferGammaPowerContour", 3, "NumericalContourCertificate", "apoly/theory214_residue.py"),
    ("BuildCircleSpectralMeasure", 2, "NonAtomicSpectralMeasure", "apoly/theory214_spectral.py"),
    ("ComputeCircleMellin", 2, "GammaRatioPacket", "apoly/theory214_spectral.py"),
    ("ComputeCircleHeat", 2, "BesselHeatPacket", "apoly/theory214_spectral.py"),
    ("BuildMittagEvolution", 2, "FractionalEvolutionPacket", "apoly/theory214_spectral.py"),
    ("MeasureSemigroupDefect", 2, "SemigroupDefect", "apoly/theory214_spectral.py"),
    ("SaturateTheory214Adapters", 2, "GuardedAdapterClosure", "apoly/theory214_propagation.py"),
    ("QueryTypedCoordinates", 2, "GuardedCoordinateCandidate", "apoly/theory214_propagation.py"),
    ("RankTheory214Successor", 2, "RankedFrontier", "apoly/theory214_publication.py"),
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
        if row.get("record") == "theory214_export_start":
            start += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory214_export_end":
            end = row
    if start != 1 or end is None or end["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory214 Lean export")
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
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory214Export.lean"])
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
        "schema": "Theory214-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh build EnvLean",
                     "./lean-env.sh lake env lean Theory214Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build and elaborated environment export",
    })


def completeness():
    panels, receipts = [], []
    for phase, _claim, first, last in phase_bounds():
        path = f"theory214-{phase}-panel.json"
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
        "schema": "Theory214-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [21569, 21792], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    actual = {
        "grammar_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_sha256": file_digest(PARENT_ATLAS),
        "atlas_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "contract_sha256": file_digest("theory214-campaign-contract.json"),
        "contract_digest": load("theory214-campaign-contract.json")["digest"],
        "parent_panel_sha256": file_digest("theory213-closure-panel.json"),
        "parent_panel_digest": load("theory213-closure-panel.json")["digest"],
    }
    if actual != PINNED:
        raise PublicationError(f"parent pin mismatch: {actual}")
    return seal({"schema": "Theory214-parent-pins-v1", "pins": actual})


def independent_reconstruction(lean):
    reruns = {
        "ranksix": build_ranksix(False), "product": build_product(False),
        "residue": build_residue(False), "spectral": build_spectral(False),
        "propagation": build_propagation(False),
    }
    paths = {
        "ranksix": ("theory214-rank-six-computation-panel.json", "theory214-rank-six.json"),
        "product": ("theory214-product-computation-panel.json", "theory214-product.json"),
        "residue": ("theory214-residue-computation-panel.json", "theory214-residue.json"),
        "spectral": ("theory214-spectral-computation-panel.json", "theory214-spectral.json"),
        "propagation": ("theory214-propagation-computation-panel.json", "theory214-propagation.json"),
    }
    checks = {}
    for name, result in reruns.items():
        panel_path, result_path = paths[name]
        checks[name + "_panel"] = canonical(result[0]) == canonical(load(panel_path))
        checks[name + "_result"] = canonical(result[1]) == canonical(load(result_path))
        checks[name + "_digest"] = valid_digest(load(result_path))
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.RelativeRankSix.project_cycle",
        "EnvLean.RelativeRankSix.tl7_H5_vanishes",
        "EnvLean.RelativeRankSix.tl7_H6_vanishes",
        "EnvLean.RelativeRankSix.tl7_strict_misses_twenty_four",
        "EnvLean.RelativeRankSix.thetaProduct_facet_split",
        "EnvLean.ResidueJetFinite.requiredDegree_succ",
        "EnvLean.ResidueJetFinite.convolutionCoefficient_zero",
        "EnvLean.CircleMellin.circle_half_rejected",
        "EnvLean.Theory214Kernel.d6_kind_partition",
        "EnvLean.Theory214Kernel.search_does_not_promote",
    }
    checks["kernel_witnesses_present"] = required <= names
    rank = reruns["ranksix"][1]
    checks["rank_six_profiles_exact"] = [row["betti_H5_H6"] for row in rank["clients"]] == [[0, 0]] * 3
    checks["TL7_native_d6_exact"] = [(row["d6_cells"], row["d6_rank"]) for row in rank["clients"]] == [
        (0, 0), (0, 0), (36, 36)]
    checks["tetrahedral_totalizer_not_promoted"] = (
        reruns["product"][1]["tetrahedral_totalizer"]["native_state"] == "constructor-not-yet-registered")
    checks["residue_pilots_within_tolerance"] = max(
        row["absolute_error"] for row in reruns["residue"][1]["gamma_power_pilots"]) < 1e-9
    checks["circle_Mellin_within_tolerance"] = max(
        row["absolute_error"] for row in reruns["spectral"][1]["circle_Mellin"]["pilots"]) < 1e-10
    checks["adapter_fixed_point_exact"] = (
        reruns["propagation"][1]["fixed_point"]["fixed_point"] and
        len(reruns["propagation"][1]["fixed_point"]["steps"]) == 12)
    checks["search_keeps_manual_authority"] = all(
        result[1]["automatic_promotions"] == 0 for result in reruns.values())
    if not all(checks.values()):
        raise PublicationError(f"independent reconstruction mismatch: {checks}")
    return seal({
        "schema": "Theory214-independent-reconstruction-v1", "checks": checks,
        "artifact_digests": {path: load(path)["digest"] for _panel, path in paths.values()},
        "historical_work_replays": 0, "automatic_promotions": 0,
        "authority": "fresh exact/numerical constructors plus a separate Lean environment export",
    })


def successor_ranking():
    rows = (
        (1, "primitive-H4-constructor-search", "Use context actions and non-product constructors to attack the residual TL6/TL7 H4 ranks eight and twelve."),
        (2, "theta-tetrahedron-native-totalizer", "Find a native constructor or obstruction for the eight-facet shell."),
        (3, "all-rank-relative-exactness", "Promote global-then-relative products from schemas and finite clients to a parameterized theorem."),
        (4, "arbitrary-slope-FoxH-chambers", "Extend exact pole walls and convergence to non-unit rational slopes."),
        (5, "certified-contour-tails", "Replace truncated-contour pilots by interval and tail-error certificates."),
        (6, "operator-Mellin-functional-calculus", "Lift the non-atomic circle client to guarded operator-valued inversion."),
        (7, "general-Mittag-RDIC-evolution", "Test beta-dependent positivity, resolvent laws, and long-time exponents."),
        (8, "pole-wall-sheaf-monodromy", "Globalize branch and contour chambers as a constructible sheaf."),
        (9, "path-integral-Mellin-pilot", "Build one externally checked Mellin--Barnes path-kernel receiver."),
        (10, "rank-seven-stability", "Enumerate the next native product rank and test horizontal stability."),
        (11, "adapter-abduction-recursion", "Let typed adapters generate and rank new cross-lineage construction hypotheses."),
        (12, "spectral-edge-family", "Classify Mellin walls from general non-atomic edge exponents."),
    )
    return seal({
        "schema": "Theory214-successor-ranking-v1",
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
                "name": f"Theory214Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory214-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory214Phase" + phase.title(), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory214-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, executor in SCHEMAS:
        rows.append({
            "name": "T214" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory214-executable-schema",
            "status": "executable-adjudication", "semantic_executable": True,
            "executor": executor, "residual": "manual theorem promotion required",
            "evidence": expected(21788), "work": 21788,
        })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": PINNED["grammar_sha256"], "parent_length": len(parent),
        "parent_target_digest": PINNED["grammar_digest"],
        "delta_path": "atlas-deltas/theory214/grammar.jsonl",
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
        "id": "t214-theory", "name": "Theory214 rank-six and non-atomic Mellin synthesis",
        "rank": 130, "lineage": "theory214", "status": "finite-exact-kernel-numerical-scoped",
        "carrier": "typed higher relation complex",
        "features": ["relative rank-six", "theta-cube products", "tetrahedral totalizer",
                     "finite residue jets", "pole walls", "non-atomic circle Mellin",
                     "fractional evolution", "guarded adapter closure"],
        "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({"id": "t214-e-parent", "source": "t213-theory", "target": "t214-theory",
                  "kind": "rank-six-nonatomic-Mellin-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": expected(21792)})
    for phase, _claim, first, last in phase_bounds():
        phase_id = "t214-phase-" + phase
        nodes.append({"id": phase_id, "name": f"Theory214 {phase}", "rank": 10,
                      "lineage": "theory214-phase", "status": "panel-backed",
                      "carrier": f"theory214-{phase}-panel.json",
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t214-e-phase-" + phase, "source": phase_id,
                      "target": "t214-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
        for work in range(first, last + 1):
            work_id = f"t214-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory214-work", "status": "receipt-address",
                          "carrier": expected(work),
                          "fiber": fibre(receiver="claim-receipt", authority="receipt-scoped")})
            edges.append({"id": f"t214-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                          "evidence": expected(work)})
    clients = (
        ("ranksix", "Relative native rank-six completion", "theory214-rank-six.json", "finite-integral-exact"),
        ("product", "Theta products and tetrahedral totalizer", "theory214-product.json", "exact-formal-native-open"),
        ("residue", "Finite residue jets and pole walls", "theory214-residue.json", "exact-numerical-source-scoped"),
        ("spectral", "Non-atomic circle Mellin and fractional evolution", "theory214-spectral.json", "exact-numerical-operator-open"),
        ("propagation", "Theory214 guarded adapter closure", "theory214-propagation.json", "executable-proposal-gated"),
    )
    for slug, name, evidence, status in clients:
        node = "t214-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 5, "lineage": "theory214-client",
                      "status": status, "carrier": evidence,
                      "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t214-e-client-" + slug, "source": node, "target": "t214-theory",
                      "kind": "client-in-campaign", "strength": status, "lossy": False,
                      "open_frontier": True, "reflects": True, "guards": list(GUARDS),
                      "evidence": evidence})
    for record in load("theory214-propagation.json")["typed_coordinates"]:
        node = "t214-coordinate-" + safe(record["type"])
        nodes.append({
            "id": node, "name": record["type"], "rank": 1,
            "lineage": "theory214-coordinate", "status": record["authority"],
            "carrier": record["carrier"], "features": [record["grading"]],
            "fiber": {"receiver": "typed-coordinate", "coordinate_type": record["type"],
                      "values": record["values"], "guards": record["guards"],
                      "registry_version": "Theory214-v1",
                      "authority": record["authority"]},
        })
        edges.append({"id": "t214-e-" + safe(record["type"]), "source": node,
                      "target": "t214-client-propagation", "kind": "coordinate-in-registry",
                      "strength": "typed-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": "theory214-propagation.json"})
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower()
        node = "t214-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
                      "lineage": "theory214-formal", "status": "kernel-checked",
                      "carrier": relative, "features": [f"{count} exported declarations"],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=file_digest(relative))})
        edges.append({"id": "t214-e-formal-" + slug, "source": node, "target": "t214-theory",
                      "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory214-lean-build-receipt.json"})
    cells.extend((
        {"id": "t214-cell-relative-d6", "name": "global-certified relative six-cell family", "rank": 11,
         "status": "finite-integral-exact", "incidence": ["t214-client-ranksix", "t213-client-rankfive"],
         "fiber": fibre(receiver="relative-rank-six")},
        {"id": "t214-cell-theta-product", "name": "theta times cube recursive family", "rank": 10,
         "status": "exact-schema-finite-realizations", "incidence": ["t214-client-ranksix", "t214-client-product"],
         "fiber": fibre(receiver="theta-product")},
        {"id": "t214-cell-tetra-totalizer", "name": "tetrahedral theta totalizer candidate", "rank": 10,
         "status": "formal-filler-native-open", "incidence": ["t214-client-product"],
         "fiber": fibre(receiver="mixed-shell", authority="formal-only")},
        {"id": "t214-cell-residue-jet", "name": "arbitrary finite multiplicity residue jet", "rank": 12,
         "status": "orders-one-through-six-verified", "incidence": ["t214-client-residue"],
         "fiber": fibre(receiver="finite-residue-jet")},
        {"id": "t214-cell-pole-wall", "name": "exact finite pole-wall arrangement", "rank": 11,
         "status": "finite-window-exact", "incidence": ["t214-client-residue"],
         "fiber": fibre(receiver="tropical-pole-wall")},
        {"id": "t214-cell-circle-mellin", "name": "non-atomic circle Mellin gamma ratio", "rank": 12,
         "status": "exact-client-numerically-reconstructed", "incidence": ["t214-client-spectral", "t214-cell-residue-jet"],
         "fiber": fibre(receiver="trace-spectral-Mellin")},
        {"id": "t214-cell-unified", "name": "rank-six and non-atomic Mellin cross-chart", "rank": 14,
         "status": "guarded-cross-chart", "incidence": ["t214-cell-relative-d6", "t214-cell-pole-wall",
                                                            "t214-cell-circle-mellin", "t214-client-propagation"],
         "fiber": fibre(receiver="Theory214-synthesis")},
    ))
    for name, _arity, output, executor in SCHEMAS:
        routes.append({"id": "T214-SCHEMA-" + safe(name).upper(),
                       "role": "executable-search-schema", "status": "proposal-gated",
                       "evidence": executor, "route": [name, output],
                       "authority": "executable scoped client", "residual": "manual promotion required"})
    for adapter in load("theory214-propagation.json")["adapters"]:
        routes.append({"id": "T214-ADAPTER-" + safe(adapter["name"]).upper(),
                       "role": "cross-lineage-adapter", "status": adapter["authority"],
                       "evidence": "theory214-propagation.json",
                       "route": adapter["inputs"] + [adapter["output"]],
                       "authority": adapter["authority"], "residual": "manual promotion required"})
    for candidate in load("theory214-propagation.json")["discovery_candidates"]:
        routes.append({"id": "T214-DISCOVERY-" + safe(candidate["id"]).upper(),
                       "role": "adjudicated-discovery-candidate", "status": candidate["status"],
                       "evidence": "theory214-propagation.json", "route": candidate["inputs"],
                       "authority": candidate["status"], "residual": candidate["consequence"]})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T214-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": "open",
                       "evidence": "theory214-successor-ranking.json", "route": [candidate["id"]],
                       "authority": "manual synthesis", "residual": candidate["missing"]})
        residuals.append({"id": f"T214-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t214-theory", "observer": "remaining rank/analytic horn",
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
        "identifier": "Coh_poly/Theory214-rank-six-nonatomic-Mellin-atlas/v1",
        "work": 21792, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory214/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "Global-before-relative incidence constructs thirty-six native TL7 rank-six cells whose "
            "integral boundary map kills H5 rank thirty-six without creating H6; strict projection misses "
            "twenty-four cells. Theta-cube products obey a 2k+3 facet law while the tetrahedral shell remains "
            "a distinct formal, non-native totalizer. Gamma-power residues through order six obey the finite "
            "jet convolution law, exact pole walls retain multiplicity, and the non-atomic circle spectral "
            "measure has guarded Mellin moment 4^-s Gamma(1/2-s)/(sqrt(pi)Gamma(1-s)) for s<1/2."),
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
        deltas[name] = {"path": f"atlas-deltas/theory214/atlas/{name}.jsonl",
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
    return f"""# Theory 214 -- rank-six exactness and non-atomic Mellin semantics

Theory 214 closes Works 21569--21792 under the governing rule **freeze evidence, not ontology**.

## Strongest discoveries

1. The Theory213 TL7 H5 rank 36 is exactly the image of 36 native relative six-cells: 32 six-cubes and four theta-by-cube cells.  Their integral boundary rank is 36, so H5 and H6 both vanish.  Only 12 survive a strict post-quotient construction.
2. The product family obeys the all-k facet law Theta times I^k has 2k+3 facets.  The eight-facet theta--tetrahedron is provably not in that family; it now has a formal totalizer packet but still no native constructor.
3. Gamma(s)^r z^-s residues for orders one through six obey one finite law: retain the regular jet through degree r-1.  Independent contour pilots agree below 8e-12, and jet multiplication is coefficient convolution.
4. Exact finite collision walls retain pole occurrence multiplicities and are executable by reflective search without pretending that a finite window is global analytic continuation.
5. The infinite-circle Laplacian supplies the first non-atomic spectral Mellin client.  Its moment is 4^-s Gamma(1/2-s)/(sqrt(pi) Gamma(1-s)) for real s<1/2: zero has no atom, but the spectral edge still creates a sharp convergence wall.
6. The beta-one-half Mittag--Leffler client is positive at the tested times and has a visible nonzero semigroup defect, preserving the distinction between fractional and exponential evolution.

## Authority boundary

Finite incidence, rank computations, product counts, rational pole walls, and formal jet laws are exact.  Listed contour, quadrature, series, positivity, and asymptotic values are numerical with explicit tolerances.  General Fox H convergence, unrestricted contour closure, operator functional calculus, and all-rank exactness remain open or source-scoped.  No search result or formal filler is automatically promoted.

## Next frontier

The leading target is `{ranking['primary_recommendation']}`; all {ranking['alternative_paths_retained']} alternatives remain addressable in `theory214-successor-ranking.json`.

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
        "four_formal_modules_exported": lean["summary"]["module_count"] == 4,
        "Lean_build_and_axioms_clean": lean["declaration_count"] >= 100 and not lean["unexpected_axioms"],
        "independent_reconstruction_exact": all(reconstruction["checks"].values()),
        "nineteen_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == 19,
        "eight_typed_coordinates_first_class": sum(
            row.get("lineage") == "theory214-coordinate" for row in atlas_new["nodes"]) == 8,
        "seven_cross_chart_higher_cells": len(atlas_new["higher_cells"]) == 7,
        "atlas_referential_integrity": True,
        "successor_alternatives_retained": ranking["alternative_paths_retained"] == 11,
        "rank_six_profiles_retained": reconstruction["checks"]["rank_six_profiles_exact"],
        "tetrahedral_totalizer_guard_retained": reconstruction["checks"]["tetrahedral_totalizer_not_promoted"],
        "circle_Mellin_guard_retained": reconstruction["checks"]["circle_Mellin_within_tolerance"],
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory214-publication-panel-v1", "theory": 214,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory214-parent-pins.json": json_bytes(pins),
        ROOT / "theory214-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory214-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory214-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory214-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory214-closure-panel.json": json_bytes(panel),
        ROOT / "theory-214.md": synthesis(panel, ranking).encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory214/grammar-manifest.json")) != \
                grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory214/atlas/manifest.json")) != \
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
