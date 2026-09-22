#!/usr/bin/env python3
"""Append-only publication of Theory 238 into the global registries."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory237_publication import PublicationError, install, json_bytes
from theory238_campaign import PHASES
from theory238_common import FIRST_WORK, LAST_WORK, ROOT, digest, file_digest, finalize_panel, load, safe, seal, valid_digest, write_json
from theory238_search import RULES


PARENT_GRAMMAR = "atlas-deltas/theory237/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory237/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory238"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory238"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = (
    "carrier, coefficient, branch, occurrence, residual, direction, receiver, and authority retained",
    "exact and conditional recovery remain separate",
    "learned guidance allocates effort only; exact checking and manual adjudication retain authority",
    "kernel, finite, algebraic, computational, mixed-source, source, conditional, proposal, analogy, and negative statuses remain distinct",
)


def evidence_for(work):
    match = re.search(r"\((evidence/Theory238-[^)]+\.json)\)", (ROOT / f"work-{work}.md").read_text())
    if not match or not (ROOT / match.group(1)).is_file():
        raise PublicationError(f"missing Theory238 work/evidence address {work}")
    return match.group(1)


def phase_bounds():
    for index, (name, *_rest) in enumerate(PHASES):
        first = FIRST_WORK + 32 * index
        yield name, first, first + 31


def completeness():
    phases, receipts = [], []
    for name, first, last in phase_bounds():
        path = f"theory238-{name}-phase-panel.json"; panel = load(path)
        if not valid_digest(panel) or panel["failures"]:
            raise PublicationError(f"invalid phase panel {path}")
        phases.append({"phase": name, "path": path, "digest": panel["digest"], "sha256": file_digest(path), "work_range": [first, last]})
        for work in range(first, last + 1):
            evidence = evidence_for(work); row = load(evidence)
            if not valid_digest(row) or row["work"] != work or row["phase"] != name:
                raise PublicationError(f"receipt mismatch {work}")
            if row["panel_digest"] != panel["digest"] or not all(row["phase_checks"].values()):
                raise PublicationError(f"failed receipt {work}")
            receipts.append({"work": work, "evidence": evidence, "sha256": file_digest(evidence), "document": row["document"]})
    return seal({
        "schema": "Theory238-campaign-completeness-v1", "phase_panels": phases,
        "receipts": receipts, "phase_count": len(phases), "receipt_count": len(receipts),
        "work_range": [FIRST_WORK, LAST_WORK], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def benchmark_bundle():
    parent = load("benchmark-clients/manifest-v15.json")
    halo = load("theory238-halo.json")
    by_obligation = {row["obligation"]: row for row in halo["obligations"]}
    packets, entries = {}, []
    for entry in parent["clients"]:
        old = load(entry["path"]); packet = copy.deepcopy(old); packet.pop("digest", None)
        ids = [row["id"] for row in old["hard_obligations"]]
        rows = [by_obligation[identifier] for identifier in ids]
        packet.update({
            "schema": "BenchmarkClientSpec-v16", "spec_version": 16,
            "previous_packet_digest": old["digest"],
            "campaign_state": {
                "campaign": "Theory238",
                "authority": "append-only relaxation-controlled search and exact-local-mathematics delta; all hard obligations remain open",
                "bounded_advances": [row["Theory238_gain"] for row in rows],
                "conditioned_statuses": [row["conditioned_status"] for row in rows],
                "remaining_native_inputs": [row["residual"] for row in rows],
                "hard_discharges": [],
                "next_exact_input": next((row["residual"] for row in rows if row["conditioned_status"] != "unchanged-open"), rows[0]["residual"]),
            },
        })
        packet["version_pins"] = {
            **packet.get("version_pins", {}),
            "Theory238_governance_digest": load("theory238-governance.json")["digest"],
            "parent_v15_manifest_digest": parent["digest"],
            "relaxation_model_sha256": load("theory238-relaxation.json")["model"]["sha256"],
            "frozen_Theory237_deck_sha256": load("theory238-prospective-evaluation.json")["frozen_deck"]["sha256"],
            "authority_policy": "exact, conditional, source, proposal, and negative remain separate",
            "automatic_promotions": 0,
        }
        packet = seal(packet); path = f"benchmark-clients/{entry['client_id']}-v16.json"
        packets[path] = packet
        entries.append({"client_id": entry["client_id"], "path": path, "digest": packet["digest"], "spec_version": 16})
    manifest = seal({
        "schema": "BenchmarkClientManifest-v16", "registry_version": 16,
        "previous_manifest_path": "benchmark-clients/manifest-v15.json",
        "previous_manifest_digest": parent["digest"], "clients": entries,
        "policy": parent["policy"], "hard_discharge_count": 0,
        "local_advance_count": sum(row["conditioned_status"] != "unchanged-open" for row in halo["obligations"]),
        "automatic_promotions": 0,
    })
    return packets, manifest


def grammar_bundle():
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory238Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory238-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": evidence_for(work), "work": work,
            })
        rows.append({
            "name": "Theory238Phase" + safe(name).title().replace("-", ""), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory238-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": evidence_for(last), "work": last,
        })
    for rule in RULES:
        rows.append({
            "name": "T238" + rule.name, "arity": len(rule.inputs),
            "input_sorts": list(rule.inputs), "output_sort": rule.output,
            "guards": list(GUARDS), "lane": "theory238-construction-schema",
            "status": rule.authority, "semantic_executable": True,
            "executor": "apoly/theory238_search.py",
            "residual": ", ".join(rule.residuals) or "manual theorem promotion required",
            "evidence": "theory238-search.json", "work": LAST_WORK,
        })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + i, "payload": row}) + "\n" for i, row in enumerate(rows)).encode("ascii")
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": file_digest(PARENT_GRAMMAR), "parent_length": len(parent),
        "parent_target_digest": digest_value(parent), "delta_path": "atlas-deltas/theory238/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, coefficient, values, axes, shape, observer, authority, evidence, guards=()):
    source = load(evidence)
    typed = {"carrier": carrier, "coefficient": coefficient, "coordinate_type": kind, "observer": observer, "values": values, "axes": axes}
    return {
        "schema": "Theory238-coordinate-object-v1", "id": identifier,
        "coordinate_type": kind, "carrier": carrier, "coefficient": coefficient,
        "values": values, "axes": axes, "shape": shape, "normalization": "literal exact",
        "observer": observer, "authority": authority, "guards": list(guards), "symmetry": [],
        "provenance": {"extractor": "Theory238TypedCoordinate/v1", "path": evidence, "source_digest": source["digest"]},
        "raw_value_hash": digest(values), "shape_hash": digest(shape), "typed_value_hash": digest(typed),
        "semantic_hash": digest({"typed": typed, "guards": list(guards), "authority": authority}),
    }


def axis(labels, name="component"):
    return [{"name": name, "labels": labels}]


def coordinate_bundle():
    rows = [
        coordinate("coord-t238-trajectories", "RichTrajectoryProfile", "Theory228--238 construction trajectories", "exact counts", [426,1511,491,59,10], axis(["records","steps","inherited-rules","prospective-rich-records","rich-fields"]), [5], "censor-preserving ten-field export", "computational", "theory238-trajectories.json"),
        coordinate("coord-t238-generation", "RelaxationGenerationProfile", "59-client prospective relaxation deck", "exact counts", [6,2,242,14278], axis(["relaxable-axes","axis-cap","variants-per-client","total-generated"]), [4], "declared one/two-axis generation", "computational", "theory238-relaxation.json", ["hard guards excluded"]),
        coordinate("coord-t238-policy", "EqualBudgetPolicyMatrix", "five policies at checker budget 24", "exact counts", [[31,43,31,56,59],[956,741,941,279,171]], [{"name":"metric","labels":["recovered","checker-calls"]},{"name":"policy","labels":["flat","Theory237-hierarchy","profuse","learned-triage","adaptive"]}], [2,5], "equal-budget policy comparison", "computational-mixed", "theory238-relaxation.json", ["recovered splits into exact and conditional"]),
        coordinate("coord-t238-reservoirs", "ReviewReservoirProfile", "checked manual-review portfolio", "exact counts", [10,6,6,5,5,32], axis(["pareto","novelty","uncertainty","separator","random-tail","total"]), [6], "diverse portfolio extraction", "computational", "theory238-relaxation.json"),
        coordinate("coord-t238-frozen-deck", "LaterFrozenDeckOutcomeProfile", "immutable Theory237 prospective deck", "exact counts", [16,7,1,1,6,1], axis(["clients","exact-local","guarded-local","negative-control","conditional","unrecovered"]), [6], "later evaluation without deck mutation", "computational", "theory238-prospective-evaluation.json"),
        coordinate("coord-t238-ablations", "PolicyAblationProfile", "Theory238 controller", "exact counts", [15,9,0,0,0], axis(["hostiles","lineage-holdouts","unsafe-accepts","hard-guard-relaxations","automatic-promotions"]), [5], "information and safety ablation", "computational-negative", "theory238-ablations.json"),
        coordinate("coord-t238-forest", "FactorizationForestProfile", "binary words through length eight in truncated additive monoid", "exact counts", [510,3,12,1], axis(["words","max-height","Simon-bound","product-alias-witnesses"]), [4], "bounded exhaustive forest verification", "finite-exact", "theory238-mathematics.json"),
        coordinate("coord-t238-spectral-fold", "SpectralFoldResidualProfile", "normalized adjacency of C6", "Q", [0,"2/9",4], axis(["equitable-offblock-square","hostile-offblock-square","reconstruction-blocks"]), [3], "four-block spectral reconstruction", "finite-exact", "theory238-mathematics.json", ["symmetric finite client"]),
        coordinate("coord-t238-append", "AppendResolventFamilyProfile", "bases 2,3 and moduli 2..9", "exact counts", [16,11,2,8], axis(["clients","nonnormal","bases","moduli-per-base"]), [4], "exact rational resolvent family", "finite-exact", "theory238-mathematics.json"),
        coordinate("coord-t238-kpi", "DerivedKPiProfile", "K(3) tower and special fibre", "exact counts", [6,1,1,1], axis(["tower-levels","H0-rank","H1-rank","Tor1-rank"]), [4], "WPR derived completion", "algebraic-exact", "theory238-mathematics.json"),
        coordinate("coord-t238-c2", "FiniteC2ResidueProfile", "C2(F3) spherical incidence complex", "exact counts", [40,40,160,79,81,8,8], axis(["points","Lagrangians","flags","boundary-rank","H1","apartment-length","transvections"]), [7], "finite incidence enumeration", "finite-exact", "theory238-mathematics.json"),
        coordinate("coord-t238-disk", "UnitaryDiskLikeProfile", "weighted C^2 dagger-Frobenius algebra", "exact counts", [2,3,1,0], axis(["dimension","sphere-value","positive-pairing","special-normalization"]), [4], "string-diagram identity audit", "finite-exact", "theory238-mathematics.json"),
        coordinate("coord-t238-component-forest", "ComponentForestSeparationProfile", "loopy three-vertex graph", "exact counts", [1,1,1], axis(["same-edge-count","same-global-activity","component-separation"]), [3], "component-addressed activity", "mixed-exact-source", "theory238-crosslineage.json"),
        coordinate("coord-t238-hodge", "RestrictedSplitOcticHodgeProfile", "very-general separated-variable octic fourfold", "exact integers", [343,2499,344], axis(["primitive-rank","Gram-determinant-exponent","full-middle-rank"]), [3], "explicit cycle-span comparison", "mixed-exact-source", "theory238-crosslineage.json", ["very-general split locus only"]),
        coordinate("coord-t238-solid", "SolidSyntomicK3Profile", "K_syn(3) over Spf(Z3)", "exact booleans/counts", [1,1,1], axis(["special-H0","special-H1","dualizable"]), [3], "native receiver-local special fibre", "mixed-exact-source", "theory238-solid-syntomic.json"),
        coordinate("coord-t238-corpus", "PostBlindCorpusProfile", "Theory238 exact/adapter/surprise readers", "exact counts", [16,16,4,3], axis(["source-pins","candidates","rejections","reader-lanes"]), [4], "post-blind read-only intake", "source-audit", "theory238-corpus.json"),
        coordinate("coord-t238-search", "RecursiveSearchProfile", "Theory238 rich-state grammar", "exact counts", [491,83,574,83,38,37,8,12], axis(["inherited-rules","new-rules","registry","candidates","debt-free","conditional","holes","max-depth"]), [8], "bounded recursive saturation", "checked-proposal", "theory238-search.json"),
        coordinate("coord-t238-adjudication", "ManualAdjudicationProfile", "Theory238 search and review portfolios", "exact counts", [83,8,32,16,0], axis(["candidate-decisions","macro-decisions","portfolio-reviews","deck-reviews","automatic-promotions"]), [5], "manual authority firewall", "manual-scoped", "theory238-adjudication.json"),
        coordinate("coord-t238-halo", "BenchmarkHaloProfile", "four standing benchmark clients", "exact counts", [15,6,9,0], axis(["obligations","local-advances","unchanged","hard-discharges"]), [4], "blind-first conditioned halo", "manual-advisory", "theory238-halo.json"),
        coordinate("coord-t238-lean", "FormalAuthorityProfile", "Theory238 selective Lean kernel", "exact counts", [67,27,0], axis(["declarations","theorems","unexpected-axioms"]), [3], "kernel declaration export", "kernel-checked", "theory238-lean-build-receipt.json"),
        coordinate("coord-t238-campaign", "CampaignProfile", "Theory238 append-only ledger", "exact counts", [30,960,0], axis(["phases","works","automatic-promotions"]), [3], "campaign completeness", "protocol-exact", "theory238-campaign-ledger.json"),
    ]
    raw = "".join(atlas_canonical(row) + "\n" for row in rows).encode("ascii")
    parent_count = load("theory237-coordinate-delta.json")["target_count"]
    meta = seal({
        "schema": "Theory238-coordinate-delta-v1", "parent_count": parent_count,
        "parent_delta": "theory237-coordinate-delta.jsonl", "new_count": len(rows),
        "target_count": parent_count + len(rows), "jsonl": "theory238-coordinate-delta.jsonl",
        "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows,
    })
    return rows, raw, meta


def fibre(**updates):
    return {
        "carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
        "orientation": "retained", "occurrence": "retained", "action": "retained",
        "observer_family": "retained", "receiver": "retained", "source_version": "retained",
        "residual_family": "retained", "authority": "scoped", "registry_version": "Theory238-v1",
        **updates,
    }


def node(slug, name, status, carrier, rank=8, lineage="theory238-client", features=None):
    row = {"id": "t238-" + slug, "name": name, "rank": rank, "lineage": lineage, "status": status, "carrier": carrier, "fiber": fibre(authority=status, receiver=slug)}
    if features is not None:
        row["features"] = [features]
    return row


def atlas_additions(coordinates):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append(node("theory", "Theory238 relaxation-controlled search and typed residual completion", "mixed-authority", "theory238-synthesis.json", 153, "theory238"))
    edges.append({"id": "t238-e-parent", "source": "t237-theory", "target": "t238-theory", "kind": "relax-check-triage-continue-extension", "strength": "append-only", "lossy": False, "open_frontier": True, "reflects": True, "guards": list(GUARDS), "evidence": "theory238-synthesis.json"})
    clients = (
        ("governance","pinned governance","protocol-exact","theory238-governance.json"),
        ("blind","fresh blind benchmark and skeptic packet","advisory","theory238-blind.json"),
        ("trajectories","ten-field rich trajectories","computational","theory238-trajectories.json"),
        ("relaxation","relaxation controller and policy comparison","computational-mixed","theory238-relaxation.json"),
        ("prospective","later frozen-deck evaluation","computational","theory238-prospective-evaluation.json"),
        ("ablations","policy and information ablations","computational-negative","theory238-ablations.json"),
        ("mathematics","exact local stress clients","mixed-exact","theory238-mathematics.json"),
        ("solid","solid-syntomic K3 receiver","mixed-exact-source","theory238-solid-syntomic.json"),
        ("crosslineage","residual completion and restricted Hodge bridge","mixed-exact-source","theory238-crosslineage.json"),
        ("corpus","post-blind corpus intake","source-audit","theory238-corpus.json"),
        ("search","recursive rich-state grammar search","checked-proposal","theory238-search.json"),
        ("adjudication","complete manual adjudication","manual-scoped","theory238-adjudication.json"),
        ("halo","conditioned benchmark halo","manual-advisory","theory238-halo.json"),
        ("formal","selective Lean kernel","kernel-checked","theory238-lean-build-receipt.json"),
        ("reconstruction","independent reconstruction","independent-review","theory238-independent-reconstruction.json"),
        ("review","authority and scope review","independent-review","theory238-review.json"),
    )
    for slug, name, status, carrier in clients:
        nodes.append(node("client-" + slug, name, status, carrier))
        edges.append({"id": "t238-e-client-" + slug, "source": "t238-client-" + slug, "target": "t238-theory", "kind": "validated-client-of-campaign", "strength": status, "lossy": False, "open_frontier": True, "reflects": True, "guards": list(GUARDS), "evidence": carrier})
    for row in coordinates:
        slug = row["id"].removeprefix("coord-t238-")
        nodes.append(node("coord-" + slug, row["coordinate_type"], row["authority"], row["provenance"]["path"], 9, "theory238-coordinate", row["semantic_hash"]))
        edges.append({"id": "t238-e-coord-" + slug, "source": "t238-coord-" + slug, "target": "t238-theory", "kind": "typed-coordinate-of-campaign", "strength": row["authority"], "lossy": False, "open_frontier": False, "reflects": True, "guards": list(GUARDS), "evidence": row["provenance"]["path"]})
    sections = (
        ("architecture", "rich state, relaxation, checking, triage, and adaptive continuation", ["t238-client-trajectories","t238-client-relaxation","t238-client-prospective","t238-client-ablations"]),
        ("mathematics", "factorization, spectral, append, K(pi), C2, and disk-like clients", ["t238-client-mathematics","t238-client-solid"]),
        ("crosslineage", "residual completion, restricted Hodge, and solid comparison", ["t238-client-crosslineage","t238-client-solid"]),
        ("foundry", "corpus, recursive search, and adjudication", ["t238-client-corpus","t238-client-search","t238-client-adjudication"]),
        ("halo", "blind and conditioned benchmark halo", ["t238-client-blind","t238-client-halo"]),
        ("assurance", "formal proof, reconstruction, and authority review", ["t238-client-formal","t238-client-reconstruction","t238-client-review"]),
    )
    for index, (slug, name, incidence) in enumerate(sections):
        cells.append({"id": "t238-cell-" + slug, "name": name, "rank": 20 + index, "status": "guarded-cross-chart", "incidence": incidence, "fiber": fibre(authority="mixed-guarded", receiver=slug)})
    cells.append({"id": "t238-cell-unified", "name": "Theory238 guarded synthesis", "rank": 35, "status": "guarded-cross-chart", "incidence": [row["id"] for row in cells], "fiber": fibre(authority="mixed-guarded", receiver="unified")})

    search = load("theory238-search.json"); adjudication = load("theory238-adjudication.json")
    candidates = {row["candidate_id"]: row for row in search["retained_candidates"]}
    for index, decision in enumerate(adjudication["candidate_adjudications"], 1):
        candidate = candidates[decision["candidate_id"]]
        routes.append({"id": f"T238-ADJ-{index:03d}", "role": "manual-adjudication", "status": decision["manual_decision"], "evidence": "theory238-adjudication.json", "route": [decision["candidate_id"]] + candidate["route"], "authority": candidate["authority"], "residual": candidate["missing"] + candidate["residuals"]})
    macro_by_id = {row["macro_id"]: row for row in search["macro_rule_candidates"]}
    for index, decision in enumerate(adjudication["macro_adjudications"], 1):
        macro = macro_by_id[decision["macro_id"]]
        routes.append({"id": f"T238-MACRO-{index:02d}", "role": "macro-proposal-adjudication", "status": decision["manual_decision"], "evidence": "theory238-adjudication.json", "route": [decision["macro_id"]] + [f"{row['first']}->{row['second']}" for row in macro["instances"]], "authority": "proposal", "residual": ["bounded support only", "automatic registration false"]})
    for index, row in enumerate(adjudication["portfolio_reviews"], 1):
        routes.append({"id": f"T238-PORTFOLIO-{index:02d}", "role": "review-portfolio", "status": row["manual_decision"], "evidence": "theory238-adjudication.json", "route": [row["reservoir"], row["candidate_id"]], "authority": "manual-retrospective", "residual": ["not prospective training evidence"]})
    for index, row in enumerate(adjudication["later_deck_reviews"], 1):
        routes.append({"id": f"T238-DECK-{index:02d}", "role": "later-frozen-deck-review", "status": row["later_outcome"], "evidence": "theory238-prospective-evaluation.json", "route": [row["client_id"], row["target_type"]], "authority": row["expected_authority_ceiling"], "residual": [row["reason"]]})
    for index, row in enumerate(load("theory238-halo.json")["obligations"], 1):
        routes.append({"id": f"T238-HALO-{index:02d}", "role": "benchmark-halo", "status": row["conditioned_status"], "evidence": "theory238-halo.json", "route": [row["obligation"]], "authority": "manual-advisory", "residual": [row["residual"]]})
    for rule in RULES:
        routes.append({"id": "T238-SCHEMA-" + safe(rule.name).upper(), "role": "construction-schema", "status": rule.authority, "evidence": "apoly/theory238_search.py", "route": [rule.name, rule.output], "authority": rule.authority, "residual": list(rule.residuals) or ["manual theorem promotion required"]})
    for index, item in enumerate(load("theory238-synthesis.json")["successor_frontier"], 1):
        routes.append({"id": f"T238-SUCCESSOR-{index:02d}", "role": "ranked-successor", "status": "open", "evidence": "theory238-synthesis.json", "route": [item], "authority": "manual-scoped", "residual": [item]})
        residuals.append({"id": f"T238-RESIDUAL-SUCCESSOR-{index:02d}", "carrier": "t238-theory", "observer": "successor native debt", "kernel": item, "zero_means": item + " is discharged", "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="proposal-only")})
    for entry in load("benchmark-clients/manifest-v15.json")["clients"]:
        for obligation in load(entry["path"])["hard_obligations"]:
            residuals.append({"id": "T238-RESIDUAL-BENCHMARK-" + safe(obligation["id"]).upper(), "carrier": "t238-theory", "observer": entry["client_id"], "kernel": obligation["id"], "zero_means": "standing hard obligation has a native proof", "status": obligation["status"], "guards": list(GUARDS), "fiber": fibre(authority="open", receiver=entry["client_id"])})
    central = (
        ("THREE-AXIS-CAP", "three-axis relaxation cap", "three-axis hostile unresolved"),
        ("FRESH-PROSPECTIVE", "prospective filtering evidence", "genuinely later deck not yet evaluated"),
        ("HODGE-GLOBALIZATION", "split-octic globalization/descent/period", "restricted-family theorem does not globalize"),
        ("SOLID-GENERALIZATION", "solid receiver coefficient and descent", "receiver-local K3 not benchmark-wide"),
        ("C2-AFFINE", "finite-to-affine C2 globalization", "overlap/action/measurability missing"),
        ("HIGHER-DISK", "higher disk-like receiver", "n=1 skeleton only"),
    )
    for identifier, observer, kernel in central:
        residuals.append({"id": "T238-RESIDUAL-" + identifier, "carrier": "t238-theory", "observer": observer, "kernel": kernel, "zero_means": observer + " is natively discharged", "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="open")})
    return out


def atlas_bundle(coordinates, coordinate_meta):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(coordinates)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory238-relaxation-controlled-atlas/v1",
        "work": LAST_WORK, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory238/grammar-manifest.json",
        "halo": "halo-deltas/theory238/manifest.json",
        "benchmark_registry": "benchmark-clients/manifest-v16.json",
        "coordinate_registry": {"parent_count": coordinate_meta["parent_count"], "delta": coordinate_meta["jsonl"], "count": coordinate_meta["target_count"]},
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": load("theory238-synthesis.json")["central_theorem"],
        "authority": "relaxation and learned ordering never mutate mathematical authority; exact, conditional, source, proposal, and negative tiers remain separate",
    })
    target = dict(overlay); target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raws, collections, deltas = {}, {}, {}
    for name in COLLECTIONS:
        start, rows = len(parent[name]), new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n" for i, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows), "target_length": start + len(rows), "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": f"atlas-deltas/theory238/atlas/{name}.jsonl", "file_sha256": hashlib.sha256(raw).hexdigest(), "record_count": len(rows)}
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": file_digest(PARENT_ATLAS), "parent_semantic_digest": digest_value(parent),
        "collections": collections, "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    return parent, new, target, raws, manifest


def validate_atlas(parent, new, target):
    for name in COLLECTIONS:
        identifiers = [row["id"] for row in new[name]]
        if len(identifiers) != len(set(identifiers)) or set(identifiers).intersection(row["id"] for row in parent[name]):
            raise PublicationError(f"atlas ID collision {name}")
    node_ids = {row["id"] for row in target["nodes"]}
    for row in new["edges"]:
        if row["source"] not in node_ids or row["target"] not in node_ids:
            raise PublicationError(f"missing endpoint {row['id']}")
    relation_ids = node_ids | {row["id"] for row in target["edges"]} | {row["id"] for row in target["higher_cells"]}
    for row in new["higher_cells"]:
        if any(value not in relation_ids for value in row.get("incidence", [])):
            raise PublicationError(f"missing incidence {row['id']}")


def halo_manifest():
    packets = []
    for path, kind in (
        ("theory238-blind.md", "role-report"),
        ("theory238-blind.json", "packet"),
        ("theory238-blind-computation-panel.json", "packet"),
        ("theory238-halo.json", "packet"),
        ("theory238-halo-computation-panel.json", "packet"),
        ("theory238-corpus.json", "packet"),
        ("theory238-corpus-computation-panel.json", "packet"),
    ):
        value = load(path) if path.endswith(".json") else None
        packets.append({"path": path, "kind": kind, "sha256": file_digest(path), "digest": value.get("digest") if value else None})
    return seal({
        "schema": "Theory238-halo-delta-manifest-v1", "campaign": "Theory238",
        "parent_manifest": "halo-deltas/theory237/manifest.json",
        "parent_manifest_sha256": file_digest("halo-deltas/theory237/manifest.json"),
        "blind_input_manifest": "benchmark-clients/manifest-v15.json",
        "published_registry_manifest": "benchmark-clients/manifest-v16.json",
        "blind_isolation": "logical input boundary with content pins; not process sandboxing",
        "packet_count": len(packets), "packets": packets, "automatic_promotions": 0,
    })


def build(write=False):
    complete = completeness()
    benchmark_packets, benchmark_manifest = benchmark_bundle()
    grammar_rows, grammar_raw, grammar_manifest = grammar_bundle()
    coordinates, coordinate_raw, coordinate_meta = coordinate_bundle()
    parent, new, target, atlas_raw, atlas_manifest = atlas_bundle(coordinates, coordinate_meta)
    validate_atlas(parent, new, target)
    halo = halo_manifest(); relaxation = load("theory238-relaxation.json")
    assurance = seal({
        "schema": "Theory238-publication-assurance-v1",
        "Lean_digest": load("theory238-lean-build-receipt.json")["digest"],
        "reconstruction_digest": load("theory238-independent-reconstruction.json")["digest"],
        "review_digest": load("theory238-review.json")["digest"],
        "campaign_digest": load("theory238-campaign-ledger.json")["digest"],
        "checks": {
            "Lean_clean": not load("theory238-lean-build-receipt.json")["unexpected_axioms"],
            "reconstruction_green": load("theory238-independent-reconstruction-computation-panel.json")["failures"] == 0,
            "review_green": load("theory238-review-computation-panel.json")["failures"] == 0,
            "campaign_green": load("theory238-campaign-computation-panel.json")["failures"] == 0,
            "exact_conditional_separated": relaxation["equal_budget_policy_comparison"][-1]["debt_free_exact_recoveries"] == 24 and relaxation["equal_budget_policy_comparison"][-1]["valid_conditional_routes"] == 35,
            "frozen_deck_immutable": load("theory238-independent-reconstruction.json")["reconstruction"]["deck"]["null_originals"],
            "all_candidates_adjudicated": len(load("theory238-adjudication.json")["candidate_adjudications"]) == load("theory238-search.json")["candidate_count"],
            "macros_not_registered": all(not row["automatic_registration"] for row in load("theory238-adjudication.json")["macro_adjudications"]),
            "all_benchmarks_open": load("theory238-halo.json")["hard_discharges"] == 0,
            "RL_disabled": relaxation["RL_enabled"] is False,
            "zero_promotions": relaxation["automatic_promotions"] == 0,
        },
        "external_model": relaxation["model"], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    expected_counts = {"nodes": 38, "edges": 38, "higher_cells": 7, "proof_routes": 255, "residual_signatures": 39}
    checks = {
        "thirty_phase_panels": complete["phase_count"] == 30,
        "all_960_receipts": complete["receipt_count"] == 960,
        "grammar_parent_exact": grammar_manifest["parent_length"] == len(reconstruct_grammar(PARENT_GRAMMAR)),
        "grammar_delta_1073": grammar_manifest["delta_length"] == 960 + 30 + len(RULES) == 1073,
        "grammar_reconstructs": digest_value(reconstruct_grammar(PARENT_GRAMMAR) + grammar_rows) == grammar_manifest["target_digest"],
        "macro_proposals_excluded_from_grammar": not any(row["name"].startswith("T238-M") for row in grammar_rows),
        "twenty_one_coordinates": coordinate_meta["new_count"] == 21,
        "coordinate_parent_355": coordinate_meta["parent_count"] == 355,
        "atlas_parent_exact": atlas_manifest["parent_semantic_digest"] == digest_value(parent),
        "atlas_target_exact": atlas_manifest["target_semantic_digest"] == digest_value(target),
        "atlas_delta_counts": {name: len(new[name]) for name in COLLECTIONS} == expected_counts,
        "v16_registry": benchmark_manifest["registry_version"] == 16,
        "six_local_advances": benchmark_manifest["local_advance_count"] == 6,
        "all_benchmark_obligations_open": all(obligation["status"] == "open" for packet in benchmark_packets.values() for obligation in packet["hard_obligations"]),
        "halo_seven_packets": halo["packet_count"] == 7,
        "assurance_green": all(assurance["checks"].values()),
        "zero_replays_promotions": complete["historical_work_replays"] == complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory238-publication-panel-v1", "theory": 238,
        "completeness_digest": complete["digest"], "assurance_digest": assurance["digest"],
        "coordinate_delta_digest": coordinate_meta["digest"], "halo_manifest_digest": halo["digest"],
        "benchmark_manifest_digest": benchmark_manifest["digest"],
        "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication checks failed: {checks}")
    outputs = {
        ROOT / "theory238-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory238-publication-assurance.json": json_bytes(assurance),
        ROOT / "theory238-coordinate-delta.json": json_bytes(coordinate_meta),
        ROOT / "theory238-coordinate-delta.jsonl": coordinate_raw,
        ROOT / "theory238-closure-panel.json": json_bytes(panel),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
        HALO_DIRECTORY / "manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v16.json": json_bytes(benchmark_manifest),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark_manifest),
    }
    for path, packet in benchmark_packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs, mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory238/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory238/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return panel


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"], "atlas_target": panel["atlas_target_digest"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
