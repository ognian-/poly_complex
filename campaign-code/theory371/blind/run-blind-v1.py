#!/usr/bin/env python3
"""Bounded blind metadata/gate sentinel; never executes native mathematics."""
import copy
import datetime
import hashlib
import json
import subprocess
from pathlib import Path

BASELINE = "1330bae11fc9c430b11e63b76aa5046a82e68162"
OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
CLIENTS = ("classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid")
NOW = datetime.datetime.now(datetime.timezone.utc).isoformat()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def write(name, value):
    p = OUT / name
    p.write_text(json.dumps(value, sort_keys=True, indent=2) + "\n")
    return {"path": str(p.relative_to(ROOT)), "sha256": sha(p.read_bytes()), "bytes": p.stat().st_size}


pins = []


def pin(path, freeze_bytes=False):
    raw = subprocess.check_output(["git", "show", f"{BASELINE}:{path}"], cwd=ROOT)
    assert (ROOT / path).read_bytes() == raw, f"baseline mismatch: {path}"
    record = {"path": path, "sha256": sha(raw), "bytes": len(raw), "baseline_byte_match": True}
    if freeze_bytes:
        frozen = OUT / "frozen" / path
        frozen.parent.mkdir(parents=True, exist_ok=True)
        frozen.write_bytes(raw)
        record["frozen_path"] = str(frozen.relative_to(ROOT))
    pins.append(record)
    return raw, record


def checked_json(path, freeze_bytes=False):
    raw, record = pin(path, freeze_bytes)
    value = json.loads(raw)
    if "digest" in value:
        body = copy.deepcopy(value)
        expected = body.pop("digest")
        assert sha(canonical(body)) == expected, f"canonical digest mismatch: {path}"
        record["declared_canonical_digest"] = expected
    return value


assert subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode().strip() == BASELINE
for path in ("AGENTS.md", "benchmark-halo-protocol.md"):
    pin(path, True)
manifest = checked_json("benchmark-clients/manifest.json", True)
assert manifest["automatic_promotions"] == 0
config = checked_json("search-current.json", True)
assert config["automatic_promotions"] == 0
revision = config["runtime_revision"]
assert revision["new_native_interfaces"] == revision["new_native_rules"] == 0
assert revision["inherited_rules_unchanged"] is True
operational = {
    "schema": config["schema"], "backend": config["backend"],
    "bindings_module": config["bindings_module"],
    "documentation_revision": config["documentation_revision"],
    "data": config["data"],
    "runtime_revision": {key: revision[key] for key in (
        "path", "native_interfaces", "native_rules", "new_native_interfaces",
        "new_native_rules", "inherited_native_interfaces", "inherited_native_rules",
        "inherited_rules_unchanged")},
    "current_written": {}, "automatic_promotions": 0,
}
for key in ("atlas", "grammar", "coordinates", "registry"):
    pin(config["data"][key])
for key in ("atlas", "grammar", "coordinates"):
    item = config[f"current_written_{key}"]
    _, record = pin(item["path"])
    assert record["sha256"] == item["sha256"]
    operational["current_written"][key] = {
        "path": item["path"], "sha256": item["sha256"], "bytes": item["bytes"]}
pin(revision["path"])

projections = []
sentinels = []
all_ids = []
checks = []
for entry in manifest["clients"]:
    cid = entry["client_id"]
    assert cid in CLIENTS and entry["spec_version"] == 31
    current = checked_json(entry["path"], True)
    original = checked_json(f"benchmark-clients/{cid}-v1.json", True)
    assert current["digest"] == entry["digest"]
    assert current["automatic_promotions"] == original["automatic_promotions"] == 0
    assert current["hard_obligations"] == original["hard_obligations"]
    assert current["initial_interfaces"] == original["initial_interfaces"]
    assert current["target_interface"] == original["target_interface"]
    assert current["forbidden_relaxations"] == original["forbidden_relaxations"]
    obligations = current["hard_obligations"]
    residuals = current["normalized_residuals"]
    guards = current["type_guards"]
    assert set(guards) == {"branch", "coefficient", "domain", "grading", "receiver", "variance"}
    assert all(isinstance(v, str) and v for v in guards.values())
    assert len(obligations) == len(residuals)
    for obligation, residual in zip(obligations, residuals):
        assert obligation["status"] == "open"
        assert residual == {"obligation_id": obligation["id"], "ast": {
            "op": "missing-native-output", "expected_type": obligation["expected_type"],
            "test": obligation["discharge_test"]}}
        all_ids.append(obligation["id"])
    interfaces = current["authoritative_atlas_interfaces"]
    assert [item["sort"] for item in interfaces] == current["initial_interfaces"]
    assert all(item["state"] == "required; evidence and authority resolved per run" for item in interfaces)
    projection = {key: current[key] for key in (
        "client_id", "spec_version", "digest", "target_interface", "initial_interfaces",
        "authoritative_atlas_interfaces", "hard_obligations", "normalized_residuals",
        "type_guards", "forbidden_relaxations", "hostile_controls", "reopening_policy", "search_bounds")}
    projections.append(projection)
    sentinel = {
        "client_id": cid, "spec_version": 31, "baseline_spec_digest": current["digest"],
        "obligation_ids": [item["id"] for item in obligations],
        "status": "unchanged-open", "changed_typed_inputs": [],
        "supplied_native_outputs": [], "new_native_trigger": False,
        "residual_before": residuals, "residual_after": residuals,
        "guard_digest": sha(canonical(guards)),
        "residual_digest_before": sha(canonical(residuals)),
        "residual_digest_after": sha(canonical(residuals)),
        "reason": "All exact hard gates remain open; no changed native operands or output certificates were supplied. Operational revision reports zero new native interfaces and rules.",
        "bounded_conclusion": "No hard discharge or typed deep-attack trigger in the allowed metadata/specification slice.",
        "reopening_condition": "Supply a genuinely new guarded native output matching a named expected type, a strict receiver-local residual reduction, a changed guard/dependency, or an exact source theorem with hypotheses intact.",
        "authority": "advisory metadata/gate check; no mathematical promotion",
    }
    sentinels.append(sentinel)
    checks.append({"client_id": cid, "cheap_sentinel": "pass", "open_gate_count": len(obligations),
        "v1_hard_obligations_exactly_preserved": True,
        "exact_residual_ast_alignment": True, "six_receiver_guards_present": True,
        "unchanged_residual_digest": True})
assert len(projections) == 4 and {item["client_id"] for item in projections} == set(CLIENTS)
assert len(all_ids) == len(set(all_ids)) == 15

# Fresh interface-only hostile specimen. This is an early gate, not a backend
# checker and not a mathematical counterexample. SolidBaseChange is already an
# advertised initial-interface sort and one obligation's expected native type.
naked = {"sort": "SolidBaseChange"}
required = ("native_output", "source", "target", "coefficient", "domain", "variance", "receiver_certificate")
missing = [key for key in required if key not in naked]
assert missing == list(required)
separator = {
    "role": "skeptical orthogonal surprise", "specimen": naked,
    "client_id": "condensed-perfectoid", "obligation_id": "COND-SOLID-BASE-CHANGE",
    "observation": "SolidBaseChange is both an advertised initial-interface sort and a hard obligation's expected type; sort registration does not supply the named native comparison or its topology-preserving certificate.",
    "gate_result": "reject-as-hard-discharge", "missing_gate_fields": missing,
    "checker_scope": "fresh local absence/nominal-interface gate only; no activated-backend or native-mathematics execution",
    "authority": "computational metadata separator; no theorem or native obstruction",
    "falsifier": "A native SolidBaseChange payload with the source/target, coefficient, domain, variance, topology-preserving base-change proof and receiver certificate required by the standing specification.",
}
projection_pin = write("client-gates-v1.json", {
    "schema": "Theory371BlindClientGates-v1", "baseline_commit": BASELINE,
    "hard_obligation_count": 15, "clients": projections, "automatic_promotions": 0})
operational_pin = write("operational-projection-v1.json", operational)
check_pin = write("exact-checks-v1.json", {
    "schema": "Theory371BlindExactChecks-v1", "baseline_commit": BASELINE,
    "checks": checks, "unique_hard_obligation_count": 15,
    "native_replay_count": 0, "full_backend_boot_count": 0,
    "fresh_nominal_separator": separator, "automatic_promotions": 0})
visibility = {
    "campaign_expected_conclusions_read": False, "campaign_scope_or_synthesis_read": False,
    "literature_or_mirror_read": False, "prior_conclusion_packet_read": False,
    "native_or_source_fixture_replayed": False,
    "accidental_visibility": [
        "Initial filename discovery printed historical artifact filenames, including source/client-related filenames; contents were not read.",
        "Authorized current/v1 client specifications embed historical Theory253 campaign_state prose, proof-forest roots, and historical version/source digest pointer names; these fields were visible during initial whole-spec reads, excluded from projection and inference, and no pointed-to packet was opened.",
        "search-current top-level key names exposed historical/source branch labels; only operational schema/backend/data paths, revision counts and byte/hash metadata were subsequently projected.",
        "git status exposed untracked Theory371/progress filenames from concurrent root work; contents were not read."],
    "inference_allowlist": ["protocol requirements", "current/v1 standing client exact hard gates",
        "current receiver guards and interface sorts", "current operational metadata and byte digests"],
}
freeze = {
    "schema": "Theory371BlindFreeze-v1", "campaign": "Theory371", "run_id": "blind-four-client-v1",
    "sealed_at_utc": NOW, "baseline_commit": BASELINE, "pins": pins,
    "client_gate_projection": projection_pin, "operational_projection": operational_pin,
    "exact_check_receipt": check_pin, "standing_registry_version": 31,
    "source_versions": "No literature/source content was used; historical source/version pointer visibility disclosed and excluded from inference.",
    "visibility": visibility,
    "bounds": {"client_count": 4, "hard_obligations": 15, "atlas_slice": "metadata and client specifications only; atlas data byte-pinned without reading mathematical records",
        "grammar_slice": "metadata and counts only; grammar data byte-pinned without reading mathematical records",
        "route_search_depth": 0, "native_execution_budget": 0, "backend_boots": 0,
        "supplied_frontier_delta": None, "supplied_native_outputs": [], "fresh_nominal_gate_specimens": 1},
    "automatic_promotions": 0,
}
freeze_pin = write("freeze-v1.json", freeze)
advisory = {
    "schema": "Theory371BlindAdvisory-v1", "campaign": "Theory371", "run_id": "blind-four-client-v1",
    "roles": ["sentinel", "skeptical reviewer", "orthogonal surprise"],
    "baseline_commit": BASELINE, "freeze_pin": freeze_pin,
    "sentinels": sentinels, "hard_obligation_count": 15, "hard_discharge_count": 0,
    "new_typed_native_triggers": [], "candidate_native_outputs": [],
    "hypotheses": [{"id": "BLIND371-NATIVE-PAYLOAD-REQUIRED", "status": "interface-level candidate/reopening hypothesis",
        "statement": "A future guarded native payload matching a named expected output type may justify a conditioned deep attack; registered sort names and observer data alone do not satisfy the current discharge tests.",
        "guards": "All coefficient/domain/branch/grading/variance/receiver guards in client-gates-v1.json remain in force.",
        "falsifier": "A receiver-local supplied construction with the discharge certificate narrows or discharges an exact residual; a changed schema may instead require a reviewed refinement."}],
    "residuals": "Exactly the 15 frozen missing-native-output ASTs, preserved per client in the sentinels and client-gates-v1.json.",
    "orthogonal_surprise": separator,
    "provenance": ["AGENTS.md", "benchmark-halo-protocol.md", "benchmark-clients/manifest.json",
        "eight baseline current/v1 client specifications", "operational metadata projection of search-current.json"],
    "visibility": visibility,
    "bounded_conclusion": "All four clients received a fresh cheap sentinel. Within this metadata/specification-only slice, the exact 15 hard gates and residuals remain unchanged-open and no genuinely new typed native trigger was supplied or advertised by revision counts.",
    "nonclaims": ["No mathematical impossibility or global no-path conclusion.",
        "No campaign mathematical result, literature theorem, new atlas route, native fixture, or activated backend was assessed.",
        "No sort-label absence gate is a native mathematical obstruction or kernel-checked proof."],
    "no_path_scope": "No route search was requested or executed: depth zero, zero native executions, frozen baseline atlas/grammar metadata, no supplied frontier delta. This is absence of a supplied trigger, not absence of a mathematical construction.",
    "reopening_conditions": ["new guarded native output", "strict exact residual reduction", "changed guard/dependency or reviewed schema", "matching pinned source theorem with intact hypotheses"],
    "authority": "advisory; main agent alone integrates and adjudicates", "automatic_promotions": 0,
}
advisory_pin = write("advisory-v1.json", advisory)
driver_pin = {"path": str(Path(__file__).resolve().relative_to(ROOT)), "sha256": sha(Path(__file__).read_bytes()), "bytes": Path(__file__).stat().st_size}
seal = write("seal-v1.json", {
    "schema": "Theory371BlindPacketSeal-v1", "baseline_commit": BASELINE,
    "sealed_at_utc": NOW, "artifacts": [freeze_pin, advisory_pin, projection_pin, operational_pin, check_pin, driver_pin],
    "automatic_promotions": 0,
    "boundary": "sealed before release of conditioned or corpus material to this agent"})
print(json.dumps({"status": "sealed", "clients": 4, "open_hard_obligations": 15,
    "new_typed_native_triggers": 0, "native_replays": 0, "seal": seal}, sort_keys=True))
