#!/usr/bin/env python3
"""Transactional Theory204 publication and closure audit.

The publisher activates the Lean barrel, inventories declarations from the
elaborated environment, reruns every campaign constructor, and appends a
typed delta to the pinned Theory203 grammar and atlas.  Kernel proofs, exact
finite reconstructions, and successor proposals retain distinct authorities.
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
from theory204_campaign import MODULES, PHASES
from theory204_common import ROOT, canonical, file_digest, finalize_panel, seal, valid_digest
from theory204_native_k7 import build as build_native
from theory204_authority_roundtrip import build as build_authority
from theory204_laurent_clients import build as build_laurent
from theory204_finite_tl import build as build_finite_tl
from theory204_k7_two_lift import build as build_two_lift


DIRECTORY = ROOT / "atlas-deltas/theory204"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory203/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory203/atlas/manifest.json"
CAMPAIGN_CONTRACT = "theory204-campaign-contract.json"
LEAN_EXPORTER = "env-lean/Theory204Export.lean"
PANEL = ROOT / "theory204-publication-panel.json"

# Campaign-start pins.  The publisher never learns a live parent value and
# then compares it with itself.
PINNED = {
    "campaign_contract_sha256": "269a47779ae31e075ac3ce27dc998d6d06d8121e4e1ca7902df31051de935244",
    "campaign_contract_digest": "9363ee6b9ff39b75bb892c2fee8169726af778b858713157c932aacb1946b3b9",
    "grammar_manifest_sha256": "300e58457579c0c84490ce2846c83cbc80f48ea98f1a384a6a9bb70641041de6",
    "grammar_target_digest": "a409dcd41c8a0a46b71f5439fe8de982ee4bf91336e156305274e8f252bbdc91",
    "atlas_manifest_sha256": "e15340507dbf7df0d9f41973ed2cd29b41e2318a4d80697782270fd96dc52901",
    "atlas_target_digest": "9bf95c075d33397ef58c37f669f9975bf69a6de80c89b9ad812c8811b1de59f9",
}

COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = tuple(dict.fromkeys(path for phase in PHASES for path in MODULES[phase]))
MODULE_BY_FQ = {"EnvLean." + Path(path).stem: path for path in MODULE_PATHS}
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}

GUARDS = (
    "carrier retained",
    "coefficient ring retained",
    "integer degree and real/auxiliary rank distinguished",
    "orientation and occurrence addresses retained",
    "kernel, reconstructed-exact, source, and proposal authority distinguished",
    "native filler distinguished from free attachment and observer zero",
    "search proposes only",
    "zero automatic promotion",
)

SCHEMAS = (
    ("RegisterNativeFiniteClient", 2, "NativeFiniteClient", "apoly/theory204_native_k7.py"),
    ("RoundTripKernelClaim", 2, "ValidatedReflectedClaim", "apoly/theory204_authority_roundtrip.py"),
    ("InvalidateDependentClaim", 2, "InvalidationResidual", "apoly/theory204_authority_roundtrip.py"),
    ("BuildLaurentCyclicAction", 2, "LaurentCyclicAction", "apoly/theory204_laurent_clients.py"),
    ("TransportLaurentCover", 3, "LaurentIntertwiner", "apoly/theory204_laurent_clients.py"),
    ("EnumerateCatalanClient", 2, "FiniteTLClient", "apoly/theory204_finite_tl.py"),
    ("RegisterTLCommutingDiamond", 3, "NativeCommutingDiamond", "apoly/theory204_k7_two_lift.py"),
    ("TransferTwoFace", 3, "TransferredTwoCycle", "apoly/theory204_k7_two_lift.py"),
    ("SolveNativeTwoLift", 3, "IntegralNativeTwoLift", "apoly/theory204_k7_two_lift.py"),
    ("AdjudicateNativeFiller", 3, "NativeFillerVerdict", "apoly/theory204_k7_two_lift.py"),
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
        if row.get("record") == "theory204_export_start":
            starts += 1
        elif row.get("record") == "declaration":
            rows.append(row)
        elif row.get("record") == "theory204_export_end":
            ends.append(row)
    if starts != 1 or len(ends) != 1 or not rows:
        raise PublicationError("malformed Theory204 Lean export")
    rows.sort(key=lambda row: row["name"])
    if ends[0].get("declaration_count") != len(rows):
        raise PublicationError("Lean export count mismatch")
    if ends[0].get("module_count") != len(MODULE_BY_FQ):
        raise PublicationError("Lean export module count mismatch")
    names = [row["name"] for row in rows]
    if len(names) != len(set(names)):
        raise PublicationError("duplicate exported declaration")
    if any("⋯" in row["type"] for row in rows):
        raise PublicationError("truncated exported type")
    return rows, ends[0]


def lean_build_receipt(records: list[dict]) -> dict:
    root_path = ROOT / "env-lean/EnvLean.lean"
    barrel_path = ROOT / "env-lean/EnvLean/Theory204Kernel.lean"
    exporter_path = ROOT / LEAN_EXPORTER
    root_imports = anchored_imports(root_path.read_text())
    barrel_imports = anchored_imports(barrel_path.read_text())
    expected_imports = set(MODULE_BY_FQ) - {"EnvLean.Theory204Kernel"}
    if "EnvLean.Theory204Kernel" not in root_imports:
        raise PublicationError("default root misses Theory204 barrel")
    if set(barrel_imports) != expected_imports:
        raise PublicationError("Theory204 barrel import set mismatch")
    if any(source_audit(exporter_path.read_text()).values()):
        raise PublicationError("Theory204 exporter failed source audit")

    build = run_checked(["./lean-env.sh", "build", "EnvLean"])
    export = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory204Export.lean"])
    status = run_checked(["./lean-env.sh", "status"])
    declarations, summary = parse_export(export.stdout + "\n" + export.stderr)
    exported_modules = {row["module"] for row in declarations}
    if exported_modules != set(MODULE_BY_FQ):
        raise PublicationError(f"exported module mismatch: {sorted(exported_modules)}")
    unexpected = sorted({
        axiom for row in declarations for axiom in row.get("axioms", [])
        if axiom not in STANDARD_AXIOMS
    })
    if unexpected:
        raise PublicationError(f"unexpected Lean axioms: {unexpected}")
    lake_manifest = load("env-lean/lake-manifest.json")
    mathlib = next(row for row in lake_manifest["packages"] if row["name"] == "mathlib")
    return seal({
        "schema": "Theory204-Lean-environment-build-receipt-v1",
        "commands": [
            {"argv": ["./lean-env.sh", "build", "EnvLean"], "exit_code": build.returncode},
            {"argv": ["./lean-env.sh", "lake", "env", "lean", "Theory204Export.lean"],
             "exit_code": export.returncode},
        ],
        "toolchain_status": status.stdout.strip(),
        "mathlib_revision": mathlib["rev"],
        "root": {"path": "env-lean/EnvLean.lean", "sha256": file_digest(root_path),
                 "imports": root_imports},
        "barrel": {"path": "env-lean/EnvLean/Theory204Kernel.lean",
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
        item["declaration_id"] = "t204-decl-" + hashlib.sha256(
            row["name"].encode()
        ).hexdigest()[:20]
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
        "schema": "Theory204-formal-kernel-manifest-v1",
        "root_import": "env-lean/EnvLean.lean",
        "barrel": "env-lean/EnvLean/Theory204Kernel.lean",
        "build_receipt": "theory204-lean-build-receipt.json",
        "build_receipt_digest": build["digest"],
        "modules": modules,
        "module_count": len(modules),
        "declaration_count": sum(row["declaration_count"] for row in modules),
        "authority_rule": "declarations and axioms come from the elaborated Lean environment",
    })


def theorem_kind(kind: str) -> bool:
    return kind == "theorem"


def dependency_complex(manifest: dict) -> dict:
    nodes, edges, module_ids = [], [], {}
    for module in manifest["modules"]:
        module_id = "t204-module-" + module["short_module"].lower()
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
    node_ids = {row["id"] for row in nodes}
    if len(node_ids) != len(nodes) or any(
        edge["source"] not in node_ids or edge["target"] not in node_ids for edge in edges
    ):
        raise PublicationError("invalid formal dependency complex")
    return seal({
        "schema": "Theory204-formal-dependency-complex-v1",
        "nodes": nodes, "edges": edges,
        "node_count": len(nodes), "edge_count": len(edges),
        "resolution": "declaration ownership plus anchored module imports",
        "guard": "module imports are coarser than proof-term premise dependencies",
    })


def declaration_index(build: dict) -> dict[str, dict]:
    return {row["name"]: row for row in build["declarations"]}


def require_declaration(index: dict[str, dict], name: str, tokens=()) -> dict:
    if name not in index:
        raise PublicationError(f"missing Lean declaration: {name}")
    row = index[name]
    if any(token not in row["type"] for token in tokens):
        raise PublicationError(f"Lean declaration type mismatch: {name}")
    return row


def rerun_reconstruction(build: dict) -> dict:
    native_packet, native_source = build_native()
    authority_panel = build_authority(False)
    laurent_panel = build_laurent(False)
    finite_panel = build_finite_tl(False)
    lift_panel, lift_result = build_two_lift(False)
    stored_native = load("theory204-native-k7-tl6-data.json")
    stored_lift = load("theory204-k7-two-cell-lift.json")
    stored_artifacts = (
        "theory204-native-k7-tl6-data.json",
        "theory204-authority-roundtrip.json",
        "theory204-laurent-exact-clients.json",
        "theory204-finite-tl-data.json",
        "theory204-k7-two-cell-lift.json",
    )
    if not all(valid_digest(load(path)) for path in stored_artifacts):
        raise PublicationError("a primary Theory204 artifact has an invalid internal digest")
    checks = {
        "native_packet_byte_semantics_reconstructed": canonical(native_packet) == canonical(stored_native),
        "native_Lean_source_reconstructed": native_source == (
            ROOT / "env-lean/EnvLean/NativeK7TL6.lean").read_text(),
        "authority_roundtrip_rerun": authority_panel == load("theory204-authority-roundtrip-panel.json"),
        "laurent_clients_rerun": laurent_panel == load("theory204-laurent-client-panel.json"),
        "finite_TL_rerun": finite_panel == load("theory204-finite-tl-generation-panel.json"),
        "two_lift_panel_rerun": lift_panel == load("theory204-k7-two-cell-lift-panel.json"),
        "two_lift_result_rerun": canonical(lift_result) == canonical(stored_lift),
        "all_300_faces_native_lifted": lift_result["native_commuting_square_lifted_faces"] == 300,
        "native_diamond_span_is_full_cycle_rank": (
            lift_result["receiver"]["native_square_span_rank"] == 345
            and stored_native["cycle_ranks"]["TL6"] == 345),
        "deleted_and_unsigned_hostiles_fire": all(lift_result["hostiles"].values()),
    }
    if not all(checks.values()):
        raise PublicationError(f"reconstruction mismatch: {checks}")

    index = declaration_index(build)
    witnesses = [
        require_declaration(index, "EnvLean.NativeK7TL6.native_cardinalities",
                            ("132", "210", "330", "476")),
        require_declaration(index, "EnvLean.NativeK7TL6.native_cone_profile",
                            ("79", "120", "266")),
        require_declaration(index, "EnvLean.ReflectedClaimManifest.manifest_wire_roundTrip"),
        require_declaration(index, "EnvLean.LaurentCyclicAction.cyclicShift_pow_card"),
        require_declaration(index, "EnvLean.FiniteTLClients.tl6_card", ("5",)),
        require_declaration(index, "EnvLean.K7TwoCellLift.native_lift_implies_range_membership"),
        require_declaration(index, "EnvLean.K7TwoCellLift.cycle_without_native_filler"),
    ]
    return seal({
        "schema": "Theory204-independent-reconstruction-v1",
        "checks": checks,
        "kernel_witnesses": [{"name": row["name"], "type": row["type"],
                              "axioms": row["axioms"]} for row in witnesses],
        "artifact_digests": {path: load(path)["digest"] for path in stored_artifacts},
        "cross_authority_verdict": (
            "shared finite invariants agree; kernel proofs and exact reconstructions retain "
            "separate authority"
        ),
        "automatic_promotions": 0,
    })


def campaign_completeness() -> dict:
    panels, receipts, seen = [], [], set()
    for phase, _claim, first, last in phase_bounds():
        panel_path = ROOT / f"theory204-{phase}-panel.json"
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
            if receipt.get("work") != work or receipt.get("phase") != phase:
                raise PublicationError(f"receipt scope mismatch: {evidence}")
            if not all(receipt.get("phase_checks", {}).values()):
                raise PublicationError(f"failed receipt check: {evidence}")
            if receipt.get("panel_digest") != panel["digest"]:
                raise PublicationError(f"receipt/panel mismatch: {evidence}")
            document = receipt.get("document")
            if not document or not (ROOT / document).exists():
                raise PublicationError(f"missing claim document: {evidence}")
            work_text = (ROOT / f"work-{work}.md").read_text()
            if f"({document})" not in work_text or f"({evidence})" not in work_text:
                raise PublicationError(f"broken Work record: {work}")
            receipts.append({"work": work, "phase": phase, "path": evidence,
                             "file_sha256": file_digest(evidence), "document": document,
                             "document_sha256": file_digest(document),
                             "work_record_sha256": file_digest(f"work-{work}.md")})
    return seal({
        "schema": "Theory204-campaign-completeness-v1",
        "phase_panels": panels, "receipts": receipts,
        "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [19617, 19808], "claim_range": [1, 192],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })


def parent_pins() -> dict:
    contract = load(CAMPAIGN_CONTRACT)
    grammar = reconstruct_grammar(PARENT_GRAMMAR)
    atlas = fast_materialize(PARENT_ATLAS)
    actual = {
        "campaign_contract_sha256": file_digest(CAMPAIGN_CONTRACT),
        "campaign_contract_digest": contract.get("digest"),
        "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(grammar),
        "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
        "atlas_target_digest": digest_value(atlas),
    }
    if actual != PINNED:
        raise PublicationError(f"parent/campaign pin mismatch: {actual}")
    return seal({"schema": "Theory204-parent-pins-v1", "pins": actual,
                 "grammar_manifest": PARENT_GRAMMAR, "atlas_manifest": PARENT_ATLAS})


def successor_ranking() -> dict:
    candidates = (
        (1, "canonical-sparse-two-lift", "high", "construct a choice-independent sparse chain map on all K7 two-cells"),
        (2, "diamond-syzygies-and-three-cells", "highest", "compute the 435-dimensional relation space among 780 diamonds and compare K7 three-cells"),
        (3, "kernel-native-two-face-client", "high", "formalize finite face boundaries and selected integral lifts in Lean"),
        (4, "uniform-laurent-characteristic-resultant", "high", "prove X^N-1 and the arbitrary Laurent determinant/resultant theorem uniformly"),
        (5, "generic-affine-TL-planar-algebra", "high", "replace finite tables by generic annular TL and trace/cotrace laws"),
        (6, "proof-term-dependency-extraction", "medium", "refine module invalidation to theorem-premise invalidation"),
        (7, "finite-abelian-laurent-actions", "medium", "extend cyclic covers to multigenerator finite abelian deck actions"),
        (8, "integral-lift-lattice-geometry", "high", "explain integral solvability, coefficient -2, and total-unimodularity defects"),
    )
    return seal({
        "schema": "Theory204-ranked-successor-frontier-v1",
        "candidates": [{"rank": rank, "id": cid, "priority": priority,
                        "missing": missing, "authority": "manual synthesis",
                        "automatic_promotion": False}
                       for rank, cid, priority, missing in candidates],
        "primary_recommendation": "diamond-syzygies-and-three-cells",
        "reason": (
            "the 780 commuting diamonds span the complete 345-dimensional TL6 cycle space; "
            "their 435-dimensional syzygy space is the first unexplored higher-coherence layer"
        ),
        "alternative_paths_retained": len(candidates) - 1,
        "automatic_promotions": 0,
    })


def grammar_rows():
    rows = []
    for phase, _claim, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory204Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory204-receipt",
                "status": "receipt-address", "semantic_executable": False,
                "executor": None, "residual": "receipt is not itself a proof",
                "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory204Phase" + phase.title(), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory204-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last),
            "work": last,
        })
    for name, arity, output, executor in SCHEMAS:
        rows.append({
            "name": "T204" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory204-executable-schema",
            "status": "executable-adjudication", "semantic_executable": True,
            "executor": executor, "residual": "client-specific premises remain explicit",
            "evidence": expected(19807), "work": 19807,
        })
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
        "delta_path": "atlas-deltas/theory204/grammar.jsonl",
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
    nodes.append({"id": "t204-theory", "name": "Theory204 native clients and two-cell lift",
                  "rank": 120, "lineage": "theory204", "status": "mixed-exact-authority",
                  "carrier": "formal plus exact reconstructed complex",
                  "fiber": fibre(receiver="campaign-synthesis")})
    edges.append({"id": "t204-e-parent", "source": "t203-theory", "target": "t204-theory",
                  "kind": "native-client-and-higher-lift-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": False, "reflects": True,
                  "guards": list(GUARDS), "evidence": expected(19808)})
    for phase, _claim, first, last in phase_bounds():
        phase_id = "t204-phase-" + phase
        nodes.append({"id": phase_id, "name": phase, "rank": 10,
                      "lineage": "theory204-phase", "status": "panel-backed",
                      "carrier": f"theory204-{phase}-panel.json",
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t204-e-phase-" + phase, "source": phase_id,
                      "target": "t204-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
        for work in range(first, last + 1):
            work_id = f"t204-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory204-work", "status": "receipt-address",
                          "carrier": expected(work),
                          "fiber": fibre(receiver="claim-receipt", authority="receipt-scoped")})
            edges.append({"id": f"t204-e-work-{work}", "source": work_id,
                          "target": phase_id, "kind": "claim-in-phase",
                          "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True,
                          "guards": list(GUARDS), "evidence": expected(work)})

    for module in formal["modules"]:
        module_id = "t204-formal-" + module["short_module"].lower()
        nodes.append({"id": module_id, "name": module["module"], "rank": 2,
                      "lineage": "theory204-formal-module", "status": "kernel-checked",
                      "carrier": module["path"],
                      "features": [row["name"] for row in module["declarations"]],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=module["sha256"])})
        edges.append({"id": "t204-e-formal-" + module["short_module"].lower(),
                      "source": module_id, "target": "t204-theory",
                      "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory204-formal-kernel-manifest.json"})
        for declaration in module["declarations"]:
            if not theorem_kind(declaration["kind"]):
                continue
            node_id = "t204-theorem-" + declaration["declaration_id"].removeprefix("t204-decl-")
            nodes.append({"id": node_id, "name": declaration["name"], "rank": 1,
                          "lineage": "theory204-kernel-theorem", "status": "kernel-checked",
                          "carrier": module["path"], "features": [declaration["type"]],
                          "fiber": fibre(receiver="Lean-theorem", authority="kernel-checked",
                                         axioms=declaration["axioms"])})
            edges.append({"id": "t204-e-" + node_id, "source": node_id,
                          "target": module_id, "kind": "theorem-in-module",
                          "strength": "environment-exported", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                          "evidence": "theory204-lean-build-receipt.json"})

    clients = (
        ("native-graph", "Native K7/TL6 graph and cone", "kernel-checked", "theory204-native-k7-tl6-data.json"),
        ("authority-roundtrip", "Executable proof-authority round trip", "kernel-plus-executable", "theory204-authority-roundtrip.json"),
        ("laurent-cyclic", "Two-sided cyclic Laurent action", "kernel-plus-exact-clients", "theory204-laurent-exact-clients.json"),
        ("finite-tl", "Native finite Catalan/TL action", "kernel-checked", "theory204-finite-tl-data.json"),
        ("k7-faces", "Addressed K7 two-face family", "reconstructed-exact", "theory204-k7-two-cell-lift.json"),
        ("tl-diamonds", "Native TL commuting-diamond family", "reconstructed-exact", "theory204-k7-two-cell-lift.json"),
        ("integral-two-lift", "Integral K7-to-TL two-chain lift", "reconstructed-exact", "theory204-k7-two-cell-lift.json"),
    )
    for slug, name, status, evidence in clients:
        node_id = "t204-client-" + slug
        nodes.append({"id": node_id, "name": name, "rank": 3,
                      "lineage": "theory204-native-client", "status": status,
                      "carrier": evidence, "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t204-e-client-" + slug, "source": node_id,
                      "target": "t204-theory", "kind": "client-in-campaign",
                      "strength": status, "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": evidence})

    structural = (
        ("native-cone", ("t204-client-native-graph", "t204-formal-nativek7tl6"), "kernel-checked"),
        ("authority-loop", ("t204-client-authority-roundtrip", "t204-formal-reflectedclaimmanifest"), "executable-exact"),
        ("laurent-cover", ("t204-client-laurent-cyclic", "t204-formal-laurentcyclicaction"), "kernel-plus-finite-controls"),
        ("finite-annular", ("t204-client-finite-tl", "t204-formal-finitetlclients"), "kernel-checked"),
        ("k7-tl-integral-two-lift", ("t204-client-k7-faces", "t204-client-tl-diamonds", "t204-client-integral-two-lift", "t204-formal-k7twocelllift"), "reconstructed-exact-plus-generic-kernel"),
        ("native-filler-separation", ("t204-client-integral-two-lift", "t204-formal-k7twocelllift"), "authority-separated"),
    )
    for slug, incidence, status in structural:
        cells.append({"id": "t204-cell-" + slug, "name": slug, "rank": len(incidence),
                      "status": status, "incidence": list(incidence),
                      "fiber": fibre(receiver="higher-relation")})

    for node in dependency["nodes"]:
        if node["kind"] == "lean-declaration" and theorem_kind(node["declaration_kind"]):
            routes.append({"id": "T204-ROUTE-" + node["id"].upper(),
                           "role": "kernel-proof-address", "status": "kernel-checked",
                           "evidence": "theory204-formal-dependency-complex.json",
                           "route": [node["module"], node["label"]],
                           "authority": "Lean environment export",
                           "residual": "parameters and typeclass hypotheses remain explicit"})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T204-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": candidate["priority"],
                       "evidence": "theory204-successor-ranking.json",
                       "route": [candidate["id"]], "authority": "manual synthesis",
                       "residual": candidate["missing"]})
        residuals.append({"id": f"T204-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t204-theory", "observer": "missing higher client",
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
        "format_version": 2, "identifier": "Coh_poly/Theory204-native-two-lift-atlas/v1",
        "work": 19808, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory204/grammar-manifest.json",
        "global_counts": counts, "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "native finite graph/TL clients and a generic native-filler criterion combine with "
            "an exact integral lift of all 300 K7 two-faces through 780 native TL diamonds"
        ),
        "authority": (
            "Lean claims are environment-exported; finite two-cell data are reconstructed-exact; "
            "successors remain proposals"
        ),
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
        deltas[name] = {"path": f"atlas-deltas/theory204/atlas/{name}.jsonl",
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
    if any(row["semantic_executable"] and not (ROOT / row["executor"]).exists() for row in rows):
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
    with tempfile.TemporaryDirectory(prefix=".theory204-stage-", dir=ROOT) as temporary:
        stage = Path(temporary)
        relative = stage.relative_to(ROOT)
        (stage / "grammar.jsonl").write_bytes(grammar_raw)
        shadow_grammar = dict(grammar_manifest)
        shadow_grammar["delta_path"] = str(relative / "grammar.jsonl")
        (stage / "grammar-manifest.json").write_bytes(json_bytes(shadow_grammar))
        grammar_ok = digest_value(reconstruct_grammar(
            str((relative / "grammar-manifest.json")))) == grammar_manifest["target_digest"]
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
        descriptor, temporary = tempfile.mkstemp(prefix=".theory204-install-", dir=path.parent)
        try:
            with os.fdopen(descriptor, "wb") as handle:
                handle.write(data); handle.flush(); os.fsync(handle.fileno())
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
        "theory204-lean-build-receipt.json", "theory204-formal-kernel-manifest.json",
        "theory204-formal-dependency-complex.json", "theory204-independent-reconstruction.json",
        "theory204-successor-ranking.json", "theory204-campaign-completeness.json",
        "theory204-parent-pins.json",
    }
    validate_grammar(grammar_parent, grammar_rows_, grammar_manifest)
    validate_atlas(atlas_parent, atlas_new, atlas_target, proposed)
    grammar_ok, atlas_ok = staged_validation(grammar_raw, grammar_manifest,
                                             atlas_raw, atlas_manifest)
    checks = {
        "pinned_parent_and_contract": valid_digest(pins),
        "six_phases_and_192_receipts": completeness["phase_count"] == 6 and completeness["receipt_count"] == 192,
        "eight_formal_modules_static_clean": len(formal["modules"]) == 8 and all(not any(row["audit"].values()) for row in formal["modules"]),
        "default_root_and_barrel_complete": "EnvLean.Theory204Kernel" in lean["root"]["imports"] and set(lean["barrel"]["imports"]) == set(MODULE_BY_FQ) - {"EnvLean.Theory204Kernel"},
        "Lean_build_export_and_axioms_clean": lean["declaration_count"] == formal["declaration_count"] and not lean["unexpected_axioms"],
        "independent_reconstruction_and_hostiles": all(reconstruction["checks"].values()),
        "authority_never_merged": reconstruction["automatic_promotions"] == 0,
        "grammar_reconstructs_in_stage": grammar_ok,
        "atlas_reconstructs_in_stage": atlas_ok,
        "ten_executable_schemas_registered": sum(row["semantic_executable"] for row in grammar_rows_) == len(SCHEMAS),
        "atlas_referential_integrity": True,
        "ranked_successors_preserve_alternatives": ranking["alternative_paths_retained"] == 7,
        "historical_replays_zero": completeness["historical_work_replays"] == 0,
        "automatic_promotions_zero": ranking["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory204-publication-panel-v1", "theory": 204,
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
        raise PublicationError(f"Theory204 publication checks failed: {checks}")
    outputs = {
        ROOT / "theory204-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory204-formal-kernel-manifest.json": json_bytes(formal),
        ROOT / "theory204-formal-dependency-complex.json": json_bytes(dependency),
        ROOT / "theory204-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory204-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory204-campaign-completeness.json": json_bytes(completeness),
        ROOT / "theory204-parent-pins.json": json_bytes(pins),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    outputs[PANEL] = json_bytes(panel)
    if write:
        install(outputs, replace_draft)
        if digest_value(reconstruct_grammar("atlas-deltas/theory204/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory204/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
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
