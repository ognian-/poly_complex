"""Package lossless advisory343 contacts and operational limits for root."""
from __future__ import annotations

import json
import subprocess
import sys
from collections import Counter
from theory344_exploration import ROOT, DECK, ARMS, emit, file_digest, load_deck, timestamp


def package():
    from theory323_source_index import ManagedChartDriver
    deck = load_deck()
    initial_path = "theory344-exploration-initial-results.json"
    issuance_path = "theory344-exploration-followup-issuance.json"
    followup_path = "theory344-exploration-followup-results.json"
    initial = json.loads((ROOT / initial_path).read_text())
    issuance = json.loads((ROOT / issuance_path).read_text())
    followup = json.loads((ROOT / followup_path).read_text())
    questions = {q["id"]: q for q in deck["questions"]}
    queries = {q["id"]: q for q in initial["queries"]}
    config = json.loads((ROOT / deck["configuration"]).read_text())
    driver = ManagedChartDriver(ROOT, config["data"]["atlas"])
    namespace = []
    try:
        for job in issuance["chart_requests"]:
            channels = [[{"id": rid, "materialized_atlas_id": driver._exists(rid)}
                         for rid in channel] for channel in job["request"]["channels"]]
            namespace.append({"question": job["question"], "arm": job["arm"],
                              "channels": channels,
                              "every_role_channel_has_materialized_seed": all(
                                  any(row["materialized_atlas_id"] for row in channel)
                                  for channel in channels)})
    finally:
        driver.close()
    emit("theory344-exploration-namespace-audit.json", {
        "schema": "Theory344DeclarationAtlasNamespaceAudit-v1", "issued": timestamp(),
        "atlas_manifest": config["data"]["atlas"], "rows": namespace,
        "method": "read-only ManagedChartDriver._exists;no search rerun",
        "conclusion": "Grammar/coordinate declarations are separate from atlas-node addresses. V3 channels can act as lexical tokens even when a requested ID is not a materialized atlas seed. Multi_input and seeded flags do not certify coinput role or native construction.",
        "automatic_promotions": 0, "native_checker_calls": 0})
    cards = []
    for gate in issuance["source_inspections"]:
        qid = gate["question"]
        query = queries[qid]
        for arm, key, family_key in ((ARMS[0], "role_exact_records", "role_families"),
                                    (ARMS[1], "generic_exact_records", None)):
            records = gate[key]
            ids = [record["id"] for record in records]
            contacts = [row for row in query["arms"][arm]["displayed"]
                        if row["card"]["id"] in ids]
            passages = [source for source in issuance["exact_primary_passages"]
                        if source["question"] == qid and source["arm"] == arm]
            source_baseline_checks = []
            for record in records:
                pointer = record["source_pointer"]
                path = pointer["source"]
                raw = (ROOT / path).read_bytes()
                baseline = subprocess.run(["git", "show", deck["baseline_commit"] + ":" + path],
                                          cwd=ROOT, capture_output=True, check=True).stdout
                if raw != baseline:
                    raise ValueError("source changed from baseline: " + path)
                source_baseline_checks.append({"path": path, "sha256": file_digest(path),
                                               "baseline_identical": True})
            context_debt = []
            if qid in ("E7", "E8"):
                context_debt.append("The generic sketch's unsupplied hole axes retain its source-side coefficient/context. They are only question placeholders, not correctly refined inhabited Q-correspondence/projective ports. Root must reject native reuse and require separately addressed source/target coefficient, branch, grading and actual comparison-map dependencies.")
            cards.append({"id": "T344-EC-" + qid + ("-role" if arm == ARMS[0] else "-generic"),
                "question": qid, "arm": arm, "original_question": questions[qid]["question"],
                "record_ids": ids, "exact_records": records,
                "exact_returned_contacts": contacts, "exact_source_passages": passages,
                "source_baseline_checks": source_baseline_checks,
                "hypothesis_or_obstacle": gate["note"] if arm == ARMS[0] else
                    "Generic guard words returned these lexical contacts. Their operative receiver must be checked independently; lexical guards do not supply the requested native move.",
                "family": gate[family_key] if family_key else ["unattested-lexical-contact"],
                "authority": "advisory exact-source declaration or guarded research question",
                "first_origin": {"kind": "prospective search contact after exploration release",
                                 "event_time": query["event_time"],
                                 "historical_source_authority_unchanged": True},
                "guards": questions[qid]["guards"],
                "native_inputs": questions[qid]["seed_ids"],
                "missing_inputs": next(x["missing_ports"] for x in
                    json.loads((ROOT / "theory344-exploration-followup-spec.json").read_text())["sketches"]
                    if x["question"] == qid),
                "source_target_context_debt": context_debt,
                "decisive_test": questions[qid]["cheap_test"],
                "outcome_effect": "An exact compatible witness enables only its typed local route; a falsifier narrows or rejects the specified producer; unavailable source or absent port remains debt; budget stop is bounded.",
                "residual": gate["status"] if arm == ARMS[0] else "source-role-unattested;no native binding",
                "reopening": questions[qid]["reopening"],
                "root_adjudication": "pending;root alone may admit mathematics",
                "automatic_promotions": 0, "native_checker_calls": 0})
    if len(cards) > deck["budgets"]["root_review_portfolio_cap"]:
        raise ValueError("portfolio cap exceeded")
    emit("theory344-exploration-portfolio.json", {
        "schema": "Theory344SourceCompleteAdvisoryPortfolio-v1", "issued": timestamp(),
        "baseline_commit": deck["baseline_commit"], "exploration_release_commit": "28dc03071",
        "deck_sha256": file_digest(DECK),
        "initial_results": {"path": initial_path, "sha256": file_digest(initial_path)},
        "followup_results": {"path": followup_path, "sha256": file_digest(followup_path)},
        "cards": cards, "cap": 16, "hydrated_raw_declarations": len(initial["exact_returned_payloads"]),
        "selection_disclosure": "Four displayed cards use deterministic returned-rank interleave, reviewed-role then metadata at each rank;full raw arms remain frozen. Source-role followups inspect at most two selected declarations within that display. Generic lexical channels use its first two. This authored, nonblind comparison is not an isolated ranking-algorithm test.",
        "namespace_audit": "theory344-exploration-namespace-audit.json",
        "diagnostic": "theory344-exploration-diagnostic-results.json",
        "chronology": "Deck follows separate native release but precedes this explorer's search and native344 exposure;no future344 source consulted. Historical/source-first mechanisms remain historical, and diagnostic108-seam recovery is not a new theorem origin.",
        "authority": "candidate/source-scoped/computational classes remain separate;no native promotion",
        "automatic_promotions": 0, "native_checker_calls": 0,
        "future344_native_sources_consulted": [], "corpus_mirror_reads": 0})
    test_command = [sys.executable, "-m", "unittest", "discover", "-s", str(ROOT / "tests"),
                    "-p", "test_theory344_exploration.py", "-v"]
    tests = subprocess.run(test_command, cwd=ROOT, capture_output=True, text=True)
    info_command = [sys.executable, str(ROOT / "apoly/theory343_search.py"), "--config",
                    str(ROOT / deck["configuration"]), "info"]
    info = subprocess.run(info_command, cwd=ROOT, capture_output=True, text=True)
    counts = Counter({"metadata_queries": 16, "unseeded_v3_charts": 8,
                      "source_role_hop2_chart_attempts": 2, "generic_hop2_charts": 8,
                      "partial_sketches": len(followup["sketches"]),
                      "feedback_rounds": len(followup["feedback"]["rounds"]),
                      "feedback_question_candidates": len(followup["feedback"]["candidates"]),
                      "real_finite_diagnostics": 1, "root_cards": len(cards)})
    emit("theory344-exploration-operational-receipt.json", {
        "schema": "Theory344ExplorationOperationalReceipt-v1", "services_executed": dict(counts),
        "tests": {"command": test_command, "exit_code": tests.returncode,
                  "stdout": tests.stdout, "stderr": tests.stderr},
        "actual_cli_info": {"command": info_command, "exit_code": info.returncode,
                            "stdout": info.stdout, "stderr": info.stderr},
        "code_pins": {path: file_digest(path) for path in
            ("apoly/theory344_exploration.py", "apoly/theory344_exploration_followup.py",
             "apoly/theory344_exploration_diagnostic.py", "apoly/theory344_exploration_package.py",
             "tests/test_theory344_exploration.py")},
        "preserved_operational_failures": [
            {"phase": "followup prepare", "error": "invalid source passage:theory316-hom.md", "correction": "end35 corrected to actual end34 before issuance;no search call or receipt created"},
            {"phase": "first focused tests", "error": "wrong-sort target with unrelated supplied seed yields absent-producer hole,not hard binding rejection", "correction": "test now distinguishes other-sort absence from same-sort coefficient hard mismatch;original followup output preserved"}],
        "named_hostile_slot_interpretation_correction": "The persisted hostile_wrong_supplied_sort_coefficient slot is actually no-visible-constructor-or-seed with zero bound leaves and no hard rejection. Do not count it as incompatible supplied binding. Focused test separately verifies a same-sort wrong-coefficient hard unification rejection.",
        "native_target_context_debt": "E7/E8 question-placeholder holes are not refined inhabited Q native ports;root must reject native reuse pending explicit source/target maps and guards.",
        "spectral_outer_loop": "not run;real standalone committed graph diagnostic ran;stub never used",
        "learned_training": "off;root owns grouped trajectory-policy evaluation",
        "corpus_mirror_reads": 0, "canonical_atlas_mutations": 0,
        "canonical_grammar_mutations": 0, "automatic_promotions": 0,
        "native_checker_calls": 0, "future344_visibility": False})
    if tests.returncode or info.returncode:
        raise ValueError("operational failure;lossless receipt preserved")


if __name__ == "__main__":
    package()
