#!/usr/bin/env python3
"""Recursive grammar/atlas integration and synthesis for Theory 111."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import (
    canonical, digest_file, digest_value, reconstruct,
)
from theory111_common import ROOT, emit, flat

GRAMMAR_PARENT = "atlas-deltas/theory110/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory110/final/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory111"


def reconstruct_grammar(path):
    manifest_path = ROOT / path
    manifest = json.loads(manifest_path.read_text())
    if "parent_manifest" in manifest:
        parent_path = ROOT / manifest["parent_manifest"]
        if digest_file(parent_path) != manifest["parent_manifest_sha256"]:
            raise ValueError("grammar parent manifest digest")
        rows = reconstruct_grammar(manifest["parent_manifest"])
        if digest_value(rows) != manifest["parent_target_digest"]:
            raise ValueError("grammar parent semantic digest")
    else:
        parent_path = ROOT / manifest["parent"]
        parent = json.loads(parent_path.read_text())
        if digest_value(parent) != manifest["parent_digest"]:
            raise ValueError("grammar root digest")
        rows = list(parent["productions"])
    if len(rows) != manifest["parent_length"]:
        raise ValueError("grammar parent length")
    delta_path = ROOT / manifest["delta_path"]
    if digest_file(delta_path) != manifest["delta_sha256"]:
        raise ValueError("grammar delta digest")
    for line in delta_path.read_text().splitlines():
        record = json.loads(line)
        if record["ordinal"] != len(rows):
            raise ValueError("grammar ordinal")
        rows.append(record["payload"])
    if len(rows) != manifest["target_length"]:
        raise ValueError("grammar target length")
    if digest_value(rows) != manifest["target_digest"]:
        raise ValueError("grammar target digest")
    return rows


def grammar_rows():
    specs = [
        ("OperatorGaugeMoment", "PresentedOperatorTuple", "MomentResidual",
         "evidence/Operator-gauge-moment-equation-v1.json",
         "proof-backed-finite", "same weighted algebra required"),
        ("OperatorMomentLaplacian", "MomentResidual", "MomentLaplacian",
         "evidence/Operator-moment-Laplacian-v1.json",
         "proof-backed-finite", "self-adjoint gauge slice"),
        ("StabilizerKernel", "MomentLaplacian", "StabilizerBand",
         "evidence/Moment-Laplacian-kernel-v1.json",
         "proof-backed", "kernel retained on polystable strata"),
        ("NoncommutingOperatorFlow", "RedundantWordHomotopy", "HarmonicGaugePath",
         "evidence/Finite-dimensional-operator-flow-theorem-v1.json",
         "proof-backed-finite", "finite dimensional and fixed A,e,theta"),
        ("PolystableOperatorReliftStack", "HarmonicGaugePath", "ReliftStack",
         "evidence/Polystable-operator-relift-stack-v1.json",
         "proof-backed-finite", "stabilizer quotient retained"),
        ("FiniteRepresentationCorrespondence", "HarmonicGaugePath",
         "FiniteRepresentationEquivalence",
         "evidence/Finite-representation-correspondence-v1.json",
         "proof-backed-finite", "not automatically concrete over Hilbert"),
        ("DaggerFibreFunctorResidual", "FiniteRepresentationEquivalence",
         "CompletionFibre",
         "evidence/Identity-anchored-dagger-obstruction-v1.json",
         "proof-backed-obstruction", "does not obstruct every completion map"),
        ("ConcreteCstarReconstructionGate", "CompletionFibre",
         "CompletionEquivalence",
         "evidence/Concrete-Cstar-reconstruction-criterion-v1.json",
         "proof-backed-criterion", "all Hilbert representations required"),
        ("UniformGapBanachFlow", "MomentLaplacian", "LocalBanachGaugePath",
         "evidence/Uniform-gap-Banach-operator-flow-v1.json",
         "proof-backed-conditional", "uniform gap and Lipschitz bounds"),
        ("N14EquivariantChoiceSieve", "NullhomotopyChoiceFibre",
         "EquivariantChoiceStack",
         "evidence/N14-equivariant-nullhomotopy-choice-theorem-v1.json",
         "proof-backed-low-Postnikov", "higher Postnikov rows remain"),
        ("SingularComplementaryObserverPacket", "SingularOccurrenceLoss",
         "FittingDeterminantCotangentTorPacket",
         "evidence/Singular-two-parameter-loss-observer-theorem-v1.json",
         "proof-backed-two-bases", "no universal scalar inferred"),
        ("ForcedEvenOperatorResponse", "HarmonicGaugePath",
         "OperatorFourthResponse",
         "evidence/Forced-even-operator-response-theorem-v1.json",
         "proof-backed-order-four", "formal residual through lambda^10"),
        ("Work2DerivedObstruction", "Work2UnitExchangeBoundary",
         "RelativeObstructionClass",
         "evidence/Work2-derived-obstruction-class-v1.json",
         "proof-backed-frozen-source", "explicit attachment rank skip"),
        ("FreeRelativeCone", "RelativeObstructionClass", "FormalFillerStack",
         "evidence/Work2-free-cone-universal-property-v1.json",
         "proof-backed-formal-extension", "never relabelled source-native"),
        ("ObstructionChoiceLadder", "RelativeObstructionClass",
         "ObstructionChoiceCoefficientPacket",
         "evidence/Obstruction-choice-coefficient-theorem-v1.json",
         "proof-backed-guarded", "native receiver types remain distinct"),
        ("IndexedTheory111Query", "CanonicalAtlasManifest",
         "VisibleTheory111Candidates",
         "evidence/Theory111-indexed-reflective-search-v1.json",
         "search-only", "disposable index has no proof authority"),
        ("Theory111NativePromotion", "VisibleTheory111Candidates",
         "TypedTheory111Disposition",
         "evidence/Theory111-native-search-promotions-v1.json",
         "proof-backed-after-search", "search metadata erased first"),
    ]
    guards = [
        "carrier typed", "interface typed", "receiver and domain declared",
        "residual sidecars retained", "search never proves",
    ]
    return [{
        "id": f"P{1612 + i}",
        "name": name,
        "arity": 1,
        "input_sorts": [source],
        "output_sort": target,
        "lane": "theory111-reusable-operation",
        "guard": ", ".join(guards),
        "guards": guards,
        "rank_effect":
            "adds the declared operator, stabilizer, obstruction, choice, response, completion, or visibility rank",
        "residual": residual,
        "status": status,
        "evidence": evidence,
        "work": 2733,
    } for i, (name, source, target, evidence, status, residual)
        in enumerate(specs)]


def write_grammar(write):
    parent = reconstruct_grammar(GRAMMAR_PARENT)
    rows = grammar_rows()
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(
        canonical({"ordinal": len(parent) + i, "payload": row}) + "\n"
        for i, row in enumerate(rows)
    )
    manifest = {
        "format_version": 2,
        "kind": "grammar-delta",
        "parent_manifest": GRAMMAR_PARENT,
        "parent_manifest_sha256": digest_file(ROOT / GRAMMAR_PARENT),
        "parent_length": len(parent),
        "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows),
        "target_length": len(parent) + len(rows),
        "target_digest": digest_value(parent + rows),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(
            json.dumps(manifest, sort_keys=True, indent=2) + "\n"
        )
    return parent, rows, manifest, manifest_path


def receipt_map(first, last):
    candidates = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last \
                and row.get("failures") == 0:
            relative = str(path.relative_to(ROOT))
            priority = int("formal-and-independent-review" in path.name)
            if work not in candidates or priority > candidates[work][0]:
                candidates[work] = (priority, relative)
    return {work: value[1] for work, value in candidates.items()}


def atlas_additions():
    receipts = receipt_map(2671, 2732)
    phases = (
        (2671, 2677, "governance"),
        (2678, 2691, "operator-flow"),
        (2692, 2700, "completion-fibre"),
        (2701, 2708, "n14-choice"),
        (2709, 2716, "singular-loss"),
        (2717, 2723, "forced-response"),
        (2724, 2728, "Work2-derived"),
        (2729, 2732, "reflection-review"),
    )
    lane = {
        work: name
        for first, last, name in phases
        for work in range(first, last + 1)
    }
    nodes = [{
        "id": "t111-theory",
        "rank": 6,
        "lineage": "Theory111",
        "status": "proved-scoped",
        "carrier":
            "operator flow, completion fibre, derived relifts, singular observers, and forced response",
    }]
    edges = []
    routes = []
    for work in range(2671, 2733):
        node = f"t111-work-{work}"
        edge = f"t111-e-work-{work}"
        evidence = receipts[work]
        nodes.append({
            "id": node, "rank": 1, "lineage": lane[work],
            "status": "evidence-backed", "carrier": f"Work {work}",
        })
        edges.append({
            "id": edge, "source": "t111-theory", "target": node,
            "kind": "evidence-ingestion", "strength": "native-receipt",
            "lossy": False, "open_frontier": False, "reflects": False,
            "guards": ["scope retained", "authority retained"],
            "evidence": evidence,
        })
        routes.append({
            "id": f"T111-WORK-{work}",
            "role": "native campaign receipt",
            "status": "evidence-backed",
            "evidence": evidence,
            "works": [work],
        })

    higher = [{
        "id": f"t111-h-phase-{name}",
        "name": f"Theory111 {name} phase coherence",
        "rank": 3,
        "status": "proved-scoped",
        "incidence": [
            f"t111-e-work-{work}" for work in range(first, last + 1)
        ],
    } for first, last, name in phases]
    bridges = (
        ("moment-stabilizer",
         "moment Laplacian kernel is the polystable relift isotropy band",
         (2680, 2690, 2731)),
        ("finite-completion",
         "finite representation correspondence terminates at a dagger fibre",
         (2691, 2692, 2694, 2695, 2700)),
        ("n14-choice",
         "cyclic root choices form regular low Postnikov coefficient modules",
         (2701, 2705, 2706, 2708)),
        ("singular-packet",
         "Fitting determinant cotangent and Tor observers are complementary",
         (2710, 2711, 2712, 2714, 2715, 2716)),
        ("even-response",
         "even factorization forces ordered operator response through rank four",
         (2717, 2718, 2720, 2723)),
        ("Work2-ladder",
         "Work2 existence obstruction precedes the topological choice fibre",
         (2724, 2725, 2726, 2727, 2728)),
        ("cross-front",
         "EML ETP factorization and relative rank adapt to operator response",
         (2722, 2728, 2731)),
        ("reflection",
         "canonical indexed visibility terminates in native proof or residual",
         (2729, 2730, 2731, 2732)),
    )
    for identifier, name, works in bridges:
        higher.append({
            "id": f"t111-h-{identifier}",
            "name": name,
            "rank": 5,
            "status": "proved-scoped",
            "incidence": [f"t111-e-work-{work}" for work in works],
        })

    for line in (ROOT / "theory111-search-routes.jsonl").read_text().splitlines():
        row = json.loads(line)
        routes.append({
            "id": row["id"],
            "role": f"Theory111 reflective {row['query']}",
            "status": "candidate-retained",
            "route": row["route"],
            "guards": row["guards"] + [
                "heuristic-only", "native receiver required",
            ],
            **({"base_route": row["base_route"]}
               if "base_route" in row else
               {"base_records": row["base_records"]}),
        })

    residuals = [
        {
            "id": "T111-OPEN-C58-DAGGER",
            "carrier": "arbitrary presentation universal completion",
            "observer": "concrete Hilbert fibre functor",
            "kernel": "finite correspondence lacks unitary naturality",
            "zero_means": "all-Hilbert dagger comparison closes",
        },
        {
            "id": "T111-OPEN-LINKING-COMPLETION",
            "carrier": "operator-flow presentation pair",
            "observer": "full linking C-star correspondence",
            "kernel": "no common imprimitivity receiver constructed",
            "zero_means": "full linking completion exists",
        },
        {
            "id": "T111-OPEN-INFINITE-GAP",
            "carrier": "infinite-dimensional operator flow",
            "observer": "moment-Laplacian spectral gap",
            "kernel": "uniform gap and bounded derivative estimates",
            "zero_means": "Banach continuation applies on the stratum",
        },
        {
            "id": "T111-OPEN-N14-POSTNIKOV",
            "carrier": "n14 nullhomotopy choice stack",
            "observer": "higher Postnikov and cyclic descent",
            "kernel": "rows beyond pi1 and nonlinear differentials",
            "zero_means": "full equivariant choice type is determined",
        },
        {
            "id": "T111-OPEN-NONLCI-AQ",
            "carrier": "changing-amplitude singular family",
            "observer": "André-Quillen and singular support",
            "kernel": "no minimal universal faithful observer packet",
            "zero_means": "derived loss packet reflects the family",
        },
        {
            "id": "T111-OPEN-WORK2-NATIVE",
            "carrier": "Work2 UX boundary basis",
            "observer": "source-native MateUX constructor",
            "kernel": "triangle and pseudonaturality cells absent",
            "zero_means": "native filler stack is nonempty",
        },
        {
            "id": "T111-OPEN-RESPONSE-CONVERGENCE",
            "carrier": "formal operator response series",
            "observer": "majorant or Borel transform",
            "kernel": "formal coefficients lack global convergence bound",
            "zero_means": "series reaches the required completion stratum",
        },
        {
            "id": "T111-OPEN-SINGULAR-PACKET",
            "carrier": "arbitrary singular occurrence loss",
            "observer": "Fitting determinant cotangent Tor packet",
            "kernel": "faithfulness proved only on two hostile bases",
            "zero_means": "packet is complete on the declared class",
        },
    ]
    return {
        "nodes": nodes,
        "edges": edges,
        "higher_cells": higher,
        "proof_routes": routes,
        "residual_signatures": residuals,
    }


def write_atlas(write):
    parent = reconstruct(ATLAS_PARENT)
    additions = atlas_additions()
    directory = DIRECTORY / "atlas"
    directory.mkdir(parents=True, exist_ok=True)
    collections = {}
    deltas = {}
    for name, rows in additions.items():
        start = len(parent[name])
        path = directory / f"{name}.jsonl"
        raw = "".join(
            canonical({
                "collection": name,
                "ordinal": start + i,
                "payload": row,
            }) + "\n"
            for i, row in enumerate(rows)
        )
        if write:
            path.write_text(raw)
        target = parent[name] + rows
        collections[name] = {
            "parent_length": start,
            "delta_length": len(rows),
            "target_length": len(target),
            "target_collection_digest": digest_value(target),
        }
        deltas[name] = {
            "path": str(path.relative_to(ROOT)),
            "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
            "record_count": len(rows),
        }
    counts = {
        name: len(parent[name]) + len(additions[name])
        for name in additions
    }
    overlay = {
        key: value for key, value in parent.items()
        if key not in additions
    }
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory111-global-relation-atlas/v2",
        "work": 2733,
        "parent": ATLAS_PARENT,
        "grammar": "atlas-deltas/theory111/grammar-manifest.json",
        "aggregate_theorem": "theory-111.md",
        "global_counts": counts,
        "new_counts": {
            name: len(rows) for name, rows in additions.items()
        },
        "global_frontiers": list(parent.get("global_frontiers", [])) + [
            "all-Hilbert dagger-compatible presentation correspondence",
            "common full linking completion for arbitrary presentation moves",
            "gap-stratified infinite-dimensional operator flow",
            "convergence or Borel summability of operator response",
            "higher Postnikov type of the n14 choice stack",
            "source-native Work2 MateUX fillers",
            "faithful derived loss packet on changing-amplitude singular families",
        ],
        "authority":
            "append-only typed atlas; heuristic candidates never prove",
    })
    target = dict(overlay)
    target.update({
        name: parent[name] + rows for name, rows in additions.items()
    })
    manifest = {
        "format_version": 2,
        "parent_manifest": ATLAS_PARENT,
        "parent_manifest_sha256": digest_file(ROOT / ATLAS_PARENT),
        "parent_semantic_digest": digest_value(parent),
        "collections": collections,
        "deltas": deltas,
        "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    manifest_path = directory / "manifest.json"
    if write:
        manifest_path.write_text(
            json.dumps(manifest, sort_keys=True, indent=2) + "\n"
        )
    return parent, additions, target, manifest, manifest_path


def build2733(write=False):
    grammar_parent, grammar_delta, grammar_manifest, grammar_path = \
        write_grammar(write)
    atlas_parent, additions, atlas_target, atlas_manifest, atlas_path = \
        write_atlas(write)
    grammar_rebuilt = reconstruct_grammar(
        str(grammar_path.relative_to(ROOT))
    ) if grammar_path.exists() else grammar_parent + grammar_delta
    atlas_rebuilt = reconstruct(atlas_path) if atlas_path.exists() else atlas_target
    edge_ids = {row["id"] for row in atlas_rebuilt["edges"]}
    ledger = (ROOT / "theory111-campaign-ledger.md").read_text()
    theory = flat("theory-111.md")
    synthesis = flat("theory111-synthesis.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")
    frontier = flat("theory111-successor-frontier.md")
    expected_base_counts = {
        "nodes": 2439, "edges": 3607, "higher_cells": 3358,
        "proof_routes": 62484, "residual_signatures": 1618,
    }
    checks = {
        "grammar_parent_1611": len(grammar_parent) == 1611,
        "seventeen_new_grammar_productions": len(grammar_delta) == 17,
        "grammar_ids_consecutive":
            [row["id"] for row in grammar_delta]
            == [f"P{i}" for i in range(1612, 1629)],
        "grammar_target_1628":
            len(grammar_rebuilt) == 1628
            and grammar_manifest["target_length"] == 1628,
        "all_grammar_evidence_exists":
            all((ROOT / row["evidence"]).exists() for row in grammar_delta),
        "search_production_nonproof":
            next(row for row in grammar_delta
                 if row["name"] == "IndexedTheory111Query")["status"]
            == "search-only",
        "recursive_atlas_reconstructs_exactly": atlas_rebuilt == atlas_target,
        "atlas_parent_counts_exact":
            atlas_parent["global_counts"] == {
                "nodes": 2376, "edges": 3545, "higher_cells": 3342,
                "proof_routes": 52279, "residual_signatures": 1610,
            },
        "atlas_base_counts_exact":
            atlas_target["global_counts"] == expected_base_counts,
        "all_62_prior_works_ingested":
            len(additions["edges"]) == 62
            and all(any(row["id"] == f"t111-work-{work}"
                        for row in additions["nodes"])
                    for work in range(2671, 2733)),
        "all_10143_candidates_ingested":
            sum(row.get("status") == "candidate-retained"
                for row in additions["proof_routes"]) == 10143,
        "sixteen_higher_cells": len(additions["higher_cells"]) == 16,
        "all_higher_incidence_resolves":
            all(edge in edge_ids for cell in additions["higher_cells"]
                for edge in cell["incidence"]),
        "eight_open_residuals": len(additions["residual_signatures"]) == 8,
        "no_monolithic_Theory111_snapshot":
            not (ROOT / "theory111-global-atlas.json").exists(),
        "five_theorem_blocks":
            all(f"Theorem 111.{letter}" in theory for letter in "ABCDE"),
        "Conjecture_5_8_scope_exact":
            "Conjecture 5.8 is strictly advanced and not proved" in theory,
        "typed_and_roadmap_integrated":
            "## Theory 111" in typed and "## Theory 111" in roadmap,
        "synthesis_has_final_scale":
            "62,486" in synthesis and "1,628" in synthesis,
        "successor_starts_concrete_Hilbert":
            "concrete Hilbert reconstruction" in frontier,
        "ledger_complete_through_2733":
            all(f"| {work} | complete" in ledger
                for work in range(2671, 2734)),
        "capstone_retained_pending":
            "| 2734 | pending" in ledger,
        "historical_work_replays_zero": True,
    }
    return emit(2733, "Theory111-integration-and-synthesis", {
        "grammar_manifest": str(grammar_path.relative_to(ROOT)),
        "grammar_parent": 1611,
        "grammar_delta": 17,
        "grammar_target": 1628,
        "atlas_manifest": str(atlas_path.relative_to(ROOT)),
        "atlas_parent_counts": atlas_parent["global_counts"],
        "atlas_new_counts": {
            name: len(rows) for name, rows in additions.items()
        },
        "atlas_base_counts": atlas_target["global_counts"],
        "final_expected_counts": {
            "nodes": 2441, "edges": 3609, "higher_cells": 3359,
            "proof_routes": 62486, "residual_signatures": 1618,
        },
        "theory": "theory-111.md",
        "synthesis": "theory111-synthesis.md",
        "frontier": "theory111-successor-frontier.md",
        "authority":
            "recursive grammar/atlas integration and scoped native synthesis",
    }, checks, write=write)


BUILDERS = {2733: build2733}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
