#!/usr/bin/env python3
"""Publish Theory208 into the append-only grammar and global relation atlas."""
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
from theory208_campaign import PHASES
from theory208_catalan import build as build_catalan
from theory208_cocycle import build as build_cocycle
from theory208_common import ROOT, canonical, file_digest, finalize_panel, safe, seal, valid_digest
from theory208_comparison import build as build_comparison
from theory208_propagation import build as build_propagation


PARENT_GRAMMAR = "atlas-deltas/theory207/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory207/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory208"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/CatalanRotation.lean",
    "env-lean/EnvLean/KauffmanCocycle.lean",
    "env-lean/EnvLean/ComparisonAuthority.lean",
    "env-lean/EnvLean/Theory208Kernel.lean",
)
PINNED = {
    "grammar_sha256": "020b8011321d3cc4f4f4e39a818badeaf32baa46b2ca22fef9bb9233b6192e46",
    "grammar_digest": "48a55b9f865f10b3ed31826b8402d47c5e97a6df225ad8ac2a3de301d0236533",
    "atlas_sha256": "37e7f278dc3c36031064c9fc4aec657dd8c605a544f12e6e1de1b795c188a6e0",
    "atlas_digest": "9c57c66d1d35ed5f541d45bd330e492f53595d6c7d4e1e8b611ac7f141b1a6a8",
    "contract_sha256": "5876bbe034f1b6ef7304c7012a1962dc19ec2503b47db57515feea2fde9c5110",
    "contract_digest": "7342de365660ee0639e9f88146a0b74b46cf0b0b6a3906899f95164457e811d8",
}
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
GUARDS = (
    "carrier retained", "coefficient retained", "orientation retained",
    "operation semantics retained", "receiver retained", "address registry retained",
    "authority retained", "first information loss retained", "search proposes only",
)
SCHEMAS = (
    ("EnumerateCatalanResidues", 1, "CatalanResidueFamily", "apoly/theory208_catalan.py"),
    ("BuildRotationGraph", 1, "SignedTransportComplex", "apoly/theory208_catalan.py"),
    ("NormalizeTreeToComb", 1, "RotationPath", "apoly/theory208_catalan.py"),
    ("IdentifyFiniteAddresses", 2, "AddressBijection", "apoly/theory208_catalan.py"),
    ("AuditLoopCocycle", 1, "CocycleCertificate", "apoly/theory208_cocycle.py"),
    ("BuildTwistedExtension", 2, "KauffmanExtension", "apoly/theory208_cocycle.py"),
    ("ContractAugmentedBar", 1, "BarContraction", "apoly/theory208_cocycle.py"),
    ("ReconstructStarCertificates", 3, "SparseTransportRegistry", "apoly/theory208_comparison.py"),
    ("ComposeRotationCertificate", 3, "RotationLiftCandidate", "apoly/theory208_comparison.py"),
    ("TestFiniteComparison", 2, "ComparisonIsomorphismVerdict", "apoly/theory208_comparison.py"),
    ("QueryTypedCoordinates", 2, "GuardedCoordinateCandidate", "apoly/theory208_propagation.py"),
    ("RouteComparisonHorn", 2, "RankedAdapterProposal", "apoly/theory208_propagation.py"),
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
        if row.get("record") == "theory208_export_start":
            start += 1
        elif row.get("record") == "declaration":
            declarations.append(row)
        elif row.get("record") == "theory208_export_end":
            end = row
    if start != 1 or end is None or end["declaration_count"] != len(declarations):
        raise PublicationError("malformed Theory208 Lean export")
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
    exported = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory208Export.lean"])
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
        "schema": "Theory208-Lean-build-receipt-v1",
        "commands": ["./lean-env.sh build EnvLean",
                     "./lean-env.sh lake env lean Theory208Export.lean"],
        "toolchain": status.stdout.strip(), "sources": sources,
        "declarations": declarations, "declaration_count": len(declarations),
        "summary": summary, "unexpected_axioms": unexpected,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "authority": "successful default build and elaborated environment export",
    })


def completeness():
    panels, receipts = [], []
    for phase, _claim, first, last in phase_bounds():
        path = f"theory208-{phase}-panel.json"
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
        "schema": "Theory208-campaign-completeness-v1", "phase_panels": panels,
        "receipts": receipts, "phase_count": len(panels), "receipt_count": len(receipts),
        "work_range": [20385, 20576], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    actual = {
        "grammar_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_sha256": file_digest(PARENT_ATLAS),
        "atlas_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "contract_sha256": file_digest("theory208-campaign-contract.json"),
        "contract_digest": load("theory208-campaign-contract.json")["digest"],
    }
    if actual != PINNED:
        raise PublicationError(f"parent pin mismatch: {actual}")
    return seal({"schema": "Theory208-parent-pins-v1", "pins": actual})


def independent_reconstruction(lean):
    reruns = {
        "catalan": build_catalan(False),
        "cocycle": build_cocycle(False),
        "comparison": build_comparison(False),
        "propagation": build_propagation(False),
    }
    paths = {
        "catalan": ("theory208-catalan-computation-panel.json", "theory208-catalan.json"),
        "cocycle": ("theory208-cocycle-computation-panel.json", "theory208-cocycle.json"),
        "comparison": ("theory208-comparison-computation-panel.json", "theory208-comparison.json"),
        "propagation": ("theory208-propagation-computation-panel.json", "theory208-propagation.json"),
    }
    comparisons = {}
    for name, result in reruns.items():
        panel_path, result_path = paths[name]
        comparisons[name + "_panel"] = canonical(result[0]) == canonical(load(panel_path))
        comparisons[name + "_result"] = canonical(result[1]) == canonical(load(result_path))
        comparisons[name + "_digest"] = valid_digest(load(result_path))
    comparisons["propagation_registry"] = canonical(reruns["propagation"][2]) == canonical(
        load("theory208-coordinate-registry.json"))
    comparisons["propagation_query"] = canonical(reruns["propagation"][3]) == canonical(
        load("theory208-coordinate-query.json"))
    names = {row["name"] for row in lean["declarations"]}
    required = {
        "EnvLean.CatalanRotation.normalize",
        "EnvLean.CatalanRotation.any_two_connect",
        "EnvLean.KauffmanCocycle.twistedMul_assoc",
        "EnvLean.KauffmanCocycle.bar_extra_degree_two",
        "EnvLean.ComparisonAuthority.connected_transport",
        "EnvLean.ComparisonAuthority.residual_rank_one_of_connected",
        "EnvLean.ComparisonAuthority.comparison_preserves_rank_one",
        "EnvLean.Theory208Kernel.authority_separation",
    }
    comparisons["kernel_witnesses_present"] = required <= names
    catalan = reruns["catalan"][1]
    cocycle = reruns["cocycle"][1]
    comparison = reruns["comparison"][1]
    propagation = reruns["propagation"][1]
    comparisons["all_n_source_rank_one"] = catalan["cokernel_rank_sequence"] == [1] * 8
    comparisons["loop_is_not_survivor"] = (
        cocycle["exceptional_sphere_loop_pairing"]["signed_loop_charge"] == 0)
    comparisons["six_finite_isomorphisms"] = all(
        row["induced_map_isomorphism"] for row in comparison["finite_comparisons"])
    comparisons["all_n_target_still_open"] = comparison["all_n_target"]["status"] == "open"
    comparisons["EML_guard_retained"] = "not associative" in propagation["EML_ETP"]["EML"]["guard"]
    if not all(comparisons.values()):
        raise PublicationError(f"independent reconstruction mismatch: {comparisons}")
    return seal({
        "schema": "Theory208-independent-reconstruction-v1", "checks": comparisons,
        "artifact_digests": {path: load(path)["digest"] for _panel, path in paths.values()},
        "historical_work_replays": 0, "automatic_promotions": 0,
        "authority": "fresh exact constructor reruns plus separate Lean environment export",
    })


def successor_ranking():
    rows = (
        (1, "factorization-natural-comparison", "Construct a coherent Jones normalizer to Catalan source and native cube-theta chain functor."),
        (2, "stable-base-obstruction", "Extend the local dual obstruction or a receiver retraction to every TL_n."),
        (3, "equivariant-Morse-retract", "Build the comparison as an equivariant discrete-Morse deformation retract."),
        (4, "native-action-coherence-receiver", "Find the minimal planar/polygraphic receiver where the all-n comparison is native."),
        (5, "higher-cocycle-transgression", "Test whether the zero scalar loop pairing lifts to a nonzero coherence transgression."),
        (6, "Coxeter-parabolic-generalization", "Transport the Catalan comparison schema to other rank-two Coxeter parabolics."),
        (7, "spectral-comparison-complex", "Use source/target Laplacians to localize comparison bottlenecks without replacing proof."),
        (8, "guarded-EML-ETP-transfer", "Apply the proof-fiber schema to folded EML DAGs and ETP while retaining operation guards."),
    )
    return seal({
        "schema": "Theory208-successor-ranking-v1",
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
                "name": f"Theory208Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory208-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory208Phase" + phase.title(), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory208-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, executor in SCHEMAS:
        rows.append({
            "name": "T208" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory208-executable-schema",
            "status": "executable-adjudication", "semantic_executable": True,
            "executor": executor, "residual": "all-n target authority remains explicit",
            "evidence": expected(20560), "work": 20560,
        })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": PINNED["grammar_sha256"], "parent_length": len(parent),
        "parent_target_digest": PINNED["grammar_digest"],
        "delta_path": "atlas-deltas/theory208/grammar.jsonl",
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
        "id": "t208-theory", "name": "Theory208 all-n Catalan-TL comparison",
        "rank": 124, "lineage": "theory208", "status": "mixed-exact-open-comparison",
        "carrier": "typed higher relation complex",
        "features": ["all-n Catalan rotation connectivity", "Kauffman loop cocycle",
                     "six finite comparison isomorphisms", "factorization-natural comparison horn"],
        "fiber": fibre(receiver="campaign-synthesis"),
    })
    edges.append({"id": "t208-e-parent", "source": "t207-theory", "target": "t208-theory",
                  "kind": "all-n-comparison-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": expected(20576)})
    for phase, _claim, first, last in phase_bounds():
        phase_id = "t208-phase-" + phase
        nodes.append({"id": phase_id, "name": f"Theory208 {phase}", "rank": 10,
                      "lineage": "theory208-phase", "status": "panel-backed",
                      "carrier": f"theory208-{phase}-panel.json",
                      "fiber": fibre(receiver="validated-phase")})
        edges.append({"id": "t208-e-phase-" + phase, "source": phase_id,
                      "target": "t208-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
        for work in range(first, last + 1):
            work_id = f"t208-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0,
                          "lineage": "theory208-work", "status": "receipt-address",
                          "carrier": expected(work),
                          "fiber": fibre(receiver="claim-receipt", authority="receipt-scoped")})
            edges.append({"id": f"t208-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                          "evidence": expected(work)})
    clients = (
        ("catalan", "All-n Catalan rotation source", "theory208-catalan.json", "all-n-constructive"),
        ("cocycle", "Kauffman cocycle and bar receiver", "theory208-cocycle.json", "exact-plus-source-scoped"),
        ("comparison", "Finite Catalan-to-TL comparison", "theory208-comparison.json", "finite-exact-all-n-open"),
        ("propagation", "Comparison propagation and search", "theory208-propagation.json", "typed-adapter"),
    )
    for slug, name, evidence, status in clients:
        node = "t208-client-" + slug
        nodes.append({"id": node, "name": name, "rank": 4, "lineage": "theory208-client",
                      "status": status, "carrier": evidence,
                      "fiber": fibre(receiver=slug, authority=status)})
        edges.append({"id": "t208-e-client-" + slug, "source": node, "target": "t208-theory",
                      "kind": "client-in-campaign", "strength": status,
                      "lossy": False, "open_frontier": slug == "comparison", "reflects": True,
                      "guards": list(GUARDS), "evidence": evidence})
    coordinate_nodes = {}
    for record in load("theory208-coordinate-registry.json")["records"]:
        node = "t208-coordinate-" + safe(record["id"])
        coordinate_nodes[record["id"]] = node
        nodes.append({
            "id": node, "name": record["id"], "rank": 1, "lineage": "theory208-coordinate",
            "status": record["authority"], "carrier": record["carrier"],
            "features": [record["coordinate_type"]],
            "fiber": {"receiver": "coordinate", "coordinate_type": record["coordinate_type"],
                      "coefficient": record["coefficient"], "axes": record["axes"],
                      "values": record["values"], "normalization": record["normalization"],
                      "registry_version": "Theory208/v1", "dependence": record["dependence"],
                      "authority": record["authority"], "semantic_hash": record["semantic_hash"]},
        })
        edges.append({"id": "t208-e-" + safe(record["id"]), "source": node,
                      "target": "t208-client-propagation", "kind": "coordinate-in-registry",
                      "strength": "digest-addressed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS),
                      "evidence": "theory208-coordinate-registry.json"})
    edges.extend((
        {"id": "t208-e-coordinate-extension", "source": "t207-coordinate-coord-t207-parabolic-residue-counts",
         "target": coordinate_nodes["coord-t208-catalan-residue-vertices"],
         "kind": "constructed-prefix-and-symbolic-extension", "strength": "finite-bijection",
         "lossy": False, "open_frontier": True, "reflects": True, "guards": list(GUARDS),
         "evidence": "theory208-coordinate-query.json"},
        {"id": "t208-e-cross-tl", "source": "t207-client-stabilization",
         "target": "t208-client-comparison", "kind": "exact-comparison-lift",
         "strength": "six-finite-isomorphisms", "lossy": False, "open_frontier": True,
         "reflects": True, "guards": list(GUARDS), "evidence": "theory208-comparison.json"},
        {"id": "t208-e-cross-associahedron", "source": "t145-object-01",
         "target": "t208-client-catalan", "kind": "rotation-graph-realization",
         "strength": "all-n-combinatorial", "lossy": False, "open_frontier": False,
         "reflects": True, "guards": list(GUARDS), "evidence": "theory208-catalan.json"},
        {"id": "t208-e-cross-bar", "source": "d-normalized-bar",
         "target": "t208-client-cocycle", "kind": "augmented-bar-contraction-adapter",
         "strength": "exact-low-degree-plus-general-schema", "lossy": False, "open_frontier": True,
         "reflects": True, "guards": list(GUARDS), "evidence": "theory208-cocycle.json"},
        {"id": "t208-e-cross-factorization", "source": "d-support-factorization",
         "target": "t208-client-propagation", "kind": "natural-system-adapter",
         "strength": "typed-open-laws", "lossy": False, "open_frontier": True,
         "reflects": True, "guards": list(GUARDS), "evidence": "theory208-propagation.json"},
        {"id": "t208-e-cross-work2", "source": "Work2-parented-square",
         "target": "t208-client-propagation", "kind": "four-state-effectivity-adapter",
         "strength": "constructed", "lossy": False, "open_frontier": False,
         "reflects": True, "guards": list(GUARDS), "evidence": "theory208-propagation.json"},
        {"id": "t208-e-cross-eml", "source": "EML-cell", "target": "t208-client-propagation",
         "kind": "shape-only-guarded-transfer", "strength": "nonassociativity-guarded",
         "lossy": True, "open_frontier": True, "reflects": False, "guards": list(GUARDS),
         "evidence": "theory208-propagation.json"},
        {"id": "t208-e-cross-etp", "source": "ETP-native-critical-cell",
         "target": "t208-client-propagation", "kind": "proof-fibre-comparison-schema",
         "strength": "typed-proposal", "lossy": False, "open_frontier": True,
         "reflects": True, "guards": list(GUARDS), "evidence": "theory208-propagation.json"},
    ))
    for relative in MODULE_PATHS:
        slug = Path(relative).stem.lower()
        node = "t208-formal-" + slug
        count = sum(row["module"] == "EnvLean." + Path(relative).stem for row in lean["declarations"])
        nodes.append({"id": node, "name": "EnvLean." + Path(relative).stem, "rank": 2,
                      "lineage": "theory208-formal", "status": "kernel-checked",
                      "carrier": relative, "features": [f"{count} exported declarations"],
                      "fiber": fibre(receiver="Lean-kernel", authority="kernel-checked",
                                     source_sha256=file_digest(relative))})
        edges.append({"id": "t208-e-formal-" + slug, "source": node, "target": "t208-theory",
                      "kind": "formal-module-of-campaign", "strength": "kernel-checked-build",
                      "lossy": False, "open_frontier": False, "reflects": True,
                      "guards": list(GUARDS), "evidence": "theory208-lean-build-receipt.json"})
    cells.extend((
        {"id": "t208-cell-catalan-source", "name": "all-n Catalan transport complex", "rank": 3,
         "status": "all-n-constructive", "incidence": ["t208-client-catalan", "t145-object-01"],
         "fiber": fibre(receiver="Catalan-rotation-source")},
        {"id": "t208-cell-kauffman-extension", "name": "loop-cocycle central extension", "rank": 3,
         "status": "exact-algebraic", "incidence": ["t208-client-cocycle", "d-normalized-bar"],
         "fiber": fibre(receiver="Kauffman-extension")},
        {"id": "t208-cell-finite-comparison", "name": "six finite comparison isomorphisms", "rank": 4,
         "status": "reconstructed-exact", "incidence": ["t208-client-catalan", "t208-client-comparison",
                                                           "t207-client-stabilization"],
         "fiber": fibre(receiver="cube-theta-comparison")},
        {"id": "t208-cell-comparison-horn", "name": "all-n comparison horn", "rank": 5,
         "status": "open-six-obligation", "incidence": ["t208-client-cocycle", "t208-client-catalan",
                                                          "t208-client-comparison"],
         "fiber": fibre(receiver="factorization-natural-comparison", authority="open")},
        {"id": "t208-cell-authority-ladder", "name": "four-state native authority ladder", "rank": 4,
         "status": "typed", "incidence": ["t208-client-comparison", "t208-client-propagation"],
         "fiber": fibre(receiver="Work2-comparison-authority")},
    ))
    for name, _arity, output, executor in SCHEMAS:
        routes.append({"id": "T208-SCHEMA-" + safe(name).upper(),
                       "role": "executable-search-schema", "status": "proposal-gated",
                       "evidence": executor, "route": [name, output],
                       "authority": "executable exact client", "residual": "manual promotion required"})
    for candidate in ranking["candidates"]:
        routes.append({"id": f"T208-SEARCH-{candidate['rank']:02d}",
                       "role": "ranked-manual-successor", "status": "open",
                       "evidence": "theory208-successor-ranking.json", "route": [candidate["id"]],
                       "authority": "manual synthesis", "residual": candidate["missing"]})
        residuals.append({"id": f"T208-RESIDUAL-{candidate['rank']:02d}",
                          "carrier": "t208-theory", "observer": "missing all-n comparison client",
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
        "identifier": "Coh_poly/Theory208-all-n-comparison-atlas/v1",
        "work": 20576, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory208/grammar-manifest.json",
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "For every n>=3 the Catalan residue-rotation source has rank-one signed "
            "cokernel. For 3<=n<=8 its exact induced map to the reduced TL cube-theta "
            "residual is a nonzero isomorphism. The arbitrary-n target theorem is equivalent "
            "to a guarded factorization-natural comparison contract and remains open."
        ),
        "authority": "all-n source, finite target, source-scoped normalization, and open comparison remain separate",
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
        deltas[name] = {"path": f"atlas-deltas/theory208/atlas/{name}.jsonl",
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
        "ten_typed_coordinates_first_class": sum(
            row.get("lineage") == "theory208-coordinate" for row in atlas_new["nodes"]) == 10,
        "atlas_referential_integrity": True,
        "successor_alternatives_retained": ranking["alternative_paths_retained"] == 7,
        "all_n_target_remains_open": load("theory208-comparison.json")["all_n_target"]["status"] == "open",
        "historical_replays_zero": complete["historical_work_replays"] == 0,
        "automatic_promotions_zero": complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory208-publication-panel-v1", "theory": 208,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "lean_digest": lean["digest"], "reconstruction_digest": reconstruction["digest"],
        "ranking_digest": ranking["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication panel failed: {checks}")
    outputs = {
        ROOT / "theory208-parent-pins.json": json_bytes(pins),
        ROOT / "theory208-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory208-lean-build-receipt.json": json_bytes(lean),
        ROOT / "theory208-independent-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory208-successor-ranking.json": json_bytes(ranking),
        ROOT / "theory208-publication-panel.json": json_bytes(panel),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory208/grammar-manifest.json")) != \
                grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory208/atlas/manifest.json")) != \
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
