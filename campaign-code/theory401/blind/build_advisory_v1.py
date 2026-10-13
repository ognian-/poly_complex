"""Summarize fresh outputs without promoting declarations or written records."""
from pathlib import Path
import datetime
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent

def load(name):
    return json.loads((OUT / name).read_text())

def pin(path):
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(data), sha256=hashlib.sha256(data).hexdigest())

def put(name, value):
    target = OUT / name
    assert not target.exists(), target
    target.write_text(json.dumps(value, indent=2) + "\n")

feedback = {
    "classical-hodge": {
        "available": "The bounded query returns a signed integral polarization retraction over retained fields, a rational Betti cylinder with conditional Chow-cycle recipes, and an actual tangent-scroll residual surface remaining in its known span.",
        "guard_test": "The signed retraction does not imply effectivity or descent to F3. The cylinder identity is rational Betti equality, not rational equivalence. The residual surface does not enlarge the known target span.",
        "hypothesis": "A supplied rational algebraic cycle basis on the specified complex variety, together with its actual cycle-class and filtered comparison maps, could discharge an original gate after receiver-local verification.",
        "falsifier": "A candidate substitutes a signed retained-field polarization line, numerical pairing or within-span residual surface for every targeted rational Hodge class, or silently changes coefficient field, effectivity or the receiver.",
        "reopening": "Supply a cycle producer beyond the retained span on the original complex receiver, with the rational coefficient and comparison square certificates required by the standing specification.",
        "coefficient_qualification": "The prospective integral/effectivity query is an additional hostile stress. The canonical standing Hodge obligations remain rational Q-cycle/Q-Hodge obligations; this packet neither strengthens nor rewrites them."
    },
    "categorical-kahler": {
        "available": "The query returns a fixed-algebra state-fibre metric with an amplified Dirac separator, an explicitly marked untwisted HKR trace/deformation calculation, and two resonant disk energy classes.",
        "guard_test": "Approximate inverse state maps do not imply multiplicativity or higher coherence. The untwisted HKR row cannot silently adopt Todd or Picard markings. Two disk energy classes do not give all disk counts, an MC solution or a determinant/quilt map.",
        "hypothesis": "An actual response jet, spherical functor matrix and operational higher diagram on the same categorical carrier could instantiate the off-diagonal declaration only after all-cut naturality is checked.",
        "falsifier": "The proposed map changes the categorical carrier, uses incompatible markings, identifies the amplified Clifford and operator seminorms with constant one, or infers full disk cancellation from two resonant energy classes.",
        "reopening": "Supply the original geometric arrow and a same-object comparison with complete naturality, response matrix and required nonlinear data."
    },
    "discrete-lie": {
        "available": "The query returns integer Heisenberg lifts with a contact parity criterion, a finite Q2 edge-star result, and noncommuting Q2 frame and lattice-index calculations.",
        "guard_test": "Nonzero determinant is required for the Heisenberg lift; negative determinant reverses contact coorientation. Finite frame/index algebra does not supply the next full chamber complex, a measurable boundary map or global building and arithmeticity data.",
        "hypothesis": "An original congruence residual chain map, rank-two residue and actual apartment overlap data could support the globalization declaration when its overlap and opposition coherences are verified.",
        "falsifier": "A candidate drops the center or action augmentation, confuses nonzero matrix with nonzero determinant, treats finite stars as the entire building, or applies a complex toric-building theorem directly to a Q2 receiver.",
        "reopening": "Supply the original action-compatible chain and measurable boundary data, followed by actual chamber overlap, lattice and field hypotheses for global realization."
    },
    "condensed-perfectoid": {
        "available": "The initial generic query ranks finite entropy and analytic pending questions. A prospectively frozen exact-address follow-up retrieves the current bilateral perfect-Ainf F/V construction with its rank-one boundary memory defect under restriction.",
        "guard_test": "The perfect bilateral carrier does not supply the singular one-sided Witt tower, geometric section, Galois action or completed solid comparison. Inverse Frobenius on perfect Ainf cannot be copied to F3[e]/e10. The generic query gives no coverage evidence.",
        "hypothesis": "A literal completed solid receiver and finite-free inputs, followed by a fixed solid receiver, compact dual presentation and independent derived AB6 certificate, may support the declared comparisons only with actual native squares and effective descent.",
        "falsifier": "A candidate silently replaces singular coefficients by their perfect extension, discards the restriction boundary term, substitutes ordinary tensor for completed tensor, or concludes effective gluing from a finite-stage object.",
        "reopening": "Supply the original singular tower and geometric maps with uniform completed comparison and effective descent; keep the boundary memory and coefficient guards explicit.",
        "retrieval_limitation": "Guard-heavy lexical matches can outrank the intended receiver. The addressed follow-up is a separately frozen adaptive probe; it does not replace the original query result."
    }
}

freeze = load("question-freeze-v1.json")
commands = load("commands-v1.json") + [load("condensed-addressed-command.json")]
assert len(commands) == 22
assert all(c["exit_code"] == 0 and not c["timed_out"] for c in commands)
for artifact in freeze["baseline_pins"]:
    assert pin(ROOT / artifact["path"]) == artifact, artifact["path"]

def records(filename):
    result = load(filename)["result"]["reviewed_frontier"]
    rows = []
    for match in result["matches"]:
        record = match["record"]
        rows.append(dict(id=match["id"], record_sha256=hashlib.sha256(json.dumps(record, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest(),
            statement=record.get("statement"), remaining_operand=record.get("remaining_operand"), guards=record.get("guards", []),
            authority_class=record.get("authority_class", record.get("authority")), native_ports=record.get("native_ports", 0),
            callable_services=record.get("callable_services") or [], source_record=pin(OUT / filename),
            source_provenance="Full qualified record, existing evidence and source links remain in the raw output. Source papers and the mirrored corpus were not opened."))
    return result, rows

clients = []
gates = []
for client in freeze["clients"]:
    name = client["client_id"]
    result, matches = records(name + "-reviewed-stdout.json")
    extra = []
    if name == "condensed-perfectoid":
        _, extra = records("condensed-addressed-stdout.json")
    local_gates = []
    for obligation in client["original_hard_obligations"]:
        filename = "type-" + obligation["id"] + "-stdout.json"
        exact = load(filename)["result"]
        gate = dict(client_id=name, obligation_id=obligation["id"], original_statement=obligation["statement"],
            original_discharge_test=obligation["discharge_test"], expected_type=obligation["expected_type"], before="open", after="open",
            status_basis="No original-receiver discharge certificate was supplied in this blind probe; absence or impossibility is not inferred.",
            exact_declaration_matches=exact["matched_before_cap"], matching_declarations=[m["declaration"] for m in exact["matches"]],
            declaration_sources=[m["source"] for m in exact["matches"]], execution_binding_admitted=False, fresh_native_checker_calls=0,
            residual=next(x["ast"] for x in client["normalized_residuals"] if x["obligation_id"] == obligation["id"]),
            exact_probe=pin(OUT / filename))
        gates.append(gate)
        local_gates.append(obligation["id"])
    clients.append(dict(client_id=name, baseline_specification=client["specification"], obligation_ids=local_gates,
        question=client["question"], proposal=client["proposal"], probe=pin(OUT / (name + "-reviewed-stdout.json")),
        guarded_results=matches, adaptive_guarded_results=extra, feedback=feedback[name], declared_guards=client["guards"],
        returned_records=len(matches), eligible_records=result["eligible_records"], reviewed_library_records=result["library_records"],
        fresh_checker_calls=result["native_checker_calls"], Source_instances=result["Source_instances"],
        residual_before=client["normalized_residuals"], residual_after=client["normalized_residuals"], changed_typed_inputs=[],
        blind_result="Bounded written retrieval and exact declaration checks completed.", conditioned_result="Not run by the blind sentinel.",
        bounded_conclusion="No standing hard-gate discharge is established by this packet. Retained useful scoped results do not constitute a full original receiver construction.",
        deep_attack_trigger_fired=False, deep_attack_reason="No new literal original-receiver producer or executable binding is supplied by these baseline retrieval probes.",
        reopening_condition=feedback[name]["reopening"]))

assert len(gates) == 15
put("hard-gates-v1.json", dict(schema="Theory401BlindOriginalHardGates-v1", automatic_promotions=0, count=15, open=15, discharged=0, gates=gates))
config = load("search-current-opening.json")
info = load("current-info-stdout.json")["result"]
native = load("native-euler-interface-stdout.json")["result"]
assert native["matched_before_cap"] == 1 and native["checker_calls"] == 0
blind_boundary = dict(freeze["blind_boundary"])
blind_boundary["engineering_scripts_read_after_question_seal"] = ["campaign-code/theory400/blind/" + name for name in ["run_sentinel_v1.py", "run_exact_types_v1.py", "build_advisory_v1.py", "freeze_questions_v1.py"]]
blind_boundary["engineering_qualification"] = "Previous scripts were consulted for schema and command engineering after fresh questions were sealed. Their embedded prior interpretations were not used as this campaign's outcomes; every conclusion here points to fresh current outputs."
advisory = dict(schema="Theory401BlindHaloAdvisory-v1", campaign=401, role="fresh blind sentinel and skeptical reader for all four standing clients",
    created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), repository_head=freeze["repository_head"],
    repository_head_at_close=subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
    question_freeze=pin(OUT / "question-freeze-v1.json"), question_freeze_preceded_all_queries=True, blind_boundary=blind_boundary,
    actual_predecessor_capture=pin(ROOT / "campaign-code/theory399-402/engineering/captures-v3/theory401/capture-manifest-v1.json"),
    baseline_pins=freeze["baseline_pins"], clients=clients, hard_gates=pin(OUT / "hard-gates-v1.json"),
    native_sentinel=dict(current_info=pin(OUT / "current-info-stdout.json"), interface_result=pin(OUT / "native-euler-interface-stdout.json"),
        actual_bound_interface="Euler-normalization388", given_sort="EulerRequest388", output_sort="DirichletInterval388", matched=1,
        checker_calls=0, Source_rules=427, Source_interfaces=439, current_dispatcher_rules=430, current_dispatcher_interfaces=440,
        cross_component_casts=0, benchmark_discharge=False,
        qualification="An existing native Euler interface binds its literal input and goal shape with no checker execution. No original benchmark target is constructed; Source expansion has no fresh typed trigger."),
    exact_type_probe=dict(commands=15, matched_target_types=sum(g["exact_declaration_matches"] > 0 for g in gates),
        declaration_rows=sum(g["exact_declaration_matches"] for g in gates), empty_exact_selectors=sum(g["exact_declaration_matches"] == 0 for g in gates),
        binding_admissions=0, qualification="Exact output-sort declaration retrieval only. Historical semantic_executable flags are not native bindings. Empty selectors are not no-path proofs."),
    execution=dict(all_commands=commands, search_commands=len(commands), successful=22, timeouts=0, native_checker_calls=0,
        separately_callable_checker_calls=0, written_queries=5, prior_proofs_replayed=False, all_baseline_pins_match_at_close=True),
    service_boundary=dict(registry_manifest=config["checked_source_services"]["manifest"], registered_services=config["checked_source_services"]["services"],
        named_services_in_returned_records=sorted({s for c in clients for r in c["guarded_results"] + c["adaptive_guarded_results"] for s in r["callable_services"]}),
        execution_calls=0, qualification="A separately callable signed-curve service is advertised by one written result. No service was executed and none is a native port or a benchmark discharge."),
    cross_client_synthesis="The shared need for an original receiver-valid map organizes questions only. Cycle fields, categorical markings, action augmentation and completed topology are different guards and do not automatically form one adapter.",
    bounded_no_path=dict(status="No benchmark path constructed in this bounded sentinel; no exhaustive path search performed.",
        atlas=config["data"]["atlas"], grammar=config["data"]["grammar"], written_atlas=config["current_written_atlas"],
        visible_slice="Four literal reviewed queries with limit three, one separately frozen exact-address query with limit one, fifteen exact output-sort selectors with limit four.",
        model="Deterministic qualified lexical retrieval and exact declaration selector; no learned model invoked.",
        checker_budget=0, wall_budget_per_command_seconds=180,
        reopening="A new original-receiver producer, changed relevant grammar or dependency, or concrete gate certificate warrants a conditioned probe and possibly native execution."),
    authority="Advisory current runtime/declaration evidence and receiver-guard assessment; no new independent mathematical proof.",
    automatic_promotions=0, atlas_mutations=0, grammar_mutations=0, ledger_mutations=0, corpus_consumed=False,
    native_rules_changed=False, all_original_gates_open=True, complete_blind_packet=True)
put("advisory-v1.json", advisory)
readme = ["# Theory401 blind benchmark sentinel", "", f"Baseline: `{freeze['repository_head']}`. Fresh questions and opening manual/configuration bytes were sealed before probes.", "",
    "All 22 commands exited successfully: four fresh reviewed queries, one separately frozen exact-address follow-up, fifteen exact target-sort probes, current information and one Euler interface binding. The current reviewed library contains 1804 records. Eight conditional or open declarations occur across six of the fifteen target sorts. No native checker or separately callable checker ran.", "",
    "All fifteen standing hard gates remain open in this advisory packet. No exhaustive path search or mathematical absence claim was made. The original normalized residuals, discharge tests, coefficients and receivers are preserved.", ""]
for client in clients:
    readme.append("- **" + client["client_id"] + "**: " + client["feedback"]["available"] + " " + client["feedback"]["guard_test"])
readme += ["", "The integral/effectivity Hodge query is an additional hostile stress; the standing specification remains rational. The broad condensed query exposed a lexical relevance limitation; its original output is retained alongside the exact-address follow-up.", "",
    "The permitted operational manual included pre-existing Theory400 result summaries. Prior blind scripts were read only after question sealing for engineering/schema reference. No Theory401 scope, successor plan, Theory400 synthesis or mirrored source paper was read. The manifest pins commands, outputs, configuration, client specifications and all packet artifacts. Root adjudication remains the only promotion boundary."]
target = OUT / "README.md"
assert not target.exists()
target.write_text("\n".join(readme) + "\n")
artifacts = [pin(p) for p in sorted(OUT.rglob("*")) if p.is_file() and p.name != "manifest-v1.json"]
put("manifest-v1.json", dict(schema="Theory401BlindHaloManifest-v1", campaign=401, repository_head=freeze["repository_head"],
    created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), complete_blind_packet=True,
    question_freeze=pin(OUT / "question-freeze-v1.json"), advisory=pin(OUT / "advisory-v1.json"), all_original_hard_gates=pin(OUT / "hard-gates-v1.json"),
    artifacts=artifacts, automatic_promotions=0, authority_mutations=0, corpus_read=False))
print(json.dumps(dict(manifest=pin(OUT / "manifest-v1.json"), advisory=pin(OUT / "advisory-v1.json"), commands=22, all15_open=True), indent=2))
