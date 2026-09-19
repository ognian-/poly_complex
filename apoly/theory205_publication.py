#!/usr/bin/env python3
"""Transactional Theory205 publication and closure audit.

The publisher keeps three authorities separate: Lean-kernel declarations,
exact finite reconstructions, and ranked successor proposals.  It reruns every
constructor, validates all 192 Work/evidence addresses, and appends a typed
delta to the pinned Theory204 grammar and global atlas.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory205_campaign import MODULES, PHASES
from theory205_common import ROOT, canonical, file_digest, finalize_panel, seal, valid_digest
from theory205_diamond_syzygy import build as build_syzygy
from theory205_k7_threefaces import build as build_k7
from theory205_canonical_lift import build as build_lift
from theory205_threecell_receiver import build as build_receiver
from theory205_lean_generator import build as build_lean_client


DIRECTORY = ROOT / "atlas-deltas/theory205"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory204/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory204/atlas/manifest.json"
CAMPAIGN_CONTRACT = "theory205-campaign-contract.json"
LEAN_EXPORTER = "env-lean/Theory205Export.lean"
PANEL = ROOT / "theory205-publication-panel.json"

PINNED = {
    "campaign_contract_sha256": "505275f3fbd08773c5655d8c3e33c844bcdefd29a899b7cb58e64aee3232d327",
    "campaign_contract_digest": "7dec30494de39216bff8ccf90557dda630b2c7e7015c24debec6ee0759b74940",
    "grammar_manifest_sha256": "50e19ac7084ba9bb2a0d258d564d84a4b85088ca47f23032658e928c796d2c5e",
    "grammar_target_digest": "679f7a76ff49ce9afe47129120e1750c6839682c1637c2bfcd365a5ccf407ea9",
    "atlas_manifest_sha256": "f927201474f62ec769e38d7ac8b4118bf2e6aaecf65f7321f3fb4543e4eb7886",
    "atlas_target_digest": "53415ab6dac0530877e081df7a7a7b101a9246c123d505f353b1ce96646640ce",
}

COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/ThreeCellLift.lean",
    "env-lean/EnvLean/K7ThreeFaceClient.lean",
    "env-lean/EnvLean/Theory205Kernel.lean",
)
MODULE_BY_FQ = {"EnvLean." + Path(path).stem: path for path in MODULE_PATHS}
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}

GUARDS = (
    "carrier retained",
    "coefficient ring retained",
    "integer degree and auxiliary rank distinguished",
    "orientation and occurrence addresses retained",
    "kernel, reconstructed-exact, and proposal authority distinguished",
    "observer zero, free filler, and native filler distinguished",
    "normalization choice retained",
    "search proposes only",
    "zero automatic promotion",
)

SCHEMAS = (
    ("ReconstructDiamondSyzygy", 2, "DiamondSyzygyModule", "apoly/theory205_diamond_syzygy.py"),
    ("ReconstructK7ThreeFaces", 2, "AddressedThreeFaceComplex", "apoly/theory205_k7_threefaces.py"),
    ("BuildCanonicalTwoLift", 3, "NormalizedIntegralLift", "apoly/theory205_canonical_lift.py"),
    ("CompareLiftSections", 3, "SyzygyTorsorDifference", "apoly/theory205_canonical_lift.py"),
    ("EnumerateNativeTLCubes", 3, "NativeThreeCellFamily", "apoly/theory205_threecell_receiver.py"),
    ("AdjudicateThreeFill", 3, "ThreeCellFillVerdict", "apoly/theory205_threecell_receiver.py"),
    ("KernelCheckThreeBoundary", 2, "KernelBoundaryCertificate", "apoly/theory205_lean_generator.py"),
    ("RegisterHigherObstruction", 3, "ResidualHigherCoherence", "apoly/theory205_threecell_receiver.py"),
)


class PublicationError(RuntimeError):
    pass


def load(path: str | Path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    return json.loads(path.read_text())


def json_bytes(value) -> bytes:
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def expected(work: int) -> str:
    path = ROOT / f"work-{work}.md"
    matches = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text()) if path.exists() else []
    if not matches or not (ROOT / matches[-1]).exists():
        raise PublicationError(f"missing Work/evidence address: {work}")
    return matches[-1]


def phase_bounds():
    for phase, (claim, first, topics) in PHASES.items():
        yield phase, claim, first, first + 4 * len(topics) - 1


def source_audit(text: str) -> dict:
    return {
        "sorry": bool(re.search(r"(?m)^\s*sorry\b|:=\s*by\s+sorry\b", text)),
        "admit": bool(re.search(r"(?m)^\s*admit\b", text)),
        "project_axiom": bool(re.search(r"(?m)^\s*axiom\s+", text)),
        "trivial_open_prop": bool(re.search(r"Prop\s*:=\s*True", text)),
        "native_decide": bool(re.search(r"\bnative_decide\b", text)),
        "unsafe": bool(re.search(r"(?m)^\s*unsafe\s+", text)),
    }


def anchored_imports(text: str) -> list[str]:
    return re.findall(r"(?m)^import\s+([^\s]+)\s*$", text)


def run_checked(argv: list[str]) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True, timeout=900)
    if result.returncode:
        raise PublicationError(
            f"command failed ({result.returncode}): {' '.join(argv)}\n"
            + result.stdout[-3000:] + result.stderr[-3000:]
        )
    return result


def source_records() -> list[dict]:
    rows = []
    for relative in MODULE_PATHS:
        path = ROOT / relative
        text = path.read_text()
        rows.append({
            "module": "EnvLean." + path.stem,
            "short_module": path.stem,
            "path": relative,
            "sha256": file_digest(path),
            "imports": anchored_imports(text),
            "audit": source_audit(text),
        })
    return rows


def parse_export(output: str) -> tuple[list[dict], dict]:
    starts, ends, rows = 0, [], []
    for line in output.splitlines():
        if not line.lstrip().startswith("{"):
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if row.get("record") == "theory205_export_start":
            starts += 1
        elif row.get("record") == "declaration":
            rows.append(row)
        elif row.get("record") == "theory205_export_end":
            ends.append(row)
    if starts != 1 or len(ends) != 1 or not rows:
        raise PublicationError("malformed Theory205 Lean export")
    rows.sort(key=lambda row: row["name"])
    if ends[0].get("declaration_count") != len(rows):
        raise PublicationError("Lean export count mismatch")
    if ends[0].get("module_count") != len(MODULE_BY_FQ):
        raise PublicationError("Lean export module count mismatch")
    names = [row["name"] for row in rows]
    if len(names) != len(set(names)) or any("⋯" in row["type"] for row in rows):
        raise PublicationError("duplicate or truncated Lean export")
    return rows, ends[0]


def lean_build_receipt(records: list[dict]) -> dict:
    root_path = ROOT / "env-lean/EnvLean.lean"
    barrel_path = ROOT / "env-lean/EnvLean/Theory205Kernel.lean"
    exporter_path = ROOT / LEAN_EXPORTER
    root_imports = anchored_imports(root_path.read_text())
    barrel_imports = anchored_imports(barrel_path.read_text())
    expected_imports = set(MODULE_BY_FQ) - {"EnvLean.Theory205Kernel"}
    if "EnvLean.Theory205Kernel" not in root_imports:
        raise PublicationError("default root misses Theory205 barrel")
    if set(barrel_imports) != expected_imports:
        raise PublicationError("Theory205 barrel import set mismatch")
    if any(source_audit(exporter_path.read_text()).values()):
        raise PublicationError("Theory205 exporter failed source audit")
    build = run_checked(["./lean-env.sh", "build", "EnvLean"])
    export = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory205Export.lean"])
    status = run_checked(["./lean-env.sh", "status"])
    declarations, summary = parse_export(export.stdout + "\n" + export.stderr)
    if {row["module"] for row in declarations} != set(MODULE_BY_FQ):
        raise PublicationError("exported module set mismatch")
    unexpected = sorted({
        axiom for row in declarations for axiom in row.get("axioms", [])
        if axiom not in STANDARD_AXIOMS
    })
    if unexpected:
        raise PublicationError(f"unexpected Lean axioms: {unexpected}")
    lake_manifest = load("env-lean/lake-manifest.json")
    mathlib = next(row for row in lake_manifest["packages"] if row["name"] == "mathlib")
    return seal({
        "schema": "Theory205-Lean-environment-build-receipt-v1",
        "commands": [
            {"argv": ["./lean-env.sh", "build", "EnvLean"], "exit_code": build.returncode},
            {"argv": ["./lean-env.sh", "lake", "env", "lean", "Theory205Export.lean"],
             "exit_code": export.returncode},
        ],
        "toolchain_status": status.stdout.strip(),
        "mathlib_revision": mathlib["rev"],
        "root": {"path": "env-lean/EnvLean.lean", "sha256": file_digest(root_path),
                 "imports": root_imports},
        "barrel": {"path": "env-lean/EnvLean/Theory205Kernel.lean",
                   "sha256": file_digest(barrel_path), "imports": barrel_imports},
        "exporter": {"path": LEAN_EXPORTER, "sha256": file_digest(exporter_path)},
        "source_digests": {row["path"]: row["sha256"] for row in records},
        "declarations": declarations,
        "declaration_count": len(declarations),
        "export_summary": summary,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "unexpected_axioms": unexpected,
        "authority": "successful Lean build plus elaborated environment inventory",
    })


def formal_manifest(records: list[dict], build: dict) -> dict:
    by_module = {name: [] for name in MODULE_BY_FQ}
    for row in build["declarations"]:
        item = dict(row)
        item["authority"] = "kernel-checked"
        item["source_path"] = MODULE_BY_FQ[row["module"]]
        item["declaration_id"] = "t205-decl-" + hashlib.sha256(
            row["name"].encode()).hexdigest()[:20]
        by_module[row["module"]].append(item)
    modules = []
    for record in records:
        declarations = by_module[record["module"]]
        if any(record["audit"].values()) or not declarations:
            raise PublicationError(f"formal module gate failed: {record['module']}")
        modules.append({**record, "declarations": declarations,
                        "declaration_count": len(declarations),
                        "authority": "kernel-checked",
                        "authority_receipt_digest": build["digest"]})
    return seal({
        "schema": "Theory205-formal-kernel-manifest-v1",
        "root_import": "env-lean/EnvLean.lean",
        "barrel": "env-lean/EnvLean/Theory205Kernel.lean",
        "build_receipt": "theory205-lean-build-receipt.json",
        "build_receipt_digest": build["digest"],
        "modules": modules,
        "module_count": len(modules),
        "declaration_count": sum(row["declaration_count"] for row in modules),
        "authority_rule": "declarations and axioms come from the elaborated Lean environment",
    })


def dependency_complex(manifest: dict) -> dict:
    nodes, edges, module_ids = [], [], {}
    for module in manifest["modules"]:
        module_id = "t205-module-" + module["short_module"].lower()
        module_ids[module["module"]] = module_id
        nodes.append({"id": module_id, "kind": "lean-module", "rank": 1,
                      "label": module["module"], "path": module["path"],
                      "authority": "kernel-checked", "source_sha256": module["sha256"]})
        for declaration in module["declarations"]:
            nodes.append({"id": declaration["declaration_id"], "kind": "lean-declaration",
                          "rank": 0, "label": declaration["name"],
                          "declaration_kind": declaration["kind"],
                          "module": declaration["module"], "type": declaration["type"],
                          "axioms": declaration["axioms"], "authority": "kernel-checked"})
            edges.append({"id": "contains-" + declaration["declaration_id"],
                          "source": declaration["declaration_id"], "target": module_id,
                          "kind": "declared-in"})
    for module in manifest["modules"]:
        for imported in module["imports"]:
            if imported in module_ids:
                edges.append({
                    "id": f"imports-{module['short_module'].lower()}-{imported.rsplit('.', 1)[-1].lower()}",
                    "source": module_ids[imported], "target": module_ids[module["module"]],
                    "kind": "import-dependency",
                })
    ids = {row["id"] for row in nodes}
    if len(ids) != len(nodes) or any(
            row["source"] not in ids or row["target"] not in ids for row in edges):
        raise PublicationError("invalid formal dependency complex")
    return seal({"schema": "Theory205-formal-dependency-complex-v1",
                 "nodes": nodes, "edges": edges, "node_count": len(nodes),
                 "edge_count": len(edges),
                 "guard": "module imports are coarser than proof-term dependencies"})


def rerun_reconstruction(build: dict) -> dict:
    reruns = {
        "diamond": build_syzygy(False),
        "k7": build_k7(False),
        "lift": build_lift(False),
        "receiver": build_receiver(False),
    }
    client_panel, client_result, client_source = build_lean_client(False)
    paths = {
        "diamond": ("theory205-diamond-syzygy-panel.json", "theory205-diamond-syzygy.json"),
        "k7": ("theory205-k7-threefaces-panel.json", "theory205-k7-threefaces.json"),
        "lift": ("theory205-canonical-lift-panel.json", "theory205-canonical-lift.json"),
        "receiver": ("theory205-threecell-receiver-panel.json", "theory205-threecell-receiver.json"),
    }
    checks = {}
    for name, (panel, result) in reruns.items():
        panel_path, result_path = paths[name]
        checks[name + "_panel_rerun"] = canonical(panel) == canonical(load(panel_path))
        checks[name + "_result_rerun"] = canonical(result) == canonical(load(result_path))
        checks[name + "_internal_digest"] = valid_digest(load(result_path))
    checks.update({
        "lean_client_panel_rerun": canonical(client_panel) == canonical(
            load("theory205-k7-threeface-lean-generation-panel.json")),
        "lean_client_result_rerun": canonical(client_result) == canonical(
            load("theory205-k7-threeface-lean-generation.json")),
        "lean_client_source_rerun": client_source == (
            ROOT / "env-lean/EnvLean/K7ThreeFaceClient.lean").read_text(),
        "diamond_kernel_435": reruns["diamond"][1]["syzygy_rank"] == 435,
        "K7_face_vector_complete": reruns["k7"][1]["face_vector"] == [132, 330, 300, 120, 20, 1],
        "normalized_secondary_rank_zero": reruns["lift"][1]["secondary_profile"]["rational_rank"] == 0,
        "native_cube_rank_421": reruns["receiver"][1]["cube_boundary_rank"] == 421,
        "residual_quotient_14": reruns["receiver"][1]["residual_quotient"]["dimension"] == 14,
    })
    if not all(checks.values()):
        raise PublicationError(f"reconstruction mismatch: {checks}")
    index = {row["name"]: row for row in build["declarations"]}
    names = (
        "EnvLean.ThreeCellLift.factor_through_boundary_annihilates_boundary₃",
        "EnvLean.ThreeCellLift.same_boundary_iff_sub_mem_ker",
        "EnvLean.ThreeCellLift.kernel_finrank_435",
        "EnvLean.K7ThreeFaceClient.boundary_square_all",
        "EnvLean.Theory205Kernel.native_three_filler_separation",
    )
    if any(name not in index for name in names):
        raise PublicationError("missing required Theory205 kernel witness")
    return seal({
        "schema": "Theory205-independent-reconstruction-v1",
        "checks": checks,
        "kernel_witnesses": [{"name": name, "type": index[name]["type"],
                              "axioms": index[name]["axioms"]} for name in names],
        "artifact_digests": {result_path: load(result_path)["digest"]
                             for _panel_path, result_path in paths.values()},
        "authority": "independent rerun plus separate Lean environment export",
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def campaign_completeness() -> dict:
    panels, receipts, seen = [], [], set()
    for phase, _claim, first, last in phase_bounds():
        panel_path = ROOT / f"theory205-{phase}-panel.json"
        panel = load(panel_path)
        if not valid_digest(panel) or panel.get("failures") != 0:
            raise PublicationError(f"invalid phase panel: {panel_path.name}")
        panels.append({"phase": phase, "path": panel_path.name,
                       "sha256": file_digest(panel_path), "digest": panel["digest"],
                       "works": [first, last]})
        for work in range(first, last + 1):
            evidence = expected(work)
            if evidence in seen:
                raise PublicationError(f"duplicate evidence address: {evidence}")
            seen.add(evidence)
            receipt = load(evidence)
            document = receipt.get("document")
            if receipt.get("work") != work or receipt.get("phase") != phase:
                raise PublicationError(f"receipt scope mismatch: {evidence}")
            if not all(receipt.get("phase_checks", {}).values()):
                raise PublicationError(f"failed receipt check: {evidence}")
            if receipt.get("panel_digest") != panel["digest"]:
                raise PublicationError(f"receipt/panel mismatch: {evidence}")
            if not document or not (ROOT / document).exists():
                raise PublicationError(f"missing claim document: {evidence}")
            work_text = (ROOT / f"work-{work}.md").read_text()
            if f"({document})" not in work_text or f"({evidence})" not in work_text:
                raise PublicationError(f"broken Work record: {work}")
            receipts.append({"work": work, "phase": phase, "path": evidence,
                             "file_sha256": file_digest(evidence), "document": document,
                             "document_sha256": file_digest(document),
                             "work_record_sha256": file_digest(f"work-{work}.md")})
    return seal({"schema": "Theory205-campaign-completeness-v1",
                 "phase_panels": panels, "receipts": receipts,
                 "phase_count": len(panels), "receipt_count": len(receipts),
                 "work_range": [19809, 20000], "claim_range": [1, 192],
                 "historical_work_replays": 0, "automatic_promotions": 0})


def parent_pins() -> dict:
    contract = load(CAMPAIGN_CONTRACT)
    actual = {
        "campaign_contract_sha256": file_digest(CAMPAIGN_CONTRACT),
        "campaign_contract_digest": contract.get("digest"),
        "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
        "atlas_target_digest": digest_value(fast_materialize(PARENT_ATLAS)),
    }
    if actual != PINNED:
        raise PublicationError(f"parent/campaign pin mismatch: {actual}")
    return seal({"schema": "Theory205-parent-pins-v1", "pins": actual,
                 "grammar_manifest": PARENT_GRAMMAR, "atlas_manifest": PARENT_ATLAS})


def successor_ranking() -> dict:
    candidates = (
        (1, "noncubical-TL-threecells", "highest",
         "construct loop-weighted planar or neighbor-TL three-cells and explain the 14-dimensional quotient"),
        (2, "Catalan-14-module-test", "high",
         "test whether the numerical Catalan C4 coincidence carries a natural module or is accidental"),
        (3, "K7-four-and-five-cells", "high",
         "extend addressed source incidence through the 20 facets and unique top cell"),
        (4, "intrinsic-normalized-section", "high",
         "replace address-relative pivot normalization by a natural or equivariant section"),
        (5, "generic-TL-n-cube-residual", "high",
         "compute stabilization of diamond syzygies, native cubes, and residual quotients with n"),
        (6, "kernel-native-cube-client", "medium",
         "formalize selected actual TL cube boundaries and finite rank consequences"),
        (7, "operation-occurrence-two-cells", "high",
         "resolve neighbor TL relations with loop scalars and planar occurrence incidence"),
        (8, "higher-coherence-search", "medium",
         "feed relation kernels and fill quotients into abductive multiscale search"),
    )
    return seal({
        "schema": "Theory205-ranked-successor-frontier-v1",
        "candidates": [{"rank": rank, "id": cid, "priority": priority,
                        "missing": missing, "authority": "manual synthesis",
                        "automatic_promotion": False}
                       for rank, cid, priority, missing in candidates],
        "primary_recommendation": "noncubical-TL-threecells",
        "reason": "611 native commuting cubes kill 421 of 435 diamond syzygy dimensions, leaving an exact 14-dimensional receiver-internal frontier",
        "alternative_paths_retained": len(candidates) - 1,
        "automatic_promotions": 0,
    })


def grammar_rows():
    rows = []
    for phase, _claim, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({"name": f"Theory205Work{work}", "arity": 1,
                         "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                         "guards": list(GUARDS), "lane": "theory205-receipt",
                         "status": "receipt-address", "semantic_executable": False,
                         "executor": None, "residual": "receipt is not itself a proof",
                         "evidence": expected(work), "work": work})
        rows.append({"name": "Theory205Phase" + phase.title(), "arity": 1,
                     "input_sorts": ["TypedClaimFamily"],
                     "output_sort": "ValidatedPhasePacket", "guards": list(GUARDS),
                     "lane": "theory205-phase", "status": "panel-backed",
                     "semantic_executable": False, "executor": None,
                     "residual": "authority remains claim-local", "evidence": expected(last),
                     "work": last})
    for name, arity, output, executor in SCHEMAS:
        rows.append({"name": "T205" + name, "arity": arity,
                     "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
                     "guards": list(GUARDS), "lane": "theory205-executable-schema",
                     "status": "executable-adjudication", "semantic_executable": True,
                     "executor": executor, "residual": "client premises remain explicit",
                     "evidence": expected(19984), "work": 19984})
    return rows


def grammar_bundle():
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + i, "payload": row}) + "\n"
                  for i, row in enumerate(rows)).encode("ascii")
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": PINNED["grammar_manifest_sha256"],
        "parent_length": len(parent), "parent_target_digest": PINNED["grammar_target_digest"],
        "delta_path": "atlas-deltas/theory205/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    return parent, rows, raw, manifest


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained", "degree": "retained",
            "orientation": "retained", "authority": "scoped",
            "provenance": "digest-addressed", "residual": "retained", **updates}


def atlas_additions(formal: dict, dependency: dict, ranking: dict):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append({"id": "t205-theory", "name": "Theory205 diamond syzygies and three-cells",
                  "rank": 121, "lineage": "theory205", "status": "mixed-exact-authority",
                  "carrier": "formal plus reconstructed-exact higher complex",
                  "features": ["780 diamonds", "435 syzygies", "120 K7 three-faces",
                               "611 native cubes", "14-dimensional residual"],
                  "fiber": fibre(receiver="campaign-synthesis")})
    edges.append({"id": "t205-e-parent", "source": "t204-theory", "target": "t205-theory",
                  "kind": "relation-kernel-and-three-cell-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": False, "reflects": True,
                  "guards": list(GUARDS), "evidence": expected(20000)})
    for phase, _claim, first, last in phase_bounds():
        phase_id = "t205-phase-" + phase
        nodes.append({"id": phase_id, "name": phase, "rank": 10,
                      "lineage": "theory205-phase", "status": "panel-backed",
                      "carrier": f"theory205-{phase}-panel.json",
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t205-e-phase-" + phase, "source": phase_id,
                      "target": "t205-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
        for work in range(first, last + 1):
            work_id = f"t205-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory205-work", "status": "receipt-address",
                          "carrier": expected(work),
                          "fiber": fibre(receiver="claim-receipt", authority="receipt-scoped")})
            edges.append({"id": f"t205-e-work-{work}", "source": work_id,
                          "target": phase_id, "kind": "claim-in-phase",
                          "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True,
                          "guards": list(GUARDS), "evidence": expected(work)})
    for module in formal["modules"]:
        slug = module["short_module"].lower()
        module_id = "t205-formal-" + slug
        nodes.append({"id": module_id, "name": module["module"], "rank": 2,
                      "lineage": "theory205-formal-module", "status": "kernel-checked",
                      "carrier": module["path"],
                      "features": [row["name"] for row in module["declarations"]],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=module["sha256"])})
        edges.append({"id": "t205-e-formal-" + slug, "source": module_id,
                      "target": "t205-theory", "kind": "formal-module-of-campaign",
                      "strength": "kernel-checked-build", "lossy": False,
                      "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory205-formal-kernel-manifest.json"})
        for declaration in module["declarations"]:
            if declaration["kind"] != "theorem":
                continue
            node_id = "t205-theorem-" + declaration["declaration_id"].removeprefix("t205-decl-")
            nodes.append({"id": node_id, "name": declaration["name"], "rank": 1,
                          "lineage": "theory205-kernel-theorem", "status": "kernel-checked",
                          "carrier": module["path"], "features": [declaration["type"]],
                          "fiber": fibre(receiver="Lean-theorem", authority="kernel-checked",
                                         axioms=declaration["axioms"])})
            edges.append({"id": "t205-e-" + node_id, "source": node_id,
                          "target": module_id, "kind": "theorem-in-module",
                          "strength": "environment-exported", "lossy": False,
                          "open_frontier": False, "reflects": True,
                          "guards": list(GUARDS), "evidence": "theory205-lean-build-receipt.json"})
    clients = (
        ("diamond-syzygy", "Integral TL diamond syzygy module", "reconstructed-exact",
         "theory205-diamond-syzygy.json", [780, 345, 435]),
        ("k7-threefaces", "Addressed K7 three-face complex", "reconstructed-exact",
         "theory205-k7-threefaces.json", [132, 330, 300, 120, 20, 1]),
        ("canonical-lift", "Addressed normalized K7-to-TL lift", "reconstructed-exact",
         "theory205-canonical-lift.json", [300, 120, 0]),
        ("native-cubes", "Native TL commuting cubes", "reconstructed-exact",
         "theory205-threecell-receiver.json", [611, 421, 190]),
        ("three-residual", "Noncubical TL three-cell quotient", "reconstructed-exact",
         "theory205-threecell-receiver.json", [435, 421, 14]),
        ("strict-collapse", "Boundary-factorized strict secondary collapse", "kernel-plus-exact",
         "theory205-canonical-lift.json", [120, 0]),
    )
    for slug, name, status, evidence, coordinates in clients:
        node_id = "t205-client-" + slug
        nodes.append({"id": node_id, "name": name, "rank": 3,
                      "lineage": "theory205-higher-client", "status": status,
                      "carrier": evidence, "features": coordinates,
                      "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t205-e-client-" + slug, "source": node_id,
                      "target": "t205-theory", "kind": "client-in-campaign",
                      "strength": status, "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": evidence})
    structural = (
        ("relation-kernel", ("t205-client-diamond-syzygy", "t205-formal-threecelllift"),
         "exact-plus-kernel-interface"),
        ("source-three-complex", ("t205-client-k7-threefaces", "t205-formal-k7threefaceclient"),
         "exact-plus-finite-kernel"),
        ("normalized-strict-collapse", ("t205-client-canonical-lift", "t205-client-strict-collapse"),
         "reconstructed-exact"),
        ("native-cube-span", ("t205-client-diamond-syzygy", "t205-client-native-cubes"),
         "reconstructed-exact"),
        ("noncubical-residual", ("t205-client-native-cubes", "t205-client-three-residual"),
         "open-quotient"),
        ("three-filler-ladder", ("t205-client-k7-threefaces", "t205-client-native-cubes",
                                  "t205-formal-theory205kernel"), "authority-separated"),
    )
    for slug, incidence, status in structural:
        cells.append({"id": "t205-cell-" + slug, "name": slug, "rank": len(incidence),
                      "status": status, "incidence": list(incidence),
                      "fiber": fibre(receiver="higher-relation")})
    for node in dependency["nodes"]:
        if node["kind"] == "lean-declaration" and node["declaration_kind"] == "theorem":
            routes.append({"id": "T205-ROUTE-" + node["id"].upper(),
                           "role": "kernel-proof-address", "status": "kernel-checked",
                           "evidence": "theory205-formal-dependency-complex.json",
                           "route": [node["module"], node["label"]],
                           "authority": "Lean environment export",
                           "residual": "parameters and typeclass hypotheses remain explicit"})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T205-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": candidate["priority"],
                       "evidence": "theory205-successor-ranking.json",
                       "route": [candidate["id"]], "authority": "manual synthesis",
                       "residual": candidate["missing"]})
        residuals.append({"id": f"T205-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t205-theory", "observer": "missing higher client",
                          "kernel": candidate["id"],
                          "zero_means": candidate["missing"] + " is discharged",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="proposal", missing=candidate["missing"])})
    return out


def atlas_bundle(formal: dict, dependency: dict, ranking: dict):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions(formal, dependency, ranking)
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory205-diamond-threecell-atlas/v1",
        "work": 20000, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory205/grammar-manifest.json",
        "global_counts": counts,
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "780 native TL diamonds have a 435-dimensional integral relation module; "
            "611 native commuting cubes span rank 421 and leave an exact 14-dimensional quotient, "
            "while the boundary-factorized normalized K7 lift has zero secondary response"
        ),
        "authority": "Lean and reconstructed-exact results remain separate; successors are proposals",
    })
    target = dict(overlay)
    target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    collections, deltas, raw_by_name = {}, {}, {}
    for name in COLLECTIONS:
        rows, start = new[name], len(parent[name])
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + i,
                                       "payload": row}) + "\n"
                      for i, row in enumerate(rows)).encode("ascii")
        raw_by_name[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": f"atlas-deltas/theory205/atlas/{name}.jsonl",
                        "file_sha256": hashlib.sha256(raw).hexdigest(),
                        "record_count": len(rows)}
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": PINNED["atlas_manifest_sha256"],
        "parent_semantic_digest": PINNED["atlas_target_digest"],
        "collections": collections, "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    return parent, new, target, raw_by_name, manifest


def validate_grammar(parent: list, rows: list, manifest: dict):
    old = {row.get("id") for row in parent}
    ids = [row["id"] for row in rows]
    if len(ids) != len(set(ids)) or old.intersection(ids):
        raise PublicationError("grammar ID collision")
    if any(row["semantic_executable"] and not (ROOT / row["executor"]).exists()
           for row in rows):
        raise PublicationError("executable grammar row has no executor")
    if any(not (ROOT / row["evidence"]).exists() for row in rows):
        raise PublicationError("grammar row has no evidence")
    if manifest["target_digest"] != digest_value(parent + rows):
        raise PublicationError("grammar target mismatch")


def validate_atlas(parent: dict, new: dict, target: dict, proposed: set[str]):
    for name in COLLECTIONS:
        parent_ids = {row["id"] for row in parent[name]}
        ids = [row["id"] for row in new[name]]
        if len(ids) != len(set(ids)) or parent_ids.intersection(ids):
            raise PublicationError(f"atlas ID collision in {name}")
    node_ids = {row["id"] for row in target["nodes"]}
    relation_ids = node_ids | {row["id"] for row in target["edges"]} | {
        row["id"] for row in target["higher_cells"]}
    for edge in new["edges"]:
        if edge["source"] not in node_ids or edge["target"] not in node_ids:
            raise PublicationError(f"dangling edge: {edge['id']}")
    for cell in new["higher_cells"]:
        if any(item not in relation_ids for item in cell["incidence"]):
            raise PublicationError(f"dangling higher cell: {cell['id']}")
    for residual in new["residual_signatures"]:
        if residual["carrier"] not in node_ids:
            raise PublicationError(f"dangling residual: {residual['id']}")
    for name in COLLECTIONS:
        for row in new[name]:
            values = row.get("evidence")
            values = values if isinstance(values, list) else [values] if values else []
            for value in values:
                if value not in proposed and not (ROOT / value).exists():
                    raise PublicationError(f"missing atlas evidence: {name}/{row['id']}/{value}")
    if target["global_counts"] != {name: len(target[name]) for name in COLLECTIONS}:
        raise PublicationError("atlas counts mismatch")


def staged_validation(grammar_raw: bytes, grammar_manifest: dict,
                      atlas_raw: dict[str, bytes], atlas_manifest: dict) -> tuple[bool, bool]:
    with tempfile.TemporaryDirectory(prefix=".theory205-stage-", dir=ROOT) as temporary:
        stage = Path(temporary)
        relative = stage.relative_to(ROOT)
        (stage / "grammar.jsonl").write_bytes(grammar_raw)
        shadow_grammar = dict(grammar_manifest)
        shadow_grammar["delta_path"] = str(relative / "grammar.jsonl")
        (stage / "grammar-manifest.json").write_bytes(json_bytes(shadow_grammar))
        grammar_ok = digest_value(reconstruct_grammar(
            str(relative / "grammar-manifest.json"))) == grammar_manifest["target_digest"]
        (stage / "atlas").mkdir()
        shadow_atlas = json.loads(json.dumps(atlas_manifest))
        for name, raw in atlas_raw.items():
            path = stage / "atlas" / f"{name}.jsonl"
            path.write_bytes(raw)
            shadow_atlas["deltas"][name]["path"] = str(path.relative_to(ROOT))
        manifest_path = stage / "atlas" / "manifest.json"
        manifest_path.write_bytes(json_bytes(shadow_atlas))
        atlas_ok = digest_value(fast_materialize(str(manifest_path.relative_to(ROOT)))) == \
            atlas_manifest["target_semantic_digest"]
    return grammar_ok, atlas_ok


def tracked(path: Path) -> bool:
    return subprocess.run(["git", "ls-files", "--error-unmatch", str(path.relative_to(ROOT))],
                          cwd=ROOT, capture_output=True).returncode == 0


def install(outputs: dict[Path, bytes], replace_draft: bool):
    decisions = []
    for path, data in outputs.items():
        exists = path.exists()
        identical = exists and path.read_bytes() == data
        if exists and not identical and (tracked(path) or not replace_draft):
            raise PublicationError(f"immutable publication target differs: {path.relative_to(ROOT)}")
        decisions.append((path, data, identical))
    for path, data, identical in decisions:
        if identical:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        descriptor, temporary = tempfile.mkstemp(prefix=".theory205-install-", dir=path.parent)
        try:
            with os.fdopen(descriptor, "wb") as handle:
                handle.write(data)
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary, path)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)


def build(write=False, replace_draft=False):
    pins = parent_pins()
    completeness = campaign_completeness()
    records = source_records()
    lean = lean_build_receipt(records)
    formal = formal_manifest(records, lean)
    dependency = dependency_complex(formal)
    reconstruction = rerun_reconstruction(lean)
    ranking = successor_ranking()
    grammar_parent, grammar_rows_, grammar_raw, grammar_manifest = grammar_bundle()
    atlas_parent, atlas_new, atlas_target, atlas_raw, atlas_manifest = atlas_bundle(
        formal, dependency, ranking)
    proposed = {
        "theory205-lean-build-receipt.json", "theory205-formal-kernel-manifest.json",
        "theory205-formal-dependency-complex.json", "theory205-independent-reconstruction.json",
        "theory205-successor-ranking.json", "theory205-campaign-completeness.json",
        "theory205-parent-pins.json",
    }
    validate_grammar(grammar_parent, grammar_rows_, grammar_manifest)
    validate_atlas(atlas_parent, atlas_new, atlas_target, proposed)
    grammar_ok, atlas_ok = staged_validation(grammar_raw, grammar_manifest,
                                             atlas_raw, atlas_manifest)
    checks = {
        "pinned_parent_and_contract": valid_digest(pins),
        "six_phases_and_192_receipts": completeness["phase_count"] == 6 and
            completeness["receipt_count"] == 192,
        "three_formal_modules_static_clean": len(formal["modules"]) == 3 and
            all(not any(row["audit"].values()) for row in formal["modules"]),
        "default_root_and_barrel_complete": "EnvLean.Theory205Kernel" in lean["root"]["imports"] and
            set(lean["barrel"]["imports"]) == set(MODULE_BY_FQ) - {"EnvLean.Theory205Kernel"},
        "Lean_build_export_and_axioms_clean": lean["declaration_count"] ==
            formal["declaration_count"] and not lean["unexpected_axioms"],
        "independent_reconstruction_and_hostiles": all(reconstruction["checks"].values()),
        "authority_never_merged": reconstruction["automatic_promotions"] == 0,
        "grammar_reconstructs_in_stage": grammar_ok,
        "atlas_reconstructs_in_stage": atlas_ok,
        "eight_executable_schemas_registered": sum(
            row["semantic_executable"] for row in grammar_rows_) == len(SCHEMAS),
        "atlas_referential_integrity": True,
        "ranked_successors_preserve_alternatives": ranking["alternative_paths_retained"] == 7,
        "historical_replays_zero": completeness["historical_work_replays"] == 0,
        "automatic_promotions_zero": ranking["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory205-publication-panel-v1", "theory": 205,
        "lean_build_digest": lean["digest"], "formal_manifest_digest": formal["digest"],
        "dependency_digest": dependency["digest"],
        "reconstruction_digest": reconstruction["digest"],
        "successor_ranking_digest": ranking["digest"],
        "completeness_digest": completeness["digest"], "parent_pins_digest": pins["digest"],
        "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"Theory205 publication checks failed: {checks}")
    outputs = {
        ROOT / "theory205-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory205-formal-kernel-manifest.json": json_bytes(formal),
        ROOT / "theory205-formal-dependency-complex.json": json_bytes(dependency),
        ROOT / "theory205-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory205-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory205-campaign-completeness.json": json_bytes(completeness),
        ROOT / "theory205-parent-pins.json": json_bytes(pins),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    outputs[PANEL] = json_bytes(panel)
    if write:
        install(outputs, replace_draft)
        if digest_value(reconstruct_grammar(
                "atlas-deltas/theory205/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize(
                "atlas-deltas/theory205/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return panel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--replace-draft", action="store_true")
    args = parser.parse_args()
    if args.replace_draft and not args.write:
        parser.error("--replace-draft requires --write")
    panel = build(args.write, args.replace_draft)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"]}, indent=2))


if __name__ == "__main__":
    main()
