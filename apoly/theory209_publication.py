#!/usr/bin/env python3
"""Publish Theory209 into the append-only grammar and global relation atlas."""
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
from theory209_campaign import PHASES
from theory209_common import ROOT, canonical, file_digest, finalize_panel, safe, valid_digest
from theory209_factorization import build as build_factorization
from theory209_localization import build as build_localization
from theory209_propagation import build as build_propagation
from theory209_transport import build as build_transport


PARENT_GRAMMAR = "atlas-deltas/theory208/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory208/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory209"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/FactorFiberTransport.lean",
    "env-lean/EnvLean/StableClassGauge.lean",
    "env-lean/EnvLean/Theory209Kernel.lean",
)
PINNED = {
    "grammar_sha256": "2564ace06e848e9eee7921826905ffadbe0c5c12cba67f3f51091e082ea6a4a4",
    "grammar_digest": "b5853ddc06097486719ecc8bb1119b96322f43b50a52fb686e129857a2549319",
    "atlas_sha256": "4cdfa45ebe933b9bec0c64732c01d524067f8b98b771e193b815decc045b85fe",
    "atlas_digest": "592e64ab4070ff106e67dd607800010264a110a9df7498f0e2b2aaa70ce3d8b1",
    "contract_sha256": "5cd0cb09a5cfa3d90740aef502e7f4dcdeeffda1ba9122c7f15580c03c5f9485",
    "contract_digest": "9a96c759b7566db86e9ac1988e5a04089638b4bc29755cb85f5f2f75810df40f",
}
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "carrier retained", "coefficient retained", "orientation retained",
    "operation semantics retained", "receiver retained", "address registry retained",
    "authority retained", "first information loss retained", "search proposes only",
)
SCHEMAS = (
    ("NormalizeJonesFactor", 1, "JonesFactorCoordinate", "apoly/theory209_factorization.py"),
    ("EnumerateFactorFibre", 2, "ContextFibreGraph", "apoly/theory209_transport.py"),
    ("DiscoverThreeCubeCylinder", 2, "NativeCylinderCertificate", "apoly/theory209_transport.py"),
    ("TestTL4Bridge", 2, "NativePrismCertificate", "apoly/theory209_transport.py"),
    ("RouteResidueScaffold", 3, "NativeTransportRoute", "apoly/theory209_transport.py"),
    ("FilterJonesRankIdeal", 2, "FilteredResidualProfile", "apoly/theory209_localization.py"),
    ("SolveIntegralDualCocycle", 2, "CohomologyObserver", "apoly/theory209_localization.py"),
    ("BuildMarkovClosure", 2, "ClosureComparison", "apoly/theory209_localization.py"),
    ("AuditMarkovGauge", 2, "GaugeVerdict", "apoly/theory209_localization.py"),
    ("QueryTheory209Coordinates", 2, "GuardedCoordinateCandidate", "apoly/theory209_propagation.py"),
    ("ProposeGreenLayerAdapter", 3, "RankedAdapterProposal", "apoly/theory209_propagation.py"),
    ("CheckComparisonContract", 2, "ComparisonObligationState", "apoly/theory209_localization.py"),
)


class PublicationError(RuntimeError):
    pass


def load(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    return json.loads(path.read_text())


def seal(value):
    from theory209_common import seal as common_seal
    return common_seal(value)


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def run_checked(argv):
    result = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True, timeout=1200)
    if result.returncode:
        raise PublicationError(
            f"command failed: {' '.join(argv)}\n{result.stdout[-3000:]}{result.stderr[-3000:]}"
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
        if row.get("record") == "theory209_export_start":
            start += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory209_export_end":
            end = row
    if start != 1 or end is None or end["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory209 Lean export")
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
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory209Export.lean"])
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
        "schema": "Theory209-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh build EnvLean",
                     "./lean-env.sh lake env lean Theory209Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build and elaborated environment export",
    })


def completeness():
    panels, receipts = [], []
    for phase, _claim, first, last in phase_bounds():
        path = f"theory209-{phase}-panel.json"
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
        "schema": "Theory209-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [20577, 20768], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    actual = {
        "grammar_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_sha256": file_digest(PARENT_ATLAS),
        "atlas_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "contract_sha256": file_digest("theory209-campaign-contract.json"),
        "contract_digest": load("theory209-campaign-contract.json")["digest"],
    }
    if actual != PINNED:
        raise PublicationError(f"parent pin mismatch: {actual}")
    return seal({"schema": "Theory209-parent-pins-v1", "pins": actual})


def independent_reconstruction(lean):
    reruns = {
        "factorization": build_factorization(False),
        "transport": build_transport(False),
        "localization": build_localization(False),
        "propagation": build_propagation(False),
    }
    paths = {
        "factorization": ("theory209-factorization-computation-panel.json", "theory209-factorization.json"),
        "transport": ("theory209-transport-computation-panel.json", "theory209-transport.json"),
        "localization": ("theory209-localization-computation-panel.json", "theory209-localization.json"),
        "propagation": ("theory209-propagation-computation-panel.json", "theory209-propagation.json"),
    }
    comparisons = {}
    for name, result in reruns.items():
        panel_path, result_path = paths[name]
        comparisons[name + "_panel"] = canonical(result[0]) == canonical(load(panel_path))
        comparisons[name + "_result"] = canonical(result[1]) == canonical(load(result_path))
        comparisons[name + "_digest"] = valid_digest(load(result_path))
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.FactorFiberTransport.connected_scaffold",
        "EnvLean.FactorFiberTransport.sameBoundary_along_path",
        "EnvLean.FactorFiberTransport.all_residues_common_class",
        "EnvLean.StableClassGauge.detected_nonboundary",
        "EnvLean.StableClassGauge.correction_vanishes_on_boundaries",
        "EnvLean.StableClassGauge.correction_on_residue",
        "EnvLean.Theory209Kernel.authority_separation",
    }
    comparisons["kernel_witnesses_present"] = required <= names
    comparisons["all_factor_fibres_connected"] = all(
        row["components"] == 1
        for client in reruns["transport"][1]["clients"] for row in client["fibre_profiles"])
    comparisons["all_finite_scaffolds_connected"] = all(
        row["scaffold"]["components"] == 1 for row in reruns["transport"][1]["clients"])
    comparisons["penultimate_pattern_scoped"] = (
        reruns["localization"][1]["penultimate_layer_pattern"]["all_n_status"] == "conjectural")
    comparisons["C4_C5_remain_open"] = (
        reruns["localization"][1]["comparison_obligations_after_209"][3]["status"].startswith("open")
        and "open" in reruns["localization"][1]["comparison_obligations_after_209"][4]["status"])
    comparisons["EML_guard_retained"] = any(
        row["id"] == "T209-EML-guard" and row["status"] == "proposal-only"
        for row in reruns["propagation"][1]["adapters"])
    if not all(comparisons.values()):
        raise PublicationError(f"independent reconstruction mismatch: {comparisons}")
    return seal({
        "schema": "Theory209-independent-reconstruction-v1", "checks": comparisons,
        "artifact_digests": {path: load(path)["digest"] for _panel, path in paths.values()},
        "historical_work_replays": 0, "automatic_promotions": 0,
        "authority": "fresh exact/modular constructor reruns plus separate Lean environment export",
    })


def successor_ranking():
    rows = (
        (1, "penultimate-Green-Rees", "Compute the rank-3/rank-4 Rees sandwich complex and prove relative H2 is Z."),
        (2, "compatible-Markov-cocycle", "Construct a tower-compatible normalized integral 2-cocycle and split stabilization."),
        (3, "factorization-Morse-retract", "Match all non-penultimate diamonds by L/R normal-form descent."),
        (4, "strict-Squier-choice", "Compare scaffold path choices by contextual Squier cells."),
        (5, "full-Kauffman-quasi-normalization", "Retain loops in a quasi-terminating coherent polygraph without changing receivers."),
        (6, "Coxeter-parabolic-transfer", "Test fibre-plus-rank-two-bridge transport in Hecke/Coxeter clients."),
        (7, "spectral-Green-localization", "Use filtered Laplacians to guide, not replace, the Green-layer proof."),
        (8, "guarded-ETP-EML-transport", "Apply the scaffold schema only after native primitive cells are supplied."),
    )
    return seal({
        "schema": "Theory209-successor-ranking-v1",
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
                "name": f"Theory209Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory209-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory209Phase" + phase.title(), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory209-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, executor in SCHEMAS:
        rows.append({
            "name": "T209" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory209-executable-schema",
            "status": "executable-adjudication", "semantic_executable": True,
            "executor": executor, "residual": "manual theorem promotion required",
            "evidence": expected(20752), "work": 20752,
        })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": PINNED["grammar_sha256"], "parent_length": len(parent),
        "parent_target_digest": PINNED["grammar_digest"],
        "delta_path": "atlas-deltas/theory209/grammar.jsonl",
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
        "id": "t209-theory", "name": "Theory209 factorization-natural TL transport",
        "rank": 125, "lineage": "theory209", "status": "all-n-transport-open-Green-horn",
        "carrier": "typed higher relation complex",
        "features": ["Jones L/R factor fibres", "three-cube cylinders", "TL4 native prism",
                     "all-n common residue class", "penultimate Green-layer horn"],
        "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({"id": "t209-e-parent", "source": "t208-theory", "target": "t209-theory",
                  "kind": "factor-natural-comparison-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": expected(20768)})
    for phase, _claim, first, last in phase_bounds():
        phase_id = "t209-phase-" + phase
        nodes.append({"id": phase_id, "name": f"Theory209 {phase}", "rank": 10,
                      "lineage": "theory209-phase", "status": "panel-backed",
                      "carrier": f"theory209-{phase}-panel.json",
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t209-e-phase-" + phase, "source": phase_id,
                      "target": "t209-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
        for work in range(first, last + 1):
            work_id = f"t209-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory209-work", "status": "receipt-address",
                          "carrier": expected(work),
                          "fiber": fibre(receiver="claim-receipt", authority="receipt-scoped")})
            edges.append({"id": f"t209-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                          "evidence": expected(work)})
    clients = (
        ("factorization", "Jones L/R factor coordinates", "theory209-factorization.json", "all-n-source-finite-exact"),
        ("transport", "Native factor-fibre transport", "theory209-transport.json", "all-n-structural"),
        ("localization", "Stable-class localization", "theory209-localization.json", "mixed-exact-modular-open"),
        ("propagation", "Transport propagation and search", "theory209-propagation.json", "typed-adapter"),
    )
    for slug, name, evidence, status in clients:
        node = "t209-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 4, "lineage": "theory209-client",
                      "status": status, "carrier": evidence,
                      "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t209-e-client-" + slug, "source": node, "target": "t209-theory",
                      "kind": "client-in-campaign", "strength": status, "lossy": False,
                      "open_frontier": slug == "localization", "reflects": True,
                      "guards": list(GUARDS), "evidence": evidence})
    for record in load("theory209-propagation.json")["typed_coordinates"]:
        node = "t209-coordinate-" + safe(record["id"])
        nodes.append({
            "id": node, "name": record["id"], "rank": 1,
            "lineage": "theory209-coordinate", "status": record["authority"],
            "carrier": record["carrier"], "features": [record["kind"]],
            "fiber": {"receiver": record["receiver"], "coordinate_type": record["kind"],
                      "values": record["values"], "guards": record["guards"],
                      "registry_version": "Theory209/v1", "authority": record["authority"]},
        })
        edges.append({"id": "t209-e-" + safe(record["id"]), "source": node,
                      "target": "t209-client-propagation", "kind": "coordinate-in-registry",
                      "strength": "typed-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS),
                      "evidence": "theory209-propagation.json"})
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower()
        node = "t209-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
                      "lineage": "theory209-formal", "status": "kernel-checked",
                      "carrier": relative, "features": [f"{count} exported declarations"],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=file_digest(relative))})
        edges.append({"id": "t209-e-formal-" + slug, "source": node, "target": "t209-theory",
                      "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory209-lean-build-receipt.json"})
    cells.extend((
        {"id": "t209-cell-factor-fibres", "name": "Jones factor-fibre family", "rank": 3,
         "status": "all-n-source-authorized", "incidence": ["t209-client-factorization", "t209-client-transport"],
         "fiber": fibre(receiver="factor-fibre")},
        {"id": "t209-cell-native-primitives", "name": "three-cube cylinders and TL4 prisms", "rank": 4,
         "status": "all-n-contextual", "incidence": ["t209-client-transport", "t209-client-factorization"],
         "fiber": fibre(receiver="cube-theta")},
        {"id": "t209-cell-common-class", "name": "all-n common residue class", "rank": 5,
         "status": "proved-possibly-zero", "incidence": ["t209-client-transport", "t209-client-localization"],
         "fiber": fibre(receiver="native-quotient")},
        {"id": "t209-cell-Green-horn", "name": "penultimate Green-layer comparison horn", "rank": 6,
         "status": "open-localized", "incidence": ["t209-client-localization", "t209-client-propagation"],
         "fiber": fibre(receiver="Rees-sandwich", authority="open")},
        {"id": "t209-cell-Markov-gauge", "name": "nonsplit Markov closure gauge", "rank": 5,
         "status": "finite-exact-negative", "incidence": ["t209-client-localization", "t209-client-transport"],
         "fiber": fibre(receiver="closure-comparison")},
    ))
    for name, _arity, output, executor in SCHEMAS:
        routes.append({"id": "T209-SCHEMA-" + safe(name).upper(),
                       "role": "executable-search-schema", "status": "proposal-gated",
                       "evidence": executor, "route": [name, output],
                       "authority": "executable scoped client", "residual": "manual promotion required"})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T209-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": "open",
                       "evidence": "theory209-successor-ranking.json", "route": [candidate["id"]],
                       "authority": "manual synthesis", "residual": candidate["missing"]})
        residuals.append({"id": f"T209-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t209-theory", "observer": "remaining comparison horn",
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
        "identifier": "Coh_poly/Theory209-factor-natural-transport-atlas/v1",
        "work": 20768, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory209/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "For every n>=3 all addressed TL A2 residues have one common native cube-theta "
            "class via factor-fibre cylinders and contextual TL4 bridges.  The class generates "
            "and is nonzero exactly through the verified finite range; the arbitrary-n horn is "
            "localized to the penultimate Green layer and a stable cocycle gauge."
        ),
        "authority": "all-n transport, finite exact class detection, scoped modular filtration, and open stable horn remain separate",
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
        deltas[name] = {"path": f"atlas-deltas/theory209/atlas/{name}.jsonl",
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
        "three_formal_modules_exported": lean["summary"]["module_count"] == 3,
        "Lean_build_and_axioms_clean": lean["declaration_count"] >= 25 and not lean["unexpected_axioms"],
        "independent_reconstruction_exact": all(reconstruction["checks"].values()),
        "twelve_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == 12,
        "twelve_typed_coordinates_first_class": sum(
            row.get("lineage") == "theory209-coordinate" for row in atlas_new["nodes"]) == 12,
        "atlas_referential_integrity": True,
        "successor_alternatives_retained": ranking["alternative_paths_retained"] == 7,
        "C4_C5_remain_open": reconstruction["checks"]["C4_C5_remain_open"],
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory209-publication-panel-v1", "theory": 209,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory209-parent-pins.json": json_bytes(pins),
        ROOT / "theory209-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory209-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory209-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory209-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory209-publication-panel.json": json_bytes(panel),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory209/grammar-manifest.json")) != \
                grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory209/atlas/manifest.json")) != \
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
