#!/usr/bin/env python3
"""Append-only Theory249 atlas/grammar/coordinate/benchmark publication."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory237_publication import PublicationError, install, json_bytes
from theory241_common import ROOT, digest, file_digest, load, seal, valid_digest


PARENT_ATLAS = "atlas-deltas/theory248/atlas/manifest.json"
PARENT_GRAMMAR = "atlas-deltas/theory248/grammar-manifest.json"
PARENT_BENCHMARK = "benchmark-clients/manifest-v26.json"
PARENT_COORDINATES = "theory248-coordinate-delta.json"
PARENT_HALO = "halo-deltas/theory248/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory249"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
GUARDS = [
    "selected flat Hodge class is labelled; the obstruction applies only to the stated nonsplit bidisc",
    "curve-factor semistability and elliptic limit are not fourfold exceptional Chow or filtered-period comparison",
    "rank-two Gram Smith factors are not full Hodge-lattice saturation",
    "relative DB two-cell is not a full mixed-complex map",
    "FilteredSPC requires effective quotient, solved horizontal system and uniform positive difference gain",
    "ETP reduction order is not a certified additive filtration; retain all ordered routes and higher cells",
    "coefficient, branch, deck, orientation, Tate, 2-primary and native-realization guards retained",
    "search and policy propose only; automatic_promotions=0",
]


def sealed(value):
    row = copy.deepcopy(value)
    row.pop("digest", None)
    return seal(row)


def work_manifest():
    rows = [{"work": n, "path": f"work-{n}.md", "sha256": file_digest(f"work-{n}.md")}
            for n in range(38319, 38331)]
    return sealed({"schema": "Theory249-work-manifest-v1", "parent_last_work": 38318,
                   "work_range": [38319, 38330], "record_count": len(rows),
                   "records": rows, "automatic_promotions": 0})


def benchmark_bundle(synthesis):
    parent = load(PARENT_BENCHMARK)
    packets, entries = {}, []
    for item in parent["clients"]:
        old = load(item["path"])
        packet = copy.deepcopy(old)
        packet.pop("digest", None)
        hodge = item["client_id"] == "classical-hodge"
        packet.update({"schema": "BenchmarkClientSpec-v27", "spec_version": 27,
                       "previous_packet_digest": old["digest"],
                       "campaign_state": {
                           "campaign": "Theory249",
                           "authority": ("restricted receiver-local Hodge separator and curve-factor boundary; all unrestricted gates open"
                                         if hodge else "blind and conditioned no-change sentinel"),
                           "bounded_advances": ([
                               "selected Theory248 labelled class has reduced split-axis Hodge locus in one explicit mixed two-parameter slice",
                               "t=plus-or-minus-2 curve factors have semistable tails and factor-level elliptic graph limit; fourfold exceptional Chow open",
                               "rank-two nonline-surface Gram has Smith factors 8,24; full lattice saturation open",
                               "full relative DB mixed chain comparison and general nonsplit cycle span remain open",
                           ] if hodge else ["Theory249 no-change sentinel; no native receiver trigger"]),
                           "conditioned_statuses": (["open-with-scoped-separator"] * len(old["hard_obligations"])
                                                    if hodge else ["unchanged-open"] * len(old["hard_obligations"])),
                           "remaining_native_inputs": [ob["statement"] for ob in old["hard_obligations"]],
                           "hard_discharges": [],
                           "next_exact_input": (
                               "new nonsplit flat Hodge class plus native cycle and normalized same-family period; separate fourfold boundary and integral Smith inputs"
                               if hodge else old["campaign_state"]["next_exact_input"]),
                       }})
        packet["version_pins"] = {**packet.get("version_pins", {}),
                                  "Theory249_synthesis_digest": synthesis["digest"],
                                  "Theory249_hodge_sha256": file_digest("theory249-hodge-agent.json"),
                                  "Theory249_filtered_clients_sha256": file_digest("theory249-filtered-clients.json"),
                                  "parent_v26_manifest_digest": parent["digest"],
                                  "automatic_promotions": 0}
        packet = sealed(packet)
        path = f"benchmark-clients/{item['client_id']}-v27.json"
        packets[path] = packet
        entries.append({"client_id": item["client_id"], "path": path,
                        "digest": packet["digest"], "spec_version": 27})
    manifest = sealed({"schema": "BenchmarkClientManifest-v27", "registry_version": 27,
                       "previous_manifest_path": PARENT_BENCHMARK,
                       "previous_manifest_digest": parent["digest"], "clients": entries,
                       "policy": parent["policy"], "hard_discharge_count": 0,
                       "scoped_completed_instance_count": 3,
                       "automatic_promotions": 0})
    return packets, manifest


def grammar_bundle():
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    specs = [
        ("SelectedNonsplitPeriodSeparator", ["SelectedFlatOcticClass", "MixedDeformationMonomial", "DegreeTenResidueTest"],
         "ReducedSplitAxisHodgeLocus", "receiver-local-proof-plus-formal-finite", "theory249-hodge-agent.md", "apoly/theory249_hodge_probe.py", 38321),
        ("SemistableCurveFactorBoundary", ["SplitPencilBoundary", "EighthRootBaseChange"],
         "CurveTailAndEllipticFactorLimit", "receiver-local-proof", "theory249-hodge-agent.md", "apoly/theory249_hodge_probe.py", 38322),
        ("NonlineTwoClassGram", ["FermatOcticSurface", "ExplicitNonlineCurve"],
         "PresentedRankTwoIntegralGram", "receiver-local-exact", "theory249-surface-gram.md", "apoly/theory249_surface_gram.py", 38323),
        ("CompileFiniteTargetFilteredSPC", ["EffectiveFilteredQuotient", "SolvedHorizontalSystem", "PositiveDifferenceGain", "InvariantDomain", "TargetGrade"],
         "ResidualCertifiedFiniteTarget", "proved-finite-kernel", "theory249-filtered-spc.md", "apoly/theory249_filtered_clients.py", 38325),
        ("RetainResonantSPCObstruction", ["UnsolvedHorizontalBlock", "ObstructionProjection"],
         "SPCResidualNotFiller", "guarded-residual", "theory249-filtered-spc.md", None, 38326),
        ("ETPAdditiveGrade", ["MatrixSchubertProofFibre", "EffectiveProofQuotient", "UniformReturnGain"],
         "CertifiedETPFilteredCompiler", "open-missing-input", "theory249-search.md", None, 38327),
        ("FullRelativeDBMixedTransfer", ["ChosenDBTwoCellCompanion", "RelativeDBChainModel", "AllLengthKoszulTransfer"],
         "FullMixedComparison", "open-missing-input", "theory249-db-boundary.md", None, 38324),
    ]
    rows = []
    for i, (name, inputs, output, status, evidence, executor, work) in enumerate(specs, 1):
        rows.append({"id": f"P{len(parent)+i}", "name": "Theory249"+name,
                     "arity": len(inputs), "input_sorts": inputs, "output_sort": output,
                     "guards": GUARDS, "lane": "theory249-Hodge-and-FilteredSPC",
                     "status": status, "semantic_executable": executor is not None,
                     "executor": executor,
                     "executor_scope": ("finite exact support only, not execution of the geometric theorem"
                                        if executor else "no executable checker"),
                     "residual": "scoped construction or named missing native input",
                     "evidence": evidence, "work": work})
    raw = "".join(atlas_canonical({"ordinal": len(parent)+i, "payload": row})+"\n"
                  for i, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta",
                "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": "atlas-deltas/theory249/grammar.jsonl",
                "delta_sha256": hashlib.sha256(raw).hexdigest(),
                "delta_length": len(rows), "target_length": len(parent)+len(rows),
                "target_digest": digest_value(parent+rows)}
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, values, axes, authority, evidence):
    typed = {"carrier": carrier, "coefficient": "declared per axis",
             "coordinate_type": kind, "values": values, "axes": axes}
    return {"schema": "Theory249-coordinate-object-v1", "id": identifier,
            "coordinate_type": kind, "carrier": carrier, "coefficient": "declared per axis",
            "values": values, "axes": axes, "shape": [len(values)],
            "normalization": "literal exact", "observer": kind, "authority": authority,
            "guards": GUARDS, "symmetry": [],
            "provenance": {"extractor": "Theory249TypedCoordinate/v1", "path": evidence,
                           "source_sha256": file_digest(evidence)},
            "raw_value_hash": digest(values), "shape_hash": digest([len(values)]),
            "typed_value_hash": digest(typed),
            "semantic_hash": digest({"typed": typed, "guards": GUARDS, "authority": authority})}


def coordinate_bundle():
    hodge = load("theory249-hodge-agent.json")
    gram = load("theory249-surface-gram.json")
    client = load("theory249-filtered-clients.json")
    search = load("theory249-search.json")
    policy = load("theory249-policy.json")
    rows = [
        coordinate("coord-t249-mixed-period", "LabelledMixedPeriodSupport",
                   "selected rational class in explicit smooth octic bidisc",
                   [1, 3, 1], ["nonzero-mixed-character-products", "zero-products", "reduced-split-axis"],
                   "receiver-local-proof-plus-formal-finite", "theory249-hodge-agent.json"),
        coordinate("coord-t249-curve-boundary", "SemistableCurveGraphProfile",
                   "t=plus-or-minus-2 curve factor after eighth-root base",
                   [2, 4, 8, 3, 21], ["quartic-components", "genus-three-tails", "nodes", "graph-rank", "genus"],
                   "receiver-local-proof-plus-exact", "theory249-hodge-agent.json"),
        coordinate("coord-t249-surface-gram", "PresentedIntegralGramProfile",
                   "span of hyperplane and selected nonline curve on Fermat octic surface",
                   [8, 8, -16, -192, 8, 24], ["h-square", "h-C", "C-square", "determinant", "smith-1", "smith-2"],
                   "receiver-local-exact", "theory249-surface-gram.json"),
        coordinate("coord-t249-filtered-clients", "FiniteFilteredClientProfile",
                   "two Q-power-series finite-target examples",
                   [client["check_count"], 2, 0], ["exact-checks", "unlike-positive-clients", "false-fillers"],
                   "finite-exact-plus-Lean-kernel", "theory249-filtered-clients.json"),
        coordinate("coord-t249-etp-routes", "LosslessETPRouteProfile",
                   "frozen Matrix-Schubert ETP critical-coherence proof fibres",
                   [search["matrix"]["path_count"], len(search["matrix"]["higher_cells"]),
                    search["matrix"]["parallel_path_pairs"], search["comparison"]["edge_expansions_saved"], 0],
                   ["ordered-routes", "higher-peak-cells", "parallel-pairs", "prefix-visits-saved", "false-merges"],
                   "proposal-computation", "theory249-search.json"),
        coordinate("coord-t249-policy", "NoUpdatePolicyProfile",
                   "Theory249 canonical trajectory export grouped by mathematical family",
                   [policy["canonical_records"], policy["independent_positive_families"], 0],
                   ["canonical-records", "independent-positive-families", "learned-updates"],
                   "proposal-evaluation", "theory249-policy.json"),
    ]
    assert hodge["check_count"] == 15 and gram["check_count"] == 10
    raw = "".join(atlas_canonical(row)+"\n" for row in rows).encode("ascii")
    parent_count = load(PARENT_COORDINATES)["target_count"]
    meta = sealed({"schema": "Theory249-coordinate-delta-v1",
                   "parent_count": parent_count,
                   "parent_delta": "theory248-coordinate-delta.jsonl",
                   "new_count": len(rows), "target_count": parent_count+len(rows),
                   "jsonl": "theory249-coordinate-delta.jsonl",
                   "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows})
    return rows, raw, meta


def fibre(authority, receiver):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "filtration": "retained", "effectivity": "retained", "observer_family": "retained",
            "receiver": receiver, "source_version": "retained", "residual_family": "retained",
            "authority": authority, "registry_version": "Theory249-v1"}


def atlas_bundle(coords, coord_meta, synthesis):
    parent = fast_materialize(PARENT_ATLAS)
    new = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (new[name] for name in COLLECTIONS)
    nodes.append({"id": "t249-theory", "name": "Theory249 labelled Hodge separator and FilteredSPC",
                  "rank": 164, "lineage": "theory249", "status": "mixed-guarded",
                  "carrier": "theory249-synthesis.json", "fiber": fibre("mixed-authority", "theory")})
    edges.append({"id": "t249-e-parent", "source": "t248-theory", "target": "t249-theory",
                  "kind": "append-only-scoped-successor", "strength": "guarded",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": GUARDS, "evidence": "theory249-synthesis.json"})
    clients = [
        ("hodge", "labelled mixed-period obstruction", "receiver-local-proof", "theory249-hodge-agent.md"),
        ("boundary", "semistable curve factors versus unresolved fourfold", "mixed-positive-open", "theory249-hodge-agent.md"),
        ("gram", "rank-two integral surface Gram block", "finite-exact", "theory249-surface-gram.md"),
        ("db", "labelled nonsplit DB obstruction and full-map hole", "mixed-negative-open", "theory249-db-boundary.md"),
        ("filtered", "finite-target FilteredSPC theorem", "proved-finite-kernel", "theory249-filtered-spc.md"),
        ("corpus", "pinned read-only source and orthogonal surprise", "source-scoped", "theory249-corpus-surprise-agent.md"),
        ("search", "lossless ETP proof route diagnostic", "proposal-computation", "theory249-search.json"),
        ("policy", "no-update trajectory policy evaluation", "evaluated-no-promotion", "theory249-policy.json"),
        ("halo", "blind and conditioned four-client halo", "manual-advisory", "theory249-conditioned-halo.md"),
        ("review", "main-integrator skeptical review", "manual-review", "theory249-independent-review.md"),
    ]
    for slug, name, authority, carrier in clients:
        ident = "t249-client-"+slug
        nodes.append({"id": ident, "name": name, "rank": 10,
                      "lineage": "theory249-client", "status": authority,
                      "carrier": carrier, "fiber": fibre(authority, slug)})
        edges.append({"id": "t249-e-client-"+slug, "source": ident,
                      "target": "t249-theory", "kind": "scoped-client-of-campaign",
                      "strength": authority, "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": GUARDS, "evidence": carrier})
    bridges = [("t248-client-relative", "t249-client-hodge"),
               ("t248-client-semistable", "t249-client-boundary"),
               ("t248-client-nonline", "t249-client-gram"),
               ("t248-client-db", "t249-client-db"),
               ("t248-client-search", "t249-client-search")]
    parent_ids = {row["id"] for row in parent["nodes"]}
    for source, target in bridges:
        if source in parent_ids:
            edges.append({"id": "t249-e-bridge-"+source+"-"+target,
                          "source": source, "target": target,
                          "kind": "typed-inheritance-not-identification",
                          "strength": "guarded", "lossy": False,
                          "open_frontier": True, "reflects": True,
                          "guards": GUARDS, "evidence": "theory249-independent-review.md"})
    for row in coords:
        slug = row["id"].removeprefix("coord-t249-")
        ident = "t249-coord-"+slug
        nodes.append({"id": ident, "name": row["coordinate_type"], "rank": 11,
                      "lineage": "theory249-coordinate", "status": row["authority"],
                      "carrier": row["provenance"]["path"],
                      "features": [row["semantic_hash"]],
                      "fiber": fibre(row["authority"], "coord-"+slug)})
        edges.append({"id": "t249-e-coord-"+slug, "source": ident,
                      "target": "t249-theory", "kind": "typed-coordinate-of-campaign",
                      "strength": row["authority"], "lossy": False,
                      "open_frontier": False, "reflects": True,
                      "guards": GUARDS, "evidence": row["provenance"]["path"]})
    cells.extend([
        {"id": "t249-cell-hodge", "name": "native selected-class period separator and relift obstruction",
         "rank": 29, "status": "restricted-receiver-local-proof",
         "incidence": ["t248-client-relative", "t249-client-hodge", "t249-client-review", "t249-coord-mixed-period"],
         "fiber": fibre("restricted-proof", "Hodge-period")},
        {"id": "t249-cell-boundary", "name": "curve tail and elliptic factor limit versus fourfold hole",
         "rank": 29, "status": "mixed-positive-open",
         "incidence": ["t249-client-boundary", "t249-client-db", "t249-coord-curve-boundary"],
         "fiber": fibre("mixed-positive-open", "boundary")},
        {"id": "t249-cell-filtered", "name": "finite filtered solver and lossless proof-route diagnostic",
         "rank": 29, "status": "proved-kernel-with-open-ETP-adapter",
         "incidence": ["t249-client-filtered", "t249-client-search", "t249-client-policy", "t249-coord-filtered-clients", "t249-coord-etp-routes"],
         "fiber": fibre("mixed-guarded", "filtered-search")},
        {"id": "t249-cell-unified", "name": "Theory249 guarded Hodge and FilteredSPC synthesis",
         "rank": 45, "status": "mixed-guarded",
         "incidence": ["t249-cell-hodge", "t249-cell-boundary", "t249-cell-filtered", "t249-client-gram"],
         "fiber": fibre("mixed-guarded", "unified")},
    ])
    for slug, name, authority, evidence in [
        ("HODGE", "selected flat class has reduced split-axis Hodge locus in one nonsplit bidisc", "restricted-receiver-local", "theory249-hodge-agent.md"),
        ("CURVE", "eighth-root semistable curve tails and elliptic factor-level graph limit", "receiver-local", "theory249-hodge-agent.md"),
        ("GRAM", "presented rank-two integral Gram Smith block", "finite-exact", "theory249-surface-gram.md"),
        ("FILTERED", "finite-target FilteredSPC theorem and two unlike clients", "proved-finite-kernel", "theory249-filtered-spc.md"),
        ("ETP", "all ordered ETP routes preserved; no additive grade certified", "bounded-negative", "theory249-search.md"),
        ("SEARCH", "lossless prefix sharing and policy no-update", "proposal-computation", "theory249-search.json"),
    ]:
        routes.append({"id": "T249-ROUTE-"+slug,
                       "role": "retained-proof-or-search-route", "status": authority,
                       "evidence": evidence, "route": [name],
                       "authority": authority, "residual": GUARDS})
    for i, item in enumerate(synthesis["successor_frontier"], 1):
        residuals.append({"id": f"T249-RESIDUAL-{i:02d}",
                          "carrier": "t249-theory", "observer": "named native successor debt",
                          "kernel": item, "zero_means": "receiver-local discharge of exact named input",
                          "status": "open", "guards": GUARDS,
                          "fiber": fibre("standing-open", "successor")})
    overlay = copy.deepcopy(load(PARENT_ATLAS)["top_level_overlay"])
    overlay.update({"format_version": 2,
                    "identifier": "Coh_poly/Theory249-Hodge-FilteredSPC/v1",
                    "parent": PARENT_ATLAS, "work": 38330,
                    "grammar": "atlas-deltas/theory249/grammar-manifest.json",
                    "halo": "halo-deltas/theory249/manifest.json",
                    "benchmark_registry": "benchmark-clients/manifest-v27.json",
                    "coordinate_registry": {"parent_count": coord_meta["parent_count"],
                                            "delta": coord_meta["jsonl"],
                                            "count": coord_meta["target_count"]},
                    "global_counts": {name: len(parent[name])+len(new[name]) for name in COLLECTIONS},
                    "new_counts": {name: len(new[name]) for name in COLLECTIONS},
                    "global_frontiers": list(parent.get("global_frontiers", []))+
                                        [row["id"] for row in residuals],
                    "aggregate_theorem": synthesis["headline_discoveries"][0],
                    "authority": "restricted Hodge separator and finite FilteredSPC; all unrestricted hard gates open"})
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
        deltas[name] = {"path": f"atlas-deltas/theory249/atlas/{name}.jsonl",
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
    paths = ["theory249-blind-halo.md", "theory249-corpus-surprise-agent.md",
             "theory249-hodge-agent.md", "theory249-filtered-spc-agent.md",
             "theory249-conditioned-halo.md", "theory249-independent-review.md",
             "theory249-search.md", "theory249-policy.md",
             "theory249-lean-correction.md"]
    packets = [{"path": path, "sha256": file_digest(path)} for path in paths]
    return sealed({"schema": "Theory249-halo-delta-manifest-v1",
                   "campaign": "Theory249", "parent_manifest": PARENT_HALO,
                   "parent_manifest_sha256": file_digest(PARENT_HALO),
                   "blind_input_manifest": PARENT_BENCHMARK,
                   "published_registry_manifest": "benchmark-clients/manifest-v27.json",
                   "blind_isolation": "fresh blind sentinel committed before Theory249 conditioned frontier exposure",
                   "packet_count": len(packets), "packets": packets,
                   "automatic_promotions": 0})


def build(write=False):
    synthesis = load("theory249-synthesis.json")
    if not valid_digest(synthesis) or synthesis["failures"]:
        raise PublicationError("synthesis invalid")
    if synthesis["parent_digest"] != load("theory248-synthesis.json")["digest"]:
        raise PublicationError("synthesis parent mismatch")
    works = work_manifest()
    packets, benchmark = benchmark_bundle(synthesis)
    grammar_rows, grammar_raw, grammar = grammar_bundle()
    coords, coord_raw, coord_meta = coordinate_bundle()
    _, target, atlas_raw, atlas = atlas_bundle(coords, coord_meta, synthesis)
    halo = halo_manifest()
    hodge, gram, clients = (load(path) for path in (
        "theory249-hodge-agent.json", "theory249-surface-gram.json",
        "theory249-filtered-clients.json"))
    search, policy = load("theory249-search.json"), load("theory249-policy.json")
    checks = {
        "twelve_work_records": works["record_count"] == 12,
        "all_hard_obligations_open": len(packets) == 4 and sum(
            len(p["hard_obligations"]) for p in packets.values()) == 15 and all(
                ob["status"] == "open" for p in packets.values() for ob in p["hard_obligations"]),
        "hodge_exact": valid_digest(hodge) and hodge["failures"] == 0 and hodge["check_count"] == 15,
        "gram_exact": valid_digest(gram) and gram["failures"] == 0 and gram["check_count"] == 10,
        "two_filtered_clients_exact": valid_digest(clients) and clients["failures"] == 0,
        "search_routes_retained": valid_digest(search) and search["matrix"]["path_count"] == 256 and search["automatic_promotions"] == 0,
        "policy_no_update": valid_digest(policy) and not policy["model_update"] and policy["automatic_promotions"] == 0,
        "grammar_reconstructs": digest_value(reconstruct_grammar(PARENT_GRAMMAR)+grammar_rows) == grammar["target_digest"],
        "atlas_target_exact": digest_value(target) == atlas["target_semantic_digest"],
        "six_coordinates": len(coords) == 6 and coord_meta["parent_count"] == 444,
        "zero_hard_discharge": synthesis["benchmark_results"]["hard_discharges"] == 0,
        "zero_automatic_promotions": synthesis["automatic_promotions"] == 0,
    }
    closure = sealed({"schema": "Theory249-publication-closure-v1",
                      "checks": checks, "check_count": len(checks),
                      "passed": sum(checks.values()), "failures": sum(not x for x in checks.values()),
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
        ROOT / "theory249-work-manifest.json": json_bytes(works),
        ROOT / "theory249-coordinate-delta.json": json_bytes(coord_meta),
        ROOT / "theory249-coordinate-delta.jsonl": coord_raw,
        ROOT / "theory249-closure-panel.json": json_bytes(closure),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas),
        ROOT / "halo-deltas/theory249/manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v27.json": json_bytes(benchmark),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark),
    }
    for path, packet in packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs, mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory249/grammar-manifest.json")) != grammar["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory249/atlas/manifest.json")) != atlas["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return closure


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    result = build(args.write)
    print(json.dumps({"failures": result["failures"], "checks": result["check_count"],
                      "atlas_target": result["atlas_target_digest"]}, indent=2))
