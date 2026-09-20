#!/usr/bin/env python3
"""Publish Theory215 into the append-only grammar and global relation atlas."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from fractions import Fraction as Q
from pathlib import Path

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory215_campaign import PHASES
from theory215_common import ROOT, canonical, file_digest, finalize_panel, safe, seal, valid_digest
from theory215_fox import build as build_fox
from theory215_h4 import build as build_h4
from theory215_highrank import build as build_highrank
from theory215_jones import build as build_jones
from theory215_propagation import build as build_propagation
from theory215_subfactor import build as build_subfactor
from theory215_tlj import build as build_tlj


PARENT_GRAMMAR = "atlas-deltas/theory214/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory214/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory215"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/ContextThetaDiamond.lean",
    "env-lean/EnvLean/FoxTailBound.lean",
    "env-lean/EnvLean/PlanarTraceSpectral.lean",
    "env-lean/EnvLean/Theory215Kernel.lean",
)
PINNED = {
    "grammar_sha256": "2d1a3229727279fd90b52aa6b26168d751f5021d3e9b537517ce645e2efd2541",
    "grammar_digest": "6581ea465dbd46ff2f754e338b881671748b48fdb22a3e3a3a9245f58a1cc1ba",
    "atlas_sha256": "31f86830a46c80947a1b7514e7290fe9c6dc3fe90221c8db856d1fb639b9614c",
    "atlas_digest": "2a3cd0a1686c84b94e081ada28ceba925005f77d69a9b8a0e07221ca85f254b7",
    "contract_sha256": "27f07cfce88c568019c8dfd17725a2358484b4cffa62106c89d872d7cef617e1",
    "contract_digest": "5ada2eeb9673e9c386e7952a7d365c11ff365bbc29bb405f4232238f759b593e",
    "parent_panel_sha256": "328b795f56b6168f33caeac7f142549775869bbd4e21db1541a5917a51ef55d1",
    "parent_panel_digest": "af3ace11c5caa301215704bb274ca87fc392630d55265376c3e4c097e2f65a10",
}
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "carrier retained", "coefficient retained", "orientation retained",
    "occurrence multiplicity retained", "convention retained", "Log branch retained",
    "contour chamber retained", "receiver retained", "authority retained",
    "first information loss retained", "search proposes only",
)
SCHEMAS = (
    ("StratifyPrimitiveH4", 2, "ProvenanceResolvedH4", "apoly/theory215_h4.py"),
    ("ConstructContextThetaDiamond", 2, "NativeContextThetaDiamond", "apoly/theory215_h4.py"),
    ("ProbeRankSeven", 2, "RankSevenAvailability", "apoly/theory215_highrank.py"),
    ("IterateThetaProduct", 2, "ThetaProductSchema", "apoly/theory215_highrank.py"),
    ("IterateContextProduct", 2, "ContextDiamondProductSchema", "apoly/theory215_highrank.py"),
    ("BuildRationalFoxH", 2, "RationalSlopeFoxH", "apoly/theory215_fox.py"),
    ("StratifyAffinePoleWalls", 2, "RationalPoleArrangement", "apoly/theory215_fox.py"),
    ("CertifyGammaHalfTail", 2, "CertifiedContourTail", "apoly/theory215_fox.py"),
    ("BudgetContourError", 2, "AuthoritySplitContourBudget", "apoly/theory215_fox.py"),
    ("BuildTLJHalflineMeasure", 2, "TLJPrincipalGraphMeasure", "apoly/theory215_tlj.py"),
    ("ReconstructCatalanMoments", 2, "CatalanMomentProfile", "apoly/theory215_tlj.py"),
    ("ComputeTLJMellin", 2, "TLJGammaRatio", "apoly/theory215_tlj.py"),
    ("BuildPointedTubeResolution", 2, "PointedTubePeriodicComplex", "apoly/theory215_subfactor.py"),
    ("ConvolveTubeColors", 2, "TwoColorTubeSpectrum", "apoly/theory215_subfactor.py"),
    ("CompareFussL2", 3, "GuardedFussComparison", "apoly/theory215_subfactor.py"),
    ("SeparateMarkovEnergy", 2, "PlanarDualObserver", "apoly/theory215_jones.py"),
    ("ComputeTLDifferenceMeasure", 2, "TLDifferenceAtoms", "apoly/theory215_jones.py"),
    ("SaturateTheory215Adapters", 2, "GuardedAdapterClosure", "apoly/theory215_propagation.py"),
    ("QueryTypedCoordinates", 2, "GuardedCoordinateCandidate", "apoly/theory215_propagation.py"),
    ("RankTheory215Successor", 2, "RankedFrontier", "apoly/theory215_publication.py"),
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
        if row.get("record") == "theory215_export_start":
            start += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory215_export_end":
            end = row
    if start != 1 or end is None or end["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory215 Lean export")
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
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory215Export.lean"])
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
        "schema": "Theory215-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh build EnvLean",
                     "./lean-env.sh lake env lean Theory215Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build and elaborated environment export",
    })


def completeness():
    panels, receipts = [], []
    for phase, _claim, first, last in phase_bounds():
        path = f"theory215-{phase}-panel.json"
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
        "schema": "Theory215-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [21793, 22048], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    actual = {
        "grammar_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_sha256": file_digest(PARENT_ATLAS),
        "atlas_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "contract_sha256": file_digest("theory215-campaign-contract.json"),
        "contract_digest": load("theory215-campaign-contract.json")["digest"],
        "parent_panel_sha256": file_digest("theory214-closure-panel.json"),
        "parent_panel_digest": load("theory214-closure-panel.json")["digest"],
    }
    if actual != PINNED:
        raise PublicationError(f"parent pin mismatch: {actual}")
    return seal({"schema": "Theory215-parent-pins-v1", "pins": actual})


def independent_reconstruction(lean):
    reruns = {
        "h4": build_h4(False), "highrank": build_highrank(False),
        "fox": build_fox(False), "tlj": build_tlj(False),
        "subfactor": build_subfactor(False), "jones": build_jones(False),
        "propagation": build_propagation(False),
    }
    paths = {
        "h4": ("theory215-contextual-theta-H4-computation-panel.json", "theory215-contextual-theta-H4.json"),
        "highrank": ("theory215-high-rank-computation-panel.json", "theory215-high-rank.json"),
        "fox": ("theory215-fox-computation-panel.json", "theory215-fox-analytic.json"),
        "tlj": ("theory215-tlj-computation-panel.json", "theory215-tlj-spectral.json"),
        "subfactor": ("theory215-subfactor-computation-panel.json", "theory215-subfactor-pilot.json"),
        "jones": ("theory215-jones-computation-panel.json", "theory215-jones-dual-observer.json"),
        "propagation": ("theory215-propagation-computation-panel.json", "theory215-propagation.json"),
    }
    checks = {}
    for name, result in reruns.items():
        panel_path, result_path = paths[name]
        checks[name + "_panel"] = canonical(result[0]) == canonical(load(panel_path))
        checks[name + "_result"] = canonical(result[1]) == canonical(load(result_path))
        checks[name + "_digest"] = valid_digest(load(result_path))
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.ContextThetaDiamond.tl7_rank_reduction",
        "EnvLean.ContextThetaDiamond.strata_partition",
        "EnvLean.ContextThetaDiamond.contextual_product_count",
        "EnvLean.FoxTailBound.exponentialTail_decreases",
        "EnvLean.FoxTailBound.quadrature_ne_tail",
        "EnvLean.PlanarTraceSpectral.different_Mellin_threshold",
        "EnvLean.PlanarTraceSpectral.periodic_comp_minus_plus",
        "EnvLean.PlanarTraceSpectral.tl3_witness_energy_positive",
        "EnvLean.Theory215Kernel.residual_partition",
        "EnvLean.Theory215Kernel.search_does_not_promote",
    }
    checks["kernel_witnesses_present"] = required <= names
    checks["H4_twelve_to_seven"] = reruns["h4"][1]["primitive_H4"]["after"] == 7
    checks["rank_seven_absent_in_tested_clients"] = all(
        row["rank_seven_cartesian_cells"] == 0 for row in reruns["highrank"][1]["rank_seven_availability"])
    checks["Fox_tail_certified"] = all(row["finite"] for row in reruns["fox"][1]["tail_certificate_family"])
    checks["TLJ_Mellin_within_tolerance"] = max(
        row["absolute_error"] for row in reruns["tlj"][1]["packet"]["Mellin"]["pilots"]) < 2e-5
    checks["tube_internal_exact"] = reruns["subfactor"][1]["pointed_periodic_tube_complex"]["internal_homology"] == 0
    checks["Markov_energy_exact"] = reruns["jones"][1]["TL3_exact_core"]["positive_energy"] == Q(3, 2)
    checks["adapter_fixed_point_exact"] = (
        reruns["propagation"][1]["fixed_point"]["fixed_point"] and
        len(reruns["propagation"][1]["fixed_point"]["steps"]) == 14)
    checks["search_keeps_manual_authority"] = all(
        result[1]["automatic_promotions"] == 0 for result in reruns.values())
    if not all(checks.values()):
        raise PublicationError(f"independent reconstruction mismatch: {checks}")
    return seal({
        "schema": "Theory215-independent-reconstruction-v1", "checks": checks,
        "artifact_digests": {path: load(path)["digest"] for _panel, path in paths.values()},
        "historical_work_replays": 0, "automatic_promotions": 0,
        "authority": "fresh exact/numerical constructors plus a separate Lean environment export",
    })


def successor_ranking():
    rows = (
        (1, "composite-context-theta-totalizers", "Construct or obstruct the four globally closed ten-facet H4 shells by subdivided context-cell fibrations."),
        (2, "alternating-Fuss-native-tube", "Build a genuine Bisch-Jones Fuss-Catalan tube/bar complex and recover its 1/sqrt(5) zero atom internally."),
        (3, "principal-graph-tube-comparison", "Construct the guarded comparison functor separating graph-root and tube-canonical spectral measures."),
        (4, "theta-tetrahedron-native-totalizer", "Find a native constructor or obstruction for the distinct eight-facet theta-tetrahedral shell."),
        (5, "relative-only-H4-relift", "Explain the three deep-boundary defects and test corrected global relifts."),
        (6, "arbitrary-slope-Fox-tail-estimates", "Extend certified Gamma-half tails to general rational-slope Fox H packets."),
        (7, "operator-Mellin-tube-calculus", "Lift finite tube spectral packets to guarded operator-valued Mellin inversion."),
        (8, "Fuss-Jones-dual-observers", "Compare Markov closure, annular sector, and tube spectra on one non-pointed standard invariant."),
        (9, "all-rank-context-fibration", "State and prove a parameterized Grothendieck theta-fibration constructor theorem."),
        (10, "rank-eight-availability", "Move beyond the TL7 commuting-width ceiling without treating finite absence as obstruction."),
        (11, "pole-wall-sheaf-monodromy", "Globalize rational collision chambers with branch and contour transport."),
        (12, "spectral-edge-universality", "Classify Mellin thresholds from general non-atomic edge exponents and multiplicities."),
        (13, "path-integral-planar-Mellin", "Test a planar transfer kernel as a Mellin-Barnes path-integral receiver."),
        (14, "abductive-adapter-recursion", "Use the new fibred constructor and dual observers to propose further cross-lineage adapters."),
    )
    return seal({
        "schema": "Theory215-successor-ranking-v1",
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
                "name": f"Theory215Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory215-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory215Phase" + phase.title(), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory215-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, executor in SCHEMAS:
        rows.append({
            "name": "T215" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory215-executable-schema",
            "status": "executable-adjudication", "semantic_executable": True,
            "executor": executor, "residual": "manual theorem promotion required",
            "evidence": expected(22036), "work": 22036,
        })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": PINNED["grammar_sha256"], "parent_length": len(parent),
        "parent_target_digest": PINNED["grammar_digest"],
        "delta_path": "atlas-deltas/theory215/grammar.jsonl",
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
        "id": "t215-theory", "name": "Theory215 contextual H4 and planar spectral synthesis",
        "rank": 131, "lineage": "theory215", "status": "native-exact-analytic-source-separated",
        "carrier": "typed higher relation complex",
        "features": ["contextual theta diamonds", "H4 provenance strata", "rank-seven probe",
                     "rational-slope Fox H", "certified contour tails", "TLJ Catalan spectrum",
                     "pointed tube resolution", "Jones/spectral dual observers", "guarded adapter closure"],
        "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({"id": "t215-e-parent", "source": "t214-theory", "target": "t215-theory",
                  "kind": "contextual-planar-spectral-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": expected(22048)})
    for phase, _claim, first, last in phase_bounds():
        phase_id = "t215-phase-" + phase
        nodes.append({"id": phase_id, "name": f"Theory215 {phase}", "rank": 10,
                      "lineage": "theory215-phase", "status": "panel-backed",
                      "carrier": f"theory215-{phase}-panel.json",
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t215-e-phase-" + phase, "source": phase_id,
                      "target": "t215-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
        for work in range(first, last + 1):
            work_id = f"t215-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory215-work", "status": "receipt-address",
                          "carrier": expected(work),
                          "fiber": fibre(receiver="claim-receipt", authority="receipt-scoped")})
            edges.append({"id": f"t215-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                          "evidence": expected(work)})
    clients = (
        ("h4", "Contextual theta H4 completion", "theory215-contextual-theta-H4.json", "native-integral-exact"),
        ("highrank", "High-rank fibred product recursion", "theory215-high-rank.json", "finite-exact-formal"),
        ("fox", "Rational-slope Fox H analytic maturation", "theory215-fox-analytic.json", "exact-analytic-numerical-separated"),
        ("tlj", "TLJ A-infinity Catalan spectrum", "theory215-tlj-spectral.json", "exact-client-source-guarded"),
        ("subfactor", "Pointed tube and Fuss comparison", "theory215-subfactor-pilot.json", "native-source-separated"),
        ("jones", "Jones and spectral dual observer", "theory215-jones-dual-observer.json", "finite-exact"),
        ("propagation", "Theory215 guarded adapter closure", "theory215-propagation.json", "executable-proposal-gated"),
    )
    for slug, name, evidence, status in clients:
        node = "t215-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 5, "lineage": "theory215-client",
                      "status": status, "carrier": evidence,
                      "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t215-e-client-" + slug, "source": node, "target": "t215-theory",
                      "kind": "client-in-campaign", "strength": status, "lossy": False,
                      "open_frontier": True, "reflects": True, "guards": list(GUARDS),
                      "evidence": evidence})
    for record in load("theory215-propagation.json")["typed_coordinates"]:
        node = "t215-coordinate-" + safe(record["type"])
        nodes.append({
            "id": node, "name": record["type"], "rank": 1,
            "lineage": "theory215-coordinate", "status": record["authority"],
            "carrier": record["carrier"], "features": [record["grading"]],
            "fiber": {"receiver": "typed-coordinate", "coordinate_type": record["type"],
                      "values": record["values"], "guards": record["guards"],
                      "registry_version": "Theory215-v1",
                      "authority": record["authority"]},
        })
        edges.append({"id": "t215-e-" + safe(record["type"]), "source": node,
                      "target": "t215-client-propagation", "kind": "coordinate-in-registry",
                      "strength": "typed-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": "theory215-propagation.json"})
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower()
        node = "t215-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
                      "lineage": "theory215-formal", "status": "kernel-checked",
                      "carrier": relative, "features": [f"{count} exported declarations"],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=file_digest(relative))})
        edges.append({"id": "t215-e-formal-" + slug, "source": node, "target": "t215-theory",
                      "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory215-lean-build-receipt.json"})
    cells.extend((
        {"id": "t215-cell-context-H4", "name": "contextual theta-diamond completion", "rank": 12,
         "status": "native-integral-exact", "incidence": ["t215-client-h4", "t214-client-ranksix"],
         "fiber": fibre(receiver="contextual-H4")},
        {"id": "t215-cell-H4-strata", "name": "native/global/relative H4 provenance trichotomy", "rank": 11,
         "status": "finite-exact", "incidence": ["t215-client-h4"],
         "fiber": fibre(receiver="H4-provenance")},
        {"id": "t215-cell-Fox-tail", "name": "rational Fox pole and certified tail packet", "rank": 12,
         "status": "exact-and-analytic-bound", "incidence": ["t215-client-fox", "t214-client-residue"],
         "fiber": fibre(receiver="Fox-analytic")},
        {"id": "t215-cell-TLJ-measure", "name": "TLJ Catalan shifted-semicircle packet", "rank": 12,
         "status": "exact-principal-graph-client", "incidence": ["t215-client-tlj", "t214-client-spectral"],
         "fiber": fibre(receiver="TLJ-principal-graph")},
        {"id": "t215-cell-tube-periodic", "name": "pointed tube periodic Hilbert complex", "rank": 12,
         "status": "native-exact", "incidence": ["t215-client-subfactor", "t215-cell-TLJ-measure"],
         "fiber": fibre(receiver="tube-canonical")},
        {"id": "t215-cell-Jones-dual", "name": "Markov and spectral dual observer", "rank": 12,
         "status": "finite-exact", "incidence": ["t215-client-jones", "t215-cell-tube-periodic"],
         "fiber": fibre(receiver="planar-dual-observer")},
        {"id": "t215-cell-Fuss-port", "name": "guarded alternating Fuss tube port", "rank": 12,
         "status": "native-control-source-scoped-target", "incidence": ["t215-client-subfactor", "t215-cell-Jones-dual"],
         "fiber": fibre(receiver="Fuss-standard-invariant", authority="mixed-separated")},
        {"id": "t215-cell-unified", "name": "contextual and planar spectral cross-chart", "rank": 15,
         "status": "guarded-cross-chart", "incidence": ["t215-cell-context-H4", "t215-cell-Fox-tail",
                                                            "t215-cell-TLJ-measure", "t215-cell-Jones-dual",
                                                            "t215-cell-Fuss-port", "t215-client-propagation"],
         "fiber": fibre(receiver="Theory215-synthesis")},
    ))
    for name, _arity, output, executor in SCHEMAS:
        routes.append({"id": "T215-SCHEMA-" + safe(name).upper(),
                       "role": "executable-search-schema", "status": "proposal-gated",
                       "evidence": executor, "route": [name, output],
                       "authority": "executable scoped client", "residual": "manual promotion required"})
    for adapter in load("theory215-propagation.json")["adapters"]:
        routes.append({"id": "T215-ADAPTER-" + safe(adapter["name"]).upper(),
                       "role": "cross-lineage-adapter", "status": adapter["authority"],
                       "evidence": "theory215-propagation.json",
                       "route": adapter["inputs"] + [adapter["output"]],
                       "authority": adapter["authority"], "residual": "manual promotion required"})
    for candidate in load("theory215-propagation.json")["discovery_candidates"]:
        routes.append({"id": "T215-DISCOVERY-" + safe(candidate["id"]).upper(),
                       "role": "adjudicated-discovery-candidate", "status": candidate["status"],
                       "evidence": "theory215-propagation.json", "route": candidate["inputs"],
                       "authority": candidate["status"], "residual": candidate["consequence"]})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T215-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": "open",
                       "evidence": "theory215-successor-ranking.json", "route": [candidate["id"]],
                       "authority": "manual synthesis", "residual": candidate["missing"]})
        residuals.append({"id": f"T215-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t215-theory", "observer": "remaining rank/analytic horn",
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
        "identifier": "Coh_poly/Theory215-contextual-planar-spectral-atlas/v1",
        "work": 22048, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory215/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "The twelve primitive TL7 H4 classes split into five native contextual theta-diamond "
            "fillers, four globally closed composite shells, and three relative-only classes; adjoining "
            "the five native fillers lowers H4 from twelve to seven without creating a new top kernel. "
            "Rational-slope Fox H packets admit exact pole-wall arithmetic and certified Gamma-half contour "
            "tails. The TLJ A-infinity principal-graph measure has Catalan moments and Mellin threshold "
            "three-halves, while a native pointed tube resolution and the exact TL3 Markov-energy witness "
            "prove that equal zero atoms or closure scalars do not determine positive planar spectra."),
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
        deltas[name] = {"path": f"atlas-deltas/theory215/atlas/{name}.jsonl",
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
    return f"""# Theory 215 -- contextual H4 and planar spectral synthesis

Theory 215 closes Works 21793--22048 under the governing rule **freeze evidence, not ontology**.

## Strongest discoveries

1. The twelve primitive TL7 H4 representatives split into three provenance strata: five native contextual theta-diamond boundaries, four globally closed ten-facet composite shells, and three relative-only cycles with deep-boundary defects.  Adjoining the five native cells lowers H4 from twelve to seven and creates no new top kernel.
2. The contextual theta-diamond family obeys the all-k facet law 2k+7, beside the earlier theta-product law 2k+3.  No seven-dimensional Cartesian cells occur in the tested TL5--TL7 carriers; this is a finite availability result, not a global obstruction.
3. A rational-slope Fox H packet with slopes one-half and three-halves now has exact affine pole and collision walls, a certified Gamma-half contour-tail family, and an authority-split quadrature budget.  Mellin convolution and operator-valued Mellin inversion remain guarded ports.
4. The TLJ A-infinity principal-graph Laplacian has shifted-semicircle density, Catalan adjacency moments, exact heat formula, and Mellin threshold three-halves.  The circle client has the same support and zero atom but threshold one-half, proving those coarse coordinates do not determine the spectral measure.
5. A native pointed D(Z/2) tube complex has alternating differentials 1-R and 1+R, exact internal Laplacian 4I, and vanishing internal homology.  The Bisch--Jones Fuss--Catalan value 1/sqrt(5) is retained as a source-scoped target; its native tube/bar realization remains open.
6. In TL3, x=e1-e2 has Markov trace zero but positive energy tau(x*x)=3/2 and spectral measure (delta_0+delta_3)/2.  Hence Markov closure and zero-mode data are genuinely lossy observers of the positive planar spectrum.
7. Fourteen guarded adapters reach a fixed point while retaining twelve typed coordinates and six adjudicated candidates; none is automatically promoted.

## Authority boundary

Finite incidence, rank computations, rational pole walls, TL diagram algebra, and pointed tube matrices are exact.  The displayed Fox tail inequality is analytic; quadrature pilots carry explicit tolerances.  General Fox H convergence, unrestricted contour deformation, a native alternating Fuss tube/bar complex, and a principal-graph-to-tube comparison remain open or source-scoped.  No search result or formal filler is automatically promoted.

## Next frontier

The leading target is `{ranking['primary_recommendation']}`; all {ranking['alternative_paths_retained']} alternatives remain addressable in `theory215-successor-ranking.json`.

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
        "eight_phases_256_receipts": complete["phase_count"] == 8 and complete["receipt_count"] == 256,
        "four_formal_modules_exported": lean["summary"]["module_count"] == 4,
        "Lean_build_and_axioms_clean": lean["declaration_count"] >= 100 and not lean["unexpected_axioms"],
        "independent_reconstruction_exact": all(reconstruction["checks"].values()),
        "twenty_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == 20,
        "twelve_typed_coordinates_first_class": sum(
            row.get("lineage") == "theory215-coordinate" for row in atlas_new["nodes"]) == 12,
        "eight_cross_chart_higher_cells": len(atlas_new["higher_cells"]) == 8,
        "atlas_referential_integrity": True,
        "successor_alternatives_retained": ranking["alternative_paths_retained"] == 13,
        "contextual_H4_rank_drop_retained": reconstruction["checks"]["H4_twelve_to_seven"],
        "Fox_tail_certificate_retained": reconstruction["checks"]["Fox_tail_certified"],
        "TLJ_Mellin_guard_retained": reconstruction["checks"]["TLJ_Mellin_within_tolerance"],
        "tube_internal_exactness_retained": reconstruction["checks"]["tube_internal_exact"],
        "Markov_energy_separation_retained": reconstruction["checks"]["Markov_energy_exact"],
        "adapter_fixed_point_retained": reconstruction["checks"]["adapter_fixed_point_exact"],
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory215-publication-panel-v1", "theory": 215,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory215-parent-pins.json": json_bytes(pins),
        ROOT / "theory215-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory215-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory215-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory215-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory215-closure-panel.json": json_bytes(panel),
        ROOT / "theory-215.md": synthesis(panel, ranking).encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory215/grammar-manifest.json")) != \
                grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory215/atlas/manifest.json")) != \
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
