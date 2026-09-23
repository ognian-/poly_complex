#!/usr/bin/env python3
"""Append-only Theory250 mechanism and first-IVHS publication.

Technique contracts are indexed as guarded research actions. Only two
contract-local finite checkers and the separate exact fixed-Fermat IVHS screen
are semantically executable; none promotes a benchmark obligation.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
import subprocess

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory237_publication import PublicationError, install, json_bytes
from theory241_common import ROOT, digest, file_digest, load, seal, valid_digest


PARENT_ATLAS = "atlas-deltas/theory249/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory249/grammar-manifest.json"
PARENT_BENCHMARK = "benchmark-clients/manifest-v27.json"
PARENT_COORDINATES = "theory249-coordinate-delta.json"
PARENT_HALO = "halo-deltas/theory249/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory250"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = [
    "the Fermat-octic q screen is first-order and necessary only, not Hodge persistence",
    "fixed-fibre algebraic cycles do not supply a native relative cycle on the nonsplit family",
    "rational orbit packets, complex character counts, and integral saturation are distinct",
    "same-family period jets and native-cycle comparison remain open",
    "contract source anchors provide reviewed mechanisms, not transported target theorems",
    "hard coefficient, branch, object, grading, orientation and native-filler mismatches reject",
    "finite checkers act only on supplied matrices or finite spectral atoms",
    "search, feedback, literature and learned ranking never promote; automatic_promotions=0",
]


def sealed(value):
    row = copy.deepcopy(value)
    row.pop("digest", None)
    return seal(row)


def work_manifest():
    rows = [{"work": n, "path": f"work-{n}.md", "sha256": file_digest(f"work-{n}.md")}
            for n in range(38331, 38341)]
    return sealed({"schema": "Theory250-work-manifest-v1", "parent_last_work": 38330,
                   "work_range": [38331, 38340], "record_count": len(rows),
                   "records": rows, "automatic_promotions": 0})


def benchmark_bundle(synthesis, hodge, library, preprobe, feedback, bridge):
    parent = load(PARENT_BENCHMARK)
    if not valid_digest(parent):
        raise PublicationError("invalid parent benchmark manifest")
    packets, entries = {}, []
    for item in parent["clients"]:
        old = load(item["path"])
        if not valid_digest(old) or old["digest"] != item["digest"]:
            raise PublicationError(f"invalid parent benchmark packet: {item['client_id']}")
        packet = copy.deepcopy(old)
        packet.pop("digest", None)
        is_hodge = item["client_id"] == "classical-hodge"
        packet.update({
            "schema": "BenchmarkClientSpec-v28", "spec_version": 28,
            "previous_packet_digest": old["digest"],
            "campaign_state": {
                "campaign": "Theory250",
                "authority": ("exact fixed-Fermat first-IVHS necessary screen; no native relative cycle or unrestricted discharge"
                              if is_hodge else "blind and conditioned no-change sentinel"),
                "bounded_advances": ([
                    "15 of 45 explicit fixed-Fermat residual orbit packets are q-first-IVHS killed; 30 have one surviving character product",
                    "full fixed-Fermat Hodge-character census has 625 wholly q-killed size-four orbits; 2500 primitive dimensions plus h^2 give 2501 first-order kernel dimensions",
                    "a first-order screen is not Hodge persistence, a relative algebraic cycle, integral saturation, or a general-octic cycle span",
                ] if is_hodge else ["Theory250 no-change sentinel; no native receiver trigger"]),
                "conditioned_statuses": (["open-with-scoped-first-IVHS-screen"] * len(old["hard_obligations"])
                                         if is_hodge else ["unchanged-open"] * len(old["hard_obligations"])),
                "remaining_native_inputs": [ob["statement"] for ob in old["hard_obligations"]],
                "hard_discharges": [],
                "next_exact_input": (
                    "construct a labelled native relative algebraic family for a killed orbit or compute its second same-family period jet"
                    if is_hodge else old["campaign_state"]["next_exact_input"]),
            },
        })
        packet["version_pins"] = {**packet.get("version_pins", {}),
                                  "Theory250_synthesis_digest": synthesis["digest"],
                                  "Theory250_hodge_digest": hodge["digest"],
                                  "Theory250_library_digest": library["digest"],
                                  "Theory250_preprobe_digest": preprobe["digest"],
                                  "Theory250_feedback_digest": feedback["digest"],
                                  "Theory250_service_bridge_digest": bridge["digest"],
                                  "parent_v27_manifest_digest": parent["digest"],
                                  "automatic_promotions": 0}
        packet = sealed(packet)
        path = f"benchmark-clients/{item['client_id']}-v28.json"
        packets[path] = packet
        entries.append({"client_id": item["client_id"], "path": path,
                        "digest": packet["digest"], "spec_version": 28})
    manifest = sealed({"schema": "BenchmarkClientManifest-v28", "registry_version": 28,
                       "previous_manifest_path": PARENT_BENCHMARK,
                       "previous_manifest_digest": parent["digest"], "clients": entries,
                       "policy": parent["policy"], "hard_discharge_count": 0,
                       "scoped_completed_instance_count": parent.get("scoped_completed_instance_count", 0),
                       "automatic_promotions": 0})
    return packets, manifest


def _role_sort(role):
    if "sorts" in role:
        return "|".join(role["sorts"])
    return "Role[" + role["category"] + "]"


def grammar_bundle(library):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = []
    for contract in library["contracts"]:
        capability = contract["capability"]
        checked = capability == "checked-instance"
        if checked != bool(contract.get("checker")):
            raise PublicationError(f"checker capability mismatch: {contract['id']}")
        feedback_only = contract["id"] == "hodge.first-jet-to-relative-test.v1"
        rows.append({
            "name": "Theory250Technique[" + contract["id"] + "]",
            "contract_id": contract["id"], "family": contract["family"],
            "capability": capability, "arity": len(contract["roles"]),
            "input_sorts": [_role_sort(role) for role in contract["roles"].values()],
            "role_bindings": contract["roles"], "relations": contract["relations"],
            "output_sort": ("BoundedFiniteCheckResult" if checked else
                            "StructuralAnalogyQuestion" if capability == "structural-analogy"
                            else "GuardedResearchQuestion"),
            "guards": GUARDS + contract["required_guards"],
            "lane": "theory250-reviewed-technique-contract",
            "status": "bounded-finite-checker" if checked else "source-reviewed-proposal-only",
            "semantic_executable": checked,
            "executor": "apoly/mechanism_discovery.py:run_checked_instance" if checked else None,
            "checker_id": contract.get("checker"),
            "executor_scope": ("supplied finite atoms or presented 2x2 integer matrix only; no theorem transport"
                               if checked else "no semantic executor; proposal or question only"),
            "move": contract["move"], "preserves": contract["preserves"],
            "forgets": contract["forgets"], "expansion": contract["expansion"],
            "source": contract["source"], "positive_instance": contract["positive_instance"],
            "hostile_instance": contract["hostile_instance"],
            "cheapest_test": contract["cheapest_test"],
            "residual": contract["move"].get("comparison_debt", "target hypotheses and native realization require receiver-local adjudication"),
            "evidence": "theory250-techniques.json", "work": 38336 if feedback_only else 38333,
        })
    rows.append({
        "name": "Theory250FixedFermatFirstIVHSOrbitScreen", "arity": 2,
        "input_sorts": ["FixedFermatHodgeCharacterOrbit", "JacobianRingDegreeEightMonomial"],
        "output_sort": "FirstIVHSNecessaryScreen", "guards": GUARDS,
        "lane": "theory250-Hodge-first-jet", "status": "receiver-local-finite-exact",
        "semantic_executable": True, "executor": "apoly/theory250_hodge_orbit_kernel.py",
        "executor_scope": "exact fixed-Fermat q multiplication and rational orbit census only",
        "residual": "higher same-family periods and native relative algebraic cycle remain open",
        "evidence": "theory250-hodge-orbit-kernel.json", "work": 38335,
    })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent)+index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent)+i, "payload": row}) + "\n"
                  for i, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta",
                "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": "atlas-deltas/theory250/grammar.jsonl",
                "delta_sha256": hashlib.sha256(raw).hexdigest(),
                "delta_length": len(rows), "target_length": len(parent)+len(rows),
                "target_digest": digest_value(parent+rows)}
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, values, axes, authority, evidence, coefficient):
    typed = {"carrier": carrier, "coefficient": coefficient,
             "coordinate_type": kind, "values": values, "axes": axes}
    return {"schema": "Theory250-coordinate-object-v1", "id": identifier,
            "coordinate_type": kind, "carrier": carrier, "coefficient": coefficient,
            "values": values, "axes": axes, "shape": [len(values)],
            "normalization": "literal exact counts", "observer": kind,
            "authority": authority, "guards": GUARDS, "symmetry": [],
            "provenance": {"extractor": "Theory250TypedCoordinate/v1", "path": evidence,
                           "source_sha256": file_digest(evidence)},
            "raw_value_hash": digest(values), "shape_hash": digest([len(values)]),
            "typed_value_hash": digest(typed),
            "semantic_hash": digest({"typed": typed, "guards": GUARDS, "authority": authority})}


def coordinate_bundle(hodge, library, preprobe):
    broad = hodge["full_hodge_character_q_screen"]
    strict = sum(len(result["strict"]["portfolio"]) for result in preprobe["results"])
    abductive = sum(len(result["abductive"]["portfolio"]) for result in preprobe["results"])
    rows = [
        coordinate("coord-t250-residual-q-screen", "FixedFermatResidualOrbitIVHSScreen",
                   "45 explicit fixed-Fermat algebraic residual Q-orbit packets in q direction",
                   [hodge["rational_orbit_count"], hodge["first_order_kernel_count"],
                    hodge["first_order_obstructed_count"]],
                   ["explicit-rational-orbits", "wholly-first-IVHS-killed", "one-survivor-obstructed"],
                   "receiver-local-finite-exact-necessary-screen", "theory250-hodge-orbit-kernel.json",
                   "Q orbit packets; integer counts"),
        coordinate("coord-t250-full-q-screen", "FixedFermatFullHodgeCharacterIVHSScreen",
                   "all fixed-Fermat Hodge-character Q-orbits in the same q direction",
                   [broad["source_hodge_addresses"], broad["rational_orbit_count"],
                    broad["fully_killed_orbit_count"],
                    broad["fully_killed_primitive_character_count"],
                    broad["first_order_rational_hodge_kernel_with_hyperplane_square"]],
                   ["complex-Hodge-character-addresses", "rational-Galois-orbits",
                    "wholly-killed-size-four-orbits", "primitive-rational-kernel-dimension",
                    "kernel-dimension-with-hyperplane-square"],
                   "receiver-local-finite-exact-necessary-screen", "theory250-hodge-orbit-kernel.json",
                   "Q Hodge-character orbit/dimension counts; integer values"),
        coordinate("coord-t250-technique-library", "ReviewedTechniqueContractProfile",
                   "reviewed Theory250 technique-contract library before and after feedback",
                   [preprobe["results"][0]["strict"]["visibility"]["reviewed_contracts"],
                    len(library["contracts"]), library["audit"]["families"],
                    library["audit"]["capabilities"]["checked-instance"],
                    library["audit"]["capabilities"]["structural-analogy"]],
                   ["preprobe-contracts", "feedback-contracts", "mechanism-families",
                    "bounded-finite-checkers", "structural-analogies"],
                   "source-reviewed-proposal-registry", "theory250-techniques.json", "integer counts"),
        coordinate("coord-t250-preprobe", "FrozenQuestionProposalProfile",
                   "five frozen Theory250 questions under capped strict and abductive proposal arms",
                   [len(preprobe["results"]), strict, abductive],
                   ["frozen-questions", "strict-retained-proposals", "abductive-retained-proposals"],
                   "proposal-only-no-quality-inference", "theory250-preprobe.json", "integer counts"),
    ]
    raw = "".join(atlas_canonical(row)+"\n" for row in rows).encode("ascii")
    parent_count = load(PARENT_COORDINATES)["target_count"]
    meta = sealed({"schema": "Theory250-coordinate-delta-v1", "parent_count": parent_count,
                   "parent_delta": "theory249-coordinate-delta.jsonl",
                   "new_count": len(rows), "target_count": parent_count+len(rows),
                   "jsonl": "theory250-coordinate-delta.jsonl",
                   "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows})
    return rows, raw, meta


def fibre(authority, receiver):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "filtration": "retained", "effectivity": "retained", "observer_family": "retained",
            "receiver": receiver, "source_version": "retained", "residual_family": "retained",
            "authority": authority, "registry_version": "Theory250-v1"}


def _slug(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def _edge(identifier, source, target, kind, strength, evidence, *, lossy=False, frontier=True):
    return {"id": identifier, "source": source, "target": target, "kind": kind,
            "strength": strength, "lossy": lossy, "open_frontier": frontier,
            "reflects": False if kind in ("source-mechanism-anchor-not-theorem-transfer",
                                           "proposal-contract-of-campaign") else True,
            "guards": GUARDS, "evidence": evidence}


def atlas_bundle(coords, coord_meta, synthesis, library):
    parent = fast_materialize(PARENT_ATLAS)
    new = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (new[name] for name in COLLECTIONS)
    parent_ids = {row["id"] for row in parent["nodes"]}
    nodes.append({"id": "t250-theory", "name": "Theory250 mechanism discovery and fixed-Fermat first-IVHS screen",
                  "rank": 165, "lineage": "theory250", "status": "mixed-guarded",
                  "carrier": "theory250-synthesis.json", "fiber": fibre("mixed-authority", "theory")})
    edges.append(_edge("t250-e-parent", "t249-theory", "t250-theory",
                       "append-only-scoped-successor", "guarded", "theory250-synthesis.json"))
    clients = [
        ("library", "reviewed mechanism contracts and capability boundaries", "source-reviewed-proposal", "theory250-techniques.json"),
        ("preprobe", "frozen-question pre-probe and visible proposal portfolios", "proposal-only", "theory250-preprobe.json"),
        ("feedback", "typed probe feedback and higher-response question", "manual-adjudicated-proposal", "theory250-feedback.json"),
        ("service", "common-state retrieval Sketch spectral and abductive reports", "proposal-interoperability", "theory250-service-bridge.json"),
        ("hodge", "fixed-Fermat q first-IVHS necessary screen", "receiver-local-finite-exact", "theory250-hodge-orbit-kernel.json"),
        ("search", "first-origin and hostile-control adjudication", "manual-scoped", "theory250-search-adjudication.md"),
        ("corpus", "post-blind mechanism-level source audit", "source-scoped", "theory250-corpus.md"),
        ("policy", "verifier-constrained no-update policy evaluation", "evaluated-no-promotion", "theory250-policy.md"),
        ("halo", "blind and conditioned four-client benchmark halo", "manual-advisory", "theory250-conditioned-halo.md"),
    ]
    for slug, name, authority, carrier in clients:
        ident = "t250-client-"+slug
        nodes.append({"id": ident, "name": name, "rank": 10, "lineage": "theory250-client",
                      "status": authority, "carrier": carrier, "fiber": fibre(authority, slug)})
        edges.append(_edge("t250-e-client-"+slug, ident, "t250-theory",
                           "scoped-client-of-campaign", authority, carrier))
    for row in coords:
        slug = row["id"].removeprefix("coord-t250-")
        ident = "t250-coord-"+slug
        nodes.append({"id": ident, "name": row["coordinate_type"], "rank": 11,
                      "lineage": "theory250-coordinate", "status": row["authority"],
                      "carrier": row["provenance"]["path"], "features": [row["semantic_hash"]],
                      "fiber": fibre(row["authority"], "coord-"+slug)})
        edges.append(_edge("t250-e-coord-"+slug, ident, "t250-theory",
                           "typed-coordinate-of-campaign", row["authority"],
                           row["provenance"]["path"], frontier=False))
    contract_ids = {}
    for contract in library["contracts"]:
        slug = _slug(contract["id"])
        ident = "t250-tech-"+slug
        contract_ids[contract["id"]] = ident
        capability = contract["capability"]
        authority = "bounded-finite-checker" if capability == "checked-instance" else "source-reviewed-proposal"
        nodes.append({"id": ident, "name": contract["id"], "rank": 12,
                      "lineage": "theory250-technique-contract", "status": authority,
                      "carrier": "theory250-techniques.json", "contract_id": contract["id"],
                      "features": [contract["family"], capability,
                                   contract["move"]["kind"],
                                   contract["source"]["lineage"]] +
                                  sorted({spec.get("category", "")
                                          for spec in contract["roles"].values()
                                          if spec.get("category")}),
                      "family": contract["family"], "capability": capability,
                      "move": contract["move"]["kind"], "required_guards": contract["required_guards"],
                      "source": contract["source"], "preserves": contract["preserves"],
                      "forgets": contract["forgets"], "checker_id": contract.get("checker"),
                      "fiber": fibre(authority, "technique-"+slug)})
        edges.append(_edge("t250-e-tech-"+slug, ident, "t250-client-library",
                           "proposal-contract-of-campaign", authority, "theory250-techniques.json",
                           lossy=bool(contract["forgets"])))
        for source in contract["atlas_ids"]:
            if source not in parent_ids:
                raise PublicationError(f"contract source atlas ID missing: {contract['id']} -> {source}")
            edges.append(_edge("t250-e-source-"+slug+"-"+_slug(source), source, ident,
                               "source-mechanism-anchor-not-theorem-transfer", "source-scoped",
                               contract["source"]["path"], lossy=bool(contract["forgets"])))
    for source in ("t247-client-explicit", "t249-client-hodge"):
        if source not in parent_ids:
            raise PublicationError(f"Hodge parent atlas ID missing: {source}")
        edges.append(_edge("t250-e-hodge-bridge-"+_slug(source), source, "t250-client-hodge",
                           "fixed-fibre-input-and-first-jet-follow-up", "guarded",
                           "theory250-hodge-kernel.md"))
    edges.append(_edge("t250-e-kernel-question", contract_ids["obstruction.kernel-reformulation.v1"],
                       "t250-client-hodge", "preprobe-question-to-manual-exact-probe",
                       "first-origin-adjudicated", "theory250-search-adjudication.md"))
    edges.append(_edge("t250-e-higher-response", "t250-client-hodge",
                       contract_ids["hodge.first-jet-to-relative-test.v1"],
                       "post-probe-higher-response-contract", "proposal-only",
                       "theory250-feedback.json"))
    cells.extend([
        {"id": "t250-cell-hodge", "name": "first-order q kernel, rational Galois guard and native-cycle debt",
         "rank": 30, "status": "finite-exact-necessary-screen-only",
         "incidence": ["t250-client-hodge", "t250-coord-residual-q-screen",
                       "t250-coord-full-q-screen", contract_ids["obstruction.kernel-reformulation.v1"],
                       contract_ids["hodge.first-jet-to-relative-test.v1"]],
         "fiber": fibre("finite-exact-necessary-only", "Hodge-first-jet")},
        {"id": "t250-cell-mechanism", "name": "reviewed contracts, frozen pre-probe and typed feedback",
         "rank": 30, "status": "proposal-and-manual-adjudication",
         "incidence": ["t250-client-library", "t250-client-preprobe", "t250-client-feedback",
                       "t250-client-search", "t250-coord-technique-library", "t250-coord-preprobe"],
         "fiber": fibre("proposal-only", "mechanism")},
        {"id": "t250-cell-unified", "name": "Theory250 first-origin synthesis with unchanged hard gates",
         "rank": 46, "status": "mixed-guarded",
         "incidence": ["t250-cell-hodge", "t250-cell-mechanism", "t250-client-corpus",
                       "t250-client-policy", "t250-client-halo"],
         "fiber": fibre("mixed-guarded", "unified")},
    ])
    for slug, name, authority, evidence in [
        ("Q-RESIDUAL", "45 explicit residual packets: 15 killed, 30 first-order obstructed", "finite-exact-necessary", "theory250-hodge-kernel.md"),
        ("Q-FULL", "5881 characters, 1506 rational orbits, 625 killed size-four packets and 2501 including h^2", "finite-exact-necessary", "theory250-hodge-orbit-kernel.json"),
        ("FIRST-ORIGIN", "kernel reformulation proposed before exact Hodge enumeration", "manual-chronology", "theory250-search-adjudication.md"),
        ("FINITE-CHECKERS", "2x2 Smith and finite spectral first-moment checks only", "bounded-finite-execution", "apoly/mechanism_discovery.py"),
        ("SOURCE", "post-blind source mechanisms retain hypotheses and failed adapter guards", "source-scoped", "theory250-corpus.md"),
        ("POLICY", "no fitted update or learned holdout; candidate volume is not success", "evaluated-no-update", "theory250-policy.md"),
        ("SERVICE", "five frozen investigations retain fourteen unlike authority-labelled service reports", "proposal-interoperability", "theory250-service-bridge.json"),
    ]:
        routes.append({"id": "T250-ROUTE-"+slug, "role": "retained-proof-or-research-route",
                       "status": authority, "evidence": evidence, "route": [name],
                       "authority": authority, "residual": GUARDS})
    for index, item in enumerate(synthesis["successor_frontier"], 1):
        residuals.append({"id": f"T250-RESIDUAL-{index:02d}", "carrier": "t250-theory",
                          "observer": "named native successor debt", "kernel": item,
                          "zero_means": "receiver-local discharge of the exact named input",
                          "status": "open", "guards": GUARDS,
                          "fiber": fibre("standing-open", "successor")})
    overlay = copy.deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    overlay.update({"format_version": 2,
                    "identifier": "Coh_poly/Theory250-mechanism-first-IVHS/v1",
                    "parent": PARENT_ATLAS, "work": 38340,
                    "grammar": "atlas-deltas/theory250/grammar-manifest.json",
                    "halo": "halo-deltas/theory250/manifest.json",
                    "benchmark_registry": "benchmark-clients/manifest-v28.json",
                    "coordinate_registry": {"parent_count": coord_meta["parent_count"],
                                            "delta": coord_meta["jsonl"],
                                            "count": coord_meta["target_count"]},
                    "global_counts": {name: len(parent[name])+len(new[name]) for name in COLLECTIONS},
                    "new_counts": {name: len(new[name]) for name in COLLECTIONS},
                    "global_frontiers": list(parent.get("global_frontiers", []))+
                                        [row["id"] for row in residuals],
                    "aggregate_theorem": synthesis["headline_discoveries"][0],
                    "authority": "fixed-Fermat exact first-IVHS necessary screen and guarded mechanism proposals; 15 hard gates open"})
    target = dict(overlay)
    target.update({name: parent[name]+new[name] for name in COLLECTIONS})
    raws, collections, deltas = {}, {}, {}
    for name in COLLECTIONS:
        start, rows = len(parent[name]), new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start+i,
                                       "payload": row})+"\n" for i, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start+len(rows),
                             "target_collection_digest": digest_value(parent[name]+rows)}
        deltas[name] = {"path": f"atlas-deltas/theory250/atlas/{name}.jsonl",
                        "file_sha256": hashlib.sha256(raw).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": file_digest(PARENT_ATLAS),
                "parent_semantic_digest": digest_value(parent),
                "collections": collections, "deltas": deltas,
                "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    node_ids = {row["id"] for row in target["nodes"]}
    cell_ids = {row["id"] for row in target["higher_cells"]}
    if any(row["source"] not in node_ids or row["target"] not in node_ids for row in edges):
        raise PublicationError("bad edge endpoint")
    if any(any(x not in node_ids | cell_ids for x in row["incidence"]) for row in cells):
        raise PublicationError("bad higher-cell incidence")
    for name in COLLECTIONS:
        ids = [row["id"] for row in new[name]]
        if len(ids) != len(set(ids)) or set(ids) & {row["id"] for row in parent[name]}:
            raise PublicationError(f"atlas ID collision: {name}")
    return new, target, raws, manifest


def halo_manifest():
    paths = ["theory250-blind-halo.md", "theory250-frozen-questions.json",
             "theory250-preprobe.json", "theory250-hodge-kernel.md",
             "theory250-search-adjudication.md", "theory250-feedback.json",
             "theory250-corpus.md", "theory250-conditioned-halo.md",
             "theory250-policy.md", "theory250-service-bridge.json"]
    packets = [{"path": path, "sha256": file_digest(path)} for path in paths]
    return sealed({"schema": "Theory250-halo-delta-manifest-v1",
                   "campaign": "Theory250", "parent_manifest": PARENT_HALO,
                   "parent_manifest_sha256": file_digest(PARENT_HALO),
                   "blind_input_manifest": PARENT_BENCHMARK,
                   "published_registry_manifest": "benchmark-clients/manifest-v28.json",
                   "blind_isolation": "fresh blind sentinel frozen before technique-library and corpus exposure",
                   "packet_count": len(packets), "packets": packets,
                   "automatic_promotions": 0})


def build(write=False, refresh_uncommitted=False):
    synthesis = load("theory250-synthesis.json")
    if not valid_digest(synthesis) or synthesis["failures"]:
        raise PublicationError("invalid Theory250 synthesis")
    if synthesis["parent_digest"] != load("theory249-synthesis.json")["digest"]:
        raise PublicationError("synthesis parent mismatch")
    hodge = load("theory250-hodge-orbit-kernel.json")
    library = load("theory250-techniques.json")
    preprobe = load("theory250-preprobe.json")
    feedback = load("theory250-feedback.json")
    bridge = load("theory250-service-bridge.json")
    works = work_manifest()
    packets, benchmark = benchmark_bundle(synthesis, hodge, library, preprobe, feedback, bridge)
    grammar_rows, grammar_raw, grammar = grammar_bundle(library)
    coords, coord_raw, coord_meta = coordinate_bundle(hodge, library, preprobe)
    _, target, atlas_raw, atlas = atlas_bundle(coords, coord_meta, synthesis, library)
    halo = halo_manifest()
    broad = hodge["full_hodge_character_q_screen"]
    checks = {
        "ten_work_records": works["record_count"] == 10,
        "all_15_hard_obligations_open": len(packets) == 4 and sum(
            len(p["hard_obligations"]) for p in packets.values()) == 15 and all(
                ob["status"] == "open" for p in packets.values() for ob in p["hard_obligations"]),
        "hodge_exact_first_jet": valid_digest(hodge) and hodge["failures"] == 0 and
            hodge["rational_orbit_count"] == 45 and hodge["first_order_kernel_count"] == 15 and
            hodge["first_order_obstructed_count"] == 30 and hodge["check_count"] == 15,
        "hodge_full_character_census": broad["source_hodge_addresses"] == 5881 and
            broad["rational_orbit_count"] == 1506 and broad["fully_killed_orbit_count"] == 625 and
            broad["fully_killed_primitive_character_count"] == 2500 and
            broad["first_order_rational_hodge_kernel_with_hyperplane_square"] == 2501,
        "reviewed_contract_capabilities": valid_digest(library) and len(library["contracts"]) == 28 and
            library["audit"]["capabilities"] == {"checked-instance": 2,
                                                   "research-recipe": 25,
                                                   "structural-analogy": 1},
        "frozen_preprobe_and_typed_feedback": valid_digest(preprobe) and valid_digest(feedback) and
            feedback["preprobe_digest"] == preprobe["digest"] and
            feedback["preprobe_library_digest"] == preprobe["library_digest"] and
            feedback["feedback_library_digest"] == library["digest"] and
            feedback["feedback_library_has_new_higher_response_contract"] and
            hodge["preprobe_digest"] == preprobe["digest"],
        "common_state_service_bridge": valid_digest(bridge) and bridge["preprobe_digest"] == preprobe["digest"]
            and len(bridge["states"]) == 5 and len(bridge["reports"]) == 14 and
            all(bridge["checks"].values()) and bridge["automatic_promotions"] == 0,
        "grammar_28_contracts_plus_finite_screen": len(grammar_rows) == 29 and
            sum(row["semantic_executable"] for row in grammar_rows) == 3 and
            digest_value(reconstruct_grammar(PARENT_GRAMMAR)+grammar_rows) == grammar["target_digest"],
        "atlas_target_exact": digest_value(target) == atlas["target_semantic_digest"],
        "four_coordinates_parent_450": len(coords) == 4 and coord_meta["parent_count"] == 450,
        "zero_hard_discharge": synthesis["benchmark_results"]["hard_discharges"] == 0 and
            synthesis["benchmark_results"]["hard_open"] == 15,
        "zero_automatic_promotions": all(x["automatic_promotions"] == 0 for x in
            (synthesis, hodge, library, preprobe, feedback, bridge, works, benchmark, halo)),
    }
    closure = sealed({"schema": "Theory250-publication-closure-v1", "checks": checks,
                      "check_count": len(checks), "passed": sum(checks.values()),
                      "failures": sum(not x for x in checks.values()),
                      "synthesis_digest": synthesis["digest"],
                      "work_manifest_digest": works["digest"],
                      "halo_manifest_digest": halo["digest"],
                      "benchmark_manifest_digest": benchmark["digest"],
                      "grammar_target_digest": grammar["target_digest"],
                      "atlas_target_digest": atlas["target_semantic_digest"],
                      "coordinate_delta_digest": coord_meta["digest"],
                      "historical_work_replays": 0, "automatic_promotions": 0})
    if closure["failures"]:
        raise PublicationError(f"closure failures: {[k for k, v in checks.items() if not v]}")
    outputs = {
        ROOT / "theory250-work-manifest.json": json_bytes(works),
        ROOT / "theory250-coordinate-delta.json": json_bytes(coord_meta),
        ROOT / "theory250-coordinate-delta.jsonl": coord_raw,
        ROOT / "theory250-closure-panel.json": json_bytes(closure),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas),
        ROOT / "halo-deltas/theory250/manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v28.json": json_bytes(benchmark),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark),
    }
    for path, packet in packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        mutable = {"benchmark-clients/manifest.json"}
        for path, raw in outputs.items():
            relative = str(path.relative_to(ROOT))
            if path.exists() and relative != "benchmark-clients/manifest.json" and path.read_bytes() != raw:
                if not refresh_uncommitted:
                    raise PublicationError(f"append-only output differs: {relative}")
                tracked = subprocess.run(["git", "ls-files", "--error-unmatch", relative],
                                         cwd=ROOT, capture_output=True, check=False).returncode == 0
                if tracked or not (relative.startswith("atlas-deltas/theory250/") or
                                   relative.startswith("halo-deltas/theory250/") or
                                   relative.startswith("benchmark-clients/") and relative.endswith("-v28.json") or
                                   relative.startswith("theory250-")):
                    raise PublicationError(f"refusing refresh of tracked or out-of-scope output: {relative}")
                mutable.add(relative)
        install(outputs, mutable=mutable)
        if digest_value(reconstruct_grammar("atlas-deltas/theory250/grammar-manifest.json")) != grammar["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory250/atlas/manifest.json")) != atlas["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return closure


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--refresh-uncommitted", action="store_true")
    args = parser.parse_args()
    result = build(args.write, args.refresh_uncommitted)
    print(json.dumps({"failures": result["failures"], "checks": result["check_count"],
                      "atlas_target": result["atlas_target_digest"]}, indent=2))
