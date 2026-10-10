#!/usr/bin/env python3
"""Read-only reconstruction of trajectory pointer, authority and state pins."""
import gzip
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def encoded(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def sha(obj):
    return hashlib.sha256(encoded(obj)).hexdigest()


def get(path):
    data = (ROOT / path).read_bytes()
    return json.loads(gzip.decompress(data) if str(path).endswith(".gz") else data)


def check_pin(p):
    b = (ROOT / p["path"]).read_bytes()
    assert len(b) == p["bytes"] and hashlib.sha256(b).hexdigest() == p["sha256"], p


def pointer(document, address):
    for part in address.strip("/").split("/"):
        if not part:
            continue
        part = part.replace("~1", "/").replace("~0", "~")
        document = document[int(part)] if isinstance(document, list) else document[part]
    return document


def main():
    first = get("campaign-code/theory369/trajectory/canonical-references-v1.json.gz")
    final = get("campaign-code/theory369/trajectory/canonical-references-v2.json.gz")
    qualification = get("campaign-code/theory369/trajectory/advisory-annotation-qualification-v1.json")
    corrected = {r["trajectory_id"]: r["corrected_reference_interpretation"] for r in qualification["affected_rows"]}
    assert len(first["records"]) == 52 and len(final["records"]) == 16 and len(corrected) == 7
    check_pin(final["parent_dataset"])
    check_pin(final["parent_annotation_qualification"])
    original = get("atlas-deltas/theory369/reviewed-records-v1.json")["records"]
    supplement = get("atlas-deltas/theory369/reviewed-records-supplement-v1.json")["records"]
    decisions = {}
    for p in ["campaign-code/theory369/root/scoped-math-admission-v1.json", "campaign-code/theory369/root/supplement-admission-v1.json"]:
        decisions.update({r["id"]: r for r in get(p)["decisions"]})
    all_ids = set()
    admitted_ids = set()
    reference_checks = 0
    companion_links = 0
    for row in first["records"] + final["records"]:
        assert row["trajectory_id"] not in all_ids
        all_ids.add(row["trajectory_id"])
        assert sha(row["initial_state"]) == row["initial_state_sha256"]
        assert row["automatic_promotions"] == 0 and row["training_example_eligible"] is False
        assert row["native_constructor_calls"] == row["mathematical_checker_calls"] == 0
        for p in row["version_pins"].values():
            if isinstance(p, dict) and "path" in p:
                check_pin(p)
        ref = row["provenance"]["reference"]
        check_pin(ref["artifact"])
        if row["trajectory_id"] in corrected:
            interpretation = corrected[row["trajectory_id"]]
            assert interpretation["artifact"] == ref["artifact"]
            assert interpretation["annotation_sha256"] == ref["canonical_record_sha256"]
            if "canonical_primary_payload_sha256" in interpretation:
                assert sha(get(ref["artifact"]["path"])) == interpretation["canonical_primary_payload_sha256"]
        else:
            result = pointer(get(ref["artifact"]["path"]), ref["json_pointer"])
            assert sha(result) == ref["canonical_record_sha256"]
            assert result["guards"] == row["retained_guards"]
            assert result["authority_class"] == row["authority_after"]
            assert decisions[result["id"]]["record_sha256"] == sha(result)
            assert result["full_parent_closed"] is False and result["semantic_executable"] is False
            admitted_ids.add(result["id"])
            reference_checks += 1
        for p in row["provenance"]["evidence"]:
            check_pin(p)
        links = row.get("earlier_dependent_advisory_regions", [])
        assert all(rid in corrected for rid in links)
        companion_links += len(links)
    assert len(admitted_ids) == reference_checks == 61
    assert admitted_ids == {r["id"] for r in original + supplement}
    assert companion_links == 7
    card = get("campaign-code/theory369/trajectory/model-card-v2.json")
    assert card["effective_training_sample_size"] == 0 and card["readiness_gate"] is False
    assert card["trained"] is False and card["model"] is None
    assert card["unique_authoritative_scoped_result_references"] == 43
    assert card["unique_authoritative_pending_question_references"] == 18
    target = OUT / "separate-reference-verification-v1.json"
    assert not target.exists()
    receipt = {"schema": "Theory369SeparateReadOnlyReferenceVerification-v1", "status": "PASS",
               "reference_rows_checked": 68, "exact_admitted_record_pointers": 61,
               "historical_annotation_rows_qualified": 7, "dependent_companion_links": 7,
               "authority_guard_state_and_input_pins_conserved": True,
               "logical_union_reference_rows": 830, "eligible_training_ESS": 0,
               "readiness_gate": False, "native_calls": 0, "mathematical_checker_calls": 0,
               "automatic_promotions": 0, "root_mathematical_adjudication_replaced": False,
               "same_agent_separate_implementation_not_independent_agent": True}
    target.write_bytes(encoded(receipt) + b"\n")
    print(json.dumps(receipt))


if __name__ == "__main__":
    main()
