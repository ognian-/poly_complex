#!/usr/bin/env python3
"""Append-only, guarded Theory254 atlas and coordinate publication."""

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


PARENT_ATLAS = "atlas-deltas/theory253/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory253/grammar-manifest.json"
PARENT_COORDINATES = "theory253-coordinate-delta.json"
PARENT_BENCHMARK = "benchmark-clients/manifest-v31.json"
PARENT_HALO = "halo-deltas/theory253/manifest.json"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = [
    "finite positive atomic trace spectrum and explicit zero-mode projection",
    "Gamma Mellin poles do not by themselves measure a near-zero spectral tail",
    "scalar trace or Betti agreement does not provide a tube comparison functor",
    "split smooth-octic Chow constructions are not nonsplit/general-octic cycle spans",
    "completed solid and rational filtered-period receivers require a common native map",
    "receipt constructors do not output global theorems",
    "assistant wiring is proposal-only; automatic_promotions=0",
]


def fibre(authority: str, receiver: str) -> dict:
    return {"carrier": "typed-complex", "coefficient": "retained",
            "grading": "retained", "orientation": "retained",
            "occurrence": "retained", "action": "retained",
            "filtration": "retained", "effectivity": "retained",
            "observer_family": "retained", "receiver": receiver,
            "source_version": "retained", "residual_family": "retained",
            "authority": authority, "registry_version": "Theory254-v1"}


def work_manifest() -> dict:
    rows = [{"work": n, "path": f"work-{n}.md", "sha256": file_digest(f"work-{n}.md")}
            for n in range(38367, 38373)]
    return seal({"schema": "Theory254-work-manifest-v1", "parent_last_work": 38366,
                 "work_range": [38367, 38372], "records": rows,
                 "automatic_promotions": 0})


def coordinate_bundle():
    parent = load(PARENT_COORDINATES)
    if not valid_digest(parent) or parent["target_count"] != 467:
        raise PublicationError("coordinate parent invalid")
    values = ["1/6", "5/6", 1, 2, "7/3", "5/3", "-7/3", "-5/3", 0, 0]
    axes = ["shared_zero_mass", "shared_positive_mass", "gap_A", "gap_B",
            "first_positive_moment_A", "first_positive_moment_B",
            "Mellin_residue_sminus1_A", "Mellin_residue_sminus1_B",
            "positive_tail_below_gap_A", "positive_tail_below_gap_B"]
    carrier = "Theory218 finite atomic trace packets A and B"
    kind = "FiniteGapMellinTailSeparationProfile"
    typed = {"carrier": carrier, "coefficient": "Q", "coordinate_type": kind,
             "values": values, "axes": axes}
    row = {"schema": "Theory254-coordinate-object-v1",
           "id": "coord-t254-finite-gap-mellin", "coordinate_type": kind,
           "carrier": carrier, "values": values, "axes": axes, "shape": [len(values)],
           "coefficient": "Q", "observer": kind,
           "normalization": "positive spectral atoms after zero projection; exact rational controls",
           "authority": "receiver-local-exact-finite", "guards": GUARDS,
           "symmetry": [],
           "provenance": {"extractor": "Theory254FiniteSpectralSeparator/v1",
                          "path": "theory254-adjudication.md",
                          "source_sha256": file_digest("theory254-adjudication.md")},
           "raw_value_hash": digest(values), "shape_hash": digest([len(values)]),
           "typed_value_hash": digest(typed),
           "semantic_hash": digest({"typed": typed, "guards": GUARDS,
                                    "authority": "receiver-local-exact-finite"})}
    raw = (canonical(row) + "\n").encode("ascii")
    meta = seal({"schema": "Theory254-coordinate-delta-v1",
                 "parent_count": parent["target_count"],
                 "parent_delta": "theory253-coordinate-delta.jsonl",
                 "new_count": 1, "target_count": parent["target_count"] + 1,
                 "jsonl": "theory254-coordinate-delta.jsonl",
                 "jsonl_sha256": sha256(raw).hexdigest(), "records": [row],
                 "automatic_promotions": 0})
    return row, raw, meta


def atlas_bundle(coordinate: dict, coord_meta: dict):
    parent = fast_materialize(PARENT_ATLAS)
    new = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (new[name] for name in COLLECTIONS)
    nodes.append({"id": "t254-theory", "name": "Theory254 provisional wiring adjudication",
                  "rank": 168, "lineage": "theory254", "status": "scoped-checked",
                  "carrier": "theory254.md", "fiber": fibre("scoped-checked", "theory")})
    clients = [
        ("spectral", "finite spectral-gap and Mellin-pole separator",
         "receiver-local-exact-finite", "theory254-adjudication.md"),
        ("hodge", "scope-aware edge-pair to smooth split Chow calibration",
         "inherited-exact-split-not-general", "theory254-adjudication.md"),
        ("rdic", "RDIC trace to native tube conditional cospan",
         "conditional-missing-functor", "theory254-adjudication.md"),
        ("condensed", "condensed and period candidate-port refusal",
         "receiver-local-type-separator", "theory254-adjudication.md"),
        ("wiring", "source-pinned proposal-to-adjudication feedback",
         "manual-evaluation", "theory254-wiring-feedback.md"),
    ]
    for slug, title, authority, path in clients:
        ident = "t254-client-" + slug
        nodes.append({"id": ident, "name": title, "rank": 10,
                      "lineage": "theory254-client", "status": authority,
                      "carrier": path, "fiber": fibre(authority, slug)})
        edges.append({"id": "t254-e-client-" + slug, "source": ident,
                      "target": "t254-theory", "kind": "scoped-client-of-campaign",
                      "strength": authority, "guards": GUARDS, "evidence": path})
    nodes.append({"id": "t254-coord-finite-gap-mellin", "name": coordinate["coordinate_type"],
                  "rank": 11, "lineage": "theory254-coordinate",
                  "status": coordinate["authority"],
                  "carrier": "theory254-adjudication.md",
                  "features": [coordinate["semantic_hash"], coordinate["coordinate_type"],
                               coordinate["carrier"]],
                  "fiber": fibre(coordinate["authority"], "finite-gap-coordinate")})
    edges.append({"id": "t254-e-coordinate", "source": "t254-coord-finite-gap-mellin",
                  "target": "t254-client-spectral", "kind": "typed-coordinate-of-exact-client",
                  "strength": "receiver-local-exact-finite", "guards": GUARDS,
                  "evidence": "theory254-adjudication.md"})
    edges.append({"id": "t254-e-parent", "source": "t253-theory",
                  "target": "t254-theory", "kind": "append-only-successor",
                  "strength": "guarded", "guards": GUARDS,
                  "evidence": "theory254.md"})
    links = [
        ("t218-theory", "t254-client-spectral", "refines-finite-spectral-control"),
        ("t200-theory", "t254-client-spectral", "near-zero-tail-separator-question"),
        ("t217-theory", "t254-client-rdic", "conditional-tube-cospan-refinement"),
        ("t244-theory", "t254-client-hodge", "historical-local-residual-retained"),
        ("t245-theory", "t254-client-hodge", "split-smooth-Chow-positive-return"),
        ("t233-theory", "t254-client-hodge", "parallel-split-family-Chow-route"),
        ("t233-theory", "t254-client-condensed", "selected-solid-object-scope-guard"),
    ]
    for index, (source, target, kind) in enumerate(links, 1):
        edges.append({"id": f"t254-e-cross-{index:02d}", "source": source,
                      "target": target, "kind": kind, "strength": "receiver-scoped",
                      "guards": GUARDS, "evidence": "theory254-adjudication.md"})
    cells.extend([
        {"id": "t254-cell-spectral", "name": "finite gap, trace moments and native-tube debt",
         "rank": 31, "status": "exact-separator-and-open-map",
         "incidence": ["t254-client-spectral", "t254-client-rdic",
                       "t254-coord-finite-gap-mellin"],
         "fiber": fibre("exact-separator-and-open-map", "spectral")},
        {"id": "t254-cell-scope", "name": "Hodge split scope, condensed receiver and wiring authority",
         "rank": 31, "status": "guarded-scope-adjudication",
         "incidence": ["t254-client-hodge", "t254-client-condensed",
                       "t254-client-wiring"],
         "fiber": fibre("guarded-scope-adjudication", "scope")},
        {"id": "t254-cell-unified", "name": "Theory254 guarded campaign closure",
         "rank": 48, "status": "mixed-guarded",
         "incidence": ["t254-cell-spectral", "t254-cell-scope"],
         "fiber": fibre("mixed-guarded", "unified")},
    ])
    for slug, title, status, path in [
        ("SPECTRAL", "finite gap with Gamma poles and moment separator", "finite-exact", "theory254-adjudication.md"),
        ("HODGE", "historical local residual to existing split Chow and open nonsplit map", "inherited-split-exact", "theory254-adjudication.md"),
        ("RDIC", "conditional diffuse control to native tube cospan", "conditional-open", "theory254-adjudication.md"),
        ("CONDENSED", "P3629 wrong-port and selected solid-object scope refusal", "type-exact-open", "theory254-adjudication.md"),
        ("RECEIPT", "P10885 source-native receipt not global theorem", "source-scope-exact", "theory254-adjudication.md"),
        ("WIRING", "provisional source cards to manual receiver questions", "proposal-adjudicated", "theory254-wiring-feedback.md"),
    ]:
        routes.append({"id": "T254-ROUTE-" + slug,
                       "role": "retained-proof-or-research-route", "status": status,
                       "evidence": path, "route": [title], "authority": status,
                       "residual": GUARDS})
    for index, debt in enumerate([
        "native tube/bar operator, symmetric envelope, canonical trace and full spectral comparison remain unconstructed",
        "finite Gamma-pole data cannot substitute for a continuous near-zero spectral tail or analytic contour theorem",
        "split smooth-octic Chow routes do not supply a nonsplit/general cycle-class span or filtered-period square",
        "condensed finite-free and filtered-period packets lack a common completed, coefficient-correct native receiver",
        "provisional wiring still lacks verified record-to-port bindings and scope-aware current-frontier fields",
    ], 1):
        residuals.append({"id": f"T254-RESIDUAL-{index:02d}",
                          "carrier": "t254-theory", "observer": "named receiver debt",
                          "kernel": debt, "zero_means": "receiver-local discharge of named input",
                          "status": "open", "guards": GUARDS,
                          "fiber": fibre("standing-open", "successor")})
    # The global metadata index reads top-level carrier/receiver fields.  Do
    # not make this campaign's records visible only through a nested fibre.
    for row in nodes:
        row.setdefault("receiver", row["fiber"]["receiver"])
    for row in edges:
        row.setdefault("carrier", row["evidence"])
        row.setdefault("receiver", row["kind"])
    for row in cells:
        row.setdefault("carrier", "theory254-adjudication.md")
        row.setdefault("receiver", row["fiber"]["receiver"])
    for row in routes:
        row.setdefault("carrier", row["evidence"])
        row.setdefault("receiver", row["role"])
    for row in residuals:
        row.setdefault("receiver", row["id"] + "-native-output")
    overlay = deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    overlay.update({"format_version": 2,
                    "identifier": "Coh_poly/Theory254-provisional-wiring-adjudication/v1",
                    "parent": PARENT_ATLAS, "work": 38372,
                    "grammar": PARENT_GRAMMAR,
                    "halo": "halo-deltas/theory254/manifest.json",
                    "benchmark_registry": PARENT_BENCHMARK,
                    "coordinate_registry": {"parent_count": coord_meta["parent_count"],
                                            "delta": coord_meta["jsonl"],
                                            "count": coord_meta["target_count"]},
                    "global_counts": {name: len(parent[name]) + len(new[name])
                                      for name in COLLECTIONS},
                    "new_counts": {name: len(new[name]) for name in COLLECTIONS},
                    "global_frontiers": list(parent.get("global_frontiers", [])) +
                                        [row["id"] for row in residuals],
                    "aggregate_theorem": "finite atomic spectral-gap/Mellin separator and scope-aware manual receiver adjudication",
                    "authority": "receiver-local exact and guarded source proposals; no standing hard discharge"})
    target = dict(overlay)
    target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raw, deltas, collections = {}, {}, {}
    for name in COLLECTIONS:
        start = len(parent[name])
        data = "".join(canonical({"collection": name, "ordinal": start + i,
                                  "payload": row}) + "\n"
                       for i, row in enumerate(new[name])).encode("ascii")
        raw[name] = data
        deltas[name] = {"path": f"atlas-deltas/theory254/atlas/{name}.jsonl",
                        "file_sha256": sha256(data).hexdigest(),
                        "record_count": len(new[name])}
        collections[name] = {"parent_length": start,
                             "delta_length": len(new[name]),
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
    paths = ["theory254-plan.md", "theory254.md", "theory254-blind-halo.md",
             "theory254-corpus-packet.md", "theory254-adjudication.md",
             "theory254-conditioned-halo.md", "theory254-policy-packet.md",
             "theory254-wiring-feedback.md", "theory254-review.md",
             "global-relation-complex-roadmap.md"]
    packets = [{"path": path, "sha256": file_digest(path)} for path in paths]
    return seal({"schema": "Theory254-halo-delta-manifest-v1",
                 "campaign": "Theory254", "parent_manifest": PARENT_HALO,
                 "parent_manifest_sha256": file_digest(PARENT_HALO),
                 "blind_input_manifest": PARENT_BENCHMARK,
                 "published_registry_manifest": PARENT_BENCHMARK,
                 "blind_isolation": "fresh v31 blind sentinel before candidate and corpus reading",
                 "packet_count": len(packets), "packets": packets,
                 "automatic_promotions": 0})


def checked_script(relative: str) -> dict:
    result = subprocess.run([sys.executable, str(ROOT / relative)], cwd=ROOT,
                            capture_output=True, text=True, check=False)
    if result.returncode:
        raise PublicationError(f"checker failed: {relative}: {result.stderr.strip()}")
    return json.loads(result.stdout)


def build(write: bool = False):
    work = work_manifest()
    coordinate, coord_raw, coord_meta = coordinate_bundle()
    target, atlas_raw, atlas = atlas_bundle(coordinate, coord_meta)
    halo = halo_manifest()
    spectral = checked_script("apoly/theory254_spectral_adjudication.py")
    scope = checked_script("apoly/theory254_scope_checks.py")
    checks = {
        "six_work_records": len(work["records"]) == 6,
        "sealed_manifests": all(valid_digest(row) for row in [work, coord_meta, halo]),
        "one_exact_coordinate": coord_meta["new_count"] == 1,
        "atlas_target_exact": digest_value(target) == atlas["target_semantic_digest"],
        "spectral_checker_passes": spectral["automatic_promotions"] == 0 and
            spectral["packets"][0]["moments_0_to_3"][1] == "7/3" and
            spectral["packets"][1]["moments_0_to_3"][1] == "5/3" and
            len(spectral["hostiles_passed"]) == 3,
        "scope_checker_passes": scope["automatic_promotions"] == 0 and
            scope["hodge_new_split_witness_residual_square"] == "84" and
            scope["P3629_actions_intertwined"] is False and
            scope["solid_special_fibre_two_grades"] is True,
        "benchmark_registry_unchanged": load(PARENT_BENCHMARK)["hard_discharge_count"] == 0,
        "source_packets_pinned": file_digest("../wiring-assist/batch-007-source-deep-packets.jsonl") ==
            "2e012fb7d6a488dc7f6b80e0144781398d60fe4e648f2d1f3f1de8f30009c084" and
            file_digest("../wiring-assist/batch-008-source-deep-packets.jsonl") ==
            "9e1f8c7bae3b89b8941a609b8384dcb6312d8f4b5af599492fa0fc7b2769c0a3",
        "zero_promotions": work["automatic_promotions"] == coord_meta["automatic_promotions"] ==
                           halo["automatic_promotions"] == 0,
    }
    closure = seal({"schema": "Theory254-publication-closure-v1",
                    "checks": checks, "check_count": len(checks),
                    "passed": sum(checks.values()),
                    "failures": sum(not value for value in checks.values()),
                    "work_manifest_digest": work["digest"],
                    "halo_manifest_digest": halo["digest"],
                    "benchmark_manifest_digest": load(PARENT_BENCHMARK)["digest"],
                    "grammar_target_digest": load(PARENT_GRAMMAR)["target_digest"],
                    "atlas_target_digest": atlas["target_semantic_digest"],
                    "coordinate_delta_digest": coord_meta["digest"],
                    "checker_scripts_sha256": {
                        "spectral": file_digest("apoly/theory254_spectral_adjudication.py"),
                        "scope": file_digest("apoly/theory254_scope_checks.py")},
                    "checker_outputs_digest": {"spectral": digest(spectral),
                                               "scope": digest(scope)},
                    "historical_work_replays": 0,
                    "automatic_promotions": 0})
    if closure["failures"]:
        raise PublicationError("closure failures " + str([k for k, ok in checks.items() if not ok]))
    outputs = {
        ROOT / "theory254-work-manifest.json": json_bytes(work),
        ROOT / "theory254-coordinate-delta.json": json_bytes(coord_meta),
        ROOT / "theory254-coordinate-delta.jsonl": coord_raw,
        ROOT / "theory254-closure-panel.json": json_bytes(closure),
        ROOT / "atlas-deltas/theory254/atlas/manifest.json": json_bytes(atlas),
        ROOT / "halo-deltas/theory254/manifest.json": json_bytes(halo),
    }
    for name, raw in atlas_raw.items():
        outputs[ROOT / f"atlas-deltas/theory254/atlas/{name}.jsonl"] = raw
    if write:
        mutable = set()
        for path in outputs:
            relative = str(path.relative_to(ROOT))
            tracked = subprocess.run(["git", "ls-files", "--error-unmatch", relative],
                                     cwd=ROOT, capture_output=True, check=False).returncode == 0
            if not tracked:
                mutable.add(relative)
        install(outputs, mutable=mutable)
        if digest_value(fast_materialize("atlas-deltas/theory254/atlas/manifest.json")) != atlas["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return closure


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print(json.dumps({"checks": result["check_count"],
                      "failures": result["failures"],
                      "atlas_target": result["atlas_target_digest"]}, indent=2))
