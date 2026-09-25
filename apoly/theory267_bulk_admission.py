"""Draft fail-closed publisher; only explicit main decisions authorize a merge.

No default decision, template acceptance, source pin, or probe count authorizes
admission. Run without --write to validate a main-authored decision document.
This helper is not an author of that document and must not generate it.
"""
from __future__ import annotations

import argparse
from collections import Counter
import gzip
import hashlib
import json

from theory257_adjudication import ROOT, canonical, digest, file_sha, install, json_data
from theory257_role_kernels import SnapshotSources
import theory267_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import (
    BASELINE, MANIFEST, RECORDS, PROBE, CHECKS, EXCEPTIONS,
    read_json, read_gzip, selected,
)

MAIN = "theory267-bulk-adjudication.json"
SOURCE_REVIEW = "theory267-bulk-source-review.json"
OLD = "adjudication/theory266/operational-records-v1.jsonl.gz"
DELTA = "adjudication/theory267/new-reviewed-records-v1.jsonl.gz"
REGISTRY = "adjudication/theory267/operational-records-v1.jsonl.gz"
COVERAGE = "adjudication/theory267/coverage-v1.json"
ADMIT = {"supported-source-role", "understood-open-role", "rejected-source-binding", "rejected-source-interpretation"}
DECISIONS = ADMIT | {"withheld"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def verify_pins(pins):
    reader = SnapshotSources()
    for path, sha in pins.items():
        actual = hashlib.sha256(reader._read(path)).hexdigest() if path.startswith("git:") else file_sha(ROOT / path)
        require(actual == sha, "changed pin: " + path)


def verify_source_review(packet):
    """Check dependencies inside the main-pinned advisory, not just its bytes."""
    require(packet.get("schema") == "Theory267SourceRoleReviewSynthesis-v1",
            "wrong source-review schema")
    require(packet.get("baseline_commit") == BASELINE, "source-review baseline mismatch")
    for key in ("input_pins", "code_pins", "source_contract_pins", "additional_source_pins"):
        pins = packet.get(key)
        require(isinstance(pins, dict) and bool(pins), "missing source-review pin map: " + key)
        verify_pins(pins)


def decision_contract(decision):
    require(decision.get("decision") in DECISIONS, "missing or unknown main decision")
    require(isinstance(decision.get("argument"), str) and decision["argument"].strip(), "missing main source-role argument")
    require(isinstance(decision.get("retained_debt"), list) and decision["retained_debt"], "missing retained debt")
    if decision["decision"] in ADMIT:
        require(isinstance(decision.get("relation_role"), str) and decision["relation_role"].strip(), "missing interpreted relation role")
    require(decision.get("mathematical_claim_verified", False) is False, "bulk cannot certify mathematical claims")
    require(decision.get("executable", False) is False, "bulk cannot add executable bindings")
    require(type(decision.get("automatic_promotions", 0)) is int and decision.get("automatic_promotions", 0) == 0, "automatic promotion forbidden")


def assign(cfg, checks, exception_ids, observer_ids, all_ids):
    """Resolve explicit group decisions without creating or inferring any."""
    required_kernels = {r.get("kernel_id", "role-rejection") for r in checks.values()}
    families = {}
    for decision in cfg["family_decisions"]:
        decision_contract(decision)
        keys = decision.get("kernel_ids")
        require(isinstance(keys, list) and keys and len(keys) == len(set(keys)), "family must name unique exact kernels")
        for kernel in keys:
            require(kernel in required_kernels and kernel not in families, "unknown or duplicate main family kernel: " + str(kernel))
            families[kernel] = decision
    require(set(families) == required_kernels, "main family decision coverage incomplete")
    explicit = {}
    for decision in cfg["explicit_decisions"]:
        decision_contract(decision)
        ids = decision.get("record_ids")
        require(isinstance(ids, list) and ids and len(ids) == len(set(ids)), "explicit decision needs unique exact record IDs")
        for rid in ids:
            require(rid in all_ids and rid not in explicit, "unknown or duplicated explicit ID: " + str(rid))
            explicit[rid] = decision
    require(exception_ids | observer_ids <= set(explicit), "every exception and observer needs an explicit main decision")
    assignments = {rid: (families[row.get("kernel_id", "role-rejection")], "main-family-adjudication") for rid, row in checks.items()}
    assignments.update({rid: (decision, "main-explicit-source-role-adjudication") for rid, decision in explicit.items()})
    require(set(assignments) == all_ids, "main decision partition does not equal frozen selection")
    return assignments


def enforce_synthesized_rejections(assignments, source_review, all_ids):
    """A frozen address rejection cannot silently become a positive role.

    Changing the source binding requires a new pinned source/adjudication
    delta. Within this frozen frame the main may reject it or withhold it,
    but neither a family default nor an explicit positive override repairs
    the addressed occurrence.
    """
    records = (source_review.get("strict_address_rejections", []) +
               source_review.get("additional_exception_address_rejections", []))
    ids = [row["record_id"] for row in records]
    count = source_review.get("source_binding_rejection_count")
    require(type(count) is int and count >= 0 and len(ids) == count,
            "synthesized rejection census mismatch")
    require(len(ids) == len(set(ids)) and set(ids) <= all_ids,
            "unknown or duplicate synthesized rejection ID")
    for rid in ids:
        require(assignments[rid][0]["decision"] in {"rejected-source-binding", "withheld"},
                "frozen source-binding rejection admitted positively: " + rid)


def supplements(byid, expected_ids):
    """Carry exact reviewed meanings and locators; validate their dependencies."""
    packets = [
        ("theory267-bulk-exception-review-v2.json", None),
        ("theory267-bulk-coordinate-review.json", "adjudication/theory267/coordinate-role-decisions-v1.jsonl.gz"),
        ("theory267-bulk-residual-review.json", "adjudication/theory267/residual-rule-checks-v1.jsonl.gz"),
        ("adjudication/theory267/residual-tail-v1.json", None),
    ]
    output = {}
    for path, ledger in packets:
        packet = read_json(path)
        for key in ("source_pins", "code_pins", "argument_pins", "input_pins", "projection_pins", "source_contract_pins"):
            if key in packet: verify_pins(packet[key])
        if "argument" in packet:
            ref=packet["argument"]; verify_pins({ref["path"]:ref["sha256"]})
        if ledger:
            require(file_sha(ROOT/ledger)==packet.get("decision_records_sha256",packet.get("records_sha256")),"supplement ledger changed")
        rows=read_gzip(ledger) if ledger else packet["records"]
        for row in rows:
            rid=row["record_id"]
            require(rid in expected_ids and rid not in output,"unexpected/duplicate supplement")
            require(row["payload_sha256"]==byid[rid]["payload_sha256"] and
                    row["selected_payload"]==byid[rid]["payload"],"supplement payload changed")
            require(row.get("automatic_promotions")==0 and row.get("mathematical_claim_verified") is False,
                    "supplement widened mathematical authority")
            refs=row.get("support_sources",[])
            verify_pins({r["path"]:r["sha256"] for r in refs})
            output[rid]={**row,"supplement_ref":{"path":ledger or path,
                "sha256":file_sha(ROOT/(ledger or path)),"record_id":rid}}
    require(set(output)==expected_ids,"supplement allocation incomplete")
    return output


def build(write=False):
    cfg = read_json(MAIN)
    require(cfg.get("schema") == "Theory267MainBulkAdjudication-v1", "wrong main adjudication schema")
    require(cfg.get("baseline_commit") == BASELINE, "main baseline mismatch")
    require(cfg.get("reviewer") == "Theory267 main integrator", "explicit main-authorship declaration required")
    require(cfg.get("main_source_review_complete") is True, "main source interpretation is incomplete")
    require(cfg.get("source_role_interpretation_only") is True, "source-role-only authority must be explicit")
    require(cfg.get("automatic_promotions") == 0 and type(cfg["automatic_promotions"]) is int, "automatic promotion forbidden")
    require(cfg.get("mathematical_claims_verified") == 0, "bulk theorem reproof is outside this helper")
    require(cfg.get("generic_bindings_added") == 0, "bulk generic port bindings are forbidden")
    pins = cfg["input_pins"]
    require({MANIFEST, RECORDS, PROBE, CHECKS, EXCEPTIONS, OLD, SOURCE_REVIEW} <= set(pins), "required main-read input pins missing")
    verify_pins(pins)
    source_review = read_json(SOURCE_REVIEW)
    verify_source_review(source_review)
    manifest, probe, exception_packet = read_json(MANIFEST), read_json(PROBE), read_json(EXCEPTIONS)
    require(manifest["selected_count"] == 27938 and manifest["excluded_count"] == 251907, "frame count mismatch")
    require(manifest["historical_census_records"] == 279845, "fixed historical denominator changed")
    require(probe["selection_manifest_sha256"] == file_sha(ROOT / MANIFEST), "probe/frame pin mismatch")
    require(probe["selected_records_sha256"] == file_sha(ROOT / RECORDS), "probe/payload pin mismatch")
    verify_pins(probe["artifacts"])
    verify_pins(probe["code_pins"])
    verify_pins(probe["argument_pins"])
    verify_pins(probe["source_pins"])
    for result in probe["strict_emitters"].values():
        require(result["errors"] == [], "strict native emitter contains unsupported branches")
    require(file_sha(ROOT / "apoly/theory267_bulk_selection.py") == manifest["configuration_code_pin"], "selection configuration changed")
    require(cfg.get("calibration_review_complete") is True, "main calibration review declaration required")
    require(cfg.get("calibration_ids") == manifest["calibration_ids"], "main calibration IDs differ from prospective freeze")
    rows = selected()
    byid = {r["record_id"]: r for r in rows}
    require(len(byid) == len(rows), "selected IDs repeat")
    check_rows = read_gzip(CHECKS)
    checks = {r["record_id"]: r for r in check_rows}
    require(len(checks) == len(check_rows) == probe["source_role_rule_checked"], "probe rule count or uniqueness differs")
    exceptions = {r["record_id"] for r in exception_packet["nonobserver_exceptions"]}
    observers = {r["record_id"] for r in exception_packet["observer_allocation"]}
    require(not (set(checks) & (exceptions | observers)) and not (exceptions & observers), "probe partition overlaps")
    require(set(checks) | exceptions | observers == set(byid), "probe partition incomplete")
    supplemental=supplements(byid,exceptions | observers)
    for rid, row in checks.items():
        require(row["payload_sha256"] == byid[rid]["payload_sha256"] and row["selected_payload"] == byid[rid]["payload"], "rule row altered selected payload")
        require(row.get("mathematical_claim_verified") is False and row.get("automatic_promotions") == 0, "probe widened authority")
        require(row.get("source_rule_matched") is True and row.get("semantic_review_complete") is False, "probe already claims main semantics")
    assignments = assign(cfg, checks, exceptions, observers, set(byid))
    enforce_synthesized_rejections(assignments, source_review, set(byid))
    old = read_gzip(OLD)
    old_ids = {r["id"] for r in old}
    require(len(old) == len(old_ids) == 251907 and not old_ids & set(byid), "prior registry count, uniqueness or disjointness failed")
    require(len(old) + len(rows) == 279845, "final-frame cumulative allocation changed")
    require(file_sha(ROOT / OLD) == manifest["exclusion_pins"][OLD], "prior registry is not frame exclusion")
    main_sha = file_sha(ROOT / MAIN)
    records_sha = file_sha(ROOT / RECORDS)
    new = []
    for source in rows:
        rid = source["record_id"]
        decision, review_kind = assignments[rid]
        if decision["decision"] == "withheld":
            continue
        checked = checks.get(rid)
        reviewed = checked or supplemental.get(rid)
        native_claim = reviewed.get("retained_claim",source["payload"]) if reviewed else source["payload"]
        claim = {"main_interpretation": decision["argument"], "native_source_claim": native_claim}
        if rid in supplemental:
            # These fields are actively indexed in operative_claim; refinements
            # must not disappear into a provenance-only or non-indexed appendix.
            for key in ("advisory_refinements","axes_and_coefficient_interpretation",
                        "literal_record_semantics","retained_claim_fields", "operative_claim", "extracted_values", "native_operands",
                        "source_role_family", "authority_clamp", "axis_metadata_warning", "operative_field_axis",
                        "binding_strength", "maximum_heat_error_time"):
                if key in reviewed:claim[key]=reviewed[key]
        source_ref = {"path": source["source_address"]["path"], "sha256": source["source_address"]["sha256"],
                      **source["source_locator"], "record_id": rid}
        refs = [{"path": MAIN, "sha256": main_sha, "record_id": rid}, source_ref,
                {"path": RECORDS, "sha256": records_sha, "record_id": rid}]
        if checked:
            refs.append({"path": CHECKS, "sha256": probe["artifacts"][CHECKS], "record_id": rid})
            refs.extend(checked.get("support_sources", []))
        else:
            refs.append({"path": EXCEPTIONS, "sha256": probe["artifacts"][EXCEPTIONS], "record_id": rid})
            refs.append(reviewed["supplement_ref"])
            refs.extend(reviewed.get("support_sources",[]))
        refs = list({digest(ref): ref for ref in refs}.values())
        new.append({"id": rid, "record_id": rid, "collection": source["collection"], "stratum": source["stratum"],
            "source_ref": source_ref, "payload_sha256": source["payload_sha256"],
            "relation_role": decision["relation_role"], "relation_kinds": [decision["relation_role"]],
            "operative_claim": canonical(claim), "retained_debt": [decision["retained_debt"], reviewed.get("retained_debt", []) if reviewed else []],
            "disposition": decision["decision"], "source_binding_rejected": decision["decision"] == "rejected-source-binding",
            "source_interpretation_rejected": decision["decision"] == "rejected-source-interpretation",
            "authority": "main-adjudicated source-role interpretation only; underlying mathematical authority unchanged",
            "reviewed_by": cfg["reviewer"], "review_kind": review_kind, "campaign": "Theory267",
            "semantic_review_complete": True, "mathematical_claim_verified": False,
            "fresh_mathematical_result": False, "mathematical_verification_scope": [],
            "executable": False, "native_binding_verified": False, "automatic_promotions": 0,
            "evidence": refs})
    union = old + new
    require(len({r["id"] for r in union}) == len(union), "registry union contains duplicate global IDs")
    receipt = {"schema": "Theory267ReviewCoverage-v1", "historical_population": 279845,
        "previously_reviewed": len(old), "new_selected": len(rows), "new_reviewed": len(new),
        "new_withheld": len(rows) - len(new), "combined_reviewed": len(union), "remaining": 279845 - len(union),
        "source_role_rule_checked": len(checks), "main_family_decision_groups": len(cfg["family_decisions"]),
        "main_explicit_decision_groups": len(cfg["explicit_decisions"]),
        "source_binding_rejections": sum(r["source_binding_rejected"] for r in new),
        "source_interpretation_rejections": sum(r["source_interpretation_rejected"] for r in new),
        "by_disposition": dict(Counter(r["disposition"] for r in new)),
        "by_collection": dict(Counter(r["collection"] for r in new)), "disjoint": True,
        "old_rows_preserved_byte_semantically": True, "mathematical_refutations_added": 0,
        "mathematical_claims_verified": 0, "generic_bindings_added": 0, "automatic_promotions": 0,
        "scope": "source-role interpretation, not theorem count, discovery-rate estimate, or automatic composability",
        "main_adjudication": {"path": MAIN, "sha256": main_sha},
        "selection_manifest": {"path": MANIFEST, "sha256": file_sha(ROOT / MANIFEST)},
        "old_registry": {"path": OLD, "sha256": file_sha(ROOT / OLD)}}
    if write:
        require(file_sha(ROOT / MAIN) == main_sha, "main adjudication changed during validation")
        encode = lambda values: gzip.compress("".join(canonical(r) + "\n" for r in values).encode(), mtime=0)
        install(DELTA, encode(new))
        install(REGISTRY, encode(union))
        require(read_gzip(REGISTRY)[:len(old)] == old, "old parsed rows changed after serialization")
        receipt["combined_registry"] = {"path": REGISTRY, "sha256": file_sha(ROOT / REGISTRY)}
        receipt["new_registry"] = {"path": DELTA, "sha256": file_sha(ROOT / DELTA)}
        install(COVERAGE, json_data(receipt))
    print(json.dumps({**receipt, "write_requested": write}, indent=2))
    return receipt


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
