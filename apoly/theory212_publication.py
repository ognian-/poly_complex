#!/usr/bin/env python3
"""Publish Theory212 into the append-only grammar and global relation atlas."""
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
from theory212_campaign import PHASES
from theory212_collision import build as build_collision
from theory212_common import ROOT, canonical, file_digest, finalize_panel, safe, seal, valid_digest
from theory212_completion import build as build_completion
from theory212_propagation import build as build_propagation
from theory212_shells import build as build_shells


PARENT_GRAMMAR = "atlas-deltas/theory211/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory211/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory212"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/CollisionCylinder.lean",
    "env-lean/EnvLean/MixedShellAuthority.lean",
    "env-lean/EnvLean/Theory212Kernel.lean",
)
PINNED = {
    "grammar_sha256": "2fbfc62096077c7bc64d61ecdb9623b9c8515faa412650914c35e4bae717cf09",
    "grammar_digest": "684197ca4313e31f3e3b3575e4b7a882bd7567c47bdbf339221051d3aae7593b",
    "atlas_sha256": "376a0713d714ac830ecf45526611196dda096c54fe0dcfaf0fa3028d214a45fd",
    "atlas_digest": "b06b150ea8f66e2346b62ef7723b8ed776b3b3fcfbae5c5fc1678ef9dae6cbe7",
    "contract_sha256": "ad925d046036933e5177a2c42283e06dd77ec07e6b1aeffd9aaa7adab7cdaf0c",
    "contract_digest": "b08aa84ff99a63ea9b27a9186e18b938fac86e522f2a886769761fe83a93d50f",
}
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "carrier retained", "coefficient retained", "orientation retained",
    "occurrence multiplicity retained", "receiver retained", "address registry retained",
    "authority retained", "first information loss retained", "search proposes only",
)
SCHEMAS = (
    ("BuildSignedCollisionCylinder", 2, "SignedCollisionCylinder", "apoly/theory212_collision.py"),
    ("LiftMissingTheta", 2, "CorrectedThetaLift", "apoly/theory212_collision.py"),
    ("VerifyKernelHomotopy", 2, "ContractingHomotopyCertificate", "apoly/theory212_collision.py"),
    ("BuildCollisionBarrels", 2, "CollisionBarrelRegistry", "apoly/theory212_collision.py"),
    ("ClassifyMixedShell", 2, "MixedShellSignature", "apoly/theory212_shells.py"),
    ("ComputeSupportHomology", 2, "SupportHomologyProfile", "apoly/theory212_shells.py"),
    ("ComputeFacetIncidenceGroup", 2, "FacetIncidenceGroup", "apoly/theory212_shells.py"),
    ("EnumeratePlanarContexts", 2, "PlanarContextFamily", "apoly/theory212_shells.py"),
    ("MeasureContextOrbit", 2, "ContextOrbitRank", "apoly/theory212_shells.py"),
    ("AuditMixedFillerAdmission", 3, "FillerAdmissionState", "apoly/theory212_completion.py"),
    ("ReliftNativeD4", 2, "CollisionNativeTotalizer", "apoly/theory212_completion.py"),
    ("LocalizeRankFiveObligation", 2, "HorizontalH4Profile", "apoly/theory212_completion.py"),
    ("QueryCollisionCoordinates", 2, "GuardedCoordinateCandidate", "apoly/theory212_propagation.py"),
    ("QueryPrimitiveContextComplement", 2, "PrimitiveComplementCandidate", "apoly/theory212_propagation.py"),
    ("ProposeMixedFiller", 3, "HigherAttachmentProposal", "apoly/theory212_propagation.py"),
    ("RankTheory212Successor", 2, "RankedFrontier", "apoly/theory212_propagation.py"),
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
        if row.get("record") == "theory212_export_start":
            start += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory212_export_end":
            end = row
    if start != 1 or end is None or end["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory212 Lean export")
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
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory212Export.lean"])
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
        "schema": "Theory212-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh build EnvLean",
                     "./lean-env.sh lake env lean Theory212Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build and elaborated environment export",
    })


def completeness():
    panels, receipts = [], []
    for phase, _claim, first, last in phase_bounds():
        path = f"theory212-{phase}-panel.json"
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
        "schema": "Theory212-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [21153, 21344], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    actual = {
        "grammar_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_sha256": file_digest(PARENT_ATLAS),
        "atlas_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "contract_sha256": file_digest("theory212-campaign-contract.json"),
        "contract_digest": load("theory212-campaign-contract.json")["digest"],
    }
    if actual != PINNED:
        raise PublicationError(f"parent pin mismatch: {actual}")
    return seal({"schema": "Theory212-parent-pins-v1", "pins": actual})


def independent_reconstruction(lean):
    reruns = {
        "collision": build_collision(False),
        "shells": build_shells(False),
        "completion": build_completion(False),
        "propagation": build_propagation(False),
    }
    paths = {
        "collision": ("theory212-collision-computation-panel.json", "theory212-collision.json"),
        "shells": ("theory212-shells-computation-panel.json", "theory212-shells.json"),
        "completion": ("theory212-completion-computation-panel.json", "theory212-completion.json"),
        "propagation": ("theory212-propagation-computation-panel.json", "theory212-propagation.json"),
    }
    checks = {}
    for name, result in reruns.items():
        panel_path, result_path = paths[name]
        checks[name + "_panel"] = canonical(result[0]) == canonical(load(panel_path))
        checks[name + "_result"] = canonical(result[1]) == canonical(load(result_path))
        checks[name + "_digest"] = valid_digest(load(result_path))
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.CollisionCylinder.cone_contract_degree_one",
        "EnvLean.CollisionCylinder.cone_contract_degree_two",
        "EnvLean.CollisionCylinder.collisionBarrel_closed",
        "EnvLean.CollisionCylinder.cone_contract_degree_three",
        "EnvLean.CollisionCylinder.correctedLift_closed",
        "EnvLean.MixedShellAuthority.boundary_admissible_ne_native",
        "EnvLean.MixedShellAuthority.primitiveComplement_positive",
        "EnvLean.MixedShellAuthority.zero_vertical_localizes",
        "EnvLean.Theory212Kernel.totalizer_rank_formula",
        "EnvLean.Theory212Kernel.local_contexts_leave_obligations",
    }
    checks["kernel_witnesses_present"] = required <= names
    checks["explicit_collision_contraction"] = all(
        row["explicit_kernel_contraction_through_degree_three"]
        for row in reruns["collision"][1]["clients"])
    checks["theta_lift_counts_exact"] = [
        row["corrected_theta_lifts"] for row in reruns["collision"][1]["clients"]] == [0, 0, 12, 24, 144]
    checks["small_core_homology_sphere"] = (
        reruns["shells"][1]["core_profiles"]["TL5_small"]["absolute_betti"] == [1, 0, 0, 1])
    checks["primitive_complements_exact"] = [
        row["unexplained_after_local_contexts"]
        for row in reruns["shells"][1]["context_orbits"]] == [8, 6]
    checks["totalizer_profiles_exact"] = [
        row["betti_H0_to_H4"] for row in reruns["completion"][1]["totalizer_clients"]] == [
            [0, 0, 1, 0, 0], [0, 0, 1, 0, 0], [0, 0, 1, 2, 0],
            [0, 0, 1, 1, 22], [0, 0, 1, 20, 352]]
    checks["zero_mixed_native_promotions"] = not any(
        row["strict_native_admission"]
        for row in reruns["completion"][1]["mixed_shell_admission_audit"])
    checks["search_keeps_manual_authority"] = reruns["propagation"][1]["automatic_promotions"] == 0
    if not all(checks.values()):
        raise PublicationError(f"independent reconstruction mismatch: {checks}")
    return seal({
        "schema": "Theory212-independent-reconstruction-v1", "checks": checks,
        "artifact_digests": {path: load(path)["digest"] for _panel, path in paths.values()},
        "historical_work_replays": 0, "automatic_promotions": 0,
        "authority": "fresh exact constructors plus a separate Lean environment export",
    })


def successor_ranking():
    rows = (
        (1, "horizontal-rank-five-syzygies", "Construct native five-cells for H4 ranks 22 and 352."),
        (2, "small-shell-filler-provenance", "Construct or identify a four-ball bounded by the eight-facet homology sphere."),
        (3, "primitive-context-complement", "Classify the unexplained odd/even residual ranks eight and six."),
        (4, "planar-operad-context-theorem", "Prove all-size corner-context functoriality through native d4."),
        (5, "all-size-collision-cylinder", "Promote the signed basis-fold cylinder from finite clients to a parameterized theorem."),
        (6, "shell-symmetry-representation", "Decompose mixed H3 under context and oriented incidence actions."),
        (7, "TL8-fine-collision-extension", "Extend the full collision-cylinder client to TL8 efficiently."),
        (8, "ETP-EML-totalizer-transfer", "Build signed occurrence/witness cylinders for folded EML DAGs."),
        (9, "associahedral-mixed-shell-comparison", "Compare the eight-facet core with K7 and related polyhedral fillers."),
        (10, "Coxeter-Hecke-context-transfer", "Test corner contexts and primitive complements in adjacent principal factors."),
    )
    return seal({
        "schema": "Theory212-successor-ranking-v1",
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
                "name": f"Theory212Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory212-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory212Phase" + phase.title(), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory212-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, executor in SCHEMAS:
        rows.append({
            "name": "T212" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory212-executable-schema",
            "status": "executable-adjudication", "semantic_executable": True,
            "executor": executor, "residual": "manual theorem promotion required",
            "evidence": expected(21276), "work": 21276,
        })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": PINNED["grammar_sha256"], "parent_length": len(parent),
        "parent_target_digest": PINNED["grammar_digest"],
        "delta_path": "atlas-deltas/theory212/grammar.jsonl",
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
        "id": "t212-theory", "name": "Theory212 collision-cylinder and mixed-shell totalizer",
        "rank": 128, "lineage": "theory212", "status": "homotopy-exact-mixed-open",
        "carrier": "typed higher relation complex",
        "features": ["signed collision cylinder", "corrected theta lifts", "collision barrels",
                     "mixed shell homology", "planar context orbits", "horizontal H4"],
        "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({"id": "t212-e-parent", "source": "t211-theory", "target": "t212-theory",
                  "kind": "collision-shell-totalization", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": expected(21344)})
    for phase, _claim, first, last in phase_bounds():
        phase_id = "t212-phase-" + phase
        nodes.append({"id": phase_id, "name": f"Theory212 {phase}", "rank": 10,
                      "lineage": "theory212-phase", "status": "panel-backed",
                      "carrier": f"theory212-{phase}-panel.json",
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t212-e-phase-" + phase, "source": phase_id,
                      "target": "t212-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
        for work in range(first, last + 1):
            work_id = f"t212-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory212-work", "status": "receipt-address",
                          "carrier": expected(work),
                          "fiber": fibre(receiver="claim-receipt", authority="receipt-scoped")})
            edges.append({"id": f"t212-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                          "evidence": expected(work)})
    clients = (
        ("collision", "Signed collision cylinder", "theory212-collision.json", "finite-exact-homotopy"),
        ("shells", "Mixed shell and context atlas", "theory212-shells.json", "finite-exact-partial-orbit"),
        ("completion", "Collision/native totalizer", "theory212-completion.json", "finite-exact-mixed-open"),
        ("propagation", "Guarded Theory212 propagation", "theory212-propagation.json", "typed-adapter"),
    )
    for slug, name, evidence, status in clients:
        node = "t212-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 4, "lineage": "theory212-client",
                      "status": status, "carrier": evidence,
                      "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t212-e-client-" + slug, "source": node, "target": "t212-theory",
                      "kind": "client-in-campaign", "strength": status, "lossy": False,
                      "open_frontier": slug != "collision", "reflects": True,
                      "guards": list(GUARDS), "evidence": evidence})
    for record in load("theory212-propagation.json")["typed_coordinates"]:
        node = "t212-coordinate-" + safe(record["id"])
        nodes.append({
            "id": node, "name": record["id"], "rank": 1,
            "lineage": "theory212-coordinate", "status": record["authority"],
            "carrier": record["carrier"], "features": [record["kind"]],
            "fiber": {"receiver": record["receiver"], "coordinate_type": record["kind"],
                      "values": record["values"], "guards": record["guards"],
                      "registry_version": "Theory212/v1", "authority": record["authority"]},
        })
        edges.append({"id": "t212-e-" + safe(record["id"]), "source": node,
                      "target": "t212-client-propagation", "kind": "coordinate-in-registry",
                      "strength": "typed-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS),
                      "evidence": "theory212-propagation.json"})
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower()
        node = "t212-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem
                    for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
                      "lineage": "theory212-formal", "status": "kernel-checked",
                      "carrier": relative, "features": [f"{count} exported declarations"],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=file_digest(relative))})
        edges.append({"id": "t212-e-formal-" + slug, "source": node, "target": "t212-theory",
                      "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory212-lean-build-receipt.json"})
    cells.extend((
        {"id": "t212-cell-cylinder", "name": "signed collision-cylinder contraction", "rank": 6,
         "status": "finite-exact", "incidence": ["t212-client-collision", "t211-client-collision"],
         "fiber": fibre(receiver="SignedCollisionCylinder")},
        {"id": "t212-cell-shell", "name": "mixed shell support classifier", "rank": 7,
         "status": "finite-exact-no-filler", "incidence": ["t212-client-shells", "t211-cell-mixed-H3"],
         "fiber": fibre(receiver="mixed-shell-support", authority="boundary-only")},
        {"id": "t212-cell-context", "name": "planar context orbit and primitive complement", "rank": 8,
         "status": "finite-exact-partial", "incidence": ["t212-cell-shell", "t212-client-propagation"],
         "fiber": fibre(receiver="completed-residual-H3")},
        {"id": "t212-cell-totalizer", "name": "collision/native d4 totalizer", "rank": 8,
         "status": "finite-exact", "incidence": ["t212-cell-cylinder", "t211-cell-native-d4"],
         "fiber": fibre(receiver="collision-native-totalizer")},
        {"id": "t212-cell-horizontal-H4", "name": "horizontal rank-five obligation", "rank": 9,
         "status": "open-native-five-cell", "incidence": ["t212-cell-totalizer", "t212-client-completion"],
         "fiber": fibre(receiver="rank-five-frontier", authority="open")},
    ))
    for name, _arity, output, executor in SCHEMAS:
        routes.append({"id": "T212-SCHEMA-" + safe(name).upper(),
                       "role": "executable-search-schema", "status": "proposal-gated",
                       "evidence": executor, "route": [name, output],
                       "authority": "executable scoped client", "residual": "manual promotion required"})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T212-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": "open",
                       "evidence": "theory212-successor-ranking.json", "route": [candidate["id"]],
                       "authority": "manual synthesis", "residual": candidate["missing"]})
        residuals.append({"id": f"T212-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t212-theory", "observer": "remaining horizontal/context horn",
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
        "identifier": "Coh_poly/Theory212-collision-cylinder-mixed-shell-atlas/v1",
        "work": 21344, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory212/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "The fine occurrence fold admits an addressed integral collision cylinder with "
            "explicit kernel contraction and corrected theta lifts through TL7.  Native coarse "
            "d4 cells relift across it, preserving the completed Betti profile.  Mixed residual "
            "shells split into planar-context orbits and primitive complements of ranks eight "
            "and six; no shell is promoted without filler provenance."
        ),
        "authority": "homotopy-exact, finite contextual, and open filler/rank-five claims remain separate",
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
        deltas[name] = {"path": f"atlas-deltas/theory212/atlas/{name}.jsonl",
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
        "Lean_build_and_axioms_clean": lean["declaration_count"] >= 100 and not lean["unexpected_axioms"],
        "independent_reconstruction_exact": all(reconstruction["checks"].values()),
        "sixteen_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == 16,
        "sixteen_typed_coordinates_first_class": sum(
            row.get("lineage") == "theory212-coordinate" for row in atlas_new["nodes"]) == 16,
        "atlas_referential_integrity": True,
        "successor_alternatives_retained": ranking["alternative_paths_retained"] == 9,
        "explicit_collision_contraction_retained": reconstruction["checks"]["explicit_collision_contraction"],
        "primitive_context_complements_retained": reconstruction["checks"]["primitive_complements_exact"],
        "zero_mixed_native_promotions": reconstruction["checks"]["zero_mixed_native_promotions"],
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory212-publication-panel-v1", "theory": 212,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory212-parent-pins.json": json_bytes(pins),
        ROOT / "theory212-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory212-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory212-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory212-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory212-publication-panel.json": json_bytes(panel),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory212/grammar-manifest.json")) != \
                grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory212/atlas/manifest.json")) != \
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
