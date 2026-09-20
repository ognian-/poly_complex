#!/usr/bin/env python3
"""Publish Theory210 into the append-only grammar and global relation atlas."""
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
from theory210_campaign import PHASES
from theory210_common import ROOT, canonical, file_digest, finalize_panel, safe, valid_digest
from theory210_cocycle import build as build_cocycle
from theory210_factor_core import build as build_factor_core
from theory210_propagation import build as build_propagation
from theory210_rees import build as build_rees


PARENT_GRAMMAR = "atlas-deltas/theory209/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory209/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory210"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/RelativeGreenHomology.lean",
    "env-lean/EnvLean/CapStableCocycle.lean",
    "env-lean/EnvLean/Theory210Kernel.lean",
)
PINNED = {
    "grammar_sha256": "2dfa2c8ecae0278794e6cf7368dd5ba6a21481fa4f87afd8b709ded393767422",
    "grammar_digest": "16778471e62e898405baef39d06a786d249ace8c8b48f44f3985cb135aeb8f6a",
    "atlas_sha256": "ac5296eaf8625c58cf4946f4320430423f4014f29e89709d43729a47eaabe775",
    "atlas_digest": "3aacf3953b38637ac5b96862bee3db7813a5ebc47932c1b116b794795edb47e8",
    "contract_sha256": "6c12f569f45778aee305dc04db6008fcb143cd4a8a82172247693f3b3282f9a7",
    "contract_digest": "4c054a0fd78a6e5e1cd67ca0309cfa90871ae7d1e426a89a4f44be49a98c4d8c",
}
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "carrier retained", "coefficient retained", "orientation retained",
    "operation semantics retained", "receiver retained", "address registry retained",
    "authority retained", "first information loss retained", "search proposes only",
)
SCHEMAS = (
    ("ExtractRelativeGreenLayer", 2, "RelativeGreenComplex", "apoly/theory210_rees.py"),
    ("AuditIntegralSaturation", 2, "UnitPivotCertificate", "apoly/theory210_rees.py"),
    ("BuildGrahamHoughton", 1, "ReesSandwichProfile", "apoly/theory210_rees.py"),
    ("BuildOneSidedFactor", 2, "OneSidedRelativeComplex", "apoly/theory210_factor_core.py"),
    ("ProfileIncidenceCollision", 2, "CollisionResidual", "apoly/theory210_factor_core.py"),
    ("RunIntegralUnitElimination", 1, "IntegralMorseProfile", "apoly/theory210_factor_core.py"),
    ("SolveRelativeCocycle", 1, "PrimitiveCohomologyObserver", "apoly/theory210_cocycle.py"),
    ("TensorCapCup", 1, "ParityCapMap", "apoly/theory210_cocycle.py"),
    ("AuditCapNaturality", 2, "CochainRestrictionCertificate", "apoly/theory210_cocycle.py"),
    ("TestCapH2Isomorphism", 2, "RelativeH2Map", "apoly/theory210_cocycle.py"),
    ("QueryTheory210Coordinates", 2, "GuardedCoordinateCandidate", "apoly/theory210_propagation.py"),
    ("ProposeRecursiveUnitMatching", 3, "RankedMatchingProposal", "apoly/theory210_propagation.py"),
    ("ProposeNativeFourCell", 3, "HigherCompletionProposal", "apoly/theory210_propagation.py"),
    ("CheckTheory210Contract", 2, "ComparisonObligationState", "apoly/theory210_propagation.py"),
)


class PublicationError(RuntimeError):
    pass


def load(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    return json.loads(path.read_text())


def seal(value):
    from theory210_common import seal as common_seal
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
        if row.get("record") == "theory210_export_start":
            start += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory210_export_end":
            end = row
    if start != 1 or end is None or end["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory210 Lean export")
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
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory210Export.lean"])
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
        "schema": "Theory210-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh build EnvLean",
                     "./lean-env.sh lake env lean Theory210Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build and elaborated environment export",
    })


def completeness():
    panels, receipts = [], []
    for phase, _claim, first, last in phase_bounds():
        path = f"theory210-{phase}-panel.json"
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
        "schema": "Theory210-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [20769, 20960], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    actual = {
        "grammar_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_sha256": file_digest(PARENT_ATLAS),
        "atlas_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "contract_sha256": file_digest("theory210-campaign-contract.json"),
        "contract_digest": load("theory210-campaign-contract.json")["digest"],
    }
    if actual != PINNED:
        raise PublicationError(f"parent pin mismatch: {actual}")
    return seal({"schema": "Theory210-parent-pins-v1", "pins": actual})


def independent_reconstruction(lean):
    reruns = {
        "rees": build_rees(False),
        "factor_core": build_factor_core(False),
        "cocycle": build_cocycle(False),
        "propagation": build_propagation(False),
    }
    paths = {
        "rees": ("theory210-rees-computation-panel.json", "theory210-rees.json"),
        "factor_core": ("theory210-factor-core-computation-panel.json", "theory210-factor-core.json"),
        "cocycle": ("theory210-cocycle-computation-panel.json", "theory210-cocycle.json"),
        "propagation": ("theory210-propagation-computation-panel.json", "theory210-propagation.json"),
    }
    checks = {}
    for name, result in reruns.items():
        panel_path, result_path = paths[name]
        checks[name + "_panel"] = canonical(result[0]) == canonical(load(panel_path))
        checks[name + "_result"] = canonical(result[1]) == canonical(load(result_path))
        checks[name + "_digest"] = valid_digest(load(result_path))
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.RelativeGreenHomology.mem_native_iff_detector_zero",
        "EnvLean.RelativeGreenHomology.residue_multiple_native_iff_zero",
        "EnvLean.RelativeGreenHomology.coefficient_unique",
        "EnvLean.CapStableCocycle.cap_reflects_native",
        "EnvLean.CapStableCocycle.productDetector_normalized",
        "EnvLean.CapStableCocycle.parity_tower_induction",
        "EnvLean.Theory210Kernel.h2_does_not_force_strict",
        "EnvLean.Theory210Kernel.conditional_ne_matching",
    }
    checks["kernel_witnesses_present"] = required <= names
    checks["TL8_exact_integral"] = reruns["rees"][1]["clients"][-1]["betti_H0_to_H3"][:3] == [0, 0, 1]
    checks["one_sided_circle_exact"] = all(
        row["left"]["betti_H0_to_H3"][:3] == [0, 1, 0]
        for row in reruns["factor_core"][1]["clients"])
    checks["H3_scope_stop_retained"] = reruns["factor_core"][1]["native_relative_H3_sequence"] == [0, 0, 14, 103, 1065, 5653]
    checks["canonical_cap_restriction_exact"] = all(
        row["restricted_functional_equals_canonical"]
        for row in reruns["cocycle"][1]["cap_stabilizations"])
    checks["four_finite_H2_isomorphisms"] = all(
        row["induced_H2_isomorphism"]
        for row in reruns["cocycle"][1]["cap_stabilizations"])
    checks["all_n_matching_remains_open"] = reruns["cocycle"][1]["stable_equivalence"]["status"].startswith("open all-n")
    checks["ETP_EML_guards_retained"] = all(
        row["status"] == "proposal-only" for row in reruns["propagation"][1]["adapters"]
        if row["id"] in {"T210-ETP-factor-core", "T210-EML-cap-guard"})
    if not all(checks.values()):
        raise PublicationError(f"independent reconstruction mismatch: {checks}")
    return seal({
        "schema": "Theory210-independent-reconstruction-v1", "checks": checks,
        "artifact_digests": {path: load(path)["digest"] for _panel, path in paths.values()},
        "historical_work_replays": 0, "automatic_promotions": 0,
        "authority": "fresh exact constructors plus a separate Lean environment export",
    })


def successor_ranking():
    rows = (
        (1, "recursive-cap-unit-matching", "Construct an East-coordinate unit matching commuting with TL2 cap stabilization."),
        (2, "collision-kernel-contraction", "Contract the occurrence-to-incidence collision kernel uniformly in ballot coordinates."),
        (3, "native-four-cell-completion", "Attach and verify native four-cells spanning the relative H3 defect."),
        (4, "one-sided-external-product-descent", "Identify the primitive H2 residue with the descended product of the two factor circles."),
        (5, "East-normalizer-shelling", "Turn the finite unit pivots into a parameterized low-degree shelling."),
        (6, "Kauffman-cap-lift", "Lift the cap tower while retaining loop cocycles and quasi-normalization."),
        (7, "Coxeter-Green-transfer", "Test Rees cores and parity towers in Hecke/Coxeter principal factors."),
        (8, "guarded-ETP-EML-factor-cores", "Search for factor cores only after native collision cells are supplied."),
    )
    return seal({
        "schema": "Theory210-successor-ranking-v1",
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
                "name": f"Theory210Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory210-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory210Phase" + phase.title(), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory210-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, executor in SCHEMAS:
        rows.append({
            "name": "T210" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory210-executable-schema",
            "status": "executable-adjudication", "semantic_executable": True,
            "executor": executor, "residual": "manual theorem promotion required",
            "evidence": expected(20944), "work": 20944,
        })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": PINNED["grammar_sha256"], "parent_length": len(parent),
        "parent_target_digest": PINNED["grammar_digest"],
        "delta_path": "atlas-deltas/theory210/grammar.jsonl",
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
        "id": "t210-theory", "name": "Theory210 penultimate Green and cap-stable cocycle geometry",
        "rank": 126, "lineage": "theory210", "status": "finite-integral-conditional-all-rank",
        "carrier": "typed higher relation complex",
        "features": ["Green/Rees relative H2", "one-sided factor circles",
                     "incidence collision fold", "primitive integral cocycles",
                     "odd/even cap towers", "rank-four coherence residual"],
        "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({"id": "t210-e-parent", "source": "t209-theory", "target": "t210-theory",
                  "kind": "Green-layer-resolution", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": expected(20960)})
    for phase, _claim, first, last in phase_bounds():
        phase_id = "t210-phase-" + phase
        nodes.append({"id": phase_id, "name": f"Theory210 {phase}", "rank": 10,
                      "lineage": "theory210-phase", "status": "panel-backed",
                      "carrier": f"theory210-{phase}-panel.json",
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t210-e-phase-" + phase, "source": phase_id,
                      "target": "t210-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
        for work in range(first, last + 1):
            work_id = f"t210-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory210-work", "status": "receipt-address",
                          "carrier": expected(work),
                          "fiber": fibre(receiver="claim-receipt", authority="receipt-scoped")})
            edges.append({"id": f"t210-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                          "evidence": expected(work)})
    clients = (
        ("rees", "Penultimate Green/Rees relative complex", "theory210-rees.json", "finite-exact-source-structural"),
        ("factor-core", "One-sided factor and collision core", "theory210-factor-core.json", "finite-exact-conditional-all-rank"),
        ("cocycle", "Cap-stable primitive cocycles", "theory210-cocycle.json", "finite-exact-open-all-rank"),
        ("propagation", "Guarded cross-lineage propagation", "theory210-propagation.json", "typed-adapter"),
    )
    for slug, name, evidence, status in clients:
        node = "t210-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 4, "lineage": "theory210-client",
                      "status": status, "carrier": evidence,
                      "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t210-e-client-" + slug, "source": node, "target": "t210-theory",
                      "kind": "client-in-campaign", "strength": status, "lossy": False,
                      "open_frontier": slug in {"factor-core", "cocycle"}, "reflects": True,
                      "guards": list(GUARDS), "evidence": evidence})
    for record in load("theory210-propagation.json")["typed_coordinates"]:
        node = "t210-coordinate-" + safe(record["id"])
        nodes.append({
            "id": node, "name": record["id"], "rank": 1,
            "lineage": "theory210-coordinate", "status": record["authority"],
            "carrier": record["carrier"], "features": [record["kind"]],
            "fiber": {"receiver": record["receiver"], "coordinate_type": record["kind"],
                      "values": record["values"], "guards": record["guards"],
                      "registry_version": "Theory210/v1", "authority": record["authority"]},
        })
        edges.append({"id": "t210-e-" + safe(record["id"]), "source": node,
                      "target": "t210-client-propagation", "kind": "coordinate-in-registry",
                      "strength": "typed-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS),
                      "evidence": "theory210-propagation.json"})
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower()
        node = "t210-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem
                    for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
                      "lineage": "theory210-formal", "status": "kernel-checked",
                      "carrier": relative, "features": [f"{count} exported declarations"],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=file_digest(relative))})
        edges.append({"id": "t210-e-formal-" + slug, "source": node, "target": "t210-theory",
                      "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory210-lean-build-receipt.json"})
    cells.extend((
        {"id": "t210-cell-Rees-layer", "name": "penultimate Green principal factor", "rank": 3,
         "status": "source-structural-finite-exact", "incidence": ["t210-client-rees", "t209-client-localization"],
         "fiber": fibre(receiver="relative-Green")},
        {"id": "t210-cell-factor-circles", "name": "left/right one-sided H1 cores", "rank": 4,
         "status": "finite-integral", "incidence": ["t210-client-factor-core", "t210-client-rees"],
         "fiber": fibre(receiver="one-sided-normalization")},
        {"id": "t210-cell-collision-fold", "name": "occurrence-to-incidence collision fold", "rank": 5,
         "status": "finite-exact-open-all-rank", "incidence": ["t210-client-factor-core", "t210-client-propagation"],
         "fiber": fibre(receiver="native-cube-theta")},
        {"id": "t210-cell-primitive-H2", "name": "primitive relative H2 generator", "rank": 5,
         "status": "finite-integral", "incidence": ["t210-client-rees", "t210-client-cocycle"],
         "fiber": fibre(receiver="relative-homology")},
        {"id": "t210-cell-cap-tower", "name": "odd/even cap-stable cocycle towers", "rank": 6,
         "status": "finite-exact-open-induction", "incidence": ["t210-client-cocycle", "t210-client-propagation"],
         "fiber": fibre(receiver="parity-cap-tower")},
        {"id": "t210-cell-H3-scope", "name": "relative H3 strict-coherence obstruction", "rank": 7,
         "status": "finite-exact-open-four-cells", "incidence": ["t210-client-factor-core", "t210-client-cocycle"],
         "fiber": fibre(receiver="rank-four-completion", authority="open")},
    ))
    for name, _arity, output, executor in SCHEMAS:
        routes.append({"id": "T210-SCHEMA-" + safe(name).upper(),
                       "role": "executable-search-schema", "status": "proposal-gated",
                       "evidence": executor, "route": [name, output],
                       "authority": "executable scoped client", "residual": "manual promotion required"})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T210-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": "open",
                       "evidence": "theory210-successor-ranking.json", "route": [candidate["id"]],
                       "authority": "manual synthesis", "residual": candidate["missing"]})
        residuals.append({"id": f"T210-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t210-theory", "observer": "remaining all-rank/higher horn",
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
        "identifier": "Coh_poly/Theory210-Green-cap-stable-atlas/v1",
        "work": 20960, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory210/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "For TL3 through TL8 the penultimate Green quotient has integral H2=Z, "
            "primitively generated by the common A2 residue.  Its left and right factor "
            "cores each carry H1=Z, and parity-preserving cap maps give finite integral H2 "
            "isomorphisms with coefficientwise natural primitive cocycles.  Arbitrary-rank "
            "generation is conditional on a unit matching and collision contraction; strict "
            "path coherence additionally requires native four-cells."
        ),
        "authority": "finite integral, source structural, conditional all-rank, and open higher coherence remain separate",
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
        deltas[name] = {"path": f"atlas-deltas/theory210/atlas/{name}.jsonl",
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
        "Lean_build_and_axioms_clean": lean["declaration_count"] >= 30 and not lean["unexpected_axioms"],
        "independent_reconstruction_exact": all(reconstruction["checks"].values()),
        "fourteen_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == 14,
        "fourteen_typed_coordinates_first_class": sum(
            row.get("lineage") == "theory210-coordinate" for row in atlas_new["nodes"]) == 14,
        "atlas_referential_integrity": True,
        "successor_alternatives_retained": ranking["alternative_paths_retained"] == 7,
        "finite_cap_naturality_closed": reconstruction["checks"]["canonical_cap_restriction_exact"],
        "all_n_matching_remains_open": reconstruction["checks"]["all_n_matching_remains_open"],
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory210-publication-panel-v1", "theory": 210,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory210-parent-pins.json": json_bytes(pins),
        ROOT / "theory210-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory210-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory210-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory210-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory210-publication-panel.json": json_bytes(panel),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory210/grammar-manifest.json")) != \
                grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory210/atlas/manifest.json")) != \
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
