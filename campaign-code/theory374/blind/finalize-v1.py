#!/usr/bin/env python3
"""Advisory-only readout and self-excluding digest seal for the blind packet."""
from __future__ import annotations

from datetime import datetime, timezone
import json

from run_v1_loader import ROOT, OUT, reference, write


def main():
    if (OUT / "seal-v1.json").exists():
        raise RuntimeError("Blind packet already sealed; refuse mutation")
    plan = json.loads((OUT / "query-plan-v1.json").read_text())
    probes = json.loads((OUT / "actual-probes-v2.json").read_text())
    assert probes["all_probes_completed"] and probes["completed_count"] == 39
    by_id = {p["probe_id"]: p for p in probes["probes"]}
    clients = []
    all_native_absent = True
    all_written_empty = True
    for client in plan["clients"]:
        targets = []
        for target in client["targets"]:
            base = client["client_id"] + "--" + target["expected_type"]
            written_receipt = by_id[base + "--written"]
            native_receipt = by_id[base + "--native-output"]
            written_output = json.loads((ROOT / written_receipt["stdout"]["path"]).read_text())
            native_output = json.loads((ROOT / native_receipt["stdout"]["path"]).read_text())
            written = written_output["result"]["reviewed_frontier"]
            native = native_output["result"]
            assert written_output["automatic_promotions"] == native_output["automatic_promotions"] == 0
            assert written_output["atlas_mutated"] is False and native_output["atlas_mutated"] is False
            assert written["native_checker_calls"] == native["checker_calls"] == 0
            absent = not native["matched_interfaces"]
            empty = not written["eligible_records"]
            all_native_absent &= absent
            all_written_empty &= empty
            targets.append({"obligation_id": target["id"], "expected_type": target["expected_type"],
                "written_query": target["expected_type"], "written_eligible_records": written["eligible_records"],
                "written_library_records": written["library_records"], "written_display_limit": 1,
                "written_result": written_receipt["stdout"], "native_result": native_receipt["stdout"],
                "native_matched_interfaces": native["matched_interfaces"], "native_holes": native["holes"],
                "native_requests": native["requests"], "native_truncated": native["truncated"],
                "native_selector_display_limit": 64, "given_operands": [], "catalogue": False,
                "native_checker_calls": 0, "authority": "advisory exact pinned metadata checks",
                "feedback": "No exact registered native output and no literal reviewed written match under the stated bounds."
                  if absent and empty else "Inspect actual retained matches/holes; no mathematical discharge is assigned.",
                "hard_gate_discharge": False, "status": "open-with-no-blind-discharge"})
        clients.append({"client_id": client["client_id"], "spec_version": client["spec_version"],
            "baseline_specification": client["specification"], "status": "blind-sentinel-completed-open",
            "targets": targets, "guards": client["guards"], "forbidden_relaxations": client["forbidden_relaxations"],
            "residual_before": client["normalized_residuals"], "residual_after": client["normalized_residuals"],
            "residual_change": "none authorized by this sentinel", "deep_attack_trigger": False,
            "digest_preserving_receipt": True,
            "reopening_condition": "A new admissible exact output, native same-receiver inputs, strict guarded residual reduction, or an exact receiver-valid source theorem; main-agent adjudication remains required.",
            "falsifier": "An actual named discharge certificate satisfying every listed receiver, coefficient, grading, variance and native-realization test would overturn the no-discharge status."})
    hostile_receipt = by_id["orthogonal-source-card-nominal-hostile"]
    hostile = json.loads((ROOT / hostile_receipt["stdout"]["path"]).read_text())
    assert hostile["nominal_admission"]["status"] == "rejected"
    assert hostile["empty_registry_public_owner_proposal"]["translation"]["status"] == "unresolved-input"
    pins = json.loads((OUT / "frozen-inputs-v1.json").read_text())
    for pin in pins["pins"]:
        assert reference(ROOT / pin["frozen"]["path"])["sha256"] == pin["original"]["sha256"]
    advisory = {"schema": "Theory374BlindSentinelAdvisory-v1", "campaign": 374,
        "role": "fresh blind all-four sentinel plus orthogonal nominal guard skeptic",
        "completed_utc": datetime.now(timezone.utc).isoformat(), "repository_commit": plan["repository_commit"],
        "configuration": plan["configuration"], "frozen_inputs": reference(OUT / "frozen-inputs-v1.json"),
        "query_plan": reference(OUT / "query-plan-v1.json"), "query_plan_revision": reference(OUT / "query-plan-v2.json"),
        "actual_probes": reference(OUT / "actual-probes-v2.json"), "all4_status": "all-four-cheap-blind-sentinels-completed",
        "clients": clients, "all19_exact_native_outputs_absent": all_native_absent,
        "all19_exact_written_queries_empty": all_written_empty, "hard_obligations_checked": 15,
        "hard_discharges": [], "all15_hard_gates_remain_open": True,
        "orthogonal_nominal_hostile": {"output": hostile_receipt["stdout"],
            "admission": hostile["nominal_admission"],
            "proposal_translation": hostile["empty_registry_public_owner_proposal"]["translation"],
            "bounded_conclusion": "Self-declared SourceCard metadata does not pass current raw-sort admission; an absent named occurrence does not bind a marked-moment native interface.",
            "non_claim": "No payload execution, construction impossibility, or deeper geometric obstruction follows."},
        "question_proposal_probe_feedback": "query-plan-v1/v2 lists exact questions/selectors; actual-probes-v2 freezes actual CLI/public API probes; per-target feedback and unchanged residuals appear here.",
        "bounds": {"reviewed_written_library_records": 298, "written_literal_queries": 19, "written_display_limit": 1,
            "exact_native_output_sort_selectors": 19, "native_selector_display_limit": 64,
            "given_operands": [], "catalogue": False, "native_checker_calls": 0, "native_execution": False,
            "completed_native_owner_initializations": 3, "cancelled_native_owner_initialization_attempts": 2,
            "shared_owner_boot": reference(OUT / "batch-owner-v2.json"), "deep_attack": False},
        "authority_boundary": "This is an advisory baseline packet. Literal retrieval and exact registered-sort absence neither prove a theorem nor establish a broad mathematical no-path result. Only main-agent receiver-local adjudication can change authority.",
        "guards": "All per-client coefficient, domain, branch, grading, receiver and variance guards are preserved verbatim; effectivity, functoriality, native realization and completeness are not inferred from metadata.",
        "non_claims": ["No campaign frontier was compared; this is the pre-frontier blind baseline.",
            "Literal empty written results do not exclude relevant records under different wording or types.",
            "Empty operands expose no executable receiver-local construction and do not exclude routes with supplied native inputs.",
            "The nominal hostile rejection is a boundary check, not a mathematical proof about the marked-moment receiver.",
            "No standing hard gate, broad parent, ontology, atlas, grammar or ledger is closed or mutated."],
        "blindness": {"campaign_conclusions_read": False, "campaign_frontier_read": False,
            "campaign_source_suggestions_received": False, "manual_source_corpus_reads": False,
            "literature_federation_queried": False, "source_management": False,
            "backend_dependency_verification": "The documented/current owner verifies repository dependencies internally; no source-corpus mathematical reading or corpus query was performed.",
            "old_mathematical_replay": False},
        "automatic_promotions": 0, "atlas_mutated": False, "grammar_mutated": False,
        "ledger_mutated": False, "commits_created": False}
    write(OUT / "advisory-v1.json", advisory)
    files = [reference(path) for path in sorted(OUT.rglob("*")) if path.is_file() and path.name != "seal-v1.json"]
    seal = {"schema": "Theory374BlindSeal-v1", "campaign": 374, "role_complete": True,
        "sealed_utc": datetime.now(timezone.utc).isoformat(), "repository_commit": plan["repository_commit"],
        "advisory": reference(OUT / "advisory-v1.json"), "file_count": len(files), "files": files,
        "coverage": "All packet files except this self-referential seal; its actual bytes/digest are reported externally to the main agent.",
        "automatic_promotions": 0, "campaign_frontier_or_conclusions_read_before_seal": False}
    write(OUT / "seal-v1.json", seal)
    print(json.dumps({"seal": reference(OUT / "seal-v1.json"), "all4_status": advisory["all4_status"],
                      "all15_hard_gates_remain_open": True, "all19_native_outputs_absent": all_native_absent,
                      "all19_written_queries_empty": all_written_empty}, sort_keys=True))


if __name__ == "__main__":
    main()
