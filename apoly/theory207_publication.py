#!/usr/bin/env python3
"""Publish Theory207 into the append-only grammar and global relation atlas."""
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
from theory207_campaign import PHASES
from theory207_coherence import build as build_coherence
from theory207_common import ROOT, canonical, file_digest, finalize_panel, safe, seal, valid_digest
from theory207_parabolic import build as build_parabolic
from theory207_stabilization import build as build_stabilization
from theory207_transport import build as build_transport


PARENT_GRAMMAR = "atlas-deltas/theory206/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory206/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory207"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/ParabolicResidue.lean",
    "env-lean/EnvLean/ReceiverRelativeHomology.lean",
    "env-lean/EnvLean/CoherenceAuthority.lean",
    "env-lean/EnvLean/Theory207Kernel.lean",
)
PINNED = {
    "grammar_sha256": "fe0f735480f768c8e0bc3cf0b21e68f2e773e5f9cecbe025c11381bac46e5c82",
    "grammar_digest": "c8848af71b02950d770dea071edfc6cebe53e10e058c8143c1bf9ee65e5935b0",
    "atlas_sha256": "cecf91da56b59536f39110c20c3929707c812712c02beb96f272f9b3fd2c0995",
    "atlas_digest": "f16c4e8be1361ee8a5e2babf6c7474275942c5b80d3e0188c4b8ccbf722d2cbd",
    "contract_sha256": "9323ed10bddde957d52b63254bd9f10fe7c97f648010815e550eb94aaf5ab9bd",
    "contract_digest": "fc50d0e997b08cabe7fc1deee4d2a3ae36afdde503dcb0feba0247780325369f",
}
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "carrier retained", "coefficient retained", "address registry retained",
    "orientation and direction retained", "normalization retained",
    "receiver version retained", "authority retained", "search proposes only",
)
SCHEMAS = (
    ("EnumerateParabolicResidues", 2, "AddressedResidueFamily", "apoly/theory207_parabolic.py"),
    ("FactorOutsideCatalan", 3, "CatalanTensorDecomposition", "apoly/theory207_parabolic.py"),
    ("BuildTLHigherReceiver", 2, "ReceiverBoundarySystem", "apoly/theory207_stabilization.py"),
    ("TransportResidueClass", 3, "SignedTransportCertificate", "apoly/theory207_stabilization.py"),
    ("TestResidualOne", 2, "ReceiverRelativeRankVerdict", "apoly/theory207_stabilization.py"),
    ("SaturateCriticalContexts", 3, "ScopedCriticalSpan", "apoly/theory207_coherence.py"),
    ("EvaluateDualObstruction", 2, "ExactNonmembershipCertificate", "apoly/theory207_coherence.py"),
    ("CompareReceiverFiltration", 3, "ReceiverExactRankProfile", "apoly/theory207_transport.py"),
    ("Work2Effectivity", 2, "FourWayFillerAuthority", "apoly/theory207_transport.py"),
    ("LiftK7Higher", 2, "TypedK7AttachmentTower", "apoly/theory207_transport.py"),
    ("QueryTypedCoordinates", 2, "GuardedCoordinateCandidate", "apoly/theory207_transport.py"),
    ("AdjudicateActionCoherence", 3, "NativeOrFreeCoherenceVerdict", "apoly/theory207_coherence.py"),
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
    result = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True, timeout=1200)
    if result.returncode:
        raise PublicationError(
            f"command failed: {' '.join(argv)}\n{result.stdout[-2000:]}{result.stderr[-2000:]}"
        )
    return result


def expected(work):
    text = (ROOT / f"work-{work}.md").read_text()
    matches = re.findall(r"\((evidence/[^)]+\.json)\)", text)
    if not matches or not (ROOT / matches[-1]).exists():
        raise PublicationError(f"missing Work/evidence address {work}")
    return matches[-1]


def phase_bounds():
    for phase, (claim, first, topics) in PHASES.items():
        yield phase, claim, first, first + 4 * len(topics) - 1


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
        if row.get("record") == "theory207_export_start":
            start += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory207_export_end":
            end = row
    if start != 1 or end is None or end["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory207 Lean export")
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
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory207Export.lean"])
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
        "schema": "Theory207-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh build EnvLean",
                     "./lean-env.sh lake env lean Theory207Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build and elaborated environment export",
    })


def completeness():
    panels, receipts = [], []
    for phase, _claim, first, last in phase_bounds():
        path = f"theory207-{phase}-panel.json"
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
        "schema": "Theory207-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [20193, 20384], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    actual = {
        "grammar_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_sha256": file_digest(PARENT_ATLAS),
        "atlas_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "contract_sha256": file_digest("theory207-campaign-contract.json"),
        "contract_digest": load("theory207-campaign-contract.json")["digest"],
    }
    if actual != PINNED:
        raise PublicationError(f"parent pin mismatch: {actual}")
    return seal({"schema": "Theory207-parent-pins-v1", "pins": actual})


def independent_reconstruction(lean):
    reruns = {
        "parabolic": build_parabolic(False),
        "stabilization": build_stabilization(False),
        "coherence": build_coherence(False),
        "transport": build_transport(False),
    }
    paths = {
        "parabolic": ("theory207-parabolic-computation-panel.json", "theory207-parabolic.json"),
        "stabilization": ("theory207-stabilization-computation-panel.json", "theory207-stabilization.json"),
        "coherence": ("theory207-coherence-computation-panel.json", "theory207-coherence.json"),
        "transport": ("theory207-transport-computation-panel.json", "theory207-transport.json"),
    }
    comparisons = {}
    for name, result in reruns.items():
        panel_path, result_path = paths[name]
        comparisons[name + "_panel"] = canonical(result[0]) == canonical(load(panel_path))
        comparisons[name + "_result"] = canonical(result[1]) == canonical(load(result_path))
        comparisons[name + "_digest"] = valid_digest(load(result_path))
    comparisons["transport_registry"] = canonical(reruns["transport"][2]) == canonical(
        load("theory207-coordinate-registry.json"))
    comparisons["transport_query"] = canonical(reruns["transport"][3]) == canonical(
        load("theory207-coordinate-query.json"))
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.ParabolicResidue.catalan_residue_convolution",
        "EnvLean.ParabolicResidue.residual_rank_one",
        "EnvLean.ReceiverRelativeHomology.rank_one_completion",
        "EnvLean.CoherenceAuthority.not_mem_span_of_dual_obstruction",
        "EnvLean.CoherenceAuthority.closed_does_not_force_native",
        "EnvLean.Theory207Kernel.K7_higher_bundle",
    }
    comparisons["kernel_witnesses_present"] = required <= names
    parabolic = reruns["parabolic"][1]
    stabilization = reruns["stabilization"][1]
    coherence = reruns["coherence"][1]
    transport = reruns["transport"][1]
    comparisons["196_residues"] = parabolic["total_addressed_residues"] == 196
    comparisons["finite_residual_one"] = all(
        row["cube_theta_residual"] == 1 and row["completed_residual"] == 0
        for row in stabilization["clients"])
    comparisons["dual_obstruction_nonzero"] = (
        coherence["exceptional_occurrence_sphere"]["critical_span_obstruction"]["sphere_value"] == "1"
        and not coherence["filler_verdict"]["in_local_critical_confluence_span"])
    comparisons["authority_separated"] = (
        transport["work2_effectivity"]["observer_boundary_zero"]
        and transport["work2_effectivity"]["free_filler_can_be_adjoined"]
        and not transport["work2_effectivity"]["base_native_filler"]
        and transport["work2_effectivity"]["extension_native_filler"])
    if not all(comparisons.values()):
        raise PublicationError(f"independent reconstruction mismatch: {comparisons}")
    return seal({
        "schema": "Theory207-independent-reconstruction-v1", "checks": comparisons,
        "artifact_digests": {path: load(path)["digest"] for _panel, path in paths.values()},
        "historical_work_replays": 0, "automatic_promotions": 0,
        "authority": "fresh exact constructor reruns plus separate Lean environment export",
    })


def successor_ranking():
    rows = (
        (1, "all-n-parabolic-generation", "Prove parabolic generation and connected signed transport for every TL_n."),
        (2, "completed-global-TL-polygraph", "Complete a terminating coherent global TL action presentation and retest globular filling."),
        (3, "residue-transport-associahedron", "Identify residue transport certificates with explicit associahedral rotation paths."),
        (4, "action-coherence-native-receiver", "Construct a natural planar or categorical receiver where action coherence is native."),
        (5, "equivariant-parabolic-residues", "Generalize the rank-two residue theorem beyond type A and TL."),
        (6, "spectral-residue-transport", "Analyze the Laplacian and bottlenecks of the residue transport graph."),
        (7, "EML-fold-parabolic-coherence", "Test the residual mechanism on folded EML DAG action complexes."),
        (8, "K7-TL-higher-comparison", "Construct only justified maps between complete K7 cells and higher TL coherence."),
    )
    return seal({
        "schema": "Theory207-successor-ranking-v1",
        "candidates": [{"rank": rank, "id": identifier, "missing": missing,
                        "authority": "manual synthesis", "automatic_promotion": False}
                       for rank, identifier, missing in rows],
        "primary_recommendation": rows[0][1], "alternative_paths_retained": 7,
        "automatic_promotions": 0,
    })


def grammar_bundle():
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = []
    for phase, _claim, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory207Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory207-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory207Phase" + phase.title(), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory207-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, executor in SCHEMAS:
        rows.append({
            "name": "T207" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory207-executable-schema",
            "status": "executable-adjudication", "semantic_executable": True,
            "executor": executor, "residual": "native authority and all-n scope remain explicit",
            "evidence": expected(20376), "work": 20376,
        })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": PINNED["grammar_sha256"], "parent_length": len(parent),
        "parent_target_digest": PINNED["grammar_digest"],
        "delta_path": "atlas-deltas/theory207/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    return parent, rows, raw, manifest


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained", "degree": "retained",
            "orientation": "retained", "authority": "scoped", "receiver": "retained",
            "registry_version": "retained", **updates}


def atlas_additions(lean, ranking):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append({
        "id": "t207-theory", "name": "Theory207 parabolic action coherence",
        "rank": 123, "lineage": "theory207", "status": "mixed-exact-authority",
        "carrier": "typed higher relation complex",
        "features": ["196 addressed A2 residues", "TL3-TL8 residual one",
                     "four-support dual obstruction", "receiver-relative completion"],
        "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({"id": "t207-e-parent", "source": "t206-theory", "target": "t207-theory",
                  "kind": "parabolic-coherence-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": False, "reflects": True,
                  "guards": list(GUARDS), "evidence": expected(20384)})
    for phase, _claim, first, last in phase_bounds():
        phase_id = "t207-phase-" + phase
        nodes.append({"id": phase_id, "name": f"Theory207 {phase}", "rank": 10,
                      "lineage": "theory207-phase", "status": "panel-backed",
                      "carrier": f"theory207-{phase}-panel.json",
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t207-e-phase-" + phase, "source": phase_id,
                      "target": "t207-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
        for work in range(first, last + 1):
            work_id = f"t207-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory207-work", "status": "receipt-address",
                          "carrier": expected(work),
                          "fiber": fibre(receiver="claim-receipt", authority="receipt-scoped")})
            edges.append({"id": f"t207-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                          "evidence": expected(work)})
    clients = (
        ("parabolic", "Addressed A2 residue census", "theory207-parabolic.json"),
        ("stabilization", "TL3 through TL8 residual transport", "theory207-stabilization.json"),
        ("coherence", "Action-coherence obstruction receiver", "theory207-coherence.json"),
        ("transport", "Work2 OPD K7 transport packet", "theory207-transport.json"),
    )
    for slug, name, evidence in clients:
        node = "t207-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 4, "lineage": "theory207-client",
                      "status": "reconstructed-exact", "carrier": evidence,
                      "fiber": fibre(receiver=slug, authority="reconstructed-exact")})
        edges.append({"id": "t207-e-client-" + slug, "source": node, "target": "t207-theory",
                      "kind": "client-in-campaign", "strength": "reconstructed-exact",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": evidence})
    coordinate_nodes = {}
    for record in load("theory207-coordinate-registry.json")["records"]:
        node = "t207-coordinate-" + safe(record["id"])
        coordinate_nodes[record["id"]] = node
        nodes.append({
            "id": node, "name": record["id"], "rank": 1, "lineage": "theory207-coordinate",
            "status": record["authority"], "carrier": record["carrier"],
            "features": [record["coordinate_type"]],
            "fiber": {"receiver": "coordinate", "coordinate_type": record["coordinate_type"],
                      "coefficient": record["coefficient"], "axes": record["axes"],
                      "values": record["values"], "normalization": record["normalization"],
                      "registry_version": "Theory207/v1", "dependence": record["dependence"],
                      "authority": record["authority"], "semantic_hash": record["semantic_hash"]},
        })
        edges.append({"id": "t207-e-" + safe(record["id"]), "source": node,
                      "target": "t207-client-transport", "kind": "coordinate-in-registry",
                      "strength": "digest-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS),
                      "evidence": "theory207-coordinate-registry.json"})
    edges.append({
        "id": "t207-e-catalan-shift", "source": "t200-coordinate-coord-t200-tl-counts",
        "target": coordinate_nodes["coord-t207-parabolic-residue-counts"],
        "kind": "constructed-Catalan-rank-shift", "strength": "finite-explicit-bijection",
        "lossy": False, "open_frontier": True, "reflects": True, "guards": list(GUARDS),
        "evidence": "theory207-coordinate-query.json",
    })
    for source, target, kind in (
        ("t200-temperley-lieb", "t207-client-parabolic", "parabolic-residue-refinement"),
        ("t206-client-theta", "t207-client-stabilization", "finite-receiver-extension"),
        ("t206-client-planar", "t207-client-coherence", "dual-obstruction-refinement"),
        ("t191-Work2", "t207-client-transport", "effectivity-authority-adapter"),
        ("t145-object-01", "t207-client-transport", "relative-rank-adapter"),
        ("t206-client-k7-higher", "t207-client-transport", "K7-typed-lift"),
    ):
        edges.append({"id": "t207-e-cross-" + safe(source + "-" + target), "source": source,
                      "target": target, "kind": kind, "strength": "constructed-adapter",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": expected(20372)})
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower()
        node = "t207-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
                      "lineage": "theory207-formal", "status": "kernel-checked",
                      "carrier": relative, "features": [f"{count} exported declarations"],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=file_digest(relative))})
        edges.append({"id": "t207-e-formal-" + slug, "source": node, "target": "t207-theory",
                      "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory207-lean-build-receipt.json"})
    cells.extend((
        {"id": "t207-cell-local-residue", "name": "integral A2 residue sphere", "rank": 3,
         "status": "reconstructed-exact", "incidence": ["t207-client-parabolic", "t200-temperley-lieb"],
         "fiber": fibre(receiver="local-parabolic")},
        {"id": "t207-cell-residue-transport", "name": "common transported residue class", "rank": 4,
         "status": "finite-exact", "incidence": ["t207-client-parabolic", "t207-client-stabilization"],
         "fiber": fibre(receiver="cube-theta-quotient")},
        {"id": "t207-cell-dual-obstruction", "name": "four-support dual obstruction", "rank": 4,
         "status": "exact-nonmembership", "incidence": ["t207-client-coherence", "t206-client-planar"],
         "fiber": fibre(receiver="critical-context-span")},
        {"id": "t207-cell-free-completion", "name": "parabolic action-coherence completion", "rank": 4,
         "status": "free-not-base-native", "incidence": ["t207-client-stabilization", "t207-client-coherence"],
         "fiber": fibre(receiver="parabolic-completed", authority="freely-adjoined")},
        {"id": "t207-cell-K7-OPD-Work2", "name": "complete K7 typed native filler", "rank": 6,
         "status": "constructed-adapter", "incidence": ["t207-client-transport", "t206-client-k7-higher"],
         "fiber": fibre(receiver="K7-Work2-OPD")},
    ))
    for name, _arity, output, executor in SCHEMAS:
        routes.append({"id": "T207-SCHEMA-" + safe(name).upper(),
                       "role": "executable-search-schema", "status": "proposal-gated",
                       "evidence": executor, "route": [name, output],
                       "authority": "executable exact client", "residual": "manual promotion required"})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T207-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": "open",
                       "evidence": "theory207-successor-ranking.json", "route": [candidate["id"]],
                       "authority": "manual synthesis", "residual": candidate["missing"]})
        residuals.append({"id": f"T207-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t207-theory", "observer": "missing universal or native client",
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
        "identifier": "Coh_poly/Theory207-parabolic-action-coherence-atlas/v1",
        "work": 20384, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory207/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "For exact TL_n clients 3<=n<=8, the C_(n-2) addressed A2 residue spheres "
            "transport to one nonzero cube-theta quotient class; one declared parabolic "
            "action-coherence generator kills it, while an exact dual functional proves "
            "that the TL6 occurrence sphere is absent from the tested local critical span."
        ),
        "authority": "kernel, reconstructed-exact, free-completion, and open all-n authorities remain separate",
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
        deltas[name] = {"path": f"atlas-deltas/theory207/atlas/{name}.jsonl",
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
        "parent_and_contract_pinned": valid_digest(pins),
        "six_phases_192_receipts": complete["phase_count"] == 6 and complete["receipt_count"] == 192,
        "four_formal_modules_exported": lean["summary"]["module_count"] == 4,
        "Lean_build_and_axioms_clean": lean["declaration_count"] >= 35 and not lean["unexpected_axioms"],
        "independent_reconstruction_exact": all(reconstruction["checks"].values()),
        "twelve_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == 12,
        "typed_coordinates_first_class": sum(
            row.get("lineage") == "theory207-coordinate" for row in atlas_new["nodes"]) == 8,
        "atlas_referential_integrity": True,
        "successor_alternatives_retained": ranking["alternative_paths_retained"] == 7,
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory207-publication-panel-v1", "theory": 207,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory207-parent-pins.json": json_bytes(pins),
        ROOT / "theory207-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory207-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory207-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory207-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory207-publication-panel.json": json_bytes(panel),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory207/grammar-manifest.json")) != \
                grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory207/atlas/manifest.json")) != \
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
