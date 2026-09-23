#!/usr/bin/env python3
"""Append-only Theory253 publication over the frozen Theory252 registries."""
from __future__ import annotations

from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import subprocess

from atlas_delta_adapter import canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory237_publication import PublicationError, install, json_bytes
from theory241_common import ROOT, digest, file_digest, load, seal, valid_digest


PARENT_ATLAS = "atlas-deltas/theory252/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory252/grammar-manifest.json"
PARENT_COORDINATES = "theory252-coordinate-delta.json"
PARENT_BENCHMARK = "benchmark-clients/manifest-v30.json"
PARENT_HALO = "halo-deltas/theory252/manifest.json"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = [
    "formal simple-root theorem is branch-local over Q[[t]], not analytic or general Hensel",
    "coupled two-term HPL is finite exact; arbitrary chain complexes are not covered",
    "ETP positive grade is on a post-enumeration addressed path-search module, not ambient polynomials",
    "spectral atom degeneracy is not Gamma pole order; zero mode must be projected",
    "all indexed atlas records are visible but only reviewed operations may propose typed moves",
    "preprobe generic missing-producer cards are not first-origin mathematical constructions",
    "source proximity and policy scores never promote; automatic_promotions=0",
]


def work_manifest() -> dict:
    rows = [{"work": n, "path": f"work-{n}.md", "sha256": file_digest(f"work-{n}.md")}
            for n in range(38359, 38367)]
    return seal({"schema": "Theory253-work-manifest-v1", "parent_last_work": 38358,
                 "work_range": [38359, 38366], "records": rows,
                 "automatic_promotions": 0})


def coordinates():
    parent = load(PARENT_COORDINATES)
    if not valid_digest(parent):
        raise PublicationError("coordinate parent digest invalid")
    specifications = [
        ("formal-root", "FormalSimpleRootProfile", "Q[[t]] chosen simple-root branch",
         [1, 1, 1, 0], ["uniform_grade_gain", "finite_root_compatible",
                        "formal_root_unique_on_branch", "unrestricted_Hensel_claim"],
         "Q", "Lean-kernel-checked-scoped", "theory253-filtered-spc.md"),
        ("hpl-transfer", "FiniteChainTransferCoefficients",
         "two-term coupled transfer modulo t^7", [0, 1, -1, 1, -2, 2, -1],
         ["t^0", "t^1", "t^2", "t^3", "t^4", "t^5", "t^6"],
         "Q[t]/t^7", "finite-exact", "theory253-filtered-spc.md"),
        ("etp-paths", "AddressedProofSearchProfile",
         "ETP-Coh-4-1-4-3-2-0-2 addressed finite fibre", [4, 2, 1, 0, 12, 3],
         ["prefixes", "complete_histories", "higher_comparisons",
          "false_merges", "divisibility_checks", "exact_reductions"],
         "Q-linearized-path-module", "finite-exact-not-native-ambient", "theory253-filtered-spc.md"),
        ("global-index", "GlobalMechanismVisibilityProfile",
         "Theory252 five atlas collections plus grammar and coordinates",
         [279787, 235010, 44315, 462, 30, 26, 40, 202101],
         ["all_indexed", "atlas_indexed", "grammar_indexed", "coordinates_indexed",
          "reviewed_contracts", "reviewed_families", "reviewed_operation_addresses",
          "atlas_missing_specific_carrier_and_receiver"],
         "counts", "metadata-index-exact", "theory253-global-index.md"),
        ("mellin-residues", "FiniteMellinResidueProfile",
         "addressed positive finite spectrum after zero projection",
         [3, -7, "17/2", "-43/6"], ["residue_s0", "residue_sminus1", "residue_sminus2", "residue_sminus3"],
         "Q", "finite-exact-plus-analytic-guard", "theory253-mellin-probe.md"),
    ]
    rows = []
    for slug, kind, carrier, values, axes, coefficient, authority, path in specifications:
        typed = {"carrier": carrier, "coefficient": coefficient,
                 "coordinate_type": kind, "values": values, "axes": axes}
        rows.append({"schema": "Theory253-coordinate-object-v1", "id": "coord-t253-" + slug,
                     "coordinate_type": kind, "carrier": carrier, "values": values,
                     "axes": axes, "shape": [len(values)], "coefficient": coefficient,
                     "normalization": "literal named exact values and bounded authority",
                     "observer": kind, "authority": authority, "guards": GUARDS,
                     "symmetry": [],
                     "provenance": {"extractor": "Theory253TypedCoordinate/v1",
                                    "path": path, "source_sha256": file_digest(path)},
                     "raw_value_hash": digest(values), "shape_hash": digest([len(values)]),
                     "typed_value_hash": digest(typed),
                     "semantic_hash": digest({"typed": typed, "guards": GUARDS,
                                              "authority": authority})})
    raw = "".join(canonical(row) + "\n" for row in rows).encode("ascii")
    meta = seal({"schema": "Theory253-coordinate-delta-v1",
                 "parent_count": parent["target_count"],
                 "parent_delta": "theory252-coordinate-delta.jsonl",
                 "new_count": len(rows), "target_count": parent["target_count"] + len(rows),
                 "jsonl": "theory253-coordinate-delta.jsonl",
                 "jsonl_sha256": sha256(raw).hexdigest(), "records": rows,
                 "automatic_promotions": 0})
    return rows, raw, meta


def grammar_bundle():
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    specifications = [
        ("formal-simple-root-branch-lift",
         ["FiniteRationalJetQuotient", "SimpleRootData", "FixedFormalPolynomial"],
         "CompatibleFormalSimpleRoot", "guarded-theorem-schema",
         "finite branch return, one-grade gain, compatible quotient limit",
         "chosen constant root and nonzero derivative over Q; no analytic convergence",
         "theory253-filtered-spc.md"),
        ("coupled-two-term-chain-transfer",
         ["FiniteRationalJetQuotient", "CoupledTwoTermRetract"],
         "FiniteTransferredChainDifferential", "guarded-instance",
         "solve contractible block and check corrected chain maps",
         "only the named two-term coupled receiver is checked",
         "theory253-filtered-spc.md"),
        ("addressed-etp-path-search-grade",
         ["FiniteAddressedReductionDAG", "EndpointForgetfulMap"],
         "LosslessGradedPathSearchOverlay", "guarded-instance",
         "compute coheight, quotient by grade, retain ordered route and higher-cell sidecar",
         "post-enumeration grade only; no ambient polynomial gain",
         "theory253-filtered-spc.md"),
        ("finite-atomic-mellin-residue",
         ["FinitePositiveAtomicSpectrum", "ZeroModeProjection", "ContourGuards"],
         "FiniteMellinResiduePacket", "research-recipe",
         "Mellin-transform positive heat sum and retain addressed spectral multiplicity",
         "Gamma pole order is separate from spectral degeneracy; contour guard unformalized",
         "theory253-mellin-probe.md"),
        ("page-two-survival-zigzag",
         ["StrongVerticalRetract", "PageSurvivalQuotient"],
         "PageTwoDifferential", "source-scoped-recipe",
         "form d1 K d1 on the E2 survival quotient",
         "BV conclusion separately requires Severa order and rank-one module guards",
         "theory253-corpus-pilots.md"),
        ("global-reviewed-mechanism-question",
         ["TypedResearchNeed", "ReviewedTechniqueContract"],
         "GuardedResearchQuestion", "proposal-only",
         "retrieve exact ports and relational roles; ask for missing map or intermediate",
         "indexed metadata and lexical aliases do not supply executable maps",
         "theory253-search-followup.md"),
    ]
    rows = []
    for slug, inputs, output, capability, move, debt, evidence in specifications:
        rows.append({"id": f"P{len(parent)+len(rows)+1}",
                     "name": "Theory253Mechanism[" + slug + "]", "family": slug,
                     "capability": capability, "arity": len(inputs),
                     "input_sorts": inputs, "output_sort": output,
                     "guards": GUARDS, "lane": "theory253-reviewed-scoped-mechanism",
                     "status": "receiver-scoped-or-research-question",
                     "semantic_executable": False, "executor": None,
                     "executor_scope": "no arbitrary theorem transport or automatic promotion",
                     "move": {"kind": slug, "description": move},
                     "expansion": [move, "check target native receiver and named debt"],
                     "evidence": evidence, "residual": debt})
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n"
                  for i, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta",
                "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": "atlas-deltas/theory253/grammar.jsonl",
                "delta_sha256": sha256(raw).hexdigest(), "delta_length": len(rows),
                "target_length": len(parent) + len(rows),
                "target_digest": digest_value(parent + rows)}
    return rows, raw, manifest


def benchmark_bundle():
    parent = load(PARENT_BENCHMARK)
    if not valid_digest(parent):
        raise PublicationError("benchmark parent digest invalid")
    packets, entries = {}, []
    for item in parent["clients"]:
        old = load(item["path"])
        if not valid_digest(old) or old["digest"] != item["digest"]:
            raise PublicationError("benchmark parent client mismatch")
        row = deepcopy(old)
        row.pop("digest")
        row.update({"schema": "BenchmarkClientSpec-v31", "spec_version": 31,
                    "previous_packet_digest": old["digest"]})
        row["campaign_state"] = {
            "campaign": "Theory253", "authority": "conditioned no-change hard-gate sentinel",
            "bounded_advances": ["formal rational-jet root and finite chain/spectral receivers are outside the named benchmark output type"],
            "conditioned_statuses": ["unchanged-open"] * len(old["hard_obligations"]),
            "remaining_native_inputs": [ob["statement"] for ob in old["hard_obligations"]],
            "hard_discharges": [],
            "next_exact_input": old["campaign_state"]["next_exact_input"],
        }
        row["version_pins"] = {**row.get("version_pins", {}),
                               "Theory253_conditioned_sha256": file_digest("theory253-conditioned-halo.md"),
                               "Theory253_formal_sha256": file_digest("env-lean/EnvLean/FilteredSPC253.lean"),
                               "parent_v30_manifest_digest": parent["digest"],
                               "automatic_promotions": 0}
        row = seal(row)
        path = f"benchmark-clients/{item['client_id']}-v31.json"
        packets[path] = row
        entries.append({"client_id": item["client_id"], "path": path,
                        "digest": row["digest"], "spec_version": 31})
    manifest = seal({"schema": "BenchmarkClientManifest-v31", "registry_version": 31,
                     "previous_manifest_path": PARENT_BENCHMARK,
                     "previous_manifest_digest": parent["digest"],
                     "clients": entries, "policy": parent["policy"],
                     "hard_discharge_count": 0,
                     "scoped_completed_instance_count": parent.get("scoped_completed_instance_count", 0),
                     "automatic_promotions": 0})
    return packets, manifest


def fibre(authority: str, receiver: str):
    return {"carrier": "typed-complex", "coefficient": "retained",
            "grading": "retained", "orientation": "retained", "occurrence": "retained",
            "action": "retained", "filtration": "retained", "effectivity": "retained",
            "observer_family": "retained", "receiver": receiver,
            "source_version": "retained", "residual_family": "retained",
            "authority": authority, "registry_version": "Theory253-v1"}


def atlas_bundle(coords, coord_meta):
    parent = fast_materialize(PARENT_ATLAS)
    new = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (new[name] for name in COLLECTIONS)
    nodes.append({"id": "t253-theory", "name": "Theory253 filtered receivers and mechanism search",
                  "rank": 167, "lineage": "theory253", "status": "mixed-guarded",
                  "carrier": "theory253.md", "fiber": fibre("mixed-guarded", "theory")})
    edges.append({"id": "t253-e-parent", "source": "t252-theory", "target": "t253-theory",
                  "kind": "append-only-successor", "strength": "guarded",
                  "guards": GUARDS, "evidence": "theory253.md"})
    clients = [
        ("formal", "branch-local formal rational-jet root", "Lean-kernel-checked-scoped", "theory253-filtered-spc.md"),
        ("hpl", "coupled finite two-term transfer", "finite-exact", "theory253-filtered-spc.md"),
        ("etp", "addressed ETP path-search grade with native debt", "finite-exact-scoped", "theory253-filtered-spc.md"),
        ("source", "terminal ambiguity and bicomplex source pilots", "source-scoped-plus-finite-exact", "theory253-corpus-pilots.md"),
        ("mellin", "finite spectrum Mellin residue and multiplicity separator", "finite-exact-analytic-guard", "theory253-mellin-probe.md"),
        ("search", "whole-atlas mechanism retrieval and feedback", "proposal-only", "theory253-search-followup.md"),
        ("policy", "trajectory policy readiness abstention", "evaluated-no-update", "theory253-policy-packet.md"),
        ("halo", "blind and conditioned four-client sentinel", "manual-advisory", "theory253-conditioned-halo.md"),
    ]
    for slug, title, authority, path in clients:
        ident = "t253-client-" + slug
        nodes.append({"id": ident, "name": title, "rank": 10,
                      "lineage": "theory253-client", "status": authority,
                      "carrier": path, "fiber": fibre(authority, slug)})
        edges.append({"id": "t253-e-client-" + slug, "source": ident,
                      "target": "t253-theory", "kind": "scoped-client-of-campaign",
                      "strength": authority, "guards": GUARDS, "evidence": path})
    for row in coords:
        slug = row["id"].removeprefix("coord-t253-")
        ident = "t253-coord-" + slug
        nodes.append({"id": ident, "name": row["coordinate_type"], "rank": 11,
                      "lineage": "theory253-coordinate", "status": row["authority"],
                      "carrier": row["provenance"]["path"],
                      "features": [row["semantic_hash"], row["coordinate_type"], row["carrier"]],
                      "fiber": fibre(row["authority"], "coordinate-" + slug)})
        edges.append({"id": "t253-e-coordinate-" + slug, "source": ident,
                      "target": "t253-theory", "kind": "typed-coordinate-of-campaign",
                      "strength": row["authority"], "guards": GUARDS,
                      "evidence": row["provenance"]["path"]})
    for slug, source, target, kind, evidence in [
        ("formal-prev", "t252-client-filtered", "t253-client-formal", "formal-branch-gain-successor", "theory253-filtered-spc.md"),
        ("etp-prev", "t252-client-proof-fibre", "t253-client-etp", "addressed-path-search-successor", "theory253-filtered-spc.md"),
        ("hpl-page", "t253-client-hpl", "t253-client-source", "guarded-chain-to-page-question", "theory253-corpus-pilots.md"),
        ("mellin-search", "t253-client-search", "t253-client-mellin", "negative-preprobe-to-manual-probe", "theory253-mellin-probe.md"),
    ]:
        edges.append({"id": "t253-e-" + slug, "source": source,
                      "target": target, "kind": kind, "strength": "receiver-scoped",
                      "guards": GUARDS, "evidence": evidence})
    cells.extend([
        {"id": "t253-cell-filtered", "name": "formal gain, HPL transfer and addressed ETP scope",
         "rank": 31, "status": "mixed-checked-and-open",
         "incidence": ["t253-client-formal", "t253-client-hpl", "t253-client-etp",
                       "t253-coord-formal-root", "t253-coord-hpl-transfer",
                       "t253-coord-etp-paths"], "fiber": fibre("mixed-checked-and-open", "filtered")},
        {"id": "t253-cell-search", "name": "global indexing, source mechanisms and manual Mellin separator",
         "rank": 31, "status": "proposal-and-exact-probe",
         "incidence": ["t253-client-search", "t253-client-source", "t253-client-mellin",
                       "t253-coord-global-index", "t253-coord-mellin-residues"],
         "fiber": fibre("proposal-and-exact-probe", "search")},
        {"id": "t253-cell-unified", "name": "guarded Theory253 campaign closure",
         "rank": 48, "status": "mixed-guarded",
         "incidence": ["t253-cell-filtered", "t253-cell-search", "t253-client-halo",
                       "t253-client-policy"], "fiber": fibre("mixed-guarded", "unified")},
    ])
    for slug, title, status, evidence in [
        ("FORMAL", "finite convolution to branch-local formal root", "Lean-kernel-checked-scoped", "theory253-filtered-spc.md"),
        ("HPL", "independent finite two-term transfer solvers and maps", "finite-exact", "theory253-filtered-spc.md"),
        ("ETP", "two ordered route sidecars through bounded path grade", "finite-exact-scoped", "theory253-filtered-spc.md"),
        ("SOURCE", "pinned source mechanisms and unlike finite pilots", "source-scoped-plus-exact", "theory253-corpus-pilots.md"),
        ("MELLIN", "spectral degeneracy separated from Gamma pole order", "manual-exact-analytic-guard", "theory253-mellin-probe.md"),
        ("SEARCH", "frozen preprobe, guarded followup and source/checker accounting", "proposal-and-feedback", "theory253-search-followup.md"),
    ]:
        routes.append({"id": "T253-ROUTE-" + slug, "role": "retained-proof-or-research-route",
                       "status": status, "evidence": evidence, "route": [title],
                       "authority": status, "residual": GUARDS})
    debts = [
        "construct a native ETP proof-history grade and effective return before finite enumeration",
        "general HPL and longer chain complexes need nontrivial square-zero and local solver checks",
        "reviewed relational mechanisms do not yet compose most frozen cross-lineage sorts",
        "prospective first-origin useful-lead rate is unestablished under equal human effort",
        "Mellin contour shifts require branch, decay and native spectral input guards",
        "all fifteen standing benchmark hard obligations remain open",
    ]
    for i, debt in enumerate(debts, 1):
        residuals.append({"id": f"T253-RESIDUAL-{i:02d}",
                          "carrier": "t253-theory", "observer": "named successor debt",
                          "kernel": debt, "zero_means": "receiver-local discharge of named input",
                          "status": "open", "guards": GUARDS,
                          "fiber": fibre("standing-open", "successor")})
    overlay = deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    overlay.update({"format_version": 2,
                    "identifier": "Coh_poly/Theory253-filtered-global-mechanisms/v1",
                    "parent": PARENT_ATLAS, "work": 38366,
                    "grammar": "atlas-deltas/theory253/grammar-manifest.json",
                    "halo": "halo-deltas/theory253/manifest.json",
                    "benchmark_registry": "benchmark-clients/manifest-v31.json",
                    "coordinate_registry": {"parent_count": coord_meta["parent_count"],
                                            "delta": coord_meta["jsonl"],
                                            "count": coord_meta["target_count"]},
                    "global_counts": {name: len(parent[name]) + len(new[name])
                                      for name in COLLECTIONS},
                    "new_counts": {name: len(new[name]) for name in COLLECTIONS},
                    "global_frontiers": list(parent.get("global_frontiers", [])) +
                                        [row["id"] for row in residuals],
                    "aggregate_theorem": "branch-local formal rational-jet lift plus unlike finite chain and provenance receivers",
                    "authority": "Lean-scoped, receiver-local exact and guarded proposals; no standing hard discharge"})
    target = dict(overlay)
    target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raw, deltas, collections = {}, {}, {}
    for name in COLLECTIONS:
        start = len(parent[name])
        data = "".join(canonical({"collection": name, "ordinal": start + i,
                                  "payload": row}) + "\n"
                       for i, row in enumerate(new[name])).encode("ascii")
        raw[name] = data
        deltas[name] = {"path": f"atlas-deltas/theory253/atlas/{name}.jsonl",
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
    if any(any(x not in node_ids | cell_ids for x in row["incidence"]) for row in cells):
        raise PublicationError("bad atlas higher-cell incidence")
    for name in COLLECTIONS:
        old_ids = {row["id"] for row in parent[name]}
        new_ids = [row["id"] for row in new[name]]
        if len(new_ids) != len(set(new_ids)) or old_ids.intersection(new_ids):
            raise PublicationError("atlas ID collision " + name)
    return target, raw, manifest


def halo_manifest():
    paths = ["theory253-blind-halo.md", "theory253-conditioned-halo.md",
             "theory253-corpus-packet.md", "theory253-corpus-pilots.md",
             "theory253-filtered-spc.md", "theory253-mellin-probe.md",
             "theory253-search-followup.md", "theory253-policy-packet.md",
             "theory253-independent-review.md"]
    packets = [{"path": path, "sha256": file_digest(path)} for path in paths]
    return seal({"schema": "Theory253-halo-delta-manifest-v1",
                 "campaign": "Theory253", "parent_manifest": PARENT_HALO,
                 "parent_manifest_sha256": file_digest(PARENT_HALO),
                 "blind_input_manifest": PARENT_BENCHMARK,
                 "published_registry_manifest": "benchmark-clients/manifest-v31.json",
                 "blind_isolation": "fresh v30 blind sentinel before frontier, source reading and preprobe",
                 "packet_count": len(packets), "packets": packets,
                 "automatic_promotions": 0})


def build(write=False):
    work = work_manifest()
    coords, coord_raw, coord_meta = coordinates()
    grammar_rows, grammar_raw, grammar = grammar_bundle()
    packets, benchmark = benchmark_bundle()
    target, atlas_raw, atlas = atlas_bundle(coords, coord_meta)
    halo = halo_manifest()
    checks = {
        "eight_work_records": len(work["records"]) == 8,
        "sealed_manifests": all(valid_digest(row) for row in [work, coord_meta, benchmark, halo]),
        "lean_formal_module_present": (ROOT / "env-lean/EnvLean/FilteredSPC253.lean").is_file(),
        "source_mechanisms_four": __import__("theory253_source_mechanisms").receipt()["source_receipt"]["mechanisms"] == 4,
        "global_preprobe_no_promotion": load("theory253-global-search-preprobe.json")["automatic_promotions"] == 0,
        "all_standing_gates_open": sum(len(p["hard_obligations"]) for p in packets.values()) == 15 and
                                   all(o["status"] == "open" for p in packets.values()
                                       for o in p["hard_obligations"]),
        "six_guarded_grammar_rules": len(grammar_rows) == 6 and
                                     all(not row["semantic_executable"] for row in grammar_rows),
        "grammar_target_exact": digest_value(reconstruct_grammar(PARENT_GRAMMAR) + grammar_rows) == grammar["target_digest"],
        "atlas_target_exact": digest_value(target) == atlas["target_semantic_digest"],
        "zero_automatic_promotions": all(row["automatic_promotions"] == 0 for row in
                                         [work, coord_meta, benchmark, halo]),
    }
    closure = seal({"schema": "Theory253-publication-closure-v1", "checks": checks,
                    "check_count": len(checks), "passed": sum(checks.values()),
                    "failures": sum(not ok for ok in checks.values()),
                    "work_manifest_digest": work["digest"],
                    "halo_manifest_digest": halo["digest"],
                    "benchmark_manifest_digest": benchmark["digest"],
                    "grammar_target_digest": grammar["target_digest"],
                    "atlas_target_digest": atlas["target_semantic_digest"],
                    "coordinate_delta_digest": coord_meta["digest"],
                    "historical_work_replays": 0,
                    "automatic_promotions": 0})
    if closure["failures"]:
        raise PublicationError("closure failures " + str([k for k, ok in checks.items() if not ok]))
    outputs = {
        ROOT / "theory253-work-manifest.json": json_bytes(work),
        ROOT / "theory253-coordinate-delta.json": json_bytes(coord_meta),
        ROOT / "theory253-coordinate-delta.jsonl": coord_raw,
        ROOT / "theory253-closure-panel.json": json_bytes(closure),
        ROOT / "atlas-deltas/theory253/grammar.jsonl": grammar_raw,
        ROOT / "atlas-deltas/theory253/grammar-manifest.json": json_bytes(grammar),
        ROOT / "atlas-deltas/theory253/atlas/manifest.json": json_bytes(atlas),
        ROOT / "halo-deltas/theory253/manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v31.json": json_bytes(benchmark),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark),
    }
    for path, packet in packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ROOT / f"atlas-deltas/theory253/atlas/{name}.jsonl"] = raw
    if write:
        mutable = {"benchmark-clients/manifest.json"}
        for path in outputs:
            relative = str(path.relative_to(ROOT))
            tracked = subprocess.run(["git", "ls-files", "--error-unmatch", relative],
                                     cwd=ROOT, capture_output=True, check=False).returncode == 0
            if not tracked:
                mutable.add(relative)
        install(outputs, mutable=mutable)
        if digest_value(reconstruct_grammar("atlas-deltas/theory253/grammar-manifest.json")) != grammar["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory253/atlas/manifest.json")) != atlas["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return closure


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    row = build(args.write)
    print(json.dumps({"checks": row["check_count"], "failures": row["failures"],
                      "atlas_target": row["atlas_target_digest"]}, indent=2))
