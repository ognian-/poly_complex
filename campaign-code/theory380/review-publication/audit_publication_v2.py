#!/usr/bin/env python3
"""Append the reviewed successor-portfolio check to the frozen v1 audit."""
import audit_publication_v1 as audit

base_continuity_checks = audit.continuity_checks


def continuity_checks(a):
    base_continuity_checks(a)
    path = audit.D + "root/successor-test-portfolio-v1.json"
    portfolio = audit.read(path)
    successor = audit.read("planning/after-theory380/scope-v1.json")
    a.check("successor_test_portfolio_exact_pin", successor["root_theory380_successor_test_portfolio"] == audit.pin(path))
    a.check("successor_test_portfolio_root_authority", portfolio["root_adjudicated"] is True and portfolio["adjudicated_by"] == "root" and portfolio["automatic_promotions"] == 0)
    a.check("successor_test_portfolio_conserves_all_other_obligations", portfolio["all_other_literal_obligations_remain_mandatory"] is True and portfolio["sequencing_is_not_scope_reduction"] is True and portfolio["whole_binding_closures"] == 0 and portfolio["new_facet_ids"] == portfolio["new_parent_ids"] == [])
    records = audit.read("atlas-deltas/theory380/reviewed-records-v1.json")["records"]
    ids = {r["id"] for r in records}
    tests = portfolio["tests"]
    operative = {tuple(pair) for pair in audit.read(successor["operative_binding_view"]["path"])["operative_pairs"]}
    targets = {(b["commitment_id"], b["facet_id"]) for t in tests for b in t["existing_bindings"]}
    a.check("successor_test_portfolio_consumes_all_admitted_clauses", {rid for t in tests for rid in t["consumes_record_ids"]} == ids and portfolio["current_admitted_records"] == audit.pin(audit.D + "root/selected-records-input-v1.json"))
    a.check("successor_test_portfolio_all_targets_still_operative", targets <= operative and all(t["existing_bindings"] for t in tests))
    a.check("successor_tests_are_unexecuted_guarded_attempts", all(t["status"] == "advisory-next-attempt-not-executed" and t["automatic_promotions"] == 0 and t["broader_parents_remain_open"] is True and t["completed_clauses_are_inputs"] is True and t["review_qualifications_override_unqualified_primary_or_draft_wording"] is True and t["experiment"] and t["hostile_controls"] and t["missing_producer_and_reopening_trigger"] for t in tests))
    a.check("successor_portfolio_adopts_exact_advisory_test_array", tests == audit.read(portfolio["advisory_input"]["path"])["tests"])
    a.pins(portfolio, "successor_test_portfolio")


audit.continuity_checks = continuity_checks

if __name__ == "__main__":
    raise SystemExit(audit.main())
