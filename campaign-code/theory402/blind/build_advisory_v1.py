"""Seal the bounded Theory402 blind packet without authoritative mutations."""
from pathlib import Path
import datetime
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def pin(path):
    raw = path.read_bytes()
    return dict(path=path.relative_to(ROOT).as_posix(), bytes=len(raw),
                sha256=hashlib.sha256(raw).hexdigest())


def read(name):
    return json.loads((OUT / name).read_text())


def put(name, value):
    path = OUT / name
    assert not path.exists(), path
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


frozen = read("question-freeze-v1.json")
commands = read("commands-v1.json")
assert len(commands) == 21 and all(r["exit_code"] == 0 and not r["timed_out"] for r in commands)
hostile = read("native-euler-sourcecard-hostile-command.json")
assert hostile["exit_code"] == 2 and not hostile["timed_out"]
rejection = read("native-euler-sourcecard-hostile-stderr.txt")
assert rejection["status"] == "rejected"
assert rejection["reason"] == "Euler native component accepts raw EulerRequest388 objects only"
positive = read("native-euler-interface-stdout.json")["result"]
assert positive["matched_before_cap"] == 1 and positive["checker_calls"] == 0

assessment = {
    "classical-hodge": {
        "result": "The four displayed rows concern local jet/metric data, an untwisted HKR trace, integral history and signed lattice projectors. Their literal guards retain Chow descent, rational cycle production and same-object filtered comparison. None supplies an original benchmark discharge certificate.",
        "hypothesis": "An explicit coefficient-correct cycle correspondence on the named variety, with its same-object comparison square, could reactivate the two historical matching declarations.",
        "falsifier": "A lattice projector action or Gaussian determinant alone fails the Chow/cycle receiver test; complex or rational cohomological equality cannot supply an integral descended correspondence.",
        "residual": "CycleClassMap same-object-square-open; FilteredPeriodComparison filtered-chain-map-open; global AlgebraicCycleFamily still unconstructed in this sentinel.",
    },
    "categorical-kahler": {
        "result": "The four displayed rows provide conditional brane residuals, finite contact curvature tensors, conservative angular flow and a local holomorphic third-jet shear. They retain same-energy disk, global source, Kahler-metric, receiver and native-register debts. The exact OffDiagonalResponse declaration remains conditional on all-cut naturality.",
        "hypothesis": "An actual response matrix on one fixed categorical Kahler carrier plus a checked naturality square could sharpen the off-diagonal obligation.",
        "falsifier": "A local holomorphic symplectic shear does not establish Kahler metric preservation or global ruled gluing; finite jets and formal fillers do not discharge nonlinear native reconstruction.",
        "residual": "All-cut naturality, native GeometricMorphism, SameObjectComparison and NonlinearMomentCorrespondence remain separate operands.",
    },
    "discrete-lie": {
        "result": "The displayed graph quotient and truncated integral DGA have explicit nonfaithfulness or equivariance defects. The two stabilizer records concern a named finite cellular fibre and controlled-loss examples. They provide no measurable boundary or global building realization. The historical GlobalBuildingMorphism declaration explicitly retains globalization-open.",
        "hypothesis": "Supplying an equivariant chain homotopy for the actual action, together with chosen overlap coherence and a measurable boundary map, would create a typed reopening trigger.",
        "falsifier": "The retrieved DGA fails strict multiplication-by-two equivariance; a contact loop surviving pi1 can vanish in H1; finite symmetric-fibre selection does not prove all-stabilizer or all-apartment statements.",
        "residual": "Original action-compatible chain map, measurable boundary realization, apartment overlap/opposition coherence, lattice and local-field rigidity hypotheses.",
    },
    "condensed-perfectoid": {
        "result": "The top row proves finite-perfect solid W-linear exchange after crystalline specialization on its fixed projective tower; this is a useful guarded input. The adjacent CM rows retain derived/solid specialization and descent debt, and the finite-free checker solves a finite prime-power cochain problem. None is the original whole-tower comparison.",
        "hypothesis": "A completed derived specialization map for the original nonsplit prismatic tower, with named coefficients and effective descent, could connect the written finite-perfect exchange to the original benchmark.",
        "falsifier": "The retrieved W[1/p] separator blocks unrestricted coefficient exchange. Ordinary specialization of a nonzero CM inverse limit and the ordinary limit of finite specializations differ; finite-stage base change cannot be silently interchanged with the infinite limit.",
        "residual": "Native comparison square, solid base change, A_inf derived/solid specialization-limit exchange and perfectoid descent; the post-crystalline finite-perfect theorem does not erase them.",
    },
}

clients = []
hard_gates = []
declaration_total = 0
for c in frozen["clients"]:
    client = c["client_id"]
    retrieval_name = client + "-reviewed-stdout.json"
    retrieval = read(retrieval_name)["result"]["reviewed_frontier"]
    assert retrieval["native_checker_calls"] == 0 and retrieval["automatic_promotions"] == 0
    assert len(retrieval["matches"]) == 4
    summaries = []
    for match in retrieval["matches"]:
        r = match["record"]
        assert r["native_ports"] == 0 and r["automatic_promotions"] == 0
        summaries.append(dict(id=match["id"], native_ports=r["native_ports"],
            authority=r.get("authority_class", r.get("authority")),
            statement=r.get("statement"), remaining_operand=r.get("remaining_operand"),
            actual_receiver=r.get("actual_receiver"), guards=r.get("guards", [])))
    local_gates = []
    for obligation in c["obligations"]:
        result_file = "type-" + obligation["id"] + "-stdout.json"
        result = read(result_file)["result"]
        assert result["matched_before_cap"] == len(result["matches"]) <= 4
        assert all(m["execution_binding_admitted_by_this_command"] is False for m in result["matches"])
        declaration_total += len(result["matches"])
        declarations = [{"id":m["declaration"]["id"],
                         "name":m["declaration"].get("name"),
                         "status":m["declaration"].get("status"),
                         "input_sorts":m["declaration"].get("input_sorts"),
                         "residual":m["declaration"].get("residual"),
                         "semantic_executable_historical":m["declaration"].get("semantic_executable"),
                         "execution_binding_admitted_by_this_command":False}
                        for m in result["matches"]]
        row = dict(client_id=client, obligation_id=obligation["id"],
            original_statement=obligation["statement"], expected_type=obligation["expected_type"],
            original_discharge_test=obligation["discharge_test"], status="unchanged-open",
            disposition="historical-declarations-without-current-execution-admission" if declarations
                        else "no-exact-declaration-in-pinned-grammar",
            matched_before_cap=result["matched_before_cap"], declarations=declarations,
            receiver_guards=c["type_guards"], evidence=pin(OUT / result_file),
            original_discharge_certificate_supplied=False, native_checker_calls=0,
            residual_before=next(r["ast"] for r in c["normalized_residuals"] if r["obligation_id"] == obligation["id"]),
            residual_after=next(r["ast"] for r in c["normalized_residuals"] if r["obligation_id"] == obligation["id"]),
            reopening="A new actual typed producer satisfying this original discharge test, with unchanged receiver guards, or a new exact receiver-local obstruction.",
            bounded_conclusion="Exact declaration inventory and displayed reviewed rows only. No complete native proof search was run; this is not a theorem of absence.",
            automatic_promotions=0)
        hard_gates.append(row)
        local_gates.append(obligation["id"])
    clients.append(dict(client_id=client, specification=c["specification"],
        spec_digest=c["spec_digest"], question=c["question"], query=c["retrieval_query"],
        baseline_digest=c["specification"]["sha256"], status="unchanged-open",
        sentinel_executed=True, retrieval=pin(OUT / retrieval_name),
        displayed_records=summaries, eligible_records=retrieval["eligible_records"],
        original_hard_gates=local_gates, normalized_residuals_unchanged=c["normalized_residuals"],
        hostile_controls=c["hostile_controls"], forbidden_relaxations=c["forbidden_relaxations"],
        deep_attack_trigger=False, deep_attack_performed=False,
        typed_followup_assessment=assessment[client], automatic_promotions=0))

assert len(hard_gates) == 15 and len({r["obligation_id"] for r in hard_gates}) == 15
assert declaration_total == 8
put("hard-gates-v1.json", dict(schema="Theory402OriginalBenchmarkGateDispositions-v1",
    campaign=402, original_gate_count=15, discharged=0, open=15, gates=hard_gates,
    automatic_promotions=0))

checks = []
for artifact in frozen["input_pins"] + frozen["snapshots"] + [c["specification"] for c in frozen["clients"]]:
    actual = pin(ROOT / artifact["path"])
    assert actual == artifact, artifact["path"]
    checks.append(dict(path=artifact["path"], sha256=artifact["sha256"], unchanged=True))
put("input-reverification-v1.json", dict(schema="Theory402BlindInputReverification-v1",
    observed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), checks=checks,
    checked=len(checks), automatic_promotions=0))

advisory = dict(schema="Theory402BlindBenchmarkAdvisory-v1", campaign=402,
    repository_commit=frozen["repository_commit"],
    question_seal=pin(OUT / "questions-seal-v1.json"), question_freeze=pin(OUT / "question-freeze-v1.json"),
    configuration=pin(OUT / "search-current-opening.json"), manual=pin(OUT / "search-manual-opening.md"),
    authority="fresh advisory sentinel; exact computational inventory and manual receiver-local compatibility assessment; no theorem promotion",
    clients=clients, hard_gate_dispositions=pin(OUT / "hard-gates-v1.json"),
    original_hard_gates=15, hard_discharges=0, unchanged_open_hard_gates=15,
    commands=pin(OUT / "commands-v1.json"),
    execution_summary=dict(successful_initial_commands=21, reviewed_queries=4,
        original_target_sort_queries=15, exact_declarations_returned=8,
        exact_target_sorts_with_matches=6, exact_target_sorts_without_matches=9,
        current_info_checks=1, native_positive_interface_controls=1,
        native_hostile_interface_controls=1, expected_hostile_exit_code=2,
        total_command_count=22, native_checker_calls=0, source_checker_calls=0,
        native_proof_searches=0, new_native_interfaces=0),
    native_interface_guard=dict(positive=pin(OUT / "native-euler-interface-stdout.json"),
        hostile=pin(OUT / "native-euler-sourcecard-hostile-command.json"),
        rejection=rejection, freeze=pin(OUT / "typed-followup-freeze-v1.json"),
        bounded_conclusion="The admitted Euler component recognizes its exact raw sort and rejects an identical payload labelled SourceCard before checker execution. Its unrelated arithmetic output does not satisfy any benchmark gate."),
    hypotheses=[dict(client_id=k, hypothesis=v["hypothesis"], falsifier=v["falsifier"], residual=v["residual"])
                for k,v in assessment.items()],
    source_visibility=dict(corpus_sources_read=False, literature_suggestions_read=False,
        campaign_expected_conclusions_read=False, successor_scope_read=False,
        prior_campaign_synthesis_files_read=False,
        engineering_only_after_question_freeze=pin(OUT / "engineering-visibility-v1.json"),
        additional_engineering_reads=["apoly/theory368_search.py", "apoly/theory367_interfaces.py",
            "apoly/theory368_live_search_current.py", "apoly/theory389_interval_native.py",
            "theory367-operational-contract-v2.json"],
        permitted_baseline_qualification=frozen["visibility"]["manual_exposure"]),
    no_change_receipts=dict(client_count=4, original_specifications_unchanged=True,
        evidence=pin(OUT / "input-reverification-v1.json")),
    limitations=["Reviewed retrieval is bounded to four displayed records per fresh query; full ordering is retained but not adjudicated wholesale.",
        "Grammar results are historical exact declarations. A semantic_executable flag admits no present native binding.",
        "The 15 original target types were all queried, but no original receiver inputs were manufactured and no exhaustive construction search was run.",
        "The permitted current manual and current qualified records expose predecessor mathematics; this is blind to the new Theory402 frontier, not to the published baseline.",
        "No external sources were read. Source-scoped statements embedded in existing qualified records retain their inherited authority."],
    recurrent_lane_disposition=dict(four_client_sentinel="ran", original_target_sort_sentinel="ran",
        native_boundary_control="ran", deep_attack="no new receiver-valid trigger in this bounded pass",
        literature="deferred until final blind seal", conditioned_halo="root-owned later comparison"),
    reopening_conditions=["New current grammar or native-interface admission changes an original target producer.",
        "An explicit original-receiver comparison map, coherence, descent or coefficient certificate becomes available.",
        "A receiver-local exact obstruction or changed guard invalidates an inherited candidate route."],
    automatic_promotions=0, atlas_mutated=False, grammar_mutated=False)
put("advisory-v1.json", advisory)
artifacts = [pin(p) for p in sorted(OUT.iterdir()) if p.is_file() and p.name != "manifest-v1.json"]
manifest = dict(schema="Theory402BlindBenchmarkSeal-v1", campaign=402,
    sealed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
    status="SEALED", repository_commit=frozen["repository_commit"],
    question_seal=pin(OUT / "questions-seal-v1.json"), advisory=pin(OUT / "advisory-v1.json"),
    hard_gates=pin(OUT / "hard-gates-v1.json"), artifacts=artifacts,
    artifact_count=len(artifacts), all_pin_paths="repository-relative",
    blind_to_new_frontier=True, sources_read_before_seal=False,
    executed_commands=22, all_four_clients_executed=True, original_gate_count=15,
    unchanged_open_gate_count=15, automatic_promotions=0,
    atlas_mutated=False, grammar_mutated=False)
put("manifest-v1.json", manifest)
for p in artifacts:
    assert pin(ROOT / p["path"]) == p
print(json.dumps(dict(manifest=pin(OUT / "manifest-v1.json"),
                     advisory=pin(OUT / "advisory-v1.json"), artifact_count=len(artifacts),
                     commands=22, open_gates=15, hard_discharges=0), indent=2))
