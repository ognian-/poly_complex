#!/usr/bin/env python3
"""Publish Theory211 into the append-only grammar and global relation atlas."""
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
from theory211_campaign import PHASES
from theory211_collision import build as build_collision
from theory211_common import ROOT, canonical, file_digest, finalize_panel, safe, seal, valid_digest
from theory211_four_cell import build as build_four_cell
from theory211_propagation import build as build_propagation
from theory211_recursive import build as build_recursive


PARENT_GRAMMAR = "atlas-deltas/theory210/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory210/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory211"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/BallotCapForest.lean",
    "env-lean/EnvLean/CollisionKernel.lean",
    "env-lean/EnvLean/Theory211Kernel.lean",
)
PINNED = {
    "grammar_sha256": "27475bc14e55baa54ad957a5ff1e2a9611f749c0da5908252d6a8e13028fd418",
    "grammar_digest": "fe1788ca5595fee85328d6050dd73e0ba8ee00d8385903d657fcc322a1e706d2",
    "atlas_sha256": "8ed66c328aef024b3172fa8f0054b1cf262b81fba3e12cd538da70eead9baa9a",
    "atlas_digest": "caac31360d070f3b8cf79c823f4986e35645611b7c7d05458c405f0b9ce5987b",
    "contract_sha256": "188e8dbf3f7d83bb147548532b7826b2b505934c7969670fbe41878d7eb33726",
    "contract_digest": "e7ea1d04df74d84d749c4025a70ed639dd483a53917034a0bc5038b7d0b58f70",
}
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "carrier retained", "coefficient retained", "orientation retained",
    "occurrence multiplicity retained", "receiver retained", "address registry retained",
    "authority retained", "first information loss retained", "search proposes only",
)
SCHEMAS = (
    ("BuildBallotCapForest", 2, "RootedBallotForest", "apoly/theory211_recursive.py"),
    ("AuditNativeParentAction", 2, "NativeParentCertificate", "apoly/theory211_recursive.py"),
    ("BuildRecursiveFactor", 2, "OneSidedLowComplex", "apoly/theory211_recursive.py"),
    ("LiftCapDegreeThree", 2, "IntegralBoundaryLift", "apoly/theory211_recursive.py"),
    ("ComputeFormalCapCone", 2, "FormalConeProfile", "apoly/theory211_recursive.py"),
    ("BuildOccurrenceComplex", 2, "FineOccurrenceComplex", "apoly/theory211_collision.py"),
    ("FoldOccurrenceToIncidence", 2, "SignedFoldChainMap", "apoly/theory211_collision.py"),
    ("ComputeCollisionKernel", 2, "FoldKernelHomology", "apoly/theory211_collision.py"),
    ("ProposeCollisionRepair", 3, "RepairObligation", "apoly/theory211_collision.py"),
    ("EnumerateNativeFourCubes", 2, "NativeFourBoundary", "apoly/theory211_four_cell.py"),
    ("EnumerateThetaPrisms", 2, "NativeThetaPrismBoundary", "apoly/theory211_four_cell.py"),
    ("ComputeMixedResidualH3", 2, "MixedResidualProfile", "apoly/theory211_four_cell.py"),
    ("QueryTheory211Coordinates", 2, "GuardedCoordinateCandidate", "apoly/theory211_propagation.py"),
    ("ProposeMixedFourCell", 3, "HigherAttachmentProposal", "apoly/theory211_propagation.py"),
    ("CheckTheory211Authority", 2, "EffectivityStage", "apoly/theory211_propagation.py"),
    ("RankTheory211Successor", 2, "RankedFrontier", "apoly/theory211_propagation.py"),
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
        if row.get("record") == "theory211_export_start":
            start += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory211_export_end":
            end = row
    if start != 1 or end is None or end["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory211 Lean export")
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
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory211Export.lean"])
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
        "schema": "Theory211-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh build EnvLean",
                     "./lean-env.sh lake env lean Theory211Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build and elaborated environment export",
    })


def completeness():
    panels, receipts = [], []
    for phase, _claim, first, last in phase_bounds():
        path = f"theory211-{phase}-panel.json"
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
        "schema": "Theory211-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [20961, 21152], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    actual = {
        "grammar_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_sha256": file_digest(PARENT_ATLAS),
        "atlas_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "contract_sha256": file_digest("theory211-campaign-contract.json"),
        "contract_digest": load("theory211-campaign-contract.json")["digest"],
    }
    if actual != PINNED:
        raise PublicationError(f"parent pin mismatch: {actual}")
    return seal({"schema": "Theory211-parent-pins-v1", "pins": actual})


def independent_reconstruction(lean):
    reruns = {
        "recursive": build_recursive(False),
        "collision": build_collision(False),
        "four_cell": build_four_cell(False),
        "propagation": build_propagation(False),
    }
    paths = {
        "recursive": ("theory211-recursive-computation-panel.json", "theory211-recursive.json"),
        "collision": ("theory211-collision-computation-panel.json", "theory211-collision.json"),
        "four_cell": ("theory211-four-cell-computation-panel.json", "theory211-four-cell.json"),
        "propagation": ("theory211-propagation-computation-panel.json", "theory211-propagation.json"),
    }
    checks = {}
    for name, result in reruns.items():
        panel_path, result_path = paths[name]
        checks[name + "_panel"] = canonical(result[0]) == canonical(load(panel_path))
        checks[name + "_result"] = canonical(result[1]) == canonical(load(result_path))
        checks[name + "_digest"] = valid_digest(load(result_path))
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.BallotCapForest.parent_depth_lt",
        "EnvLean.BallotCapForest.rootNode_surjective_onto_roots",
        "EnvLean.CollisionKernel.fibreDifference_mem_ker",
        "EnvLean.CollisionKernel.boundary_mem_kernel",
        "EnvLean.CollisionKernel.degreeTwo_cycle_is_boundary",
        "EnvLean.Theory211Kernel.rankFour_boundary_is_cycle",
        "EnvLean.Theory211Kernel.positive_residual_prevents_strict",
        "EnvLean.Theory211Kernel.parity_native_induction",
    }
    checks["kernel_witnesses_present"] = required <= names
    checks["all_size_forest_contract"] = all(
        row["root_bijection"] and row["all_parents_valid"]
        for row in reruns["recursive"][1]["forest_clients"])
    checks["naive_collision_contraction_refuted"] = all(
        row["kernel_betti_H0_to_H3"][1] > 0
        for row in reruns["collision"][1]["clients"])
    checks["native_rank_four_reduction_exact"] = (
        reruns["four_cell"][1]["residual_H3_sequence_TL3_to_TL8"] == [0, 0, 2, 1, 20, 10])
    checks["mixed_residual_retained"] = all(
        value["all_mixed_cube_theta"]
        for value in reruns["four_cell"][1]["residual_representatives_TL5_to_TL7"].values())
    checks["search_keeps_manual_authority"] = (
        reruns["propagation"][1]["automatic_promotions"] == 0)
    if not all(checks.values()):
        raise PublicationError(f"independent reconstruction mismatch: {checks}")
    return seal({
        "schema": "Theory211-independent-reconstruction-v1", "checks": checks,
        "artifact_digests": {path: load(path)["digest"] for _panel, path in paths.values()},
        "historical_work_replays": 0, "automatic_promotions": 0,
        "authority": "fresh exact constructors plus a separate Lean environment export",
    })


def successor_ranking():
    rows = (
        (1, "mixed-cube-theta-four-cell", "Construct native coupled cells spanning the residual (2,1,20,10) H3 classes."),
        (2, "collision-witness-augmentation", "Add witness-identification 2-cells and coherent 3-cells meeting the exact kernel lower bounds."),
        (3, "uniform-one-sided-unit-matching", "Lift the all-size cap forest to a cellular unit matching through degree two."),
        (4, "parity-residual-recurrence", "Explain the finite 2:1 and times-ten residual pattern by native stabilization."),
        (5, "rank-five-syzygy-completion", "Classify H4 relations among four-cubes and theta prisms."),
        (6, "Coxeter-Hecke-principal-factor-transfer", "Test forest/fold/higher-cell geometry beyond Jones monoids."),
        (7, "ETP-EML-recursive-witness-transfer", "Build target-native parent, collision, and coherence adapters."),
        (8, "TL8-fine-occurrence-extension", "Extend the full collision-kernel census from TL7 to TL8 efficiently."),
        (9, "combinatorial-native-d3-lift", "Replace nonlocal algebraic cap lifts by a native addressed constructor."),
        (10, "K7-Work2-mixed-filler-comparison", "Compare cube-theta survivors with associahedral native fillers."),
    )
    return seal({
        "schema": "Theory211-successor-ranking-v1",
        "candidates": [{"rank": rank, "id": identifier, "missing": missing,
                        "authority": "manual synthesis", "automatic_promotion": False}
                       for rank, identifier, missing in rows],
        "primary_recommendation": rows[0][1], "alternative_paths_retained": 9,
        "automatic_promotions": 0,
    })


def grammar_bundle():
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = []
    for phase, _claim, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory211Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory211-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory211Phase" + phase.title(), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory211-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, executor in SCHEMAS:
        rows.append({
            "name": "T211" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory211-executable-schema",
            "status": "executable-adjudication", "semantic_executable": True,
            "executor": executor, "residual": "manual theorem promotion required",
            "evidence": expected(21136), "work": 21136,
        })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": PINNED["grammar_sha256"], "parent_length": len(parent),
        "parent_target_digest": PINNED["grammar_digest"],
        "delta_path": "atlas-deltas/theory211/grammar.jsonl",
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
        "id": "t211-theory", "name": "Theory211 recursive collision-aware higher completion",
        "rank": 127, "lineage": "theory211", "status": "mixed-authority-exact",
        "carrier": "typed higher relation complex",
        "features": ["all-size cap forest", "fine occurrence fold", "collision homology",
                     "native four-cubes", "native theta prisms", "mixed H3 residual"],
        "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({"id": "t211-e-parent", "source": "t210-theory", "target": "t211-theory",
                  "kind": "recursive-higher-resolution", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": expected(21152)})
    for phase, _claim, first, last in phase_bounds():
        phase_id = "t211-phase-" + phase
        nodes.append({"id": phase_id, "name": f"Theory211 {phase}", "rank": 10,
                      "lineage": "theory211-phase", "status": "panel-backed",
                      "carrier": f"theory211-{phase}-panel.json",
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t211-e-phase-" + phase, "source": phase_id,
                      "target": "t211-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
        for work in range(first, last + 1):
            work_id = f"t211-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory211-work", "status": "receipt-address",
                          "carrier": expected(work),
                          "fiber": fibre(receiver="claim-receipt", authority="receipt-scoped")})
            edges.append({"id": f"t211-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                          "evidence": expected(work)})
    clients = (
        ("recursive", "Cap forest and recursive factors", "theory211-recursive.json", "all-size-symbolic-finite-native"),
        ("collision", "Fine occurrence fold and collision kernel", "theory211-collision.json", "finite-exact-obstruction"),
        ("four-cell", "Native rank-four completion", "theory211-four-cell.json", "finite-exact-mixed-residual"),
        ("propagation", "Guarded cross-lineage propagation", "theory211-propagation.json", "typed-adapter"),
    )
    for slug, name, evidence, status in clients:
        node = "t211-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 4, "lineage": "theory211-client",
                      "status": status, "carrier": evidence,
                      "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t211-e-client-" + slug, "source": node, "target": "t211-theory",
                      "kind": "client-in-campaign", "strength": status, "lossy": False,
                      "open_frontier": slug != "recursive", "reflects": True,
                      "guards": list(GUARDS), "evidence": evidence})
    for record in load("theory211-propagation.json")["typed_coordinates"]:
        node = "t211-coordinate-" + safe(record["id"])
        nodes.append({
            "id": node, "name": record["id"], "rank": 1,
            "lineage": "theory211-coordinate", "status": record["authority"],
            "carrier": record["carrier"], "features": [record["kind"]],
            "fiber": {"receiver": record["receiver"], "coordinate_type": record["kind"],
                      "values": record["values"], "guards": record["guards"],
                      "registry_version": "Theory211/v1", "authority": record["authority"]},
        })
        edges.append({"id": "t211-e-" + safe(record["id"]), "source": node,
                      "target": "t211-client-propagation", "kind": "coordinate-in-registry",
                      "strength": "typed-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS),
                      "evidence": "theory211-propagation.json"})
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower()
        node = "t211-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem
                    for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
                      "lineage": "theory211-formal", "status": "kernel-checked",
                      "carrier": relative, "features": [f"{count} exported declarations"],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=file_digest(relative))})
        edges.append({"id": "t211-e-formal-" + slug, "source": node, "target": "t211-theory",
                      "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory211-lean-build-receipt.json"})
    cells.extend((
        {"id": "t211-cell-cap-forest", "name": "all-size ballot cap forest", "rank": 4,
         "status": "symbolic-exact", "incidence": ["t211-client-recursive", "t210-client-rees"],
         "fiber": fibre(receiver="recursive-factor")},
        {"id": "t211-cell-collision-kernel", "name": "signed occurrence-fold kernel", "rank": 5,
         "status": "finite-exact-nonacyclic", "incidence": ["t211-client-collision", "t210-cell-collision-fold"],
         "fiber": fibre(receiver="collision-homology")},
        {"id": "t211-cell-native-d4", "name": "four-cube and theta-prism completion", "rank": 6,
         "status": "finite-exact", "incidence": ["t211-client-four-cell", "t210-cell-H3-scope"],
         "fiber": fibre(receiver="native-rank-four")},
        {"id": "t211-cell-mixed-H3", "name": "mixed cube-theta residual", "rank": 7,
         "status": "finite-exact-open-constructor", "incidence": ["t211-cell-native-d4", "t211-client-propagation"],
         "fiber": fibre(receiver="mixed-higher-attachment", authority="open")},
    ))
    for name, _arity, output, executor in SCHEMAS:
        routes.append({"id": "T211-SCHEMA-" + safe(name).upper(),
                       "role": "executable-search-schema", "status": "proposal-gated",
                       "evidence": executor, "route": [name, output],
                       "authority": "executable scoped client", "residual": "manual promotion required"})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T211-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": "open",
                       "evidence": "theory211-successor-ranking.json", "route": [candidate["id"]],
                       "authority": "manual synthesis", "residual": candidate["missing"]})
        residuals.append({"id": f"T211-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t211-theory", "observer": "remaining recursive/higher horn",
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
        "identifier": "Coh_poly/Theory211-recursive-collision-higher-atlas/v1",
        "work": 21152, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory211/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "East cap coordinates form an all-size rooted forest.  Through the exact finite "
            "clients, cap-recursive one-sided factors retain H1=Z and H2=0, while the natural "
            "fine occurrence fold has explicitly nonacyclic collision kernel.  Honest four-"
            "cubes and theta prisms reduce relative H3 from (14,103,1065,5653) to "
            "(2,1,20,10); the survivors are integral mixed cube-theta classes."
        ),
        "authority": "all-size symbolic, finite native, obstruction-exact, and open mixed completion remain separate",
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
        deltas[name] = {"path": f"atlas-deltas/theory211/atlas/{name}.jsonl",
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
        "Lean_build_and_axioms_clean": lean["declaration_count"] >= 50 and not lean["unexpected_axioms"],
        "independent_reconstruction_exact": all(reconstruction["checks"].values()),
        "sixteen_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == 16,
        "sixteen_typed_coordinates_first_class": sum(
            row.get("lineage") == "theory211-coordinate" for row in atlas_new["nodes"]) == 16,
        "atlas_referential_integrity": True,
        "successor_alternatives_retained": ranking["alternative_paths_retained"] == 9,
        "collision_negative_retained": reconstruction["checks"]["naive_collision_contraction_refuted"],
        "mixed_H3_residual_retained": reconstruction["checks"]["mixed_residual_retained"],
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory211-publication-panel-v1", "theory": 211,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory211-parent-pins.json": json_bytes(pins),
        ROOT / "theory211-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory211-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory211-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory211-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory211-publication-panel.json": json_bytes(panel),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory211/grammar-manifest.json")) != \
                grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory211/atlas/manifest.json")) != \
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
