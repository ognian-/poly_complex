#!/usr/bin/env python3
"""Adjudicate only completed blind operational probes and seal their evidence."""
import datetime
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def load(path):
    return json.loads(path.read_text())


def write(name, value):
    path = OUT / name
    assert not path.exists(), "Blind evidence is append-only: " + name
    path.write_text(json.dumps(value, sort_keys=True, indent=2) + "\n")


def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


assert not (OUT / "seal-v1.json").exists()
baseline = load(OUT / "baseline-pins-v1.json")
manifest = load(OUT / "snapshots/benchmark-clients/manifest.json")
questions = load(OUT / "prospective-questions-v1.json")
commands = {path.stem: load(path) for path in (OUT / "commands").glob("*.json")}
assert len(commands) == 24
assert set(commands) == {row["id"] for row in questions["probes"]}
assert all(row["returncode"] == 0 for row in commands.values())
for row in baseline["pins"]:
    assert pin(ROOT / row["path"]) == row, "Pinned baseline changed: " + row["path"]


def data(name):
    outer = json.loads(commands[name]["stdout"])
    assert outer["returncode"] == 0 and outer["automatic_promotions"] == 0
    assert outer["result"]["automatic_promotions"] == 0
    assert outer["result"]["atlas_mutated"] is False
    return outer["result"]["result"]


info = data("backend-info")
clients = []
hostiles = []
for ref in manifest["clients"]:
    spec = load(OUT / "snapshots" / ref["path"])
    cid = spec["client_id"]
    grammar = []
    for obligation in spec["hard_obligations"]:
        name = cid + "--grammar--" + obligation["id"]
        result = data(name)
        grammar.append(dict(obligation_id=obligation["id"], expected_type=obligation["expected_type"],
                       matched_before_cap=result["matched_before_cap"], matches=result["matches"],
                       command="commands/" + name + ".json"))
    target_name = cid + "--grammar-target"
    target = data(target_name)
    assert target["matched_before_cap"] == 0 and target["matches"] == []
    query_name = cid + "--reviewed-spec-query"
    written = data(query_name)["reviewed_frontier"]
    conditional = [match for row in grammar for match in row["matches"]
                   if match["declaration"].get("status") == "conditional"
                   and match["declaration"].get("semantic_executable") is True]
    assert conditional, "Inspect a different hostile control rather than inferring one"
    match = conditional[0]
    decl = match["declaration"]
    assert match["execution_binding_admitted_by_this_command"] is False
    assert decl["residual"]
    hostile = dict(client_id=cid, declaration_id=decl["id"],
        tempting_inference="A historical semantic_executable flag and matching output sort supply a current native producer and discharge the standing obligation.",
        rejected=True, exact_predicates=dict(historical_semantic_executable=True,
        current_command_binding_admitted=False, conditional=True, nonempty_residual=True),
        input_sorts=decl["input_sorts"], residual=decl["residual"],
        authority="executable metadata-boundary audit only; no receiver-local mathematical checker",
        native_checker_calls=0)
    hostiles.append(hostile)
    missing = []
    for gate in grammar:
        for matched in gate["matches"]:
            declaration = matched["declaration"]
            inputs = declaration.get("input_sorts", [])
            if isinstance(inputs, str):
                inputs = [inputs]
            assert inputs, "Do not infer a missing operand for a nullary declaration"
            assert matched["execution_binding_admitted_by_this_command"] is False
            missing.append(dict(declaration_id=declaration["id"], obligation_id=gate["obligation_id"],
                expected_type=gate["expected_type"], supplied_input_sorts=[],
                missing_input_sorts=inputs, all_declared_inputs_missing=True,
                current_binding_admitted=False, provenance=matched["source"],
                guards=declaration.get("guards", []), residual=declaration.get("residual"),
                omitted_residual_is_not_discharge="residual" not in declaration,
                authority="exact declaration-level input comparison only; no native interface or mathematical execution"))
    clients.append(dict(client_id=cid, specification=ref, specification_file_pin=pin(ROOT / ref["path"]),
        hard_obligations=spec["hard_obligations"], guards=spec["type_guards"],
        forbidden_relaxations=spec["forbidden_relaxations"], grammar_probes=grammar,
        full_target_declaration_probe=dict(target=spec["target_interface"], matched_before_cap=target["matched_before_cap"],
            matches=target["matches"], authority=target["authority"],
            scope="exact declaration scan only; not native interface enumeration", command="commands/"+target_name+".json", no_path_claim=False),
        written_probe=dict(query=written["query"], eligible_records=written["eligible_records"],
            displayed_ids=[item["id"] for item in written["matches"]],
            guarded_results=[dict(id=item["id"], guards=item["record"].get("guards", []),
                native_input_inferred=item["record"].get("native_input_inferred"),
                authority_class=item["record"].get("authority_class")) for item in written["matches"]],
            command="commands/"+query_name+".json", authority="advisory qualified lexical retrieval only"),
        hypotheses=[dict(status="investigation candidate only", declaration_id=decl["id"],
            input_sorts=decl["input_sorts"], statement="Exact receiver operands and a local certificate for the retained residual are needed to evaluate this partial route.",
            residual=decl["residual"], provenance=match["source"])],
        falsifiers=["A newly declared full-target producer falsifies the exact declaration absence for the changed pins. Native interface applicability remains untested.",
            "Failure of a coefficient, same-object, naturality, equivariance, topology or descent guard blocks a proposed route despite its matching output name."],
        residuals=dict(standing_unchanged=spec["normalized_residuals"],
            observed=[dict(declaration_id=item["declaration"]["id"], status=item["declaration"].get("status"),
                residual=item["declaration"].get("residual")) for row in grammar for item in row["matches"]]),
        hostile_control=hostile, typed_missing_input_probes=missing,
        compact_no_change_receipt=dict(client_spec_digest=spec["digest"], hard_discharges=[],
            frontier_delta_examined=False, new_native_inputs=[],
            bounded_conclusion="No exact full-target declaration was returned for the pinned grammar. Every returned partial declaration requires unsupplied typed operands; exact-sort declarations and qualified written hits retain all guards and residuals. Native interfaces were not enumerated. No standing hard obligation is discharged by this blind operational probe.",
            reopening=spec["reopening_policy"]), deep_attack_trigger=False))

write("hostile-near-match-controls-v1.json", dict(schema="Theory407BlindHostileMetadataControls-v1",
    controls=hostiles, all_four_reject_automatic_native_inference=True, mathematical_checker_calls=0,
    automatic_promotions=0))
packet = dict(schema="Theory407BlindHaloAdvisoryPacket-v1", role="fresh blind sentinel",
    baseline_commit=baseline["baseline_commit"], baseline_pins="baseline-pins-v1.json",
    prospective_questions="prospective-questions-v1.json", retained_view_verification="retained-view-verification-v1.json",
    sealed_before_conditioned_work=True, clients=clients, client_count=4, standing_hard_obligations=15,
    all_standing_hard_obligations_retained_open=True, automatic_promotions=0, promotions=[],
    authority="fresh computational operational receipts plus advisory typed residuals; no new mathematical theorem authority",
    native_checker_calls=0, mathematical_checker_calls=0,
    typed_missing_input_declarations=sum(len(c["typed_missing_input_probes"]) for c in clients),
    execution=dict(backend_info=1, exact_sort_grammar_probes=15, full_target_declaration_probes=4,
        qualified_written_queries=4, commands=24, hostile_metadata_controls=4,
        all_commands_successful=True, native_execution_requested=False, explicit_inputs=[],
        full_target_interface_skip_reason="Cheap exact declaration probes supply the requested bounded sentinel; repeated costly interface scans have no supplied operands and are unnecessary for these declaration-level conclusions.",
        limit_per_probe=4, full_target_interface_probes=0, per_command_timeout_seconds=180,
        max_command_seconds=max(row["seconds"] for row in commands.values())),
    bounds=["Exact output-sort declaration scans do not enumerate native interfaces or all construction paths.",
        "No explicit raw operands were supplied or synthesized; no native receiver checker was executed.",
        "Written retrieval is bounded by literal spec-derived queries, the qualified baseline view and limit four.",
        "Absence under these pins does not establish impossibility, exhaustive no-path, or universal/global completion."],
    blindness=dict(campaign_scope_read=False, campaign_expected_conclusions_read=False,
        campaign_source_suggestions_read=False, corpus_mirror_read=False,
        allowed_exposure="Existing public configuration/manual/specifications and source-manifest metadata, engineering implementation and timing metadata of previous runner, and baseline returned rows."),
    provenance=dict(retained_native_data_pins=info["data_pins"],
        native_composition_extension=info["native_composition_extension"],
        command_index="command-index-v1.json", source_manifest_pins="baseline-pins-v1.json"),
    cross_client_observation="Historical conditional declarations retain distinct receiver inputs and residuals. A common metadata failure mode is observed; no common mathematical adapter is inferred.",
    orthogonal_observation=dict(declaration_id="P44469", status="main-reviewed mathematical proposal schema",
        missing_inputs=["FixedBESolidReceiver", "CompactDualPresentation", "IndependentDerivedAB6"],
        observation="The TensorLimitExchange declaration omits a residual field but has semantic_executable=false, executor=null and no constructed native binding. An absent residual field cannot discharge the tower/topology or independent derived AB6 inputs.",
        falsifier="An actual receiver-local execution admission and supplied exact operands would require a new typed pass.",
        source="atlas-deltas/theory271/grammar.jsonl", corpus_read=False,
        source_content_read=False, authority="orthogonal metadata-boundary audit"),
    reopening_conditions=["A changed admitted native interface registry or new exact raw operands for the named receiver.",
        "A receiver-local certificate strictly reduces a listed residual while retaining its coefficient/domain/branch/grading/variance guards.",
        "A changed atlas, grammar or source, or a concrete failure signal, followed by a freshly pinned bounded probe."],
    atlas_mutations=False, grammar_mutations=False, corpus_mutations=False)
write("advisory-packet-v1.json", packet)
write("verification-v1.json", dict(schema="Theory407BlindVerification-v1", pins_unchanged=True,
    pinned_input_count=len(baseline["pins"]), exact_current_view_dependencies=True,
    all_24_command_receipts_successful=True, exact_grammar_probes=15,
    full_target_declaration_probes=4, written_queries=4, metadata_controls=4,
    all_15_hard_obligations_retained=True, typed_missing_input_declarations=sum(len(c["typed_missing_input_probes"]) for c in clients),
    full_target_interfaces_enumerated=False, automatic_promotions=0))
files = [pin(path) for path in sorted(OUT.rglob("*")) if path.is_file()]
write("seal-v1.json", dict(schema="Theory407BlindSeal-v1",
    sealed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), baseline_commit=baseline["baseline_commit"],
    blind_packet="advisory-packet-v1.json", artifact_count=len(files), files=files,
    automatic_promotions=0, frozen_before_conditioned_source_work=True))
print(json.dumps(dict(packet=pin(OUT / "advisory-packet-v1.json"), seal=pin(OUT / "seal-v1.json"),
    commands=len(commands), files=len(files)), indent=2))
