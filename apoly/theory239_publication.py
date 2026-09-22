#!/usr/bin/env python3
"""Append-only publication of Theory 239 into the global registries."""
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
from theory239_campaign import PHASES
from theory239_common import (
    FIRST_WORK,
    LAST_WORK,
    ROOT,
    digest,
    file_digest,
    finalize_panel,
    load,
    safe,
    seal,
    valid_digest,
)
from theory239_search import RULES


PARENT_GRAMMAR = "atlas-deltas/theory238/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory238/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory239"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory239"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = (
    "same object and family, codimension/bidegree, coefficient and Tate twist retained",
    "filtration, effectivity, monodromy/descent, occurrence, receiver, provenance, and authority retained",
    "literature and search propose; exact local checks and receiver-local manual mathematics adjudicate",
    "kernel, finite, algebraic, source, mixed, conditional, proposal, analogy, negative, and formal statuses remain distinct",
)


def evidence_for(work):
    match = re.search(r"\((evidence/Theory239-[^)]+\.json)\)", (ROOT / f"work-{work}.md").read_text())
    if not match or not (ROOT / match.group(1)).is_file():
        raise PublicationError(f"missing Theory239 work/evidence address {work}")
    return match.group(1)


def phase_bounds():
    for index, (name, *_rest) in enumerate(PHASES):
        first = FIRST_WORK + 32 * index
        yield name, first, first + 31


def completeness():
    phases, receipts = [], []
    for name, first, last in phase_bounds():
        path = f"theory239-{name}-phase-panel.json"
        panel = load(path)
        if not valid_digest(panel) or panel["failures"]:
            raise PublicationError(f"invalid phase panel {path}")
        phases.append({
            "phase": name,
            "path": path,
            "digest": panel["digest"],
            "sha256": file_digest(path),
            "work_range": [first, last],
        })
        for work in range(first, last + 1):
            evidence = evidence_for(work)
            row = load(evidence)
            if not valid_digest(row) or row["work"] != work or row["phase"] != name:
                raise PublicationError(f"receipt mismatch {work}")
            if row["panel_digest"] != panel["digest"] or not all(row["phase_checks"].values()):
                raise PublicationError(f"failed receipt {work}")
            receipts.append({
                "work": work,
                "evidence": evidence,
                "sha256": file_digest(evidence),
                "document": row["document"],
            })
    return seal({
        "schema": "Theory239-campaign-completeness-v1",
        "phase_panels": phases,
        "receipts": receipts,
        "phase_count": len(phases),
        "receipt_count": len(receipts),
        "work_range": [FIRST_WORK, LAST_WORK],
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def _halo_index(halo):
    rows = halo.get("obligations", halo.get("conditioned_obligations", []))
    if not rows:
        rows = [
            {**obligation, "client": client["client"]}
            for client in halo.get("clients", [])
            for obligation in client.get("obligations", [])
        ]
    return {row.get("obligation", row.get("id")): row for row in rows}


def _row_field(row, *keys, default=None):
    for key in keys:
        if key in row:
            return row[key]
    return default


def benchmark_bundle():
    parent = load("benchmark-clients/manifest-v16.json")
    halo = load("theory239-halo.json")
    indexed = _halo_index(halo)
    packets, entries = {}, []
    local_advances = 0
    for entry in parent["clients"]:
        old = load(entry["path"])
        packet = copy.deepcopy(old)
        packet.pop("digest", None)
        gains, statuses, residuals = [], [], []
        for obligation in old["hard_obligations"]:
            identifier = obligation["id"]
            row = indexed.get(identifier)
            if row is None:
                gain = "Theory239 Hodge detour sentinel found no typed deep trigger; this obligation is unchanged"
                status = "unchanged-open"
                residual = obligation["statement"]
            else:
                gain = _row_field(row, "Theory239_gain", "gain", "bounded_advance", default="scoped review only")
                status = _row_field(row, "conditioned_status", "status", default="unchanged-open")
                residual = _row_field(row, "remaining_native_input", "residual", "remaining", default=obligation["statement"])
            gains.append(gain)
            statuses.append(status)
            residuals.append(residual)
            local_advances += status not in ("unchanged-open", "no-change", "no-discharge")
        packet.update({
            "schema": "BenchmarkClientSpec-v17",
            "spec_version": 17,
            "previous_packet_digest": old["digest"],
            "campaign_state": {
                "campaign": "Theory239",
                "authority": "append-only Hodge bridge foundry delta; all standing hard obligations remain open",
                "bounded_advances": gains,
                "conditioned_statuses": statuses,
                "remaining_native_inputs": residuals,
                "hard_discharges": [],
                "next_exact_input": next((r for s, r in zip(statuses, residuals) if s != "unchanged-open"), residuals[0]),
            },
        })
        packet["version_pins"] = {
            **packet.get("version_pins", {}),
            "Theory239_governance_digest": load("theory239-governance.json")["digest"],
            "Theory239_search_digest": load("theory239-search.json")["digest"],
            "Theory239_adjudication_digest": load("theory239-adjudication.json")["digest"],
            "Theory239_trajectory_policy_digest": load("theory239-trajectory-policy.json")["digest"],
            "parent_v16_manifest_digest": parent["digest"],
            "authority_policy": "search and source proximity never promote a claim",
            "automatic_promotions": 0,
        }
        packet = seal(packet)
        path = f"benchmark-clients/{entry['client_id']}-v17.json"
        packets[path] = packet
        entries.append({
            "client_id": entry["client_id"],
            "path": path,
            "digest": packet["digest"],
            "spec_version": 17,
        })
    manifest = seal({
        "schema": "BenchmarkClientManifest-v17",
        "registry_version": 17,
        "previous_manifest_path": "benchmark-clients/manifest-v16.json",
        "previous_manifest_digest": parent["digest"],
        "clients": entries,
        "policy": parent["policy"],
        "hard_discharge_count": 0,
        "local_advance_count": local_advances,
        "automatic_promotions": 0,
    })
    return packets, manifest


def grammar_bundle():
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory239Work{work}",
                "arity": 1,
                "input_sorts": ["ScopedEvidence"],
                "output_sort": "ClaimReceipt",
                "guards": list(GUARDS),
                "lane": "theory239-receipt",
                "status": "receipt-address",
                "semantic_executable": False,
                "executor": None,
                "residual": "receipt is not itself a proof",
                "evidence": evidence_for(work),
                "work": work,
            })
        rows.append({
            "name": "Theory239Phase" + safe(name).title().replace("-", ""),
            "arity": 1,
            "input_sorts": ["TypedClaimFamily"],
            "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS),
            "lane": "theory239-phase",
            "status": "panel-backed",
            "semantic_executable": False,
            "executor": None,
            "residual": "authority remains claim-local",
            "evidence": evidence_for(last),
            "work": last,
        })
    for rule in RULES:
        rows.append({
            "name": "T239" + rule.name,
            "arity": len(rule.inputs),
            "input_sorts": list(rule.inputs),
            "output_sort": rule.output,
            "guards": list(GUARDS),
            "lane": "theory239-Hodge-construction-schema",
            "status": rule.authority,
            "semantic_executable": True,
            "executor": "apoly/theory239_search.py",
            "residual": ", ".join(rule.residuals) or "manual theorem promotion required",
            "evidence": "theory239-search.json",
            "work": LAST_WORK,
        })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + i, "payload": row}) + "\n" for i, row in enumerate(rows)).encode("ascii")
    manifest = {
        "format_version": 2,
        "kind": "grammar-delta",
        "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "parent_length": len(parent),
        "parent_target_digest": digest_value(parent),
        "delta_path": "atlas-deltas/theory239/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(),
        "delta_length": len(rows),
        "target_length": len(parent) + len(rows),
        "target_digest": digest_value(parent + rows),
    }
    return parent, rows, raw, manifest


def coordinate(identifier, kind, carrier, coefficient, values, axes, shape, observer, authority, evidence, guards=()):
    source = load(evidence)
    typed = {
        "carrier": carrier,
        "coefficient": coefficient,
        "coordinate_type": kind,
        "observer": observer,
        "values": values,
        "axes": axes,
    }
    return {
        "schema": "Theory239-coordinate-object-v1",
        "id": identifier,
        "coordinate_type": kind,
        "carrier": carrier,
        "coefficient": coefficient,
        "values": values,
        "axes": axes,
        "shape": shape,
        "normalization": "literal exact",
        "observer": observer,
        "authority": authority,
        "guards": list(guards),
        "symmetry": [],
        "provenance": {"extractor": "Theory239TypedCoordinate/v1", "path": evidence, "source_digest": source["digest"]},
        "raw_value_hash": digest(values),
        "shape_hash": digest(shape),
        "typed_value_hash": digest(typed),
        "semantic_hash": digest({"typed": typed, "guards": list(guards), "authority": authority}),
    }


def axis(labels, name="component"):
    return [{"name": name, "labels": labels}]


def coordinate_bundle():
    corpus = load("theory239-corpus.json")
    search = load("theory239-search.json")
    adjudication = load("theory239-adjudication.json")
    halo = load("theory239-halo.json")
    statuses = search["status_counts"]
    hodge_math = "theory239-hodge-mathematics.json"
    obstructions = "theory239-hodge-obstructions.json"
    rows = [
        coordinate(
            "coord-t239-augmentation-monodromy",
            "AugmentationMonodromyProfile",
            "Aug(Z^8)^tensor3 inside the very-general split-octic primitive cycle local system",
            "Z with Q realization and Tate twist Q(2)",
            [343, 0, 2499],
            axis(["lattice-rank", "global-flat-labelled-invariant-rank", "scaled-Gram-determinant-exponent"]),
            [3],
            "exact augmentation representation together with the source-scoped geometric full-root-monodromy realization",
            "mixed-exact-source",
            hodge_math,
            ["ordered cover and unordered descent distinguished", "zero invariant rank does not erase the descended sub-local-system"],
        ),
        coordinate(
            "coord-t239-plane-wall",
            "PlaneWallIncidenceProfile",
            "planes in octic fourfolds",
            "exact integer dimensions",
            [1287, 45, 9, 36],
            axis(["octic-form-vector-dimension", "fixed-plane-linear-conditions", "Grassmannian-dimension", "plane-locus-codimension-lower-bound"]),
            [4],
            "Hilbert incidence dimension count",
            "finite-exact-negative",
            hodge_math,
            ["obstructs literal-plane transport only", "other cycles and correspondences remain open"],
        ),
        coordinate(
            "coord-t239-blowup-chow-hodge",
            "BlowupChowHodgeProfile",
            "Bl_{P1}(P3)",
            "Q by codimension / even cohomological degree",
            [1, 2, 2, 1],
            axis(["codimension-0", "codimension-1", "codimension-2", "codimension-3"]),
            [4],
            "matching Chow and Tate Hodge dimensions with identity cycle-class map on blow-up summands",
            "mixed-exact-source",
            hodge_math,
            ["named orthogonal object", "does not discharge the universal Hodge benchmark"],
        ),
        coordinate(
            "coord-t239-quantum-residue",
            "QuantumResidueSeparatorProfile",
            "equal-rank cubic and curve quantum blocks",
            "Q",
            [12, 2, "1/6", "5/6", "1/2", "1/2", "-1/9", "4/9", 0],
            axis(["connection-rank", "Hodge-class-rank", "cubic-root-1", "cubic-root-2", "curve-root-1", "curve-root-2", "constant-term-gap", "cubic-discriminant", "curve-discriminant"]),
            [9],
            "residue-polynomial separation despite equal coarse ranks",
            "mixed-exact-source-negative",
            obstructions,
            ["quantum residue is a separator, not a same-object Hodge comparison"],
        ),
        coordinate(
            "coord-t239-corpus",
            "HodgeCorpusProfile",
            "thirty-two pinned 2026 preprints",
            "exact counts",
            [corpus["paper_count"], len(corpus["explicit_rejections"]), len(corpus["strongest_methods"]), len(corpus["cross_paper_compositions"])],
            axis(["papers", "explicit-rejections", "strong-methods", "guarded-cross-paper-compositions"]),
            [4],
            "post-blind source adjudication",
            "source-audit",
            "theory239-corpus.json",
        ),
        coordinate(
            "coord-t239-search",
            "GuardedHodgeSearchProfile",
            "Theory239 recursive Hodge grammar",
            "exact counts",
            [search["rule_count"], search["candidate_count"], statuses.get("grounded-route", 0), statuses.get("conditional-route", 0), statuses.get("abductive-hole", 0), len(search["macro_rule_candidates"])],
            axis(["rules", "retained-candidates", "grounded", "conditional", "holes", "macro-proposals"]),
            [6],
            "inherited-debt bounded recursive saturation",
            "checked-proposal",
            "theory239-search.json",
        ),
        coordinate(
            "coord-t239-adjudication",
            "ManualHodgeAdjudicationProfile",
            "Theory239 retained candidates and macros",
            "exact counts",
            [len(adjudication.get("candidate_adjudications", [])), len(adjudication.get("macro_adjudications", [])), adjudication.get("automatic_promotions", 0)],
            axis(["candidate-decisions", "macro-decisions", "automatic-promotions"]),
            [3],
            "receiver-local manual authority firewall",
            "manual-scoped",
            "theory239-adjudication.json",
        ),
        coordinate(
            "coord-t239-halo",
            "HodgeDetourHaloProfile",
            "four standing benchmark clients",
            "exact counts",
            [len(_halo_index(halo)), sum(_row_field(r, "conditioned_status", "status", default="unchanged-open") not in ("unchanged-open", "no-change", "no-discharge") for r in _halo_index(halo).values()), halo.get("hard_discharges", 0)],
            axis(["explicit-obligations", "local-advances", "hard-discharges"]),
            [3],
            "blind-first conditioned benchmark halo",
            "manual-advisory",
            "theory239-halo.json",
        ),
        coordinate(
            "coord-t239-campaign",
            "CampaignProfile",
            "Theory239 append-only Hodge detour ledger",
            "exact counts",
            [32, 1024, 0],
            axis(["phases", "works", "automatic-promotions"]),
            [3],
            "campaign completeness",
            "protocol-exact",
            "theory239-campaign-ledger.json",
        ),
    ]
    raw = "".join(atlas_canonical(row) + "\n" for row in rows).encode("ascii")
    parent_count = load("theory238-coordinate-delta.json")["target_count"]
    meta = seal({
        "schema": "Theory239-coordinate-delta-v1",
        "parent_count": parent_count,
        "parent_delta": "theory238-coordinate-delta.jsonl",
        "new_count": len(rows),
        "target_count": parent_count + len(rows),
        "jsonl": "theory239-coordinate-delta.jsonl",
        "jsonl_sha256": hashlib.sha256(raw).hexdigest(),
        "records": rows,
    })
    return rows, raw, meta


def fibre(**updates):
    return {
        "carrier": "typed-complex",
        "coefficient": "retained",
        "grading": "retained",
        "orientation": "retained",
        "occurrence": "retained",
        "action": "retained",
        "filtration": "retained",
        "effectivity": "retained",
        "observer_family": "retained",
        "receiver": "retained",
        "source_version": "retained",
        "residual_family": "retained",
        "authority": "scoped",
        "registry_version": "Theory239-v1",
        **updates,
    }


def node(slug, name, status, carrier, rank=8, lineage="theory239-client", features=None):
    row = {
        "id": "t239-" + slug,
        "name": name,
        "rank": rank,
        "lineage": lineage,
        "status": status,
        "carrier": carrier,
        "fiber": fibre(authority=status, receiver=slug),
    }
    if features is not None:
        row["features"] = [features]
    return row


def _decision_id(row, macro=False):
    keys = ("macro_id", "id") if macro else ("candidate_id", "id")
    return next((row[key] for key in keys if key in row), None)


def _successor_text(item):
    if isinstance(item, str):
        return item
    return item.get("frontier", item.get("title", item.get("name", json.dumps(item, sort_keys=True))))


def atlas_additions(coordinates):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append(node("theory", "Theory239 Hodge bridge foundry detour", "mixed-authority", "theory239-synthesis.json", 154, "theory239"))
    edges.append({
        "id": "t239-e-parent",
        "source": "t238-theory",
        "target": "t239-theory",
        "kind": "blind-read-adapt-search-check-adjudicate-extension",
        "strength": "append-only",
        "lossy": False,
        "open_frontier": True,
        "reflects": True,
        "guards": list(GUARDS),
        "evidence": "theory239-synthesis.json",
    })
    clients = (
        ("governance", "pinned Hodge-detour governance", "protocol-exact", "theory239-governance.json"),
        ("blind", "fresh blind Hodge, atlas, and skeptic packet", "advisory", "theory239-blind.json"),
        ("corpus", "thirty-two-paper Hodge corpus", "source-audit", "theory239-corpus.json"),
        ("mathematics", "exact split-octic and blow-up clients", "mixed-exact", "theory239-hodge-mathematics.json"),
        ("bridge", "restricted cycle-class and filtered-period bridge", "mixed-exact-source", "theory239-hodge-bridge.json"),
        ("obstructions", "Hodge obstruction and hostile profiles", "mixed-exact-source-negative", "theory239-hodge-obstructions.json"),
        ("search", "guarded recursive Hodge search", "checked-proposal", "theory239-search.json"),
        ("adjudication", "complete manual adjudication", "manual-scoped", "theory239-adjudication.json"),
        ("halo", "conditioned four-client benchmark halo", "manual-advisory", "theory239-halo.json"),
        ("trajectories", "canonical Hodge construction trajectories", "computational", "theory239-trajectories.json"),
        ("policy", "verifier-constrained trajectory policy", "computational-advisory", "theory239-trajectory-policy.json"),
        ("formal", "selective Lean kernel", "kernel-checked", "theory239-lean-build-receipt.json"),
        ("reconstruction", "independent exact reconstruction", "independent-review", "theory239-independent-reconstruction.json"),
        ("review", "authority and source-scope review", "scripted-authority-review-with-independent-skeptic-input", "theory239-review.json"),
    )
    for slug, name, status, carrier in clients:
        nodes.append(node("client-" + slug, name, status, carrier))
        edges.append({
            "id": "t239-e-client-" + slug,
            "source": "t239-client-" + slug,
            "target": "t239-theory",
            "kind": "validated-client-of-campaign",
            "strength": status,
            "lossy": False,
            "open_frontier": True,
            "reflects": True,
            "guards": list(GUARDS),
            "evidence": carrier,
        })
    for row in coordinates:
        slug = row["id"].removeprefix("coord-t239-")
        nodes.append(node("coord-" + slug, row["coordinate_type"], row["authority"], row["provenance"]["path"], 9, "theory239-coordinate", row["semantic_hash"]))
        edges.append({
            "id": "t239-e-coord-" + slug,
            "source": "t239-coord-" + slug,
            "target": "t239-theory",
            "kind": "typed-coordinate-of-campaign",
            "strength": row["authority"],
            "lossy": False,
            "open_frontier": False,
            "reflects": True,
            "guards": list(GUARDS),
            "evidence": row["provenance"]["path"],
        })
    sections = (
        ("split-octic", "split-octic cycle, monodromy, wall, and period chart", ["t239-client-mathematics", "t239-client-bridge", "t239-client-obstructions"]),
        ("literature", "blind-first literature and typed adapter chart", ["t239-client-blind", "t239-client-corpus"]),
        ("foundry", "recursive search and manual adjudication chart", ["t239-client-search", "t239-client-adjudication"]),
        ("halo", "conditioned benchmark halo", ["t239-client-halo", "t239-client-bridge"]),
        ("policy", "trajectory-policy proposal lane", ["t239-client-trajectories", "t239-client-policy"]),
        ("assurance", "formal, reconstruction, and authority assurance", ["t239-client-formal", "t239-client-reconstruction", "t239-client-review"]),
    )
    for index, (slug, name, incidence) in enumerate(sections):
        cells.append({"id": "t239-cell-" + slug, "name": name, "rank": 20 + index, "status": "guarded-cross-chart", "incidence": incidence, "fiber": fibre(authority="mixed-guarded", receiver=slug)})
    cells.append({"id": "t239-cell-unified", "name": "Theory239 guarded Hodge synthesis", "rank": 36, "status": "guarded-cross-chart", "incidence": [row["id"] for row in cells], "fiber": fibre(authority="mixed-guarded", receiver="unified")})

    search = load("theory239-search.json")
    adjudication = load("theory239-adjudication.json")
    candidates = {row["candidate_id"]: row for row in search["retained_candidates"]}
    for index, decision in enumerate(adjudication.get("candidate_adjudications", []), 1):
        identifier = _decision_id(decision)
        candidate = candidates[identifier]
        routes.append({
            "id": f"T239-ADJ-{index:03d}",
            "role": "manual-Hodge-adjudication",
            "status": _row_field(decision, "manual_decision", "decision", default="conditional-debt"),
            "evidence": "theory239-adjudication.json",
            "route": [identifier] + candidate["route"],
            "authority": candidate["authority"],
            "residual": candidate["missing"] + candidate["residuals"],
        })
    macro_by_id = {_decision_id(row, macro=True): row for row in search["macro_rule_candidates"]}
    for index, decision in enumerate(adjudication.get("macro_adjudications", []), 1):
        identifier = _decision_id(decision, macro=True)
        macro = macro_by_id[identifier]
        routes.append({
            "id": f"T239-MACRO-{index:02d}",
            "role": "Hodge-macro-proposal-adjudication",
            "status": _row_field(decision, "manual_decision", "decision", default="proposal-only"),
            "evidence": "theory239-adjudication.json",
            "route": [identifier] + [f"{row['first']}->{row['second']}" for row in macro["instances"]],
            "authority": "proposal",
            "residual": ["bounded support only", "automatic registration false"],
        })
    for index, row in enumerate(_halo_index(load("theory239-halo.json")).values(), 1):
        identifier = row.get("obligation", row.get("id"))
        routes.append({
            "id": f"T239-HALO-{index:02d}",
            "role": "benchmark-halo",
            "status": _row_field(row, "conditioned_status", "status", default="unchanged-open"),
            "evidence": "theory239-halo.json",
            "route": [identifier],
            "authority": "manual-advisory",
            "residual": [_row_field(row, "remaining_native_input", "residual", "remaining", default="standing obligation remains open")],
        })
    for rule in RULES:
        routes.append({
            "id": "T239-SCHEMA-" + safe(rule.name).upper(),
            "role": "Hodge-construction-schema",
            "status": rule.authority,
            "evidence": "apoly/theory239_search.py",
            "route": [rule.name, rule.output],
            "authority": rule.authority,
            "residual": list(rule.residuals) or ["manual theorem promotion required"],
        })
    completion = search.get("bounded_completion_frontier")
    if completion:
        routes.append({
            "id": "T239-BOUNDED-COMPLETION-FRONTIER",
            "role": "out-of-budget-completion-frontier",
            "status": completion["status"],
            "evidence": "theory239-search.json",
            "route": [completion["output"]] + completion["required_inputs"],
            "authority": "bounded-negative-search",
            "residual": completion["missing"] + completion["residuals"],
        })
        residuals.append({
            "id": "T239-RESIDUAL-BOUNDED-COMPLETION",
            "carrier": "t239-theory",
            "observer": completion["output"],
            "kernel": completion["missing"] + completion["residuals"],
            "zero_means": "all five Hodge bridge interfaces compose natively within the declared receiver",
            "status": completion["status"],
            "guards": list(GUARDS),
            "fiber": fibre(authority="bounded-negative-search"),
        })
    synthesis = load("theory239-synthesis.json")
    successors = synthesis.get("successor_frontier", synthesis.get("successors", []))
    for index, item in enumerate(successors, 1):
        text = _successor_text(item)
        routes.append({"id": f"T239-SUCCESSOR-{index:02d}", "role": "ranked-successor", "status": "open", "evidence": "theory239-synthesis.json", "route": [text], "authority": "manual-scoped", "residual": [text]})
        residuals.append({"id": f"T239-RESIDUAL-SUCCESSOR-{index:02d}", "carrier": "t239-theory", "observer": "successor native debt", "kernel": text, "zero_means": text + " is discharged", "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="proposal-only")})
    parent_benchmarks = load("benchmark-clients/manifest-v16.json")
    for entry in parent_benchmarks["clients"]:
        for obligation in load(entry["path"])["hard_obligations"]:
            residuals.append({
                "id": "T239-RESIDUAL-BENCHMARK-" + safe(obligation["id"]).upper(),
                "carrier": "t239-theory",
                "observer": entry["client_id"],
                "kernel": obligation["id"],
                "zero_means": "standing hard obligation has a native proof",
                "status": obligation["status"],
                "guards": list(GUARDS),
                "fiber": fibre(authority="open", receiver=entry["client_id"]),
            })
    central = (
        ("ARBITRARY-HODGE-CYCLE", "arbitrary rational Hodge class", "no cycle-class producer outside named restricted clients"),
        ("RELATIVE-CHOW-SPECIALIZATION", "collision specialization", "proper relative Chow specialization and naturality are missing"),
        ("NONSPLIT-OCTIC-CYCLES", "global octic cycle span", "codimension-thirty-six wall requires new cycles or correspondences"),
        ("FILTERED-NEARBY", "filtered nearby/limiting comparison", "singular collision and limiting-MHS compatibility remain open"),
        ("GLOBAL-ORLOV-FAMILY", "same-object Orlov/Chow family comparison", "global family functor and cycle compatibility are missing"),
        ("HIGHER-CHOW-REGULATOR", "filtered regulator normal function", "same-family admissible higher cycle and chain map are missing"),
    )
    for identifier, observer, kernel in central:
        residuals.append({"id": "T239-RESIDUAL-" + identifier, "carrier": "t239-theory", "observer": observer, "kernel": kernel, "zero_means": observer + " is natively discharged", "status": "open", "guards": list(GUARDS), "fiber": fibre(authority="open")})
    return out


def atlas_bundle(coordinates, coordinate_meta):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions(coordinates)
    overlay = {key: value for key, value in parent.items() if key not in new}
    synthesis = load("theory239-synthesis.json")
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory239-Hodge-bridge-foundry/v1",
        "work": LAST_WORK,
        "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory239/grammar-manifest.json",
        "halo": "halo-deltas/theory239/manifest.json",
        "benchmark_registry": "benchmark-clients/manifest-v17.json",
        "coordinate_registry": {"parent_count": coordinate_meta["parent_count"], "delta": coordinate_meta["jsonl"], "count": coordinate_meta["target_count"]},
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": synthesis.get("central_theorem", synthesis.get("verdict", "Theory239 bounded Hodge bridge foundry")),
        "authority": "literature and search expose candidates; exact local checks and receiver-local manual mathematics alone determine promotion",
    })
    target = dict(overlay)
    target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raws, collections, deltas = {}, {}, {}
    for name in COLLECTIONS:
        start, rows = len(parent[name]), new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n" for i, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {
            "parent_length": start,
            "delta_length": len(rows),
            "target_length": start + len(rows),
            "target_collection_digest": digest_value(parent[name] + rows),
        }
        deltas[name] = {"path": f"atlas-deltas/theory239/atlas/{name}.jsonl", "file_sha256": hashlib.sha256(raw).hexdigest(), "record_count": len(rows)}
    manifest = {
        "format_version": 2,
        "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": file_digest(PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent),
        "collections": collections,
        "deltas": deltas,
        "top_level_overlay": overlay,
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
        ("theory239-blind.md", "role-report"),
        ("theory239-blind.json", "packet"),
        ("theory239-blind-computation-panel.json", "panel"),
        ("theory239-corpus.md", "source-report"),
        ("theory239-corpus.json", "packet"),
        ("theory239-corpus-computation-panel.json", "panel"),
        ("theory239-halo.json", "packet"),
        ("theory239-halo-computation-panel.json", "panel"),
    ):
        value = load(path) if path.endswith(".json") else None
        packets.append({"path": path, "kind": kind, "sha256": file_digest(path), "digest": value.get("digest") if value else None})
    return seal({
        "schema": "Theory239-halo-delta-manifest-v1",
        "campaign": "Theory239",
        "parent_manifest": "halo-deltas/theory238/manifest.json",
        "parent_manifest_sha256": file_digest("halo-deltas/theory238/manifest.json"),
        "blind_input_manifest": "benchmark-clients/manifest-v16.json",
        "published_registry_manifest": "benchmark-clients/manifest-v17.json",
        "blind_isolation": "logical input boundary with content pins; not process sandboxing",
        "packet_count": len(packets),
        "packets": packets,
        "automatic_promotions": 0,
    })


def _no_unexpected_axioms(receipt):
    value = receipt.get("unexpected_axioms", [])
    return not value


def _macro_not_promoted(row):
    return not row.get("automatic_registration", row.get("promotion", False))


def build(write=False):
    complete = completeness()
    benchmark_packets, benchmark_manifest = benchmark_bundle()
    grammar_parent, grammar_rows, grammar_raw, grammar_manifest = grammar_bundle()
    coordinates, coordinate_raw, coordinate_meta = coordinate_bundle()
    parent, new, target, atlas_raw, atlas_manifest = atlas_bundle(coordinates, coordinate_meta)
    validate_atlas(parent, new, target)
    halo = halo_manifest()
    lean = load("theory239-lean-build-receipt.json")
    adjudication = load("theory239-adjudication.json")
    search = load("theory239-search.json")
    trajectory = load("theory239-trajectory-policy.json")
    assurance = seal({
        "schema": "Theory239-publication-assurance-v1",
        "Lean_digest": lean["digest"],
        "reconstruction_digest": load("theory239-independent-reconstruction.json")["digest"],
        "review_digest": load("theory239-review.json")["digest"],
        "campaign_digest": load("theory239-campaign-ledger.json")["digest"],
        "checks": {
            "Lean_clean": _no_unexpected_axioms(lean),
            "reconstruction_green": load("theory239-independent-reconstruction-computation-panel.json")["failures"] == 0,
            "review_green": load("theory239-review-computation-panel.json")["failures"] == 0,
            "campaign_green": load("theory239-campaign-computation-panel.json")["failures"] == 0,
            "all_candidates_adjudicated": len(adjudication.get("candidate_adjudications", [])) == search["candidate_count"],
            "all_macros_adjudicated": len(adjudication.get("macro_adjudications", [])) == len(search["macro_rule_candidates"]),
            "macros_not_registered": all(_macro_not_promoted(row) for row in adjudication.get("macro_adjudications", [])),
            "bounded_completion_frontier_explicit": bool(search.get("bounded_completion_frontier", {}).get("missing"))
            and search["bounded_completion_frontier"].get("retained_candidate") is False
            and search["bounded_completion_frontier"].get("status") == "out-of-budget-high-debt",
            "all_benchmarks_open": load("theory239-halo.json").get("hard_discharges", 0) in (0, []),
            "RL_disabled": trajectory.get("RL_enabled", False) is False,
            "zero_promotions": adjudication.get("automatic_promotions", 0) == trajectory.get("automatic_promotions", 0) == 0,
        },
        "external_model": trajectory.get("model", trajectory.get("ranker", {"kind": "deterministic baseline"})),
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    checks = {
        "thirty_two_phase_panels": complete["phase_count"] == 32,
        "all_1024_receipts": complete["receipt_count"] == 1024,
        "grammar_parent_exact": grammar_manifest["parent_length"] == len(grammar_parent),
        "grammar_delta_1106": grammar_manifest["delta_length"] == 1024 + 32 + len(RULES) == 1106,
        "grammar_reconstructs": digest_value(grammar_parent + grammar_rows) == grammar_manifest["target_digest"],
        "macro_proposals_excluded_from_grammar": not any(row["name"].startswith("T239-M") for row in grammar_rows),
        "nine_coordinates": coordinate_meta["new_count"] == 9,
        "coordinate_parent_376": coordinate_meta["parent_count"] == 376,
        "required_coordinates_present": {"coord-t239-augmentation-monodromy", "coord-t239-plane-wall", "coord-t239-blowup-chow-hodge", "coord-t239-quantum-residue"} <= {row["id"] for row in coordinates},
        "atlas_parent_exact": atlas_manifest["parent_semantic_digest"] == digest_value(parent),
        "atlas_target_exact": atlas_manifest["target_semantic_digest"] == digest_value(target),
        "atlas_nonempty_typed_deltas": all(new[name] for name in COLLECTIONS),
        "v17_registry": benchmark_manifest["registry_version"] == 17,
        "four_benchmark_clients": len(benchmark_packets) == 4,
        "all_benchmark_obligations_open": all(obligation["status"] == "open" for packet in benchmark_packets.values() for obligation in packet["hard_obligations"]),
        "halo_eight_packets": halo["packet_count"] == 8,
        "assurance_green": all(assurance["checks"].values()),
        "zero_replays_promotions": complete["historical_work_replays"] == complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory239-publication-panel-v1",
        "theory": 239,
        "completeness_digest": complete["digest"],
        "assurance_digest": assurance["digest"],
        "coordinate_delta_digest": coordinate_meta["digest"],
        "halo_manifest_digest": halo["digest"],
        "benchmark_manifest_digest": benchmark_manifest["digest"],
        "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication checks failed: {checks}")
    outputs = {
        ROOT / "theory239-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory239-publication-assurance.json": json_bytes(assurance),
        ROOT / "theory239-coordinate-delta.json": json_bytes(coordinate_meta),
        ROOT / "theory239-coordinate-delta.jsonl": coordinate_raw,
        ROOT / "theory239-closure-panel.json": json_bytes(panel),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
        HALO_DIRECTORY / "manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v17.json": json_bytes(benchmark_manifest),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark_manifest),
    }
    for path, packet in benchmark_packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs, mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory239/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory239/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return panel


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"], "atlas_target": panel["atlas_target_digest"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
