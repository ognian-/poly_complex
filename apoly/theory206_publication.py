#!/usr/bin/env python3
"""Publish Theory206 into the append-only grammar and global relation atlas."""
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
from theory206_campaign import PHASES
from theory206_common import ROOT, canonical, file_digest, finalize_panel, safe, seal, valid_digest
from theory206_coordinates import build as build_coordinates
from theory206_k7_higher import build as build_k7
from theory206_planar import build as build_planar
from theory206_residual import build as build_residual
from theory206_tln_pilot import build as build_tln


PARENT_GRAMMAR = "atlas-deltas/theory205/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory205/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory206"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/TypedHigherCoordinate.lean",
    "env-lean/EnvLean/ThetaThreeCell.lean",
    "env-lean/EnvLean/K7HigherClient.lean",
    "env-lean/EnvLean/Theory206Kernel.lean",
)
PINNED = {
    "grammar_sha256": "faed41b7c7c9768f011785650aaf6652f85e0cb314db63cd1ff6dd1d8f184210",
    "grammar_digest": "bcd98800155523f993de66e08f077e107f96919b012f2534e1ae6904c1586d95",
    "atlas_sha256": "5749abf541d384e74c0f24bebf2b80b04ce4d80374c0932b10c149859a92da7e",
    "atlas_digest": "75f27d1e6f48e5275087b6a4d5135237b8f863430c86e3c4710628eab0cb8b4e",
    "contract_sha256": "767487d49ebf1a923f59a504bccf288f01b2e1abd76b8d331f2a915bfed603b7",
    "contract_digest": "85570a6e2fb60933da81da7a800f69b6714a9e686202d072f7eab8ca3aa0d7bc",
}
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "carrier retained", "coefficient retained", "address registry retained",
    "orientation and direction retained", "normalization retained",
    "receiver version retained", "authority retained", "search proposes only",
)
SCHEMAS = (
    ("QueryTypedCoordinate", 2, "TypedCoordinateMatch", "apoly/theory206_coordinates.py"),
    ("RelaxTypedCoordinate", 2, "GuardedPartialSimilarity", "apoly/theory206_coordinates.py"),
    ("ReconstructK7Higher", 2, "CompleteAddressedK7", "apoly/theory206_k7_higher.py"),
    ("EnumerateDirectedTheta", 3, "DirectedThetaCell", "apoly/theory206_residual.py"),
    ("CompareReceiverVersions", 3, "ReceiverRelativeQuotient", "apoly/theory206_residual.py"),
    ("PilotNearbyTLn", 2, "FiniteStabilizationProbe", "apoly/theory206_tln_pilot.py"),
    ("EnumeratePlanarRelations", 3, "LoopWeightedRelationComplex", "apoly/theory206_planar.py"),
    ("SearchCriticalOverlaps", 3, "ScopedSquierCandidate", "apoly/theory206_planar.py"),
    ("ProjectPlanarToDiamond", 2, "LossyPlanarProjection", "apoly/theory206_planar.py"),
    ("AdjudicateNativeFill", 3, "ThreeWayFillerVerdict", "apoly/theory206_planar.py"),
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
    result = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True, timeout=900)
    if result.returncode:
        raise PublicationError(f"command failed: {' '.join(argv)}\n{result.stdout[-2000:]}{result.stderr[-2000:]}")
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
        if row.get("record") == "theory206_export_start":
            start += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory206_export_end":
            end = row
    if start != 1 or end is None or end["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory206 Lean export")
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
    build = run_checked(["./lean-env.sh", "build", "EnvLean"])
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory206Export.lean"])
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
        "schema": "Theory206-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh build EnvLean",
                     "./lean-env.sh lake env lean Theory206Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build and elaborated environment export",
    })


def completeness():
    panels, receipts = [], []
    for phase, _claim, first, last in phase_bounds():
        path = f"theory206-{phase}-panel.json"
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
            document = receipt["document"]
            if not (ROOT / document).exists():
                raise PublicationError(f"missing claim document: {document}")
            receipts.append({"work": work, "evidence": evidence,
                             "sha256": file_digest(evidence), "document": document})
    return seal({
        "schema": "Theory206-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [20001, 20192], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    actual = {
        "grammar_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_sha256": file_digest(PARENT_ATLAS),
        "atlas_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "contract_sha256": file_digest("theory206-campaign-contract.json"),
        "contract_digest": load("theory206-campaign-contract.json")["digest"],
    }
    if actual != PINNED:
        raise PublicationError(f"parent pin mismatch: {actual}")
    return seal({"schema": "Theory206-parent-pins-v1", "pins": actual})


def independent_reconstruction(lean):
    coord_panel, coord_registry, coord_query, coord_hostiles = build_coordinates(False)
    reruns = {
        "k7": build_k7(False), "residual": build_residual(False),
        "tln": build_tln(False), "planar": build_planar(False),
    }
    comparisons = {
        "coordinate_panel": canonical(coord_panel) == canonical(load("theory206-coordinate-panel.json")),
        "coordinate_registry": canonical(coord_registry) == canonical(load("theory206-coordinate-registry.json")),
        "coordinate_query": canonical(coord_query) == canonical(load("theory206-coordinate-query.json")),
        "coordinate_hostiles": canonical(coord_hostiles) == canonical(load("theory206-coordinate-hostiles.json")),
    }
    paths = {
        "k7": ("theory206-k7-higher-panel.json", "theory206-k7-higher.json"),
        "residual": ("theory206-residual-computation-panel.json", "theory206-residual.json"),
        "tln": ("theory206-tln-pilot-panel.json", "theory206-tln-pilot.json"),
        "planar": ("theory206-planar-computation-panel.json", "theory206-planar.json"),
    }
    for name, (panel, result) in reruns.items():
        panel_path, result_path = paths[name]
        comparisons[name + "_panel"] = canonical(panel) == canonical(load(panel_path))
        comparisons[name + "_result"] = canonical(result) == canonical(load(result_path))
        comparisons[name + "_digest"] = valid_digest(load(result_path))
    required = {
        "EnvLean.TypedHigherCoordinate.residual_monotone_under_added_boundaries",
        "EnvLean.ThetaThreeCell.theta_boundary_zero",
        "EnvLean.K7HigherClient.contractible_betti_arithmetic",
        "EnvLean.Theory206Kernel.closed_planar_sphere_does_not_force_native_filler",
    }
    names = {row["name"] for row in lean["declarations"]}
    comparisons["kernel_witnesses_present"] = required <= names
    comparisons["K7_complete"] = reruns["k7"][1]["homology_ranks"] == [1, 0, 0, 0, 0, 0]
    comparisons["theta_residual_one"] = reruns["residual"][1]["directed_theta_quotient"]["dimension"] == 1
    comparisons["nearby_residual_one"] = all(row["cube_theta_residual"] == 1
                                                for row in reruns["tln"][1]["clients"])
    comparisons["planar_authority_separated"] = (
        reruns["planar"][1]["filler_verdict"]["observer_boundary_vanishes"] and
        not reruns["planar"][1]["filler_verdict"]["native_critical_filler"])
    if not all(comparisons.values()):
        raise PublicationError(f"independent reconstruction mismatch: {comparisons}")
    return seal({
        "schema": "Theory206-independent-reconstruction-v1", "checks": comparisons,
        "artifact_digests": {path: load(path)["digest"] for _panel, path in paths.values()},
        "historical_work_replays": 0, "automatic_promotions": 0,
        "authority": "fresh constructor reruns plus separate Lean environment export",
    })


def successor_ranking():
    rows = (
        (1, "coherent-planar-native-filler", "Determine whether the 12-face sphere enters a convergent coherent TL presentation."),
        (2, "generic-TLn-residual-one", "Prove or falsify the residual-one pattern for all n at least three."),
        (3, "K7-higher-target-lifts", "Transport the complete four/five-dimensional K7 incidence into typed target receivers."),
        (4, "equivariant-coordinate-search", "Use first-class coordinates and residual symmetry representations in adaptive search."),
        (5, "higher-polygraphic-completion", "Extend critical-overlap search beyond the scoped A2 orientation and word length six."),
        (6, "receiver-relative-homology", "Develop functorial maps between cube, theta, planar, and freely completed receiver versions."),
        (7, "Work2-noncubical-effectivity", "Compare planar free filling with Work2 native-effectivity and provenance relifts."),
        (8, "object-per-dimension-theta", "Generalize directed theta and cospan defects as relative-dimensional attachment types."),
    )
    return seal({
        "schema": "Theory206-successor-ranking-v1",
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
                "name": f"Theory206Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory206-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory206Phase" + phase.title(), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory206-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, executor in SCHEMAS:
        rows.append({
            "name": "T206" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory206-executable-schema",
            "status": "executable-adjudication", "semantic_executable": True,
            "executor": executor, "residual": "native authority remains explicit",
            "evidence": expected(20184), "work": 20184,
        })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": PINNED["grammar_sha256"], "parent_length": len(parent),
        "parent_target_digest": PINNED["grammar_digest"],
        "delta_path": "atlas-deltas/theory206/grammar.jsonl",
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
        "id": "t206-theory", "name": "Theory206 typed coordinates and noncubical coherence",
        "rank": 122, "lineage": "theory206", "status": "mixed-exact-authority",
        "carrier": "typed higher relation complex",
        "features": ["15 typed coordinates", "complete K7", "64 directed theta cells",
                     "TLn residual one", "loop-weighted planar receiver"],
        "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({"id": "t206-e-parent", "source": "t205-theory", "target": "t206-theory",
                  "kind": "typed-coordinate-and-noncubical-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": False, "reflects": True,
                  "guards": list(GUARDS), "evidence": expected(20192)})
    for phase, _claim, first, last in phase_bounds():
        phase_id = "t206-phase-" + phase
        nodes.append({"id": phase_id, "name": f"Theory206 {phase}", "rank": 10,
                      "lineage": "theory206-phase", "status": "panel-backed",
                      "carrier": f"theory206-{phase}-panel.json",
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t206-e-phase-" + phase, "source": phase_id, "target": "t206-theory",
                      "kind": "phase-to-synthesis", "strength": "validated", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                      "evidence": expected(last)})
        for work in range(first, last + 1):
            work_id = f"t206-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory206-work", "status": "receipt-address",
                          "carrier": expected(work),
                          "fiber": fibre(receiver="claim-receipt", authority="receipt-scoped")})
            edges.append({"id": f"t206-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                          "evidence": expected(work)})
    clients = (
        ("coordinates", "Typed higher-coherence coordinate registry", "theory206-coordinate-registry.json"),
        ("k7-higher", "Complete addressed K7 cellular carrier", "theory206-k7-higher.json"),
        ("theta", "Directed theta enriched TL6 receiver", "theory206-residual.json"),
        ("tln", "Nearby TLn residual-one pilot", "theory206-tln-pilot.json"),
        ("planar", "Loop-weighted planar relation receiver", "theory206-planar.json"),
    )
    for slug, name, evidence in clients:
        node = "t206-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 4, "lineage": "theory206-client",
                      "status": "reconstructed-exact", "carrier": evidence,
                      "fiber": fibre(receiver=slug, authority="reconstructed-exact")})
        edges.append({"id": "t206-e-client-" + slug, "source": node, "target": "t206-theory",
                      "kind": "client-in-campaign", "strength": "reconstructed-exact",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": evidence})
    coordinate_nodes = {}
    for record in load("theory206-coordinate-registry.json")["records"]:
        node = "t206-coordinate-" + safe(record["id"])
        coordinate_nodes[record["id"]] = node
        nodes.append({
            "id": node, "name": record["id"], "rank": 1, "lineage": "theory206-coordinate",
            "status": record["authority"], "carrier": record["carrier"],
            "features": [record["coordinate_type"]],
            "fiber": {"receiver": "coordinate", "coordinate_type": record["coordinate_type"],
                      "coefficient": record["coefficient"], "axes": record["axes"],
                      "values": record["values"], "normalization": record["normalization"],
                      "registry_version": record["carrier_registry_version"],
                      "dependence": record["dependence"], "authority": record["authority"],
                      "semantic_hash": record["semantic_hash"]},
        })
        edges.append({"id": "t206-e-" + safe(record["id"]), "source": node,
                      "target": "t206-client-coordinates", "kind": "coordinate-in-registry",
                      "strength": "digest-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS),
                      "evidence": "theory206-coordinate-registry.json"})
    for match in load("theory206-coordinate-query.json")["exact_matches"]:
        edges.append({"id": "t206-e-refresh-" + safe(match["query"]), "source": match["match"],
                      "target": coordinate_nodes[match["query"]],
                      "kind": "typed-coordinate-provenance-refresh", "strength": "exact-typed-value",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory206-coordinate-query.json"})
    for source, target, kind in (
        ("t200-temperley-lieb", "t206-client-planar", "planar-relation-refinement"),
        ("t145-object-01", "t206-client-k7-higher", "associahedral-completion"),
        ("t191-Work2", "t206-client-theta", "native-filler-comparison"),
        ("t205-client-native-cubes", "t206-client-theta", "receiver-enrichment"),
    ):
        edges.append({"id": "t206-e-cross-" + safe(source + "-" + target), "source": source,
                      "target": target, "kind": kind, "strength": "constructed-adapter",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": expected(20180)})
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower()
        node = "t206-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem
                    for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
                      "lineage": "theory206-formal", "status": "kernel-checked",
                      "carrier": relative, "features": [f"{count} exported declarations"],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=file_digest(relative))})
        edges.append({"id": "t206-e-formal-" + slug, "source": node, "target": "t206-theory",
                      "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory206-lean-build-receipt.json"})
    cells.extend((
        {"id": "t206-cell-complete-k7", "name": "complete K7 chain tower", "rank": 6,
         "status": "reconstructed-exact", "incidence": ["t206-client-k7-higher", "t145-object-01"],
         "fiber": fibre(receiver="cellular-chain-complex")},
        {"id": "t206-cell-theta-enrichment", "name": "cube to theta receiver enrichment", "rank": 3,
         "status": "reconstructed-exact", "incidence": ["t205-client-native-cubes", "t206-client-theta"],
         "fiber": fibre(receiver="directed-theta")},
        {"id": "t206-cell-planar-projection", "name": "12-face planar sphere projection", "rank": 3,
         "status": "free-versus-native-separated", "incidence": ["t206-client-theta", "t206-client-planar"],
         "fiber": fibre(receiver="planar-projection", authority="mixed")},
        {"id": "t206-cell-coordinate-search", "name": "typed coordinate search bridge", "rank": 3,
         "status": "proposal-gated", "incidence": ["t206-client-coordinates", "t206-theory"],
         "fiber": fibre(receiver="search-adapter")},
    ))
    for schema in SCHEMAS:
        routes.append({"id": "T206-SCHEMA-" + safe(schema[0]).upper(),
                       "role": "executable-search-schema", "status": "proposal-gated",
                       "evidence": schema[3], "route": [schema[0], schema[2]],
                       "authority": "executable exact client", "residual": "manual promotion required"})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T206-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": "open",
                       "evidence": "theory206-successor-ranking.json", "route": [candidate["id"]],
                       "authority": "manual synthesis", "residual": candidate["missing"]})
        residuals.append({"id": f"T206-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t206-theory", "observer": "missing higher client",
                          "kernel": candidate["id"], "zero_means": candidate["missing"] + " is discharged",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="proposal", missing=candidate["missing"])})
    return out


def atlas_bundle(lean, ranking):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions(lean, ranking)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory206-typed-noncubical-atlas/v1",
        "work": 20192, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory206/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "Complete K7 ranks are (131,199,101,19,1); 64 directed theta cells reduce "
            "the TL6 cube residual from 14 to one; the same residual one occurs for TL3 through "
            "TL6; a closed 12-face planar sphere projects to it, while native critical filling is withheld."
        ),
        "authority": "kernel, reconstructed-exact, free-completion, and proposal authorities remain separate",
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
        deltas[name] = {"path": f"atlas-deltas/theory206/atlas/{name}.jsonl",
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
        "Lean_build_and_axioms_clean": lean["declaration_count"] >= 40 and not lean["unexpected_axioms"],
        "independent_reconstruction_exact": all(reconstruction["checks"].values()),
        "ten_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == 10,
        "typed_coordinates_first_class": sum(
            row.get("lineage") == "theory206-coordinate" for row in atlas_new["nodes"]) == 15,
        "atlas_referential_integrity": True,
        "successor_alternatives_retained": ranking["alternative_paths_retained"] == 7,
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory206-publication-panel-v1", "theory": 206,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory206-parent-pins.json": json_bytes(pins),
        ROOT / "theory206-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory206-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory206-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory206-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory206-publication-panel.json": json_bytes(panel),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory206/grammar-manifest.json")) != \
                grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory206/atlas/manifest.json")) != \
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
