#!/usr/bin/env python3
"""Independently reconstruct and publish the Theory221 grammar/atlas delta."""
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
from theory221_adjudication import build as build_adjudication
from theory221_benchmarks import build as build_benchmarks
from theory221_campaign import PHASES
from theory221_checkers import build as build_checkers
from theory221_common import (ROOT, canonical, file_digest, finalize_panel, load,
                              safe, seal, valid_digest)
from theory221_discovery import build as build_discovery
from theory221_fuss_partition import build as build_fuss_partition
from theory221_gram import build as build_gram
from theory221_interfaces import build as build_interfaces
from theory221_planar import build as build_planar
from theory221_receiver import build as build_receiver
from theory221_search import build as build_search
from theory221_synthesis import build as build_synthesis
from theory221_tube_l2 import build as build_tube_l2


PARENT_GRAMMAR = "atlas-deltas/theory220/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory220/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory221"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/FussPartition221.lean",
    "env-lean/EnvLean/GramWall221.lean",
    "env-lean/EnvLean/ReceiverLadder221.lean",
    "env-lean/EnvLean/Theory221Kernel.lean",
)
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "carrier and degree retained", "root cut and occurrence addresses retained",
    "loop parameter retained", "shading and modulus debt retained",
    "trace and completion receiver retained", "residual family retained",
    "authority retained", "counterexamples retained", "search proposes only",
)
SCHEMAS = (
    ("EncodeFussPartition", 1, "EvenNoncrossingFussCarrier", "apoly/theory221_fuss_partition.py", "finite-exact"),
    ("DecodeFussPartition", 1, "TernaryFussCarrier", "apoly/theory221_fuss_partition.py", "finite-exact"),
    ("SpliceFussProfile", 2, "ProfileSpliceAction", "apoly/theory221_fuss_partition.py", "finite-exact"),
    ("ActDihedrally", 2, "FussDihedralAction", "apoly/theory221_planar.py", "finite-exact"),
    ("ContractAdjacentFuss", 2, "FussCapCupAction", "apoly/theory221_planar.py", "finite-exact"),
    ("TensorFussPartitions", 2, "FussTensorAction", "apoly/theory221_planar.py", "finite-exact"),
    ("JoinEvenNC", 2, "EvenNCJoinSemilattice", "apoly/theory221_gram.py", "finite-bounded"),
    ("BuildJoinGram", 2, "FiniteFussGramReceiver", "apoly/theory221_gram.py", "finite-exact"),
    ("FactorFussGram", 1, "GramFactorPacket", "apoly/theory221_gram.py", "sage-exact"),
    ("TestCapAdjoint", 2, "CapAdjointObstruction", "apoly/theory221_receiver.py", "finite-exact"),
    ("AdjoinFormalPlanarEnvelope", 2, "FormalPlanarEnvelope", "apoly/theory221_receiver.py", "formal-only"),
    ("BuildDihedralTubeShadow", 2, "FussDihedralTubeShadow", "apoly/theory221_tube_l2.py", "finite-exact"),
    ("ExtractRotationSpectrum", 1, "RotationTraceSpectrum", "apoly/theory221_tube_l2.py", "finite-exact"),
    ("TestSignedCapTotalizer", 1, "ChainObstruction", "apoly/theory221_gram.py", "finite-exact"),
    ("SearchNativeFussRoutes", 2, "RecursiveConstructionRoute", "apoly/theory221_search.py", "proposal-only"),
    ("AdjudicateFussPortfolio", 1, "TypedOutcomeFamily", "apoly/theory221_adjudication.py", "manual-scoped"),
    ("CompareBenchmarkHalos", 3, "BenchmarkHalo", "apoly/theory221_benchmarks.py", "manual-scoped"),
    ("RankFussSuccessors", 1, "SuccessorFrontier", "apoly/theory221_synthesis.py", "manual-scoped"),
)


class PublicationError(RuntimeError):
    pass


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def run_checked(argv):
    answer = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True, timeout=1800)
    if answer.returncode:
        raise PublicationError(f"command failed: {' '.join(argv)}\n{answer.stdout[-3000:]}{answer.stderr[-3000:]}")
    return answer


def expected(work):
    matches = re.findall(r"\((evidence/[^)]+\.json)\)", (ROOT / f"work-{work}.md").read_text())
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
    declarations = []; starts = 0; ending = None
    for line in output.splitlines():
        if not line.startswith("{"):
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if row.get("record") == "theory221_export_start":
            starts += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory221_export_end":
            ending = row
    if starts != 1 or ending is None or ending["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory221 Lean export")
    declarations.sort(key=lambda row: row["name"])
    return declarations, ending


def lean_receipt():
    sources = []
    for relative in MODULE_PATHS:
        text = (ROOT / relative).read_text(); audit = source_audit(text)
        if any(audit.values()):
            raise PublicationError(f"formal source audit failed: {relative}: {audit}")
        sources.append({"path": relative, "sha256": file_digest(relative), "audit": audit})
    run_checked(["./lean-env.sh", "lake", "build"])
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory221Export.lean"])
    status = run_checked(["./lean-env.sh", "status"])
    declarations, summary = parse_export(exported.stdout + "\n" + exported.stderr)
    modules = {"EnvLean." + Path(path).stem for path in MODULE_PATHS}
    if {row["module"] for row in declarations} != modules:
        raise PublicationError("Lean module set mismatch")
    unexpected = sorted({axiom for row in declarations for axiom in row["axioms"]
                         if axiom not in STANDARD_AXIOMS})
    if unexpected:
        raise PublicationError(f"unexpected Lean axioms: {unexpected}")
    return seal({"schema": "Theory221-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh lake build", "./lean-env.sh lake env lean Theory221Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources, "declarations": declarations,
        "declaration_count": len(declarations), "summary": summary,
        "unexpected_axioms": unexpected, "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build and elaborated environment export"})


def completeness():
    panels = []; receipts = []
    for phase, _claim, first, last in phase_bounds():
        path = f"theory221-{phase}-phase-panel.json"; panel = load(path)
        if not valid_digest(panel) or panel["failures"]:
            raise PublicationError(f"invalid phase panel {path}")
        panels.append({"phase": phase, "path": path, "digest": panel["digest"],
                       "sha256": file_digest(path), "works": [first, last]})
        for work in range(first, last + 1):
            evidence = expected(work); receipt = load(evidence)
            if receipt.get("work") != work or receipt.get("phase") != phase:
                raise PublicationError(f"receipt mismatch {work}")
            if receipt.get("panel_digest") != panel["digest"] or not all(receipt["phase_checks"].values()):
                raise PublicationError(f"failed receipt {work}")
            receipts.append({"work": work, "evidence": evidence, "sha256": file_digest(evidence),
                             "document": receipt["document"]})
    return seal({"schema": "Theory221-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [23841, 24224], "historical_work_replays": 0, "automatic_promotions": 0})


def parent_pins():
    return seal({"schema": "Theory221-parent-pins-v1", "pins": {
        "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
        "atlas_target_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "Theory220_closure_sha256": file_digest("theory220-closure-panel.json"),
        "Theory220_closure_digest": load("theory220-closure-panel.json")["digest"],
        "campaign_contract_sha256": file_digest("theory221-campaign-contract.json"),
        "campaign_contract_digest": load("theory221-campaign-contract.json")["digest"],
    }})


BUILDERS = {"fuss-partition": build_fuss_partition, "planar": build_planar,
    "gram": build_gram, "receiver": build_receiver, "tube-l2": build_tube_l2,
    "interfaces": build_interfaces, "search": build_search, "benchmarks": build_benchmarks,
    "adjudication": build_adjudication, "checkers": build_checkers,
    "discovery": build_discovery, "synthesis": build_synthesis}


def independent_reconstruction(lean):
    checks = {}; digests = {}; reruns = {}
    for name, builder in BUILDERS.items():
        panel, result = builder(False); reruns[name] = result
        checks[name + "_panel"] = canonical(panel) == canonical(load(f"theory221-{name}-computation-panel.json"))
        checks[name + "_result"] = canonical(result) == canonical(load(f"theory221-{name}.json"))
        checks[name + "_digest"] = valid_digest(load(f"theory221-{name}.json")); digests[name] = result["digest"]
    names = {row["name"] for row in lean["declarations"]}
    required = {"EnvLean.FussPartition221.encode_injective",
        "EnvLean.FussPartition221.full_tree_balance",
        "EnvLean.GramWall221.wall_discriminant",
        "EnvLean.GramWall221.positive_cup_scaling_not_native_adjoint",
        "EnvLean.ReceiverLadder221.native_finite_not_standard_ready",
        "EnvLean.ReceiverLadder221.determinants_without_chain_are_not_torsion_ready",
        "EnvLean.Theory221Kernel.promotion_firewall"}
    checks["kernel_witnesses_present"] = required <= names
    checks["345_bijection_cases"] = reruns["fuss-partition"]["bijection"]["checked_trees"] == 345
    checks["degree_four_factor"] = "x^2 - 5*x + 5" in reruns["gram"]["symbolic_determinants"][3][2]
    checks["first_adjoint_failure_degree_three"] = reruns["receiver"]["native_cap_adjoint_test"]["first_failure_degree"] == 3
    checks["tube_shadow_guarded"] = "not the tube algebra" in reruns["tube-l2"]["tube_guard"]
    checks["forty_adjudications"] = len(reruns["adjudication"]["findings"]) == 40
    checks["all_clients_no_auto_promotion"] = all(row["automatic_promotions"] == 0 for row in reruns.values())
    if not all(checks.values()):
        raise PublicationError(f"independent reconstruction mismatch: {checks}")
    return seal({"schema": "Theory221-independent-reconstruction-v1", "checks": checks,
        "artifact_digests": digests, "historical_work_replays": 0, "automatic_promotions": 0,
        "authority": "fresh constructors, exact Sage/Bareiss controls, and separate Lean export"})


def ranking_packet(synthesis):
    return seal({"schema": "Theory221-successor-ranking-v1", "parent": synthesis["digest"],
        "candidates": synthesis["successor_ranking"],
        "primary_recommendation": synthesis["successor_ranking"][0]["frontier"],
        "governing_rule": "freeze evidence, not ontology", "automatic_promotions": 0})


def grammar_bundle(pins):
    parent = reconstruct_grammar(PARENT_GRAMMAR); rows = []
    for phase, _claim, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({"name": f"Theory221Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory221-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work})
        rows.append({"name": "Theory221Phase" + phase.title().replace("_", ""), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory221-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None, "residual": "authority remains claim-local",
            "evidence": expected(last), "work": last})
    for name, arity, output, executor, status in SCHEMAS:
        rows.append({"name": "T221" + name, "arity": arity, "input_sorts": ["TypedPacket"] * arity,
            "output_sort": output, "guards": list(GUARDS), "lane": "theory221-construction-schema",
            "status": status, "semantic_executable": True, "executor": executor,
            "residual": "manual theorem promotion required", "evidence": "theory221-synthesis.json",
            "work": 24192})
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    p = pins["pins"]
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": p["grammar_manifest_sha256"], "parent_length": len(parent),
        "parent_target_digest": p["grammar_target_digest"],
        "delta_path": "atlas-deltas/theory221/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows)}
    return parent, rows, raw, manifest


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
        "orientation": "retained", "shape": "retained", "residual_family": "retained",
        "root_cut": "retained", "loop_parameter": "retained", "history": "retained",
        "authority": "scoped", "registry_version": "Theory221-v1", **updates}


def atlas_additions(lean, synthesis, ranking):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append({"id": "t221-theory", "name": "Theory221 native Fuss partition receiver", "rank": 137,
        "lineage": "theory221", "status": "finite-exact-formal-open-separated",
        "carrier": "even noncrossing Fuss carrier, join-Gram wall, receiver obstruction, tube shadow",
        "features": ["2-Dyck bijection", "cap-adjoint obstruction", "discriminant-five wall"],
        "fiber": fibre(receiver="campaign-synthesis")})
    edges.append({"id": "t221-e-parent", "source": "t220-theory", "target": "t221-theory",
        "kind": "native-Fuss-receiver-extension", "strength": "append-only", "lossy": False,
        "open_frontier": True, "reflects": True, "guards": list(GUARDS), "evidence": expected(24224)})
    for phase, _claim, _first, last in phase_bounds():
        node = "t221-phase-" + phase
        nodes.append({"id": node, "name": f"Theory221 {phase}", "rank": 10,
            "lineage": "theory221-phase", "status": "panel-backed",
            "carrier": f"theory221-{phase}-phase-panel.json", "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t221-e-phase-" + phase, "source": node, "target": "t221-theory",
            "kind": "phase-to-synthesis", "strength": "validated", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
    clients = (
        ("fuss-partition", "Even-NC Fuss carrier", "finite-exact"),
        ("planar", "Fuss planar generators", "finite-exact"),
        ("gram", "Join-Gram wall", "sage-and-rational-exact"),
        ("receiver", "Standard-invariant receiver ladder", "finite-exact-open-separated"),
        ("tube-l2", "Dihedral tube/L2 shadow", "finite-exact"),
        ("interfaces", "Reviewed interface foundry", "finite-exact"),
        ("search", "Recursive native-receiver search", "proposal-only"),
        ("benchmarks", "Six-lane benchmark halo", "manual-scoped"),
        ("adjudication", "Portfolio adjudication", "manual-scoped"),
        ("checkers", "Independent checker escalation", "finite-exact"),
        ("discovery", "Discovery ledger", "mixed-guarded"),
        ("synthesis", "Theory221 synthesis", "manual-exact-separated"),
    )
    for slug, name, status in clients:
        node = "t221-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 7, "lineage": "theory221-client",
            "status": status, "carrier": f"theory221-{slug}.json",
            "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t221-e-client-" + slug, "source": node, "target": "t221-theory",
            "kind": "client-in-campaign", "strength": status, "lossy": False, "open_frontier": True,
            "reflects": True, "guards": list(GUARDS), "evidence": f"theory221-{slug}.json"})
    benchmark = load("theory221-benchmarks.json")
    for index, row in enumerate(benchmark["lanes"], 1):
        slug = safe(row["lane"]); node = "t221-benchmark-" + slug
        nodes.append({"id": node, "name": row["lane"], "rank": 5,
            "lineage": "theory221-benchmark", "status": "guarded-benchmark-lane",
            "carrier": "theory221-benchmarks.json", "features": [row["advance"], row["separator"]],
            "fiber": fibre(receiver="benchmark-ladder", missing=row["native_missing"])})
        edges.append({"id": f"t221-e-benchmark-{index}", "source": node,
            "target": "t221-client-benchmarks", "kind": "lane-in-halo", "strength": "guarded",
            "lossy": False, "open_frontier": True, "reflects": True, "guards": list(GUARDS),
            "evidence": "theory221-benchmarks.json"})
    coordinates = (
        ("TernaryFussPrefix", [1, 1, 3, 12, 55, 273], "fuss-partition", "finite-exact"),
        ("FussCarrierTotal", 345, "fuss-partition", "finite-exact"),
        ("PlanarOperationChecks", [3257, 345, 598, 2912, 40], "planar", "finite-exact"),
        ("RootCutChanges", 2832, "planar", "finite-exact"),
        ("GramDeterminantDegrees", [1, 5, 28, 165], "gram", "sage-exact"),
        ("DegreeFourWallPolynomial", "x^2-5x+5", "gram", "sage-exact"),
        ("DegreeFourInertiaAtThree", [53, 2, 0], "gram", "rational-exact"),
        ("DegreeFourInertiaAtFour", [55, 0, 0], "gram", "rational-exact"),
        ("AdjointDefectProfile", [0, 0, 0, 28, 1386], "receiver", "finite-exact"),
        ("RotationOrbitCounts", [1, 2, 4, 10, 31], "tube-l2", "finite-exact"),
        ("RotationZeroMasses", ["1", "2/3", "1/3", "2/11", "31/273"], "tube-l2", "finite-exact"),
        ("SearchYieldProfile", [9262, 3758, 606, 2], "search", "heuristic-count"),
        ("AdjudicationOutcomeProfile", load("theory221-adjudication.json")["outcome_counts"], "adjudication", "manual-scoped"),
        ("LeanDeclarationCount", lean["declaration_count"], "formal", "kernel-checked"),
    )
    for name, values, client, authority in coordinates:
        node = "t221-coordinate-" + safe(name)
        evidence = f"theory221-{client}.json" if client != "formal" else "theory221-lean-build-receipt.json"
        nodes.append({"id": node, "name": name, "rank": 1, "lineage": "theory221-coordinate",
            "status": authority, "carrier": evidence, "features": [values],
            "fiber": fibre(receiver="typed-coordinate", authority=authority, values=values)})
        edges.append({"id": "t221-e-coordinate-" + safe(name), "source": node, "target": "t221-theory",
            "kind": "coordinate-in-registry", "strength": "typed-addressed", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS), "evidence": evidence})
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower(); node = "t221-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
            "lineage": "theory221-formal", "status": "kernel-checked", "carrier": relative,
            "features": [f"{count} exported declarations"],
            "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked", source_sha256=file_digest(relative))})
        edges.append({"id": "t221-e-formal-" + slug, "source": node, "target": "t221-theory",
            "kind": "formal-module-of-campaign", "strength": "kernel-checked-build", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS),
            "evidence": "theory221-lean-build-receipt.json"})
    cell_rows = (
        ("bijection", "tree/2-Dyck/even-NC equivalence", ["t221-client-fuss-partition"]),
        ("planar", "bounded Fuss planar generators", ["t221-cell-bijection", "t221-client-planar"]),
        ("gram", "join-Gram factor wall", ["t221-cell-planar", "t221-client-gram"]),
        ("receiver", "positive receiver and adjoint obstruction", ["t221-cell-gram", "t221-client-receiver"]),
        ("tube", "dihedral tube spectral shadow", ["t221-cell-planar", "t221-client-tube-l2"]),
        ("search", "recursive receiver search", ["t221-client-interfaces", "t221-client-search"]),
        ("benchmark", "six-lane guarded benchmark halo", ["t221-client-benchmarks", "t221-cell-search"]),
        ("adjudication", "forty-path manual ledger", ["t221-cell-search", "t221-client-adjudication"]),
        ("formal", "selective formal spine", ["t221-formal-fusspartition221", "t221-formal-gramwall221",
                                                "t221-formal-receiverladder221", "t221-formal-theory221kernel"]),
        ("sqrt5", "discriminant-five/Fuss atom adjacency", ["t221-cell-gram", "t215-client-subfactor"]),
        ("native-gap", "standard-invariant native gap", ["t221-cell-receiver", "t221-cell-tube"]),
        ("unified", "Theory221 unified synthesis", ["t221-cell-native-gap", "t221-cell-adjudication", "t221-client-synthesis"]),
    )
    for index, (slug, name, incidence) in enumerate(cell_rows):
        cells.append({"id": "t221-cell-" + slug, "name": name, "rank": 14 + min(index, 6),
            "status": "guarded-cross-chart", "incidence": incidence,
            "fiber": fibre(receiver=slug, authority="mixed-guarded")})
    for name, _arity, output, executor, status in SCHEMAS:
        routes.append({"id": "T221-SCHEMA-" + safe(name).upper(), "role": "construction-schema",
            "status": status, "evidence": executor, "route": [name, output], "authority": status,
            "residual": "manual promotion required"})
    for row in load("theory221-adjudication.json")["findings"]:
        routes.append({"id": row["id"], "role": "manual-adjudication", "status": row["outcome"],
            "evidence": "theory221-adjudication.json", "route": [row["candidate"], row["construction"]],
            "authority": row["authority"], "residual": row["missing"]})
    for row in load("theory221-checkers.json")["counterexamples"]:
        routes.append({"id": row["id"], "role": "minimal-counterexample", "status": "certified-negative",
            "evidence": "theory221-checkers.json", "route": [row["claim"], row["first_defect"]],
            "authority": "exact scoped checker", "residual": row["language"]})
    for row in load("theory221-discovery.json")["discoveries"]:
        routes.append({"id": row["id"], "role": "cross-client-discovery", "status": "scoped-discovery",
            "evidence": "theory221-discovery.json", "route": [row["title"], row["statement"]],
            "authority": row["authority"], "residual": "scope guards retained"})
    for row in load("theory221-search.json")["meta_patterns"]:
        routes.append({"id": "T221-META-" + safe(row["name"]).upper(), "role": "meta-grammar-pattern",
            "status": row["status"], "evidence": "theory221-search.json",
            "route": row["required"], "authority": "proposal-only", "residual": row["obstruction"]})
    for row in ranking["candidates"]:
        routes.append({"id": f"T221-SEARCH-{row['rank']:02d}", "role": "ranked-manual-successor",
            "status": "open", "evidence": "theory221-successor-ranking.json", "route": [row["frontier"]],
            "authority": "manual synthesis", "residual": row["why"]})
        residuals.append({"id": f"T221-RESIDUAL-{row['rank']:02d}", "carrier": "t221-theory",
            "observer": "construction/native debt", "kernel": row["frontier"],
            "zero_means": row["why"] + " is discharged", "status": "open", "guards": list(GUARDS),
            "fiber": fibre(authority="proposal", guard=row["guard"])})
    for index, row in enumerate(benchmark["lanes"], 1):
        residuals.append({"id": f"T221-RESIDUAL-BENCHMARK-{index}", "carrier": "t221-theory",
            "observer": "native receiver debt", "kernel": row["native_missing"],
            "zero_means": row["lane"] + " reaches its named receiver", "status": "open",
            "guards": list(GUARDS), "fiber": fibre(authority="conditional", separator=row["separator"])})
    residuals.extend((
        {"id": "T221-RESIDUAL-CAP-ADJOINT", "carrier": "t221-theory",
         "observer": "Gram adjoint exponent", "kernel": [28, 1386],
         "zero_means": "native cap is adjoint to cup in every degree", "status": "nonzero-bounded",
         "guards": list(GUARDS), "fiber": fibre(authority="finite-exact")},
        {"id": "T221-RESIDUAL-CHAIN-SQUARE", "carrier": "t221-theory",
         "observer": "signed cap differential square", "kernel": [3, 12, 108, 1126],
         "zero_means": "the candidate is a chain complex", "status": "nonzero-bounded",
         "guards": list(GUARDS), "fiber": fibre(authority="finite-exact")},
        {"id": "T221-RESIDUAL-ALL-DEGREE-JOIN", "carrier": "t221-theory",
         "observer": "unproved universal degree", "kernel": "n>5",
         "zero_means": "even-NC join closure is proved in all degrees", "status": "open",
         "guards": list(GUARDS), "fiber": fibre(authority="open")},
        {"id": "T221-RESIDUAL-STANDARD-INVARIANT", "carrier": "t221-theory",
         "observer": "completion inputs", "kernel": ["full planar action", "Markov trace", "symmetric envelope"],
         "zero_means": "the Fuss receiver reaches a genuine standard invariant", "status": "open",
         "guards": list(GUARDS), "fiber": fibre(authority="open")},
    ))
    return out


def atlas_bundle(lean, synthesis, ranking, pins):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(lean, synthesis, ranking)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({"format_version": 2,
        "identifier": "Coh_poly/Theory221-native-Fuss-partition-receiver-atlas/v1",
        "work": 24224, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory221/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
                            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": synthesis["aggregate_theorem"],
        "authority": "kernel, finite exact, Sage exact, manual, analogy, conditional, proposal, and open remain separate"})
    target = dict(overlay); target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raws = {}; collections = {}; deltas = {}
    for name in COLLECTIONS:
        start = len(parent[name]); rows = new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + index, "payload": row}) + "\n"
                      for index, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows),
            "target_length": start + len(rows),
            "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": f"atlas-deltas/theory221/atlas/{name}.jsonl",
            "file_sha256": hashlib.sha256(raw).hexdigest(), "record_count": len(rows)}
    p = pins["pins"]
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": p["atlas_manifest_sha256"],
        "parent_semantic_digest": p["atlas_target_digest"], "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay, "target_semantic_digest": digest_value(target)}
    return parent, new, target, raws, manifest


def validate_atlas(parent, new, target):
    for name in COLLECTIONS:
        parent_ids = {row["id"] for row in parent[name]}; ids = [row["id"] for row in new[name]]
        if len(ids) != len(set(ids)) or parent_ids.intersection(ids):
            raise PublicationError(f"atlas ID collision: {name}")
    node_ids = {row["id"] for row in target["nodes"]}
    relation_ids = node_ids | {row["id"] for row in target["edges"]} | {row["id"] for row in target["higher_cells"]}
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


def synthesis_document(panel, synthesis, ranking, atlas_manifest):
    discoveries = load("theory221-discovery.json")["discoveries"]
    results = "\n".join(f"{index}. **{row['title']}** — {row['statement']}"
                         for index, row in enumerate(discoveries, 1))
    successors = "\n".join(f"{row['rank']}. **{row['frontier']}** — {row['why']} Guard: {row['guard']}."
                            for row in ranking["candidates"])
    counts = atlas_manifest["top_level_overlay"]["global_counts"]
    summary = synthesis["search_summary"]
    return f"""# Theory 221: Native Fuss Partition Receiver

Theory 221 promotes the former ternary-Fuss count analogy to an explicit even-block
noncrossing-partition carrier, equips it with exact operations and a positive finite Gram
receiver, and locates the first obstruction to a genuine standard invariant. The governing
rule remains **freeze evidence, not ontology**.

## Principal discoveries

{results}

## Search and adjudication

The reviewed index contains {summary['typed_nodes']} typed nodes. It exposes
{summary['strict_total']:,} strict, {summary['one_axis_total']:,} one-axis-relaxed, and
{summary['two_axis_total']:,} two-axis-relaxed routes; live recursion reaches a fixed point at
depth {summary['fixed_point_depth']}. Forty retained candidates receive manual outcomes. Six
masked links are recovered and six receiver-confusing hostiles are rejected.

## Global atlas

The append-only atlas now contains {counts['nodes']} nodes, {counts['edges']} edges,
{counts['higher_cells']} higher cells, {counts['proof_routes']} proof routes, and
{counts['residual_signatures']} residual signatures.

## Successor frontier

{successors}

## Closure

Publication panel: `{panel['digest']}`. Four new Lean modules export the selectively formalized
kernel; default build, source audit, exact reconstruction, grammar reconstruction, and atlas
reconstruction pass. The positive finite receiver is explicitly not promoted to a Bisch--Jones
standard invariant, symmetric envelope, tube algebra, or L2 torsion invariant.
"""


def build(write=False):
    synthesis = load("theory221-synthesis.json")
    pins = parent_pins(); complete = completeness(); lean = lean_receipt()
    reconstruction = independent_reconstruction(lean); ranking = ranking_packet(synthesis)
    _parent_grammar, grammar_rows, grammar_raw, grammar_manifest = grammar_bundle(pins)
    atlas_parent, atlas_new, atlas_target, atlas_raw, atlas_manifest = atlas_bundle(lean, synthesis, ranking, pins)
    validate_atlas(atlas_parent, atlas_new, atlas_target)
    checks = {
        "parent_pins_valid": valid_digest(pins),
        "campaign_complete": complete["receipt_count"] == 384 and complete["phase_count"] == 12,
        "default_Lean_build": lean["declaration_count"] >= 200,
        "formal_source_audit_clean": all(not any(row["audit"].values()) for row in lean["sources"]),
        "no_unexpected_Lean_axioms": not lean["unexpected_axioms"],
        "independent_reconstruction_exact": all(reconstruction["checks"].values()),
        "eighteen_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == 18,
        "fourteen_typed_coordinates": sum(row.get("lineage") == "theory221-coordinate" for row in atlas_new["nodes"]) == 14,
        "twelve_cross_chart_cells": len(atlas_new["higher_cells"]) == 12,
        "atlas_referential_integrity": True,
        "first_adjoint_failure_degree_three": reconstruction["checks"]["first_adjoint_failure_degree_three"],
        "degree_four_factor_retained": reconstruction["checks"]["degree_four_factor"],
        "forty_adjudications": reconstruction["checks"]["forty_adjudications"],
        "six_successors_retained": len(ranking["candidates"]) == 6,
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory221-publication-panel-v1", "theory": 221,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory221-parent-pins.json": json_bytes(pins),
        ROOT / "theory221-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory221-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory221-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory221-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory221-closure-panel.json": json_bytes(panel),
        ROOT / "theory-221.md": synthesis_document(panel, synthesis, ranking, atlas_manifest).encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory221/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory221/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return panel


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
                      "atlas_target": panel["atlas_target_digest"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
