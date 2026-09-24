#!/usr/bin/env python3
"""Append-only Theory256 atlas, evidence, halo and closure publication."""

from __future__ import annotations

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

from atlas_delta_adapter import canonical, digest_value
from theory154_atlas import fast_materialize
from theory237_publication import PublicationError, install, json_bytes
from theory241_common import ROOT, digest, file_digest, load, seal, valid_digest
from theory256_lucas_receiver import compute as lucas_compute
from theory256_tower import compute as tower_compute


PARENT_ATLAS = "atlas-deltas/theory255/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory253/grammar-manifest.json"
PARENT_COORDINATES = "theory255-coordinate-delta.json"
PARENT_BENCHMARK = "benchmark-clients/manifest-v31.json"
PARENT_HALO = "halo-deltas/theory255/manifest.json"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = [
    "finite graph and surjective p-adic reduction are required for the ordinary positive tower",
    "stagewise finite free does not imply vanishing of R1 lim",
    "P4671 output is CondensedBaseChange; P15433 input is LocallyFiniteUnboundedComplex",
    "T179-RESIDUAL-26 is an open residual, not a grammar port",
    "bounded Lucas packet does not supply generic TypedPacket binding or uniform factor acquisition",
    "smooth ordered fixed-Fermat split octic Chow classes are distinct from exceptional D1 classes",
    "split Chow specialization does not provide nonsplit thimble/full nearby/period comparison",
    "known Cartan zero-defect examples do not imply an ambient-extension theorem",
    "all fifteen v31 hard outputs remain open",
    "automatic_promotions=0",
]


def fibre(authority: str, receiver: str, **fields: str) -> dict:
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
        "receiver": receiver,
        "source_version": "retained",
        "residual_family": "retained",
        "authority": authority,
        "registry_version": "Theory256-v1",
        **fields,
    }


def verify_source_pins() -> tuple[int, list[str]]:
    rows = re.findall(
        r"^\| `([^`]+)` \| `([0-9a-f]{64})` \|",
        (ROOT / "theory256-source-pins.md").read_text(),
        flags=re.MULTILINE,
    )
    if len(rows) != 15:
        raise PublicationError("expected fifteen frozen source pins")
    failed = []
    for relative, expected in rows:
        path = ROOT / relative
        actual = sha256(path.read_bytes()).hexdigest() if path.is_file() else "missing"
        if actual != expected:
            failed.append(relative)
    return len(rows), failed


def work_manifest() -> dict:
    rows = [
        {"work": n, "path": f"work-{n}.md", "sha256": file_digest(f"work-{n}.md")}
        for n in range(38379, 38385)
    ]
    return seal({
        "schema": "Theory256-work-manifest-v1",
        "parent_last_work": 38378,
        "work_range": [38379, 38384],
        "records": rows,
        "automatic_promotions": 0,
    })


def decision_bundle() -> dict:
    decisions = [
        {
            "id": "B013-Q-002",
            "class": "conditional-intermediate-with-exact-obstruction",
            "carrier": "fixed finite graph; ordinary abelian cochain tower",
            "positive": "surjective Z/p^n reduction tower commutes with fixed-graph cohomology limit",
            "hostile": "finite-free (Z, times p) tower has R1-lim = Z_p/Z",
            "native_output": False,
            "unbound": ["P4671-to-P15433", "T179-RESIDUAL-26"],
            "missing": ["completed-solid receiver functor", "tower-level derived guard", "unbounded comparison"],
            "evidence": "theory256-finite-free-tower-boundary.md",
            "authority": "elementary-ordinary-abelian-proof-plus-finite-enumeration",
        },
        {
            "id": "B010-MA-001",
            "class": "bounded-native-fixture-unbound-grammar-port",
            "carrier": "Theory192 N=5 packet and Theory193 recursive verifier with N=3 child",
            "positive": "complete packet accepted; source constructor reproduces packet",
            "hostile": "missing factor or child rejected",
            "native_output": False,
            "unbound": ["P19943-output-to-P19947-input", "generic-TypedPacket-output"],
            "missing": ["reviewed record-to-port binding", "uniform complete-factor producer"],
            "evidence": "theory256-lucas-packet.md",
            "authority": "bounded-source-native-computational",
        },
        {
            "id": "B010-MA-002",
            "class": "split-positive-supersession-with-nonsplit-residual",
            "carrier": "common ordered fixed-Fermat smooth split octic",
            "positive": "rank-49 edge-pair Chow address slice of Theory233 rank-343 plane-cycle system",
            "hostile": "smooth Chow class is not literally Theory244 exceptional D1 class",
            "native_output": False,
            "unbound": ["T244-RESIDUAL-02-as-port"],
            "missing": ["nonsplit relative cycle", "labelled thimble/full nearby comparison", "same-object filtered period"],
            "evidence": "theory256-octic-packet.md",
            "authority": "exact-corollary-existing-split-geometric-construction",
        },
        {
            "id": "B013-Q-003",
            "class": "known-boundary-recovery",
            "carrier": "Theory199/220 Cartan examples and superrigidity benchmark",
            "positive": "Theory220 already cites Theory199 known ambient-map examples",
            "hostile": "zero Cartan defect for known map does not reverse into extension",
            "native_output": False,
            "unbound": [],
            "missing": ["measurable equivariant boundary map", "coherent global building map", "ambient algebraic extension"],
            "evidence": "theory256-cartan-novelty.md",
            "authority": "source-scoped-known-boundary-audit",
        },
    ]
    return seal({
        "schema": "Theory256-provisional-backlog-decisions-v1",
        "baseline_commit": "bdd38de43f95eeedcafdbf61b3ddf994f2c02c1c",
        "source_pins": "theory256-source-pins.md",
        "decisions": decisions,
        "verified_atlas_record_to_port_bindings": 0,
        "automatic_promotions": 0,
    })


def atlas_bundle(decisions: dict):
    parent = fast_materialize(PARENT_ATLAS)
    new = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (new[name] for name in COLLECTIONS)
    nodes.append({
        "id": "t256-theory",
        "name": "Theory256 receiver-local backlog adjudication",
        "rank": 169,
        "lineage": "theory256",
        "status": "scoped-checked",
        "carrier": "theory256.md",
        "fiber": fibre("scoped-checked", "theory"),
    })
    clients = [
        ("tower", "fixed finite-graph tower and non-ML separator", "elementary-exact-proof",
         "theory256-finite-free-tower-boundary.md",
         {"coefficient": "Z/p^n and Z_p; hostile Z", "grading": "ordinary cochain 0,1 and R1-lim",
          "filtration": "inverse tower", "effectivity": "fixed finite graph only"}),
        ("lucas", "bounded native Lucas packet versus unbound generic port", "bounded-computational",
         "theory256-lucas-packet.md",
         {"coefficient": "integer", "grading": "recursive certificate depth",
          "effectivity": "N=5 with N=3 child; no uniform factorization"}),
        ("octic", "smooth split edge-pair Chow address slice", "exact-existing-corollary",
         "theory256-octic-packet.md",
         {"coefficient": "integral Chow on fixed split fibre",
          "grading": "codimension two; rank 49 address slice",
          "orientation": "ordered roots and selected collision",
          "effectivity": "split algebraic specialization only"}),
        ("cartan", "Theory199/220 known-boundary recovery", "source-scoped-known",
         "theory256-cartan-novelty.md",
         {"coefficient": "named Cartan coordinates", "action": "known ambient maps",
          "effectivity": "no reverse superrigidity implication"}),
    ]
    for slug, title, authority, evidence, fields in clients:
        ident = "t256-client-" + slug
        nodes.append({
            "id": ident, "name": title, "rank": 10,
            "lineage": "theory256-client", "status": authority,
            "carrier": evidence,
            "fiber": fibre(authority, slug, **fields),
        })
        edges.append({
            "id": "t256-e-client-" + slug, "source": ident,
            "target": "t256-theory", "kind": "scoped-client-of-campaign",
            "strength": authority, "guards": GUARDS, "evidence": evidence,
        })
    edges.extend([
        {"id": "t256-e-parent", "source": "t255-theory", "target": "t256-theory",
         "kind": "append-only-successor", "strength": "guarded",
         "guards": GUARDS, "evidence": "theory256.md"},
        {"id": "t256-e-t143-source", "source": "t143-theory", "target": "t256-client-tower",
         "kind": "ordinary-tower-subreceiver-audit-not-condensed-map",
         "strength": "guarded-intermediate", "guards": GUARDS,
         "evidence": "theory256-finite-free-tower-boundary.md"},
        {"id": "t256-e-t179-debt", "source": "t256-client-tower", "target": "t179-theory",
         "kind": "missing-unbounded-completed-solid-comparison-question",
         "strength": "open-not-composable", "guards": GUARDS,
         "evidence": "theory256-finite-free-tower-boundary.md"},
        {"id": "t256-e-t192-packet", "source": "t192-theory", "target": "t256-client-lucas",
         "kind": "bounded-native-packet-fixture",
         "strength": "receiver-local-computational-not-grammar-binding",
         "guards": GUARDS, "evidence": "theory256-lucas-packet.md"},
        {"id": "t256-e-t193-receiver", "source": "t256-client-lucas", "target": "t193-theory",
         "kind": "bounded-recursive-verifier-test-not-uniform-producer",
         "strength": "receiver-local-computational-not-grammar-binding",
         "guards": GUARDS, "evidence": "theory256-lucas-packet.md"},
        {"id": "t256-e-t233-source", "source": "t233-theory", "target": "t256-client-octic",
         "kind": "common-split-fibre-plane-source",
         "strength": "exact-existing-corollary", "guards": GUARDS,
         "evidence": "theory256-octic-packet.md"},
        {"id": "t256-e-t245-specialization", "source": "t245-theory",
         "target": "t256-client-octic",
         "kind": "selected-split-Chow-specialization-provenance",
         "strength": "exact-existing-corollary", "guards": GUARDS,
         "evidence": "theory256-octic-packet.md"},
        {"id": "t256-e-t244-distinction", "source": "t256-client-octic",
         "target": "t244-theory",
         "kind": "smooth-to-distinct-exceptional-class-scope",
         "strength": "guarded-specialization-not-nearby-map",
         "guards": GUARDS, "evidence": "theory256-octic-packet.md"},
        {"id": "t256-e-t254-prior", "source": "t254-theory", "target": "t256-client-octic",
         "kind": "prior-supersession-audit",
         "strength": "known-scope", "guards": GUARDS,
         "evidence": "theory256-octic-packet.md"},
        {"id": "t256-e-t199-source", "source": "t199-theory", "target": "t256-client-cartan",
         "kind": "known-Cartan-example-source",
         "strength": "known-boundary-not-extension", "guards": GUARDS,
         "evidence": "theory256-cartan-novelty.md"},
        {"id": "t256-e-t220-citation", "source": "t256-client-cartan",
         "target": "t220-theory", "kind": "already-cited-known-boundary",
         "strength": "known-boundary-not-extension", "guards": GUARDS,
         "evidence": "theory256-cartan-novelty.md"},
    ])
    cells.extend([
        {
            "id": "t256-cell-tower-guard",
            "name": "surjective ordinary tower versus non-ML finite-free hostile",
            "rank": 32, "status": "exact-guard-separator-not-condensed-comparison",
            "incidence": ["t143-theory", "t256-client-tower", "t179-theory"],
            "fiber": fibre("elementary-exact-proof", "tower-guard",
                           coefficient="ordinary abelian inverse systems",
                           grading="cochain degree and derived limit"),
        },
        {
            "id": "t256-cell-octic-scope",
            "name": "split Chow address slice and still-missing nearby comparison",
            "rank": 32, "status": "exact-split-corollary-open-nonsplit-filler",
            "incidence": ["t233-theory", "t245-theory",
                          "t244-theory", "t256-client-octic"],
            "fiber": fibre("exact-existing-corollary", "octic-scope",
                           coefficient="integral Chow on fixed split fibre"),
        },
    ])
    for row in decisions["decisions"]:
        slug = {
            "B013-Q-002": "TOWER",
            "B010-MA-001": "LUCAS",
            "B010-MA-002": "OCTIC",
            "B013-Q-003": "CARTAN",
        }[row["id"]]
        routes.append({
            "id": "T256-ROUTE-" + slug,
            "role": "retained-adjudication-route",
            "status": row["class"],
            "evidence": row["evidence"],
            "route": [row["positive"], row["hostile"]],
            "authority": row["authority"],
            "residual": row["missing"],
        })
    for index, (slug, debt) in enumerate([
        ("tower", "actual completed-solid graph comparison and uniform unbounded limit guard"),
        ("lucas", "reviewed TypedPacket port binding and uniform complete-factor acquisition"),
        ("octic", "labelled nonsplit relative Chow and thimble/full nearby/period square"),
        ("cartan", "measurable boundary map and coherent ambient algebraic extension"),
    ], 1):
        residuals.append({
            "id": f"T256-RESIDUAL-{index:02d}",
            "carrier": "t256-client-" + slug,
            "observer": "named native receiver debt",
            "kernel": debt,
            "zero_means": "receiver-local construction under stated guards",
            "status": "open",
            "guards": GUARDS,
            "fiber": fibre("standing-open", slug + "-successor"),
        })
    for row in nodes:
        row.setdefault("receiver", row["fiber"]["receiver"])
    for row in edges:
        row.setdefault("carrier", row["evidence"])
        row.setdefault("receiver", row["kind"])
    for row in cells:
        row.setdefault("carrier", "theory256-adjudication.md")
        row.setdefault("receiver", row["fiber"]["receiver"])
    for row in routes:
        row.setdefault("carrier", row["evidence"])
        row.setdefault("receiver", row["role"])
    for row in residuals:
        row.setdefault("receiver", row["id"] + "-native-output")

    overlay = deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory256-receiver-local-backlog-adjudication/v1",
        "parent": PARENT_ATLAS,
        "work": 38384,
        "grammar": PARENT_GRAMMAR,
        "halo": "halo-deltas/theory256/manifest.json",
        "benchmark_registry": PARENT_BENCHMARK,
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
                            [row["id"] for row in residuals],
        "aggregate_theorem": "fixed-graph ML tower versus non-ML derived-limit separator with three source-scope decisions",
        "authority": "elementary ordinary-abelian proof and scoped existing constructions; no condensed or benchmark discharge",
    })
    target = dict(overlay)
    target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raw, deltas, collection_meta = {}, {}, {}
    for name in COLLECTIONS:
        start = len(parent[name])
        data = "".join(
            canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n"
            for i, row in enumerate(new[name])
        ).encode("ascii")
        raw[name] = data
        deltas[name] = {
            "path": f"atlas-deltas/theory256/atlas/{name}.jsonl",
            "file_sha256": sha256(data).hexdigest(),
            "record_count": len(new[name]),
        }
        collection_meta[name] = {
            "parent_length": start,
            "delta_length": len(new[name]),
            "target_length": start + len(new[name]),
            "target_collection_digest": digest_value(parent[name] + new[name]),
        }
    manifest = {
        "format_version": 2,
        "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": file_digest(PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent),
        "collections": collection_meta,
        "deltas": deltas,
        "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    node_ids = {row["id"] for row in parent["nodes"] + nodes}
    cell_ids = {row["id"] for row in parent["higher_cells"] + cells}
    if any(row["source"] not in node_ids or row["target"] not in node_ids for row in edges):
        raise PublicationError("bad atlas edge endpoint")
    if any(any(ident not in node_ids | cell_ids for ident in row["incidence"]) for row in cells):
        raise PublicationError("bad higher-cell incidence")
    for name in COLLECTIONS:
        old_ids = {row["id"] for row in parent[name]}
        new_ids = [row["id"] for row in new[name]]
        if len(new_ids) != len(set(new_ids)) or old_ids.intersection(new_ids):
            raise PublicationError("atlas ID collision: " + name)
    return target, raw, manifest


def halo_manifest() -> dict:
    paths = [
        "theory256-plan.md",
        "theory256-source-pins.md",
        "theory256-blind-halo.md",
        "theory256-finite-free-tower-boundary.md",
        "theory256-lucas-packet.md",
        "theory256-octic-packet.md",
        "theory256-cartan-novelty.md",
        "theory256-adjudication.md",
        "theory256-corpus-packet.md",
        "theory256-conditioned-halo.md",
        "theory256-policy-packet.md",
        "theory256-review.md",
        "theory256.md",
        "global-relation-complex-roadmap.md",
    ]
    packets = [{"path": path, "sha256": file_digest(path)} for path in paths]
    return seal({
        "schema": "Theory256-halo-delta-manifest-v1",
        "campaign": "Theory256",
        "parent_manifest": PARENT_HALO,
        "parent_manifest_sha256": file_digest(PARENT_HALO),
        "blind_input_manifest": PARENT_BENCHMARK,
        "published_registry_manifest": PARENT_BENCHMARK,
        "blind_isolation": "fresh v31 blind sentinel before backlog and mirrored-corpus conditioning",
        "packet_count": len(packets),
        "packets": packets,
        "automatic_promotions": 0,
    })


def build(write: bool = False) -> dict:
    tower = tower_compute()
    lucas = lucas_compute()
    decisions = decision_bundle()
    work = work_manifest()
    target, atlas_raw, atlas = atlas_bundle(decisions)
    halo = halo_manifest()
    pin_count, pin_failures = verify_source_pins()
    cases = tower["cases"]
    checks = {
        "six_work_records": len(work["records"]) == 6,
        "sealed_manifests": all(valid_digest(x) for x in (work, decisions, halo)),
        "fifteen_pinned_sources": pin_count == 15 and not pin_failures,
        "fifteen_graph_controls": len(cases) == 15 and
            {(r["graph"], r["modulus"]) for r in cases} ==
            {(g, m) for g in ("tree", "cycle", "theta") for m in (2, 3, 4, 8, 9)},
        "lucas_complete_and_hostile": all(
            lucas[key] for key in (
                "source_packet_reproduced",
                "receiver_accepted_complete_packet",
                "missing_factor_breaks_product",
                "receiver_rejected_missing_factor",
                "receiver_rejected_missing_child",
            )
        ),
        "four_distinct_decisions": len({row["class"] for row in decisions["decisions"]}) == 4,
        "atlas_target_exact": digest_value(target) == atlas["target_semantic_digest"],
        "benchmark_registry_unchanged": load(PARENT_BENCHMARK)["hard_discharge_count"] == 0,
        "grammar_parent_unchanged": load(PARENT_GRAMMAR)["target_digest"] ==
            "b365bd28b01aacbe64ff88795a656c26f5c4720926b8999511f533d0fd729cd9",
        "coordinates_unchanged": load(PARENT_COORDINATES)["target_count"] == 469 and
            atlas["top_level_overlay"]["coordinate_registry"]["count"] == 469,
        "zero_port_bindings": decisions["verified_atlas_record_to_port_bindings"] == 0,
        "zero_promotions": all(
            row["automatic_promotions"] == 0 for row in (work, decisions, halo, lucas)
        ),
    }
    closure = seal({
        "schema": "Theory256-publication-closure-v1",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not ok for ok in checks.values()),
        "work_manifest_digest": work["digest"],
        "halo_manifest_digest": halo["digest"],
        "decision_digest": decisions["digest"],
        "benchmark_manifest_digest": load(PARENT_BENCHMARK)["digest"],
        "grammar_target_digest": load(PARENT_GRAMMAR)["target_digest"],
        "atlas_target_digest": atlas["target_semantic_digest"],
        "tower_checker_sha256": file_digest("apoly/theory256_tower.py"),
        "tower_output_digest": digest(tower),
        "lucas_checker_sha256": file_digest("apoly/theory256_lucas_receiver.py"),
        "lucas_output_digest": digest(lucas),
        "source_pin_count": pin_count,
        "source_pin_failures": pin_failures,
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    if closure["failures"]:
        raise PublicationError(
            "closure failures " + str([key for key, ok in checks.items() if not ok])
        )
    outputs = {
        ROOT / "theory256-work-manifest.json": json_bytes(work),
        ROOT / "theory256-closure-panel.json": json_bytes(closure),
        ROOT / "evidence/Theory256-finite-graph-tower-v1.json": json_bytes(tower),
        ROOT / "evidence/Theory256-Lucas-bounded-receiver-v1.json": json_bytes(lucas),
        ROOT / "evidence/Theory256-backlog-adjudication-v1.json": json_bytes(decisions),
        ROOT / "atlas-deltas/theory256/atlas/manifest.json": json_bytes(atlas),
        ROOT / "halo-deltas/theory256/manifest.json": json_bytes(halo),
    }
    for name, raw in atlas_raw.items():
        outputs[ROOT / f"atlas-deltas/theory256/atlas/{name}.jsonl"] = raw
    if write:
        mutable = set()
        for path in outputs:
            relative = str(path.relative_to(ROOT))
            baseline_committed = subprocess.run(
                ["git", "cat-file", "-e", "HEAD:" + relative],
                cwd=ROOT, capture_output=True, check=False,
            ).returncode == 0
            if not baseline_committed:
                mutable.add(relative)
        install(outputs, mutable=mutable)
        if digest_value(fast_materialize("atlas-deltas/theory256/atlas/manifest.json")) != atlas["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return closure


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print(json.dumps({
        "checks": result["check_count"],
        "failures": result["failures"],
        "atlas_target": result["atlas_target_digest"],
    }, indent=2))
