#!/usr/bin/env python3
"""Append-only Theory255 atlas, coordinate, halo and closure publication."""

from __future__ import annotations

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

from atlas_delta_adapter import canonical, digest_value
from theory154_atlas import fast_materialize
from theory237_publication import PublicationError, install, json_bytes
from theory241_common import ROOT, digest, file_digest, load, seal, valid_digest
from theory255_receivers import main as finite_receivers


PARENT_ATLAS = "atlas-deltas/theory254/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory253/grammar-manifest.json"
PARENT_COORDINATES = "theory254-coordinate-delta.json"
PARENT_BENCHMARK = "benchmark-clients/manifest-v31.json"
PARENT_HALO = "halo-deltas/theory254/manifest.json"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = [
    "a cone requires an actual coefficient-bearing linear or chain map",
    "the historic t158-cone uses T-I and needs a specified intertwiner",
    "toric Klyachko comparison is over C with exterior degree 0..3 and weight -u",
    "stacky two-stage result is a local rational representation-valued H2 observer",
    "generated production-input edges are not geometric forgetful maps",
    "evidence-ingestion is provenance, not a semantic arrow",
    "Theory128 S3 averaging requires characteristic zero or characteristic not 2 or 3",
    "source-scoped K0 and G0 receivers must not be identified",
    "automatic_promotions=0",
]


def fibre(authority: str, receiver: str) -> dict:
    return {"carrier": "typed-complex", "coefficient": "retained",
            "grading": "retained", "orientation": "retained",
            "occurrence": "retained", "action": "retained",
            "filtration": "retained", "effectivity": "retained",
            "observer_family": "retained", "receiver": receiver,
            "source_version": "retained", "residual_family": "retained",
            "authority": authority, "registry_version": "Theory255-v1"}


def work_manifest() -> dict:
    rows = [{"work": n, "path": f"work-{n}.md", "sha256": file_digest(f"work-{n}.md")}
            for n in range(38373, 38379)]
    return seal({"schema": "Theory255-work-manifest-v1", "parent_last_work": 38372,
                 "work_range": [38373, 38378], "records": rows,
                 "automatic_promotions": 0})


def coordinate_bundle(finite: dict):
    parent = load(PARENT_COORDINATES)
    if not valid_digest(parent) or parent["target_count"] != 468:
        raise PublicationError("coordinate parent invalid")
    values = finite["stacky"]["ordered_kernel_filtration_ranks"]
    axes = ["kernel_of_inertia_forgetting", "kernel_of_composite",
            "kernel_of_exceptional_contraction"]
    carrier = "local second-root exceptional rational representation-valued H2 observer"
    kind = "OrderedKernelFiltrationProfile"
    typed = {"carrier": carrier, "coefficient": "Q", "coordinate_type": kind,
             "values": values, "axes": axes}
    row = {"schema": "Theory255-coordinate-object-v1",
           "id": "coord-t255-stacky-ordered-kernels", "coordinate_type": kind,
           "carrier": carrier, "values": values, "axes": axes, "shape": [3],
           "coefficient": "Q", "observer": kind,
           "normalization": "ordered maps Q^2 --[1,1]--> Q --> 0; ranks ker f, ker gf, ker g",
           "authority": "receiver-local-exact-finite", "guards": GUARDS,
           "symmetry": [],
           "provenance": {"extractor": "Theory255OrderedKernel/v1",
                          "path": "theory255-adjudication.md",
                          "source_sha256": file_digest("theory255-adjudication.md")},
           "raw_value_hash": digest(values), "shape_hash": digest([3]),
           "typed_value_hash": digest(typed),
           "semantic_hash": digest({"typed": typed, "guards": GUARDS,
                                    "authority": "receiver-local-exact-finite"})}
    raw = (canonical(row) + "\n").encode("ascii")
    meta = seal({"schema": "Theory255-coordinate-delta-v1",
                 "parent_count": 468, "parent_delta": "theory254-coordinate-delta.jsonl",
                 "new_count": 1, "target_count": 469,
                 "jsonl": "theory255-coordinate-delta.jsonl",
                 "jsonl_sha256": sha256(raw).hexdigest(), "records": [row],
                 "automatic_promotions": 0})
    return row, raw, meta


def atlas_bundle(coordinate: dict, coord_meta: dict):
    parent = fast_materialize(PARENT_ATLAS)
    new = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (new[name] for name in COLLECTIONS)
    nodes.append({"id": "t255-theory", "name": "Theory255 native receiver adjudication",
                  "rank": 168, "lineage": "theory255", "status": "scoped-checked",
                  "carrier": "theory255.md", "fiber": fibre("scoped-checked", "theory")})
    clients = [
        ("toric", "weightwise Klyachko inclusion arrow cone", "receiver-local-exact-finite",
         {"coefficient": "C", "grading": "exterior degree 0..3",
          "action": "torus weights -u", "orientation": "addressed smooth fan rays"}),
        ("p2", "P2 point-subdivision surviving-fibre transfer fixture", "receiver-local-exact-finite",
         {"coefficient": "C", "grading": "exterior degree 0..2",
          "action": "torus weights -u", "orientation": "smooth complete cyclic fan"}),
        ("stacky", "local ordered inertia and exceptional residual", "receiver-local-exact-finite",
         {"coefficient": "Q", "grading": "degree-two exceptional H2 observer",
          "action": "mu2 representation", "orientation": "exceptional P1 class"}),
        ("receipt", "Theory128 evidence edge and S3 character separator", "source-scoped-exact",
         {"coefficient": "characteristic 0 or prime to 6",
          "grading": "S3 representation character", "action": "S3",
          "orientation": "not used; variance retained"}),
        ("gate", "actual-map prerequisite for cone and native filler", "checked-research-recipe",
         {"coefficient": "receiver-dependent", "grading": "receiver-dependent",
          "action": "receiver-dependent", "orientation": "receiver-dependent"}),
    ]
    for slug, title, authority, details in clients:
        ident = "t255-client-" + slug
        nodes.append({"id": ident, "name": title, "rank": 10,
                      "lineage": "theory255-client", "status": authority,
                      "carrier": "theory255-adjudication.md",
                      "fiber": {**fibre(authority, slug), **details}})
        edges.append({"id": "t255-e-client-" + slug, "source": ident,
                      "target": "t255-theory", "kind": "scoped-client-of-campaign",
                      "strength": authority, "guards": GUARDS,
                      "evidence": "theory255-adjudication.md"})
    nodes.append({"id": "t255-coord-stacky", "name": coordinate["coordinate_type"],
                  "rank": 11, "lineage": "theory255-coordinate",
                  "status": coordinate["authority"], "carrier": coordinate["carrier"],
                  "features": [coordinate["semantic_hash"], coordinate["coordinate_type"]],
                  "fiber": {**fibre(coordinate["authority"], "ordered-stacky-kernels"),
                            "coefficient": "Q", "grading": "degree-two exceptional H2 observer",
                            "action": "mu2 representation",
                            "orientation": "exceptional P1 class"}})
    edges.extend([
        {"id": "t255-e-parent", "source": "t254-theory", "target": "t255-theory",
         "kind": "append-only-successor", "strength": "guarded",
         "guards": GUARDS, "evidence": "theory255.md"},
        {"id": "t255-e-toric-source", "source": "t158-toricres",
         "target": "t255-client-toric", "kind": "audits-finite-weightwise-inclusion",
         "strength": "evidence-audit-not-coefficient-map", "guards": GUARDS,
         "evidence": "theory255-adjudication.md"},
        {"id": "t255-e-p2-control", "source": "t255-client-p2",
         "target": "t255-client-toric", "kind": "second-fan-control-of-mechanism",
         "strength": "finite-reconstruction-not-natural-map", "guards": GUARDS,
         "evidence": "theory255-adjudication.md"},
        {"id": "t255-e-cone-guard", "source": "t158-cone",
         "target": "t255-client-gate", "kind": "monodromy-cone-comparison-debt",
         "strength": "open-native-map", "guards": GUARDS,
         "evidence": "theory255-adjudication.md"},
        {"id": "t255-e-receipt-source", "source": "t128-theory",
         "target": "t255-client-receipt", "kind": "scoped-evidence-provenance-audit",
         "strength": "source-scoped", "guards": GUARDS,
         "evidence": "theory255-adjudication.md"},
        {"id": "t255-e-coordinate", "source": "t255-coord-stacky",
         "target": "t255-client-stacky", "kind": "typed-coordinate-of-finite-client",
         "strength": "receiver-local-exact", "guards": GUARDS,
         "evidence": "theory255-adjudication.md"},
    ])
    cells.extend([
        {"id": "t255-cell-toric-horn-question", "name": "weightwise cone versus native T-I horn",
         "rank": 32, "status": "partial-construction-open-filler",
         "incidence": ["t158-h-toriccone", "t255-client-toric",
                       "t255-client-p2", "t255-client-gate"],
         "fiber": fibre("partial-exact-open", "toric-horn")},
        {"id": "t255-cell-receiver-roles", "name": "three distinct source relation roles",
         "rank": 32, "status": "checked-separator",
         "incidence": ["t255-client-toric", "t255-client-stacky",
                       "t255-client-receipt", "t255-client-gate"],
         "fiber": fibre("checked-research-recipe", "map-prerequisite")},
    ])
    for slug, title, authority in [
        ("TORIC", "weightwise inclusion cone and deleted-support residual", "receiver-local-exact"),
        ("P2", "second smooth complete fan: P2 surviving-fibre loss and deleted support", "receiver-local-exact"),
        ("STACKY", "ordered rational inertia and exceptional kernel filtration", "receiver-local-exact"),
        ("RECEIPT", "Theory128 scoped evidence and character separator", "source-scoped-exact"),
        ("GATE", "require actual map before cone, refuse incidence/evidence substitution", "checked-research-recipe"),
    ]:
        routes.append({"id": "T255-ROUTE-" + slug,
                       "role": "retained-proof-or-research-route", "status": authority,
                       "evidence": "theory255-adjudication.md", "route": [title],
                       "authority": authority, "residual": GUARDS})
    for index, debt in enumerate([
        "toric horn lacks specified monodromy T and intertwining chain map into C(T-I)",
        "stacky generated input edges lack binding to the two native forgetful maps and full weighted K-theory",
        "Theory128 evidence receipt lacks geometrically defined lower-rank N-to-M incidence map",
    ], 1):
        residuals.append({"id": f"T255-RESIDUAL-{index:02d}",
                          "carrier": "t255-theory", "observer": "named native receiver debt",
                          "kernel": debt, "zero_means": "receiver-local discharge of named input",
                          "status": "open", "guards": GUARDS,
                          "fiber": fibre("standing-open", "successor")})
    for row in nodes:
        row.setdefault("receiver", row["fiber"]["receiver"])
    for row in edges:
        row.setdefault("carrier", row["evidence"])
        row.setdefault("receiver", row["kind"])
    for row in cells:
        row.setdefault("carrier", "theory255-adjudication.md")
        row.setdefault("receiver", row["fiber"]["receiver"])
    for row in routes:
        row.setdefault("carrier", row["evidence"])
        row.setdefault("receiver", row["role"])
    for row in residuals:
        row.setdefault("receiver", row["id"] + "-native-output")
    overlay = deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    overlay.update({"format_version": 2,
                    "identifier": "Coh_poly/Theory255-native-receiver-adjudication/v1",
                    "parent": PARENT_ATLAS, "work": 38378,
                    "grammar": PARENT_GRAMMAR,
                    "halo": "halo-deltas/theory255/manifest.json",
                    "benchmark_registry": PARENT_BENCHMARK,
                    "coordinate_registry": {"parent_count": 468,
                                            "delta": coord_meta["jsonl"],
                                            "count": coord_meta["target_count"]},
                    "global_counts": {name: len(parent[name]) + len(new[name])
                                      for name in COLLECTIONS},
                    "new_counts": {name: len(new[name]) for name in COLLECTIONS},
                    "global_frontiers": list(parent.get("global_frontiers", [])) +
                                        [row["id"] for row in residuals],
                    "aggregate_theorem": "finite arrow-cone and ordered stacky residual with source-role separator",
                    "authority": "receiver-local exact and guarded source roles; no native horn or benchmark discharge"})
    target = dict(overlay)
    target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raw, deltas, collections = {}, {}, {}
    for name in COLLECTIONS:
        start = len(parent[name])
        data = "".join(canonical({"collection": name, "ordinal": start + i,
                                  "payload": row}) + "\n"
                       for i, row in enumerate(new[name])).encode("ascii")
        raw[name] = data
        deltas[name] = {"path": f"atlas-deltas/theory255/atlas/{name}.jsonl",
                        "file_sha256": sha256(data).hexdigest(),
                        "record_count": len(new[name])}
        collections[name] = {"parent_length": start, "delta_length": len(new[name]),
                             "target_length": start + len(new[name]),
                             "target_collection_digest": digest_value(parent[name] + new[name])}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": file_digest(PARENT_ATLAS),
                "parent_semantic_digest": digest_value(parent),
                "collections": collections, "deltas": deltas,
                "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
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
            raise PublicationError("atlas ID collision " + name)
    return target, raw, manifest


def halo_manifest():
    paths = ["theory255-plan.md", "theory255-source-pins.md", "theory255.md",
             "theory255-blind-halo.md", "theory255-corpus-packet.md",
             "theory255-adjudication.md", "theory255-conditioned-halo.md",
             "theory255-policy-packet.md", "theory255-review.md",
             "global-relation-complex-roadmap.md"]
    packets = [{"path": path, "sha256": file_digest(path)} for path in paths]
    return seal({"schema": "Theory255-halo-delta-manifest-v1",
                 "campaign": "Theory255", "parent_manifest": PARENT_HALO,
                 "parent_manifest_sha256": file_digest(PARENT_HALO),
                 "blind_input_manifest": PARENT_BENCHMARK,
                 "published_registry_manifest": PARENT_BENCHMARK,
                 "blind_isolation": "fresh v31 blind sentinel before Batch011/corpus reading",
                 "packet_count": len(packets), "packets": packets,
                 "automatic_promotions": 0})


def build(write: bool = False):
    finite = finite_receivers()
    unit = subprocess.run([sys.executable, "apoly/test_theory255_receivers.py"],
                          cwd=ROOT, capture_output=True, text=True, check=False)
    work = work_manifest()
    coordinate, coord_raw, coord_meta = coordinate_bundle(finite)
    target, atlas_raw, atlas = atlas_bundle(coordinate, coord_meta)
    halo = halo_manifest()
    pins = {
        "../wiring-assist/batch-011-adjudication-backlog-v3.jsonl": "e254eba9e1144733c1e1f0e2b605c2209baec1e36462578efb46d15d4d21d5d7",
        "evidence/Theory158-toric-cone-adjudication-v1.json": "db54765d1e730c0865f91cc9b8c4f5c643d1e5448b918bb78edd6e2305e2c021",
        "evidence/Stacky-subdivision-residual-v1.json": "4bda9d57ad036be79a6f73852087dda22f5937bb080b66924d2e8dcbadaef135",
        "evidence/Theory128-stabilizers-and-invariants-v1.json": "269d935acbaad97282a09172acaa44f0164fe120d19adc6c4ef9e16edabc38b9",
        "../poly-assist/sources/arxiv/2609.14315v1/source/HX-2026.tex": "3c3385243cf585c574a9b5d4003df77a38412de3419cd3e310b0fa47f78e9783",
        "../poly-assist/sources/arxiv/2607.22918v2/source/Clean_2.tex": "4dc931dcb74d3b3af4a69e81699a03fe8ea5aa1d898f631d717cc09163884301",
    }
    checks = {
        "six_work_records": len(work["records"]) == 6,
        "sealed_manifests": all(valid_digest(x) for x in (work, coord_meta, halo)),
        "source_files_pinned": all(file_digest(path) == expected for path, expected in pins.items()),
        "finite_toric_exact": finite["toric"]["total_cokernel_character"] == [0, 3, 9, 4]
            and finite["toric"]["horn_declares_native_filler"] is False
            and finite["toric"]["explicit_exterior_basis_inclusion_tests"] == 124,
        "P2_transfer_exact": finite["toric_P2_transfer"]["old_dimensions"] == [1, 8, 10]
            and finite["toric_P2_transfer"]["blowup_dimensions"] == [1, 6, 9]
            and finite["toric_P2_transfer"]["total_loss"] == [0, 2, 1],
        "finite_stacky_exact": finite["stacky"]["ordered_kernel_filtration_ranks"] == [1, 2, 1]
            and finite["stacky"]["generated_grammar_edges_are_geometric_maps"] is False,
        "theory128_receipt_only": finite["theory128"]["receipt_failures"] == 0
            and finite["theory128"]["edge_is_coefficient_bearing_map"] is False,
        "five_hostiles": len(finite["hostiles_passed"]) == 5
            and len(finite["hostile_checks"]) == 5
            and all(finite["hostile_checks"].values()),
        "receiver_unit_tests": unit.returncode == 0 and "Ran 2 tests" in unit.stderr,
        "one_exact_coordinate": coord_meta["target_count"] == 469,
        "atlas_target_exact": digest_value(target) == atlas["target_semantic_digest"],
        "benchmark_registry_unchanged": load(PARENT_BENCHMARK)["hard_discharge_count"] == 0,
        "grammar_parent_unchanged": load(PARENT_GRAMMAR)["target_digest"] ==
            "b365bd28b01aacbe64ff88795a656c26f5c4720926b8999511f533d0fd729cd9",
        "zero_promotions": all(x == 0 for x in (work["automatic_promotions"],
                            coord_meta["automatic_promotions"],
                            halo["automatic_promotions"], finite["automatic_promotions"])),
    }
    closure = seal({"schema": "Theory255-publication-closure-v1",
                    "checks": checks, "check_count": len(checks),
                    "passed": sum(checks.values()),
                    "failures": sum(not value for value in checks.values()),
                    "work_manifest_digest": work["digest"],
                    "halo_manifest_digest": halo["digest"],
                    "benchmark_manifest_digest": load(PARENT_BENCHMARK)["digest"],
                    "grammar_target_digest": load(PARENT_GRAMMAR)["target_digest"],
                    "atlas_target_digest": atlas["target_semantic_digest"],
                    "coordinate_delta_digest": coord_meta["digest"],
                    "finite_checker_sha256": file_digest("apoly/theory255_receivers.py"),
                    "finite_unit_test_sha256": file_digest("apoly/test_theory255_receivers.py"),
                    "finite_checker_output_digest": digest(finite),
                    "historical_work_replays": 0,
                    "automatic_promotions": 0})
    if closure["failures"]:
        raise PublicationError("closure failures " + str([k for k, ok in checks.items() if not ok]))
    outputs = {
        ROOT / "theory255-work-manifest.json": json_bytes(work),
        ROOT / "theory255-coordinate-delta.json": json_bytes(coord_meta),
        ROOT / "theory255-coordinate-delta.jsonl": coord_raw,
        ROOT / "theory255-closure-panel.json": json_bytes(closure),
        ROOT / "evidence/Theory255-finite-receivers-v1.json": json_bytes(finite),
        ROOT / "atlas-deltas/theory255/atlas/manifest.json": json_bytes(atlas),
        ROOT / "halo-deltas/theory255/manifest.json": json_bytes(halo),
    }
    for name, raw in atlas_raw.items():
        outputs[ROOT / f"atlas-deltas/theory255/atlas/{name}.jsonl"] = raw
    if write:
        mutable = set()
        for path in outputs:
            relative = str(path.relative_to(ROOT))
            baseline_committed = subprocess.run(["git", "cat-file", "-e", "HEAD:" + relative],
                                                cwd=ROOT, capture_output=True, check=False).returncode == 0
            if not baseline_committed:
                mutable.add(relative)
        install(outputs, mutable=mutable)
        if digest_value(fast_materialize("atlas-deltas/theory255/atlas/manifest.json")) != atlas["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return closure


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print(json.dumps({"checks": result["check_count"], "failures": result["failures"],
                      "atlas_target": result["atlas_target_digest"]}, indent=2))
