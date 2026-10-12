#!/usr/bin/env python3
"""Independent read-only Theory384 publication/continuity integrity audit.

Migrated engineering checks independently inspected against the actual Theory384 capture. New sizes derive from the root publication contract. Fixed predecessor counts
are conservation sentinels, not mathematical output quotas. Historical ledger
pins designate exact byte prefixes, including after the Theory384 append.
Writes only its own bounded receipt; does not execute mathematical services,
replay historical mathematics, promote claims or replace official closure.
"""
from __future__ import annotations

import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
D = "campaign-code/theory384/"
LEDGER = "discovery-frontier/commitments-v1.jsonl"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")


def resolve_role(path):
    # Only conventional role references resolve via the immutable adopted maps.
    # Explicit evidence is independently checked at its literal original path.
    import re
    stems = {'selected-records-input':'selected_records','root-residual-decisions':'residual_decisions','residual-handoff':'residual_handoff','reviewed-mathematics-freeze':'reviewed_mathematics','local-debt-lifecycle':'local_debt_lifecycle','record-assembly-input':'record_assembly','successor-test-portfolio':'successor_portfolio'}
    m = re.fullmatch(r'campaign-code/theory(383|384)/root/([a-z-]+)-v[0-9]+\.json',path)
    if m and m[2] in stems:
        f = ROOT / f'campaign-code/theory{m[1]}/root/input-versions-v1.json'
        if f.exists(): return json.loads(f.read_bytes())['inputs'][stems[m[2]]]['path']
        if m[1]=='383': raise ValueError('Actual predecessor role map missing')
        initial={'record_assembly':2}
        return f'campaign-code/theory384/root/{m[2]}-v{initial.get(stems[m[2]],1)}.json'
    return path

def read(path):
    path = resolve_role(path)
    raw = (ROOT / path).read_bytes()
    return json.loads(gzip.decompress(raw) if path.endswith(".gz") else raw)


def pin(path, prefix_bytes=None):
    path = resolve_role(path)
    f = (ROOT / path).resolve()
    if not (f.is_relative_to(ROOT) or f.is_relative_to(ROOT.parent / "poly-assist")):
        raise ValueError("Evidence outside repository/read-only corpus: " + path)
    h, size = sha256(), 0
    with f.open("rb") as stream:
        while prefix_bytes is None or size < prefix_bytes:
            block = stream.read(1 << 20 if prefix_bytes is None else min(1 << 20, prefix_bytes-size))
            if not block:
                break
            h.update(block)
            size += len(block)
    if prefix_bytes is not None and size != prefix_bytes:
        raise ValueError("File shorter than pinned historical prefix: " + path)
    return dict(path=path, bytes=size, sha256=h.hexdigest())


def literal_pin(path, prefix_bytes=None):
    f = ROOT/path
    raw = f.read_bytes()
    if prefix_bytes is not None:
        if len(raw) < prefix_bytes: raise ValueError("Historical prefix missing")
        raw = raw[:prefix_bytes]
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())

def digest(value, ascii=False):
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=ascii,
                             separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def ref_id(value):
    return value if isinstance(value, str) else value.get("id", value.get("service_id"))


class Audit:
    def __init__(self):
        self.checks, self.errors, self.seen = {}, [], set()

    def check(self, name, value):
        self.checks[name] = bool(value)

    def section(self, name, function):
        try:
            function()
        except (OSError, ValueError, KeyError, TypeError, AssertionError, IndexError) as error:
            self.errors.append(dict(section=name, error=str(error), type=type(error).__name__))

    def pins(self, value, location):
        if isinstance(value, dict):
            if {"path", "bytes", "sha256"} <= value.keys():
                expected = {k: value[k] for k in ("path", "bytes", "sha256")}
                key = (expected["path"], expected["bytes"], expected["sha256"])
                if key not in self.seen:
                    try:
                        # A historical ledger pin is intentionally not a pin
                        # to the entire future append-only ledger.
                        limit = expected["bytes"] if expected["path"] == LEDGER else None
                        if literal_pin(expected["path"], limit) != expected:
                            self.errors.append(dict(location=location, error="pin mismatch", pin=expected))
                    except (OSError, ValueError) as error:
                        self.errors.append(dict(location=location, error=str(error), pin=expected))
                    self.seen.add(key)
            for key, item in value.items():
                self.pins(item, location + "/" + key)
        elif isinstance(value, list):
            for index, item in enumerate(value):
                self.pins(item, location + "/" + str(index))


def publication_checks(a):
    c = read(D + "root/publication-contract-v1.json")
    p = read("theory384-scoped-math-publication-v1.json")
    oldp = read("theory383-scoped-math-publication-v1.json")
    cfg = read("theory384-search-current-v1.json")
    oldcfg = read("theory383-search-current-v1.json")
    records = read("atlas-deltas/theory384/reviewed-records-v1.json")["records"]
    count, ids = c["record_count"], {r["id"] for r in records}
    a.check("root_contract_authority", c["root_adjudicated"] is True and c["automatic_promotions"] == 0)
    a.check("current_config_exact_alias", (ROOT / "search-current.json").read_bytes() == (ROOT / "theory384-search-current-v1.json").read_bytes())
    a.check("current_manual_exact_alias", (ROOT / "search-manual.md").read_bytes() == (ROOT / "theory384-search-manual-v1.md").read_bytes())
    a.check("exact_selected_records", records == read(D + "root/selected-records-input-v2.json")["records"])
    a.check("unique_scoped_records_match_root_contract", len(records) == len(ids) == count == p["scoped_mathematical_records"] and p["pending_new_questions"] == 0)
    a.check("record_authority_boundaries", all(
        r["record_kind"] == "scoped-result" and r["root_adjudicated"] is True
        and r["authority_class"] != "root-review-pending" and not r["root_adjudication_required"]
        and r["semantic_executable"] is False and r["native_ports"] == 0
        and r["full_parent_closed"] is False and r["automatic_promotions"] == 0
        and r["receiver_scope_binding"] is False and r["original_completion_tests_pending"] is True
        for r in records))
    adm = read(D + "root/scoped-math-publication-admission-v1.json")
    a.check("record_admission_exact_digests", len(adm["decisions"]) == count and
            {r["id"]: r["record_sha256"] for r in adm["decisions"]} == {r["id"]: digest(r) for r in records})
    a.check("admission_is_root_guarded", adm["adjudicated_by"] == "root" and adm["status"] == "ADMITTED-SCOPED-WITH-GUARDS" and adm["automatic_promotions"] == 0)
    a.pins(read("theory384-baseline.json"), "baseline")
    a.check("native_runtime_427_439_unchanged", cfg["runtime_revision"] == oldcfg["runtime_revision"] and
            cfg["runtime_revision"]["native_rules"] == 427 and cfg["runtime_revision"]["native_interfaces"] == 439 and
            p["new_native_rules"] == p["new_native_interfaces"] == c["new_native_rules"] == c["new_native_interfaces"] == 0)
    a.check("old_native_data_and_degree_two_retained", all(cfg[k] == oldcfg[k] for k in
            ("backend", "entrypoint", "data", "data_dependency", "integral_degree_two_service")))
    a.check("documentation_direct_parent_is_383v1", cfg["previous_documentation_configuration"] == pin("theory383-search-current-v1.json") and
            cfg["current_documentation_ancestry"]["configuration"] == pin("theory383-search-current-v1.json"))
    a.check("old_documentation_metadata_preserved", cfg["historical_theory383_documentation"] ==
            {k: oldcfg[k] for k in ("documentation_revision", "documentation_change", "previous_documentation_configuration", "immutable_configuration", "immutable_manual", "manual")})
    a.check("new_documentation_metadata_current", cfg["documentation_revision"] == "theory384-v1" and cfg["documentation_change"] != oldcfg["documentation_change"])
    a.check("policy_bound_native_guard_retained", cfg["policy_bound_native_search"]["isolated_explicit_view"] and cfg["policy_bound_native_search"]["live_root_native_policy_rejection_preserved"])
    a.check("cumulative_counts_append_contract_count", p["cumulative_reviewed_records"] == oldp["cumulative_reviewed_records"] + count and
            p["cumulative_scoped"] == oldp["cumulative_scoped"] + count and p["cumulative_pending"] == oldp["cumulative_pending"] == 245)
    lib = read("atlas-deltas/theory384/reviewed-frontier-manifest-v1.json")
    oldlib = read("atlas-deltas/theory383/reviewed-frontier-manifest-v1.json")
    a.check("reviewed_library_exact_old_prefix", lib["libraries"][:-1] == oldlib["libraries"] and len(lib["libraries"]) == len(oldlib["libraries"]) + 1)
    a.check("reviewed_library_direct_ancestry", lib["previous_manifest"] == pin("atlas-deltas/theory383/reviewed-frontier-manifest-v1.json"))
    a.check("reviewed_library_new_entry", lib["libraries"][-1] == dict(campaign="Theory384", admission=pin(D + "root/scoped-math-publication-admission-v1.json"), records=pin("atlas-deltas/theory384/reviewed-records-v1.json")))
    a.check("immutable_manual_placeholders_resolved", all(x not in (ROOT / "theory384-search-manual-v1.md").read_text() for x in ("{total}", "{scoped}", "{pending}", "{new_records}", "{new_services}", "{services}")))
    for path in ["theory384-scoped-math-publication-v1.json", "atlas-deltas/theory384/reviewed-records-v1.json",
                 D + "root/reviewed-mathematics-freeze-v2.json", D + "root/scoped-math-publication-admission-v1.json",
                 "theory384-work-evidence-manifest-v1.json", "theory384-source-context-manifest-v1.json",
                 "halo-deltas/theory384/manifest.json", D + "trajectory/manifest-v1.json", D + "trajectory/model-card-v1.json"]:
        a.pins(read(path), path)
    for key in ("current_written_atlas", "current_written_grammar", "current_written_coordinates", "checked_source_services", "policy_bound_native_search", "local_debt_lifecycle", "current_documentation_ancestry"):
        a.pins(cfg[key], "current_configuration/" + key)


def delta_checks(a):
    p = read("theory384-scoped-math-publication-v1.json")
    c = read(D + "root/publication-contract-v1.json")
    records = read("atlas-deltas/theory384/reviewed-records-v1.json")["records"]
    count, ids = c["record_count"], {r["id"] for r in records}
    m = read("atlas-deltas/theory384/atlas/manifest.json")
    old = read("atlas-deltas/theory383/atlas/manifest.json")
    a.check("atlas_direct_parent_pin", m["parent_manifest"] == "atlas-deltas/theory383/atlas/manifest.json" and m["parent_manifest_sha256"] == pin(m["parent_manifest"])["sha256"] and m["parent_semantic_digest"] == old["target_semantic_digest"])
    deltas = {}
    for col in COLLECTIONS:
        ref = m["deltas"][col]
        raw = (ROOT / ref["path"]).read_bytes()
        rows = [json.loads(line) for line in raw.splitlines()]
        meta, n = m["collections"][col], old["collections"][col]["target_length"]
        a.check("atlas_" + col + "_append_integrity", sha256(raw).hexdigest() == ref["file_sha256"] and
                len(rows) == ref["record_count"] == meta["delta_length"] == p["new_counts"][col] and
                meta["parent_length"] == n and meta["target_length"] == n + len(rows) == p["global_counts"][col] and
                all(row["collection"] == col and row["ordinal"] == n + i for i, row in enumerate(rows)))
        deltas[col] = [r["payload"] for r in rows]
        a.check("atlas_" + col + "_new_ids_unique", len({r["id"] for r in deltas[col]}) == len(rows))
    a.check("atlas_new_nodes_exact_selected", {r["id"] for r in deltas["nodes"]} == ids and all(
        {k: node[k] for k in record} == record and node["executor"] is None and node["lineage"] == "theory384"
        for node, record in zip(deltas["nodes"], records)))
    a.check("atlas_new_routes_and_residuals_match_contract", len(deltas["proof_routes"]) == len(deltas["residual_signatures"]) == count and not deltas["higher_cells"])
    a.check("atlas_new_edges_nonexecuting", all(r["semantic_executable"] is False and r["full_parent_closed"] is False and r["automatic_promotions"] == 0 for r in deltas["edges"]))
    a.check("atlas_residuals_remain_pending", all(r["status"] == "pending" and r["semantic_executable"] is False and r["automatic_promotions"] == 0 for r in deltas["residual_signatures"]))
    gm = read("atlas-deltas/theory384/grammar-manifest.json")
    og = read("atlas-deltas/theory383/grammar-manifest.json")
    raw = (ROOT / gm["delta_path"]).read_bytes()
    rows = [json.loads(line) for line in raw.splitlines()]
    a.check("grammar_direct_parent_and_append", gm["parent_manifest"] == "atlas-deltas/theory383/grammar-manifest.json" and gm["parent_manifest_sha256"] == pin(gm["parent_manifest"])["sha256"] and gm["parent_target_digest"] == og["target_digest"] and gm["parent_length"] == og["target_length"] and gm["delta_length"] == len(rows) == count and gm["target_length"] == gm["parent_length"] + count and sha256(raw).hexdigest() == gm["delta_sha256"] and all(r["ordinal"] == gm["parent_length"] + i for i, r in enumerate(rows)))
    a.check("grammar_only_selected_written_contracts", {r["payload"]["receiver_record_id"] for r in rows} == ids and all(r["payload"]["semantic_executable"] is False and r["payload"]["native_binding"] is None and r["payload"]["automatic_promotions"] == 0 for r in rows))
    byid = {r["id"]: r for r in records}
    a.check("grammar_callable_links_preserve_record_authority", all(row["payload"].get("callable_services", []) == byid[row["payload"]["receiver_record_id"]].get("callable_services", []) and row["payload"]["authority_class"] == byid[row["payload"]["receiver_record_id"]]["authority_class"] for row in rows))
    a.check("route_callable_links_preserve_record_authority", all(row.get("callable_services", []) == byid[row["id"].removeprefix("t384-route-")].get("callable_services", []) and row["authority_class"] == byid[row["id"].removeprefix("t384-route-")]["authority_class"] for row in deltas["proof_routes"]))
    coords = read("theory384-coordinate-delta.json")
    oldcoords = read("theory383-coordinate-delta.json")
    rows = [json.loads(line) for line in (ROOT / coords["jsonl"]).read_bytes().splitlines()]
    expected = read(D + "root/coordinate-specs-v1.json")["coordinates"]
    a.check("coordinates_direct_parent_and_append", coords["parent_manifest"] == pin("theory383-coordinate-delta.json") and coords["parent_count"] == oldcoords["target_count"] and coords["new_count"] == len(rows) == len(expected) == c["coordinate_count"] and coords["target_count"] == coords["parent_count"] + len(rows) and coords["jsonl_sha256"] == pin(coords["jsonl"])["sha256"] and coords["records"] == rows and coords["digest"] == digest(rows, ascii=True))
    a.check("coordinates_selected_unique_and_exact", len({r["id"] for r in rows}) == len(rows) and all(r["carrier"] == e[1] and r["name"] == e[0] and r["values"] == e[2] and r["carrier"] in ids for r, e in zip(rows, expected)))


def service_and_manifest_checks(a):
    c = read(D + "root/publication-contract-v1.json")
    services = read("atlas-deltas/theory384/checked-source-services-v1.json")["services"]
    old = read("atlas-deltas/theory383/checked-source-services-v1.json")["services"]
    a.check("services_exact_old_fiftyfive_prefix", len(old) == 55 and services[:len(old)] == old)
    new = {r["id"] for r in services[len(old):]}
    a.check("new_service_count_matches_root_contract", len(new) == c["new_checked_services"] and len(services) == len({r["id"] for r in services}) == len(old)+c["new_checked_services"])
    records = read("atlas-deltas/theory384/reviewed-records-v1.json")["records"]
    linked = {ref_id(s) for r in records for s in r.get("callable_services", [])}
    a.check("selected_callable_links_cover_new_services", new <= linked <= {r["id"] for r in services})
    adm = read(D + "root/checked-service-admission-v1.json")
    a.check("service_admission_exact_digests", len(adm["decisions"]) == len(services) and {r["id"]: r["record_sha256"] for r in adm["decisions"]} == {r["id"]: digest(r) for r in services})
    a.check("services_are_guarded_checked_instances", adm["adjudicated_by"] == "root" and adm["status"] == "ADMITTED-CHECKED-INSTANCES" and adm["automatic_promotions"] == 0 and all(r["native_source_port"] is False and r["automatic_promotions"] == 0 for r in services))
    a.pins(adm, "service_admission")
    for r in services:
        a.pins(r, "service/" + r["id"])
    p, cfg = read("theory384-scoped-math-publication-v1.json"), read("theory384-search-current-v1.json")
    a.check("reported_service_counts", p["new_checked_services"] == c["new_checked_services"] and p["total_checked_services"] == cfg["checked_source_services"]["services"] == len(services))
    assembly = read(D + "root/record-assembly-input-v3.json")
    wm = read("theory384-work-evidence-manifest-v1.json")
    groups = assembly["work_groups"]
    a.check("work_manifest_parent_and_dynamic_count", wm["parent"] == pin("theory383-work-evidence-manifest-v1.json") and len(wm["works"]) == len(groups) == c["work_count"])
    a.check("work_groups_partition_records", sorted(r for g in groups for r in g["record_ids"]) == sorted(r["id"] for r in records) and sorted(g["number"] for g in groups) == list(range(c.get("first_work_number",41995), c.get("first_work_number",41995)+c["work_count"])))
    a.check("published_work_paths_match_groups", {r["path"] for r in wm["works"]} == {f'work-{g["number"]}.md' for g in groups})
    for g in groups:
        w = read(f'evidence/Theory384-work-{g["number"]}-v1.json')
        a.check(f'work_{g["number"]}_evidence_exact_group', w["records"] == g["record_ids"] and w["all_broad_original_parents_pending"] is True and w["automatic_promotions"] == 0)
        a.pins(w, f'work/{g["number"]}')
    halo = read("halo-deltas/theory384/manifest.json")
    a.check("all_four_halo_clients_and_fifteen_open_gates", set(halo["clients"]) == {"classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid"} and halo["hard_gates"] == 15 and halo["hard_gates_closed"] == 0 and halo["automatic_promotions"] == 0)
    review = read(D + "review-runtime/review-v1.json")
    a.check("runtime_review_zero_promotions", review["automatic_promotions"] == 0)
    evaluation = read(D + "review-runtime/trajectory/evaluation-v1.json")
    a.check("trajectory_pass_no_learning", evaluation["status"] == "PASS" and evaluation["automatic_promotions"] == 0 and evaluation["training_performed"] is False and evaluation["learned_model_used"] is False)
    model = read(D + "trajectory/model-card-v1.json")
    a.check("trajectory_model_retains_authority_limits", model["training"] is False and model["learned_inference"] is False and model["ranking_gain_claimed"] is False and model["readiness_gate"] is False and model["admissible_training_ESS"] == evaluation["training_effective_sample_size"] == 0)
    tm = read(D + "trajectory/manifest-v1.json")
    rows = read(tm["dataset"]["path"])["rows"]
    a.check("trajectory_rows_exact_reference_only_families", len(rows) == c["record_count"] and {r["record_id"] for r in rows} == {r["id"] for r in records} and all(r["evaluation_only"] and not r["independent_training_episode"] and not r["native_transition_inferred"] and r["mathematical_family"] == assembly["families"][r["record_id"]] for r in rows))


def continuity_checks(a):
    opening = read(D + "execution-scope-v1.json")
    successor_path = "planning/after-theory384/scope-v1.json"
    successor = read(successor_path)
    c = read(D + "root/publication-contract-v1.json")
    oldq = {q["commitment_id"]: q for q in opening["questions"]}
    newq = {q["commitment_id"]: q for q in successor["questions"]}
    a.check("opening_executed_successor_under_100MB", all((ROOT / path).stat().st_size < 100_000_000 for path in (D + "execution-scope-v1.json", D + "executed-scope-v1.json", successor_path)))
    a.check("all_63_original_parents_conserved", len(oldq) == len(newq) == 63 and set(oldq) == set(newq))
    a.check("all_original_question_fields_preserved", all(all(k in newq[cid] and newq[cid][k] == v for k, v in q.items()) for cid, q in oldq.items()))
    contexts = sum(len(q["current_facet_receiver_interpretations"]) for q in oldq.values())
    a.check("all_5307_original_context_occurrences_preserved", contexts == 5307 == sum(len(q["current_facet_receiver_interpretations"]) for q in newq.values()))
    oldview = read(opening["operative_binding_view"]["path"])
    view = read(successor["operative_binding_view"]["path"])
    oldoperative = {tuple(p) for p in oldview["operative_pairs"]}
    historical = {(cid, f["facet_id"]) for cid, q in oldq.items() for f in q["current_facet_receiver_interpretations"]}
    lifecycle = read(D + "root/local-debt-lifecycle-v2.json")
    previous = read("campaign-code/theory383/root/local-debt-lifecycle-v1.json")
    done = {(r["commitment_id"], r["facet_id"]) for r in lifecycle["completed_bindings"]}
    olddone = {(r["commitment_id"], r["facet_id"]) for r in previous["completed_bindings"]}
    a.check("completed_86_bindings_preserved_exactly", len(olddone) == len(done) == 86 and lifecycle["completed_bindings"] == previous["completed_bindings"] and lifecycle["new_exact_local_discharges"] == 0)
    a.check("partial_clauses_exact_old_prefix_and_contract_append", lifecycle["partial_completed_clauses"][:len(previous["partial_completed_clauses"])] == previous["partial_completed_clauses"] and len(lifecycle["partial_completed_clauses"])-len(previous["partial_completed_clauses"]) == lifecycle["new_completed_scoped_clauses"] == c["record_count"])
    a.check("old_2298_bindings_and_557_facets_conserved", len(oldoperative) == 2298 and len({f for _, f in oldoperative}) == 557 and historical - olddone == oldoperative and olddone == done)
    a.check("successor_operative_partition_exact", {tuple(p) for p in view["all_historical_pairs"]} == historical and {tuple(p) for p in view["completed_local_pairs"]} == done and {tuple(p) for p in view["operative_pairs"]} == historical - done == oldoperative)
    coverage = read(D + "root/complete-receiver-coverage-v1.json")
    rows = coverage["rows"]
    a.check("complete_binding_coverage_46_source_actions", coverage["root_adjudicated"] is True and coverage["bindings"] == len(rows) == 2298 and len({(r["commitment_id"], r["facet_id"]) for r in rows}) == 2298 and {(r["commitment_id"], r["facet_id"]) for r in rows} == oldoperative and coverage["source_actions"] == 46 and coverage["all_literal_source_actions_partial"] is True)
    a.check("every_binding_has_review_overlay_and_retained_residual", all(r["root_adjudicated"] is True and r["adjudicated_by"] == "root" and r["automatic_promotions"] == 0 and r["facet_closed"] is False and r["broader_parent_closed"] is False and r["literal_original_and_all_current_contexts_retained"] is True and r["review_qualifications"] and r["current_residual"] for r in rows))
    draft = read(D + "continuity-integration/normalized-binding-coverage-draft-v1.json.gz")
    draftby = {(r["commitment_id"], r["facet_id"]): r for r in draft["rows"]}
    preserved = ("all_context_indices", "context_index_document", "inventory_index", "inventory_ref", "lane", "primary_binding_pass", "primary_facet_pass", "shared_mathematical_family")
    a.check("binding_context_and_primary_evidence_conserved", all(all(r[k] == draftby[(r["commitment_id"], r["facet_id"])][k] for k in preserved) for r in rows))
    source = read(D + "continuity-integration/source-action-coverage-draft-v1.json")
    a.check("literal_source_actions_full_inventory", len(source["rows"]) == 46 and {r["inventory_ordinal"] for r in source["rows"]} == set(range(46)) and all(r["all_source_anchors_retained"] and not r["broader_parent_closed"] for r in source["rows"]))
    pointer_docs = {}
    def resolve(ref):
        path = ref.get("manifest", ref)["path"]
        if path not in pointer_docs:
            pointer_docs[path] = read(path)
        value = pointer_docs[path]
        pointer = ref.get("json_pointer", "")
        if pointer:
            if not pointer.startswith("/"):
                raise ValueError("Invalid JSON pointer " + pointer)
            for token in pointer.split("/")[1:]:
                token = token.replace("~1", "/").replace("~0", "~")
                value = value[int(token)] if isinstance(value, list) else value[token]
        return value
    a.check("every_binding_review_qualification_pointer_resolves", all(resolve(ref) is not None for row in rows for ref in row["review_qualifications"]))
    inventory = read(D + "continuity-prep/generated/all-literal-source-actions-v1.json")["source_actions"]
    action_exact = []
    for row in source["rows"]:
        probe = resolve(row["exact_action_and_probe"])
        i = row["inventory_ordinal"]
        literal = probe.get("literal_action", probe.get("literal_source_action"))
        if row["lane"] == "geometry":
            exact = literal == inventory[i]["literal_action"] and probe["full_action_ref"] == inventory[i]["full_action_ref"]
        elif row["lane"] == "analytic":
            exact = literal == inventory[i]
        else:
            exact = literal == dict(inventory[i], inventory_ordinal=i)
        action_exact.append(exact and probe.get("inventory_ordinal", probe.get("ordinal")) == i and
                            row["commitment_id"] == probe["commitment_id"] == inventory[i]["commitment_id"])
    a.check("all_46_literal_actions_exact_in_executed_probes", len(action_exact) == 46 and all(action_exact))
    a.check("source_action_review_refs_present", bool(coverage["source_action_reviews"]))
    a.pins(coverage, "coverage")
    a.pins(source, "source_action_primary_coverage")
    residual = read(D + "root/root-residual-decisions-v2.json")
    targets = residual["residual_targets"]
    targetpairs = {(b["commitment_id"], b["facet_id"]) for t in targets.values() for key in ("existing_bindings", "cross_line_guard_bindings") for b in t.get(key, [])}
    ids = {r["id"] for r in read("atlas-deltas/theory384/reviewed-records-v1.json")["records"]}
    a.check("all_new_records_have_guarded_existing_residuals", set(targets) == ids and targetpairs <= oldoperative and not targetpairs & done and all(not t.get("new_pending_records") and not t.get("full_parent_closed") for t in targets.values()))
    adjudication = read("theory384-commitment-adjudication-v1.json")
    ars = adjudication["rows"]
    a.check("all_63_parent_adjudications_remain_partial", len(ars) == 63 and {r["commitment_id"] for r in ars} == set(oldq) and all(r["status"] == "pending" and r["full_original_parent_closed"] is False and r["result"]["status"] == "partial" and r["result"]["original_completion_test_not_closed"] is True for r in ars))
    apin = pin("theory384-commitment-adjudication-v1.json")
    a.check("new_successor_feedback_is_pinned_not_duplicated", all(newq[r["commitment_id"]]["root_theory384_result"] == dict(**apin, json_pointer=f"/rows/{i}/result") and newq[r["commitment_id"]]["root_theory384_next_action"] == dict(**apin, json_pointer=f"/rows/{i}/next_action") and newq[r["commitment_id"]]["actual_theory384_receiver_passes"] == dict(**apin, json_pointer=f"/rows/{i}/evidence") for i, r in enumerate(ars)))
    prefix = opening["opening_prefix"]
    actualprefix = pin(LEDGER, prefix["bytes"])
    with (ROOT / LEDGER).open("rb") as stream:
        n = 0
        remaining = prefix["bytes"]
        while remaining:
            block = stream.read(min(1 << 20, remaining))
            if not block:
                raise ValueError("Ledger shorter than opening prefix")
            n += block.count(b"\n")
            remaining -= len(block)
        tail = [json.loads(line) for line in stream]
    a.check("ledger_exact_opening_1924_event_prefix", actualprefix["sha256"] == prefix["sha256"] and n == opening["opening_event_count"] == read("theory384-baseline.json")["ledger_events"] == 1924)
    a.check("ledger_root_events_only", len(tail) == len(oldq)+1 and tail[0]["event"] == "change" and all(r["event"] == "attempt" and r["outcome"] == "partial" and r["full_parent_closed"] is False and r["automatic_promotions"] == 0 for r in tail[1:]) and {r["commitment_id"] for r in tail[1:]} == set(oldq) and all(r["sequence"] == opening["opening_event_count"] + 1 + i for i, r in enumerate(tail)))
    proposal = read(D + "root/ledger-append-proposal-v1.json")
    a.check("ledger_tail_exact_root_proposal", tail == proposal["events"] and proposal["original_prefix"] == actualprefix)
    actual = pin(LEDGER)
    a.check("successor_pins_actual_closing_ledger", successor["opening_event_count"] == opening["opening_event_count"] + len(tail) and successor["opening_prefix"] == {k: actual[k] for k in ("bytes", "sha256")})
    for path in [D + "root/continuity-conservation-v1.json", D + "root/residual-handoff-v2.json", D + "root/root-residual-decisions-v2.json", D + "root/local-debt-lifecycle-v2.json", D + "root/ledger-append-proposal-v1.json", "theory384-commitment-adjudication-v1.json"]:
        a.pins(read(path), path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("publication", "complete"), default="complete")
    parser.add_argument("--output", default="published-audit-v1.json")
    args = parser.parse_args()
    output = (OUT / args.output).resolve()
    if not output.is_relative_to(OUT):
        parser.error("Receipt output must remain inside publication-audit")
    required = ["theory384-scoped-math-publication-v1.json", "theory384-search-current-v1.json",
                "theory384-work-evidence-manifest-v1.json", "theory384-source-context-manifest-v1.json",
                D + "root/publication-contract-v1.json", D + "trajectory/model-card-v1.json",
                D + "review-runtime/review-v1.json", D + "review-runtime/trajectory/evaluation-v1.json"]
    if args.stage == "complete":
        required += ["planning/after-theory384/scope-v1.json", D + "root/continuity-conservation-v1.json"]
    missing = [p for p in required if not (ROOT / p).is_file()]
    a = Audit()
    if not missing:
        for name, function in (("publication", publication_checks), ("deltas", delta_checks), ("services_and_manifests", service_and_manifest_checks)):
            a.section(name, lambda f=function: f(a))
        if args.stage == "complete":
            a.section("continuity", lambda: continuity_checks(a))
    status = "NOT-READY" if missing else ("PASS" if all(a.checks.values()) and not a.errors else "FAIL")
    report = dict(schema="Theory384BoundedPublicationAudit-v1", status=status, stage=args.stage,
                  checks=a.checks, errors=a.errors, missing_inputs=missing, verified_unique_pins=len(a.seen),
                  automatic_promotions=0, authoritative_files_mutated=False,
                  new_counts_authority="root/publication-contract-v1.json; inherited counts are conservation sentinels",
                  boundary="Direct deltas, predecessor manifests, exact service prefix, authority links, complete receiver/source coverage, inherited clauses, historical ledger prefixes and scope conservation. No mathematical promotion or service replay; official commitment closure remains root responsibility.")
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(dict(status=status, checks=len(a.checks), failed_checks=[k for k, v in a.checks.items() if not v], errors=a.errors, missing_inputs=missing, receipt=str(output.relative_to(ROOT))), indent=2))
    return 0 if status == "PASS" else 2 if missing else 1


if __name__ == "__main__":
    raise SystemExit(main())
