#!/usr/bin/env python3
"""Seal main-authorized cheap sentinels with honest native budget omissions."""
from datetime import datetime, timezone
import json
import shutil

from theory261_search import ObjectRegistry, ResolutionError
from run_v1_loader import ROOT, OUT, reference, write


def main():
    if (OUT / "seal-v1.json").exists():
        raise RuntimeError("Packet already sealed; refuse overwrite")
    plan = json.loads((OUT / "query-plan-v1.json").read_text())
    owner = json.loads((OUT / "batch-owner-v2.json").read_text())
    completed = {}
    for directory in sorted((OUT / "probes").iterdir()):
        receipts = sorted(directory.glob("receipt-v*.json"))
        if receipts:
            receipt = json.loads(receipts[-1].read_text())
            assert reference(ROOT / receipt["stdout"]["path"]) == receipt["stdout"]
            completed[receipt["probe_id"]] = receipt
    guard_sources = []
    for path in ("apoly/theory261_search.py", "apoly/theory258_constructors.py"):
        target = OUT / "frozen" / path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / path, target)
        guard_sources.append({"original": reference(ROOT / path), "frozen": reference(target)})
    hostile_id = "orthogonal-source-card-nominal-hostile"
    supplied = json.loads((OUT / "inputs/orthogonal-source-card-given-v1.json").read_text())
    registry_sorts = owner["registry_snapshot"]["raw_types"]
    try:
        ObjectRegistry(supplied, extra_raw_types=registry_sorts)
        admission = {"status": "unexpectedly-admitted"}
    except ValueError as error:
        admission = {"status": "rejected", "reason": str(error)}
    assert admission["status"] == "rejected"
    registry = ObjectRegistry([], extra_raw_types=registry_sorts)
    assert registry.snapshot() == owner["registry_snapshot"]
    assert registry.digest == owner["registry_digest"]
    try:
        registry.resolve("orthogonal-source-card")
        resolution = {"status": "unexpectedly-resolved"}
    except ResolutionError as error:
        resolution = {"status": error.status, "reason": str(error)}
    assert resolution["status"] == "unresolved-input"
    directory = OUT / "probes" / hostile_id
    hostile = {"schema": "Theory374OrthogonalNominalHostile-v3", "given": supplied,
        "current_verified_registry": reference(OUT / "batch-owner-v2.json"), "guard_source_pins": guard_sources,
        "nominal_admission": admission, "empty_registry_name_resolution": resolution,
        "registry_snapshot_equal_to_verified_current_owner": True,
        "public_api": "ObjectRegistry(given, extra_raw_types=verified_current_raw_types); ObjectRegistry.resolve(name)",
        "bounded_conclusion": "A SourceCard with a self-declared input/output sort and semantic_executable=true is rejected at current raw-sort admission; its absent name does not resolve in the empty supplied registry.",
        "non_claim": "No native interface was bound or executed, and no payload or geometric theorem was tested.",
        "native_checker_calls": 0, "native_execution": False, "automatic_promotions": 0, "atlas_mutated": False}
    write(directory / "stdout.json", hostile)
    (directory / "stderr.txt").write_text("")
    hostile_receipt = {"schema": "Theory374BlindActualProbe-v3", "probe_id": hostile_id,
        "kind": "nominal-input-guard-hostile", "execution": "pinned-public-registry-guards-with-exact-verified-owner-raw-sort-snapshot",
        "returncode": 0, "stdout": reference(directory / "stdout.json"), "stderr": reference(directory / "stderr.txt"),
        "native_checker_calls": 0, "automatic_promotions": 0}
    write(directory / "receipt-v3.json", hostile_receipt)
    completed[hostile_id] = hostile_receipt
    omitted = [p for p in plan["probes"] if p["probe_id"] not in completed]
    assert all(p["kind"] == "exact-native-output-sort-selector" for p in omitted)
    write(OUT / "query-plan-v3.json", {"schema": "Theory374BlindCheapBudgetPlan-v3",
        "previous_plan": reference(OUT / "query-plan-v2.json"), "native_cutoff": reference(OUT / "native-budget-cutoff-v1.json"),
        "reason": "Main-agent-authorized bounded native sampling plus all-four exact written sentinels; expensive repeated empty-output verification supplies no typed deep trigger.",
        "completed_probe_ids": sorted(completed), "omitted_native_selectors": omitted,
        "omitted_selectors_are_not_negative_results": True,
        "orthogonal_guard_revision": "Public current raw-sort admission and name-resolution checks using the exact verified owner registry snapshot; no additional owner startup or native execution.",
        "automatic_promotions": 0})
    actual = {"schema": "Theory374BlindActualProbes-v3", "probes": [completed[k] for k in sorted(completed)],
        "completed_count": len(completed), "original_planned_count": len(plan["probes"]),
        "all_four_written_sentinels_completed": True, "native_selector_count": sum(p["kind"] == "exact-native-output-sort-selector" for p in completed.values()),
        "omitted_native_selector_count": len(omitted), "omitted_native_selectors": omitted,
        "completed_native_owner_initializations": 3, "cancelled_native_owner_initialization_attempts": 2,
        "shared_owner_boot": reference(OUT / "batch-owner-v2.json"), "native_checker_calls": 0,
        "native_execution": False, "automatic_promotions": 0}
    write(OUT / "actual-probes-v3.json", actual)
    clients = []
    native_absent = True
    written_empty = True
    for client in plan["clients"]:
        targets = []
        for target in client["targets"]:
            base = client["client_id"] + "--" + target["expected_type"]
            w = completed[base + "--written"]
            written_output = json.loads((ROOT / w["stdout"]["path"]).read_text())
            written = written_output["result"]["reviewed_frontier"]
            assert written["native_checker_calls"] == 0 and not written_output["atlas_mutated"]
            written_empty &= written["eligible_records"] == 0
            feedback = {"obligation_id": target["id"], "expected_type": target["expected_type"],
                "written_query": target["expected_type"], "written_eligible_records": written["eligible_records"],
                "written_library_records": written["library_records"], "written_display_limit": 1,
                "written_result": w["stdout"], "native_checker_calls": 0,
                "hard_gate_discharge": False, "status": "open-with-no-blind-discharge"}
            if base + "--native-output" in completed:
                n = completed[base + "--native-output"]
                native_output = json.loads((ROOT / n["stdout"]["path"]).read_text())
                native = native_output["result"]
                assert native["checker_calls"] == 0 and not native_output["atlas_mutated"]
                native_absent &= not native["matched_interfaces"]
                feedback.update(native_selector_status="completed", native_result=n["stdout"],
                    native_matched_interfaces=native["matched_interfaces"], native_holes=native["holes"],
                    native_requests=native["requests"], native_truncated=native["truncated"],
                    native_selector_display_limit=64, given_operands=[], catalogue=False,
                    feedback="No exact registered native output and no literal reviewed written match under stated bounds.")
            else:
                feedback.update(native_selector_status="not-completed-under-cheap-native-budget", native_result=None,
                    feedback="Written literal query completed; this native output-sort selector is explicitly untested. No native no-path or absence result is assigned.")
            targets.append(feedback)
        clients.append({"client_id": client["client_id"], "spec_version": client["spec_version"],
            "baseline_specification": client["specification"], "status": "cheap-blind-sentinel-completed-open",
            "targets": targets, "guards": client["guards"], "forbidden_relaxations": client["forbidden_relaxations"],
            "residual_before": client["normalized_residuals"], "residual_after": client["normalized_residuals"],
            "residual_change": "none authorized by this sentinel", "detected_deep_attack_trigger": False,
            "trigger_bound": "Only the completed literal written queries and native selectors were examined.",
            "digest_preserving_receipt": True,
            "reopening_condition": "An admissible new exact output, supplied same-receiver native operands, strict guarded residual reduction, exact obstruction or receiver-valid source theorem; omitted native sorts may be checked if a typed trigger arises.",
            "falsifier": "An actual named discharge certificate satisfying every receiver, coefficient, grading, variance and native-realization test would overturn the no-discharge status."})
    frozen = json.loads((OUT / "frozen-inputs-v1.json").read_text())
    for pin in frozen["pins"]:
        assert reference(ROOT / pin["frozen"]["path"])["sha256"] == pin["original"]["sha256"]
    advisory = {"schema": "Theory374BlindSentinelAdvisory-v1", "campaign": 374,
        "role": "fresh blind all-four sentinel plus orthogonal nominal guard skeptic",
        "completed_utc": datetime.now(timezone.utc).isoformat(), "repository_commit": plan["repository_commit"],
        "configuration": plan["configuration"], "frozen_inputs": reference(OUT / "frozen-inputs-v1.json"),
        "query_plan": reference(OUT / "query-plan-v1.json"), "query_plan_revision": reference(OUT / "query-plan-v3.json"),
        "actual_probes": reference(OUT / "actual-probes-v3.json"),
        "all4_status": "all-four-cheap-blind-sentinels-completed-with-qualified-native-budget", "clients": clients,
        "all_completed_native_outputs_absent": native_absent, "all19_exact_written_queries_empty": written_empty,
        "native_selectors_completed": actual["native_selector_count"], "native_selectors_omitted": len(omitted),
        "omitted_native_output_sorts": [p["expected_type"] for p in omitted],
        "hard_obligations_written_checked": 15, "hard_discharges": [], "all15_hard_gates_remain_open": True,
        "orthogonal_nominal_hostile": {"output": hostile_receipt["stdout"], "admission": admission, "name_resolution": resolution},
        "question_proposal_probe_feedback": "query-plan-v1/v2/v3 preserves exact questions/selectors and budget changes; actual-probes-v3 freezes actual probes and explicit omissions; per-target feedback and unchanged residuals appear here.",
        "bounds": {"reviewed_written_library_records": 298, "written_literal_queries": 19, "written_display_limit": 1,
            "native_selectors_completed": actual["native_selector_count"], "native_selectors_omitted": len(omitted),
            "native_selector_display_limit": 64, "given_operands": [], "catalogue": False,
            "native_checker_calls": 0, "native_execution": False, "completed_native_owner_initializations": 3,
            "cancelled_native_owner_initialization_attempts": 2, "shared_owner_boot": reference(OUT / "batch-owner-v2.json"),
            "deep_attack": False, "readiness": "proposal/execution/promotion separation retained"},
        "authority_boundary": "Advisory baseline packet. Literal retrieval and completed exact registered-sort absence neither prove a theorem nor establish a broad mathematical no-path result. Untested native sorts have no negative result. Only main-agent receiver-local adjudication can change authority.",
        "guards": "All per-client coefficient, domain, branch, grading, receiver and variance guards are preserved verbatim; effectivity, functoriality, native realization and completeness are not inferred from metadata.",
        "non_claims": ["No campaign frontier was compared; this is the pre-frontier blind baseline.",
            "Literal empty written results do not exclude relevant records under other wording or types.",
            "Native selectors omitted under the cheap budget are untested.",
            "Empty operands expose no executable receiver-local construction and do not exclude routes with supplied native inputs.",
            "The nominal hostile rejection is a public registry boundary check, not a payload or geometric proof.",
            "No standing hard gate, broad parent, ontology, atlas, grammar or ledger is closed or mutated."],
        "blindness": {"campaign_conclusions_read": False, "campaign_frontier_read": False,
            "campaign_source_suggestions_received": False, "manual_source_corpus_reads": False,
            "literature_federation_queried": False, "source_management": False,
            "backend_dependency_verification": "The documented/current owner verifies repository dependencies internally; no manual source-corpus reading or corpus mathematical query was performed.",
            "old_mathematical_replay": False}, "automatic_promotions": 0, "atlas_mutated": False,
        "grammar_mutated": False, "ledger_mutated": False, "commits_created": False}
    write(OUT / "advisory-v1.json", advisory)
    files = [reference(path) for path in sorted(OUT.rglob("*")) if path.is_file() and path.name != "seal-v1.json"]
    write(OUT / "seal-v1.json", {"schema": "Theory374BlindSeal-v1", "campaign": 374,
        "role_complete": True, "sealed_utc": datetime.now(timezone.utc).isoformat(),
        "repository_commit": plan["repository_commit"], "advisory": reference(OUT / "advisory-v1.json"),
        "file_count": len(files), "files": files,
        "coverage": "All packet files except this self-referential seal; its actual bytes/digest are reported externally to the main agent.",
        "automatic_promotions": 0, "campaign_frontier_or_conclusions_read_before_seal": False})
    print(json.dumps({"seal": reference(OUT / "seal-v1.json"), "all4_status": advisory["all4_status"],
        "native_selectors_completed": actual["native_selector_count"], "native_selectors_omitted": len(omitted),
        "all15_hard_gates_remain_open": True}, sort_keys=True))


if __name__ == "__main__":
    main()
