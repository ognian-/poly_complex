#!/usr/bin/env python3
"""Fresh bounded blind sentinel using reviewed retrieval and installed native registry.
No Source owner/corpus query, native execution, authoritative mutation or promotion.
"""
import copy, datetime, hashlib, json, subprocess, sys, time
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
BASELINE = "9744d499119b551c02d90bdc1f50bb6d0bbc6ce8"
STARTED_AT = datetime.datetime.now(datetime.timezone.utc).isoformat()
NOW = STARTED_AT
CLIENTS = ("classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid")
pins = []

def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode()

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def write(name, value):
    p = OUT / name
    if p.exists():
        raise ValueError("append-only output already exists: " + name)
    p.write_text(json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False) + "\n")
    return {"path": str(p.relative_to(ROOT)), "sha256": sha(p.read_bytes()), "bytes": p.stat().st_size}

def pin(path, freeze=False):
    raw = subprocess.check_output(["git", "show", f"{BASELINE}:{path}"], cwd=ROOT)
    assert (ROOT / path).read_bytes() == raw, "baseline mismatch: " + path
    row = {"path": path, "sha256": sha(raw), "bytes": len(raw), "baseline_byte_match": True}
    if freeze:
        f = OUT / "frozen" / path
        f.parent.mkdir(parents=True, exist_ok=True)
        assert not f.exists(), "append-only frozen file exists"
        f.write_bytes(raw)
        row["frozen_path"] = str(f.relative_to(ROOT))
    pins.append(row)
    return raw, row

def checked_json(path, freeze=False):
    raw, row = pin(path, freeze)
    value = json.loads(raw)
    if "digest" in value:
        body = copy.deepcopy(value)
        declared = body.pop("digest")
        assert sha(canonical(body)) == declared, "canonical mismatch: " + path
        row["declared_canonical_digest"] = declared
    return value

assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode().strip() == BASELINE
for path in ("AGENTS.md", "benchmark-halo-protocol.md", "search-manual.md"):
    pin(path, True)
manifest = checked_json("benchmark-clients/manifest.json", True)
config = checked_json("search-current.json", True)
assert manifest["automatic_promotions"] == config["automatic_promotions"] == 0
revision = config["runtime_revision"]
assert revision["new_native_interfaces"] == revision["new_native_rules"] == 0
assert revision["inherited_rules_unchanged"] is True
operational = {k: config[k] for k in ("schema", "backend", "bindings_module", "entrypoint", "data", "runtime_revision")}
operational["current_written"] = {}
operational["automatic_promotions"] = 0
for path in config["data"].values():
    pin(path)
for key in ("atlas", "grammar", "coordinates"):
    entry = config["current_written_" + key]
    _, row = pin(entry["path"])
    assert row["sha256"] == entry["sha256"] and row["bytes"] == entry["bytes"]
    operational["current_written"][key] = entry
pin(revision["path"])
for path in ("apoly/current_atlas_search.py", "apoly/theory368_search.py", "apoly/reviewed_frontier_search.py", "apoly/theory368_live_search_current.py", "apoly/theory367_interfaces.py", "apoly/theory269_search.py", "campaign-code/theory361/run-python.sh", "campaign-code/theory358/run-python.sh"):
    pin(path)

projections = []
checks = []
all_ids = []
for entry in manifest["clients"]:
    cid = entry["client_id"]
    assert cid in CLIENTS and entry["spec_version"] == 31
    current = checked_json(entry["path"], True)
    original = checked_json(f"benchmark-clients/{cid}-v1.json", True)
    assert current["digest"] == entry["digest"]
    assert current["automatic_promotions"] == original["automatic_promotions"] == 0
    for key in ("hard_obligations", "initial_interfaces", "target_interface", "forbidden_relaxations"):
        assert current[key] == original[key]
    guards = current["type_guards"]
    assert set(guards) == {"branch", "coefficient", "domain", "grading", "receiver", "variance"}
    assert all(isinstance(v, str) and v for v in guards.values())
    assert len(current["hard_obligations"]) == len(current["normalized_residuals"])
    for ob, res in zip(current["hard_obligations"], current["normalized_residuals"]):
        assert ob["status"] == "open"
        assert res == {"obligation_id": ob["id"], "ast": {"op": "missing-native-output", "expected_type": ob["expected_type"], "test": ob["discharge_test"]}}
        all_ids.append(ob["id"])
    assert [row["sort"] for row in current["authoritative_atlas_interfaces"]] == current["initial_interfaces"]
    projections.append({key: current[key] for key in ("client_id", "spec_version", "digest", "target_interface", "initial_interfaces", "authoritative_atlas_interfaces", "hard_obligations", "normalized_residuals", "type_guards", "forbidden_relaxations", "hostile_controls", "reopening_policy", "search_bounds")})
    checks.append({"client_id": cid, "v1_hard_gates_preserved": True, "exact_residual_AST_alignment": True, "all_six_guard_axes_present": True, "hard_gate_count": len(current["hard_obligations"])})
assert len(projections) == 4 and set(row["client_id"] for row in projections) == set(CLIENTS)
assert len(all_ids) == len(set(all_ids)) == 15

# Freeze the literal questions and exact request bounds before any service probe.
question_pin = write("questions-before-probe-v1.json", {
    "schema": "Theory373BlindPreprobeQuestions-v1",
    "campaign": "Theory373", "baseline_commit": BASELINE,
    "frozen_at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "role": "sentinel and orthogonal nominal-type attacker",
    "questions": [{
        "client_id": spec["client_id"],
        "written_exact_target_question": spec["target_interface"],
        "native_exact_output_sorts": [spec["target_interface"]] + [ob["expected_type"] for ob in spec["hard_obligations"]],
        "required_source_sorts": spec["initial_interfaces"],
        "hard_obligations": spec["hard_obligations"],
        "type_guards": spec["type_guards"],
        "hostile_question": "Does a nominal output-sort declaration without native payload and receiver certificate satisfy any literal discharge test?",
        "success_criterion": "Receiver-local native output satisfies the literal discharge test and all frozen guards; metadata exposure alone is not progress.",
        "falsifier": "A verified guarded operand construction supplies a native output that reduces a named residual."
    } for spec in projections],
    "bounds": {"clients": 4, "hard_obligations": 15, "written_queries": 4,
        "written_display_limit": 2, "native_output_sort_discoveries": 19,
        "native_display_limit": 4, "supplied_native_operands": [],
        "catalogue_enabled": False, "route_search_depth": 0,
        "native_execution_budget": 0, "planning_budget": 0,
        "full_Source_owner_boot_budget": 0},
    "literal_question_origin": "current v31 four standing-client contracts",
    "automatic_promotions": 0,
    "questions_frozen_before_service_import_or_probe": True
})

# Exercise the installed written retrieval service, not an inferred route.
from reviewed_frontier_search import ReviewedFrontier
reviewed = ReviewedFrontier(config)
written_results = []
try:
    for spec in projections:
        question = spec["target_interface"]
        result = reviewed.query(question, limit=2)
        assert result["native_input_inferred"] is False
        assert result["native_checker_calls"] == result["Source_instances"] == result["automatic_promotions"] == result["atlas_mutations"] == 0
        for match in result["matches"]:
            row = match["record"]
            assert row["native_ports"] == 0 and row["semantic_executable"] is False and row["full_parent_closed"] is False
        written_results.append({"client_id": spec["client_id"], "result": result})
    reviewed.verify()
    reviewed_pins = copy.deepcopy(reviewed._pins)
finally:
    reviewed.close()
assert reviewed.closed

# Exact same native engine installed by the current backend. Avoid the full
# AtlasObjectBoundSearch owner because this bounded pass needs no Source/corpus
# materialization or derived disk cache. Revision and native guards still run.
import theory368_live_search_current as backend
from theory269_search import discover
backend.verify_revision()
native = backend.legacy.native_engine([])
native._verify()
assert len(native._interfaces) == revision["native_interfaces"]
assert len(native._rules) == revision["native_rules"]
interface_results = []
for spec in projections:
    sorts = [spec["target_interface"]] + [ob["expected_type"] for ob in spec["hard_obligations"]]
    rows = []
    for output_sort in sorts:
        result = discover(native, output_sort, limit=4)
        assert result["checker_calls"] == result["automatic_promotions"] == 0
        assert result["requests"] == [] and result["sort_matching_combinations_before_cap"] == 0
        rows.append(result)
    interface_results.append({"client_id": spec["client_id"], "results": rows})
native._verify()
registry_snapshot = native.registry.snapshot()
assert registry_snapshot["objects"] == {}

# Fresh hostile nominal specimens: names do not supply guarded native payloads.
hostiles = []
required_fields = ("native_output", "source", "target", "coefficient", "domain", "variance", "receiver_certificate")
for spec in projections:
    for ob in spec["hard_obligations"]:
        specimen = {"sort": ob["expected_type"]}
        missing = [key for key in required_fields if key not in specimen]
        assert missing == list(required_fields)
        hostiles.append({"client_id": spec["client_id"], "obligation_id": ob["id"], "specimen": specimen, "required_source_sorts": spec["initial_interfaces"], "target_sort": spec["target_interface"], "guard_constraints": spec["type_guards"], "forbidden_relaxations": spec["forbidden_relaxations"], "registered_hostile_controls": spec["hostile_controls"], "missing_gate_fields": missing, "gate_result": "reject-as-hard-discharge", "checker_scope": "local nominal/payload-absence gate; not a native mathematical counterexample", "authority": "computational metadata separator", "falsifier": "A supplied native payload satisfies this exact client's discharge test with all frozen source/target and receiver guards intact."})
projection_pin = write("client-gates-v1.json", {"schema": "Theory373BlindClientGates-v1", "baseline_commit": BASELINE, "clients": projections, "hard_obligation_count": 15, "automatic_promotions": 0})
operational_pin = write("operational-projection-v1.json", operational)
written_pin = write("actual-written-queries-v1.json", {"schema": "Theory373BlindWrittenQueries-v1", "baseline_commit": BASELINE, "service": "reviewed_frontier_search.ReviewedFrontier.query as installed by current_atlas_search --reviewed-only", "results": written_results, "display_limit": 2, "full_eligible_orders_retained": True, "evidence_pins_verified_by_service": reviewed_pins, "owner_closed": True, "Source_instances": 0, "native_checker_calls": 0, "automatic_promotions": 0})
native_pin = write("actual-native-interface-discovery-v1.json", {"schema": "Theory373BlindNativeDiscovery-v1", "baseline_commit": BASELINE, "service": "exact backend.legacy.native_engine([]) installed by current368 owner, theory269_search.discover", "current_revision_verified": True, "native_registry_verified_before_after": True, "rules": len(native._rules), "interfaces": len(native._interfaces), "registry_digest": native.registry.digest, "supplied_objects": [], "catalogue_enabled": False, "results": interface_results, "display_limit": 4, "checker_calls": 0, "planning_calls": 0, "full_Source_owner_boots": 0, "authority_boundary": "actual installed native registry discovery with its local verifier; no full Source-owner verification claim", "native_dependency_pins": dict(native._pins), "automatic_promotions": 0})
checks_pin = write("exact-checks-v1.json", {"schema": "Theory373BlindExactChecks-v1", "baseline_commit": BASELINE, "checks": checks, "unique_hard_obligation_count": 15, "actual_written_queries": 4, "actual_native_output_sort_discoveries": sum(len(row["results"]) for row in interface_results), "fresh_hostile_nominal_specimens": hostiles, "native_executions": 0, "full_Source_owner_boots": 0, "automatic_promotions": 0})

visibility = {"campaign_expected_conclusions_read": False, "campaign373_scope_or_goals_read": False, "campaign373_constructor_suggestions_read": False, "user_discussion_read": False, "corpus_or_mirror_read": False, "corpus_query_calls": 0, "prior_verdict_packet_read": False, "prior_blind372_runner_read": "engineering-only; no old verdict read or inferred", "disclosures": ["Initial filename search printed historical file names; contents of pointed-to successor and source packets were not opened.", "Allowed current search manual/specifications expose baseline Theory372 written summaries and historical source/benchmark pointer names; these remain baseline data and were not treated as native outputs.", "Operational Python imports load registered modules and current revision evidence. No Source instance, mirror PDF, corpus query or source-reader lane was opened."]}
bounds = {"client_count": 4, "hard_obligations": 15, "written_queries": 4, "written_display_limit": 2, "written_slice": "current root-reviewed cumulative written library", "native_registry_interfaces": len(native._interfaces), "native_sort_discoveries": 19, "native_display_limit": 4, "catalogue_enabled": False, "supplied_native_operands": [], "route_search_depth": 0, "planning_calls": 0, "native_execution_budget": 0, "full_Source_owner_boots": 0, "frontier_delta_supplied": None}
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()
freeze_pin = write("freeze-v1.json", {"schema": "Theory373BlindFreeze-v1", "campaign": "Theory373", "run_id": "blind-four-client-v1", "started_at_utc": STARTED_AT, "sealed_at_utc": NOW, "baseline_commit": BASELINE, "pins": pins, "client_projection": projection_pin, "operational_projection": operational_pin, "written_queries": written_pin, "native_interface_discovery": native_pin, "exact_checks": checks_pin, "preprobe_questions": question_pin, "standing_registry_version": 31, "visibility": visibility, "bounds": bounds, "automatic_promotions": 0})
sentinels = []
for spec, wr, nr in zip(projections, written_results, interface_results):
    residuals = spec["normalized_residuals"]
    matches = [r["output_sort"] for r in nr["results"] if r["matched_interfaces"]]
    sentinels.append({"client_id": spec["client_id"], "spec_version": 31, "baseline_spec_digest": spec["digest"], "obligation_ids": [ob["id"] for ob in spec["hard_obligations"]], "status": "unchanged-open", "typed_source_sorts": spec["initial_interfaces"], "typed_target": spec["target_interface"], "hard_gates": spec["hard_obligations"], "guard_constraints": spec["type_guards"], "changed_typed_inputs": [], "supplied_native_outputs": [], "written_eligible_count": wr["result"]["eligible_records"], "native_matching_output_sorts": matches, "guard_digest": sha(canonical(spec["type_guards"])), "residual_before": residuals, "residual_after": residuals, "residual_digest_before": sha(canonical(residuals)), "residual_digest_after": sha(canonical(residuals)), "effectivity_and_native_realization_debt": "Every named discharge test remains open; no guarded operand, constructed native output, effective realization or comparison certificate was supplied.", "bounded_conclusion": "No hard discharge or changed guarded-native trigger in four exact-target written queries and nineteen installed-native output-sort discoveries with no supplied operands.", "reopening_condition": spec["reopening_policy"], "authority": "advisory bounded sentinel; computational interface/spec checks only"})
advisory_pin = write("advisory-v1.json", {"schema": "Theory373BlindAdvisory-v1", "campaign": "Theory373", "run_id": "blind-four-client-v1", "baseline_commit": BASELINE, "roles": ["sentinel", "skeptical nominal-guard reviewer", "orthogonal surprise"], "freeze_pin": freeze_pin, "sentinels": sentinels, "hard_obligation_count": 15, "hard_discharge_count": 0, "new_typed_native_triggers": [], "candidate_native_outputs": [], "hypothesis": {"id": "BLIND373-GUARDED-NATIVE-PAYLOAD", "statement": "A future supplied native payload meeting one exact frozen discharge test can trigger conditioned analysis; written metadata and registered output names alone cannot.", "guards": "All frozen source/target and six receiver guard axes remain required.", "falsifier": "Receiver-local output certificate narrows or discharges a named exact residual."}, "orthogonal_surprise": {"statement": "SolidBaseChange is advertised as an initial interface and a target output sort. Neither its registration nor a nominal payload provides topology-preserving base change or effective perfectoid descent.", "status": "guard separator; not impossibility"}, "visibility": visibility, "bounds": bounds, "bounded_no_path": "No executable target request was supplied by the empty-operand discovery. This is bounded by the exact installed427-rule/439-interface registry and these nineteen output-sort selectors; no compositional route planning or mathematical impossibility claim is made.", "nonclaims": ["No full Source-owner runtime verification, source-corpus retrieval, native construction replay or kernel proof.", "No written/search result promotes a claim or closes any broader benchmark parent.", "No absence under empty supplied inputs forbids a future guarded construction."], "reopening_conditions": ["new guarded native output matching a hard gate", "strict receiver-local residual reduction", "changed guard/dependency or reviewed schema", "matching pinned source theorem with hypotheses intact"], "authority": "advisory; root integrates and adjudicates", "automatic_promotions": 0})
driver_pin = {"path": str(Path(__file__).resolve().relative_to(ROOT)), "sha256": sha(Path(__file__).read_bytes()), "bytes": Path(__file__).stat().st_size}
seal_pin = write("seal-v1.json", {"schema": "Theory373BlindPacketSeal-v1", "baseline_commit": BASELINE, "sealed_at_utc": NOW, "artifacts": [question_pin, freeze_pin, advisory_pin, projection_pin, operational_pin, written_pin, native_pin, checks_pin, driver_pin], "boundary": "Frozen before this agent receives campaign373 scope, conditioned mathematics or corpus material", "automatic_promotions": 0})
print(json.dumps({"status": "sealed", "clients": 4, "open_hard_obligations": 15, "hard_discharges": 0, "written_queries": 4, "native_output_sort_discoveries": 19, "native_executions": 0, "full_Source_owner_boots": 0, "seal": seal_pin}, sort_keys=True))
