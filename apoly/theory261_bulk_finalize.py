"""Validate new advisory packets without emitter or mathematical proof replay."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import gzip
import json
import time

from theory257_adjudication import ROOT, digest, file_sha, install, json_data
from theory257_role_kernels import SnapshotSources, require, sha
from theory258_bulk_native_memory import FACTORIES
from theory261_bulk_selection import selected, MANIFEST, RECORDS

PAIRS = (
    ("bulk-role-review-v1.jsonl.gz", "bulk-review-summary-v1.json"),
    ("bulk-tail-review-v1.jsonl.gz", "bulk-tail-summary-v1.json"),
    ("bulk-residual-review-v1.jsonl.gz", "bulk-residual-summary-v1.json"),
    ("bulk-residual-tail-v1.jsonl.gz", "bulk-residual-tail-summary-v1.json"),
    ("bulk-coordinate-review-v1.jsonl.gz", "bulk-coordinate-summary-v1.json"),
)
PREFIX = "adjudication/theory261/"
DOCUMENT = "theory261-bulk-audit-contract.md"


def data(path):
    return json.loads((ROOT / path).read_text())


def records(path):
    with gzip.open(ROOT / path, "rt") as handle:
        for line in handle:
            yield json.loads(line)


def has_false_arity(value):
    if isinstance(value, dict):
        return value.get("well_formed_input_arity") is False or any(has_false_arity(v) for v in value.values())
    if isinstance(value, list):
        return any(has_false_arity(v) for v in value)
    return False


def validate_record(row, selected_row):
    require(row["selected_payload"] == selected_row["payload"]
            and row["payload_sha256"] == digest(selected_row["payload"]) == selected_row["payload_sha256"],
            "selected payload not preserved")
    require(row["collection"] == selected_row["collection"] and row["stratum"] == selected_row["stratum"],
            "selected collection/stratum changed")
    require(row.get("review_complete") is True and row.get("main_adjudication_status") == "pending", "advisory completion changed")
    require(row.get("mathematical_claim_verified") is False and row.get("fresh_mathematical_result") is False
            and row.get("automatic_promotions") == 0, "authority broadened")
    require(row.get("record_role_verified") is True or row.get("disposition") == "reviewed-role-rejection",
            "neither supported role nor interpreted role rejection")
    require(row.get("support_sources") and row.get("retained_claim") and row.get("retained_debt"), "source-role argument or debt absent")


def audit(write=False, with_coordinates=False):
    start, clock = time.monotonic(), datetime.now(timezone.utc).isoformat()
    source = {r["record_id"]: r for r in selected()}
    require(len(source) == 27987, "selected denominator changed")
    output, origins, summaries, pins, artifacts = {}, {}, {}, {}, {}
    for record_file, summary_file in (PAIRS if with_coordinates else PAIRS[:-1]):
        path, sp = PREFIX + record_file, PREFIX + summary_file
        summary = data(sp)
        summaries[sp] = summary
        require(summary["decision_records"] == path and summary["decision_records_sha256"] == file_sha(ROOT / path), "decision artifact pin differs")
        require(summary["selection_manifest_sha256"] == file_sha(ROOT / MANIFEST), "summary selection pin differs")
        for pin_field in ("source_pins", "code_pins", "argument_pins"):
            for p, expected in summary.get(pin_field, {}).items():
                require(p not in pins or pins[p] == expected, "cross-packet source pin conflict: " + p)
                pins[p] = expected
        for row in records(path):
            rid = row["record_id"]
            require(rid in source and rid not in output, "unselected or duplicate advisory occurrence")
            validate_record(row, source[rid])
            output[rid], origins[rid] = row, path
        artifacts.update({path: file_sha(ROOT / path), sp: file_sha(ROOT / sp)})
    allocated = {rid for rid, r in source.items() if with_coordinates or r["collection"] != "coordinates"}
    require(set(output) == allocated, "advisory role coverage has an exact-ID gap")
    # Direct __main__ module was omitted by its imported helper's enumeration.
    supplemental = {"apoly/theory261_bulk_residuals.py": file_sha(ROOT / "apoly/theory261_bulk_residuals.py")}
    pins.update(supplemental)
    reader = SnapshotSources()
    for path, expected in pins.items():
        require(sha(reader._read(path)) == expected, "frozen source changed: " + path)
    for row in output.values():
        for ref in row["support_sources"]:
            require(type(ref) is dict and ref.get("path") in pins and ref.get("sha256") == pins[ref["path"]],
                    "support locator not represented in verified source-pin union")
    primary = summaries[PREFIX + "bulk-review-summary-v1.json"]
    strict = [r for r in output.values() if r.get("theory261_review_stage") == "StrictMemory"]
    factories, native_inputs = {}, {}
    for prefix, (stem, expected) in FACTORIES.items():
        path = "apoly/" + stem + ".py"
        require(pins[path] == expected == file_sha(ROOT / path), "strict factory pin changed")
        population = [r for r in strict if r["record_id"].split("-")[0] == prefix]
        emitter = primary["strict_emitters"][prefix]
        require(emitter["errors"] == [], "strict factory had unsupported dependencies")
        direct = 0
        for row in population:
            claim = row["retained_claim"]
            require(digest(claim["native_record"]) == row["payload_sha256"], "strict native payload differs")
            contexts = claim["native_loop_operands"]
            require(type(contexts) is list, "strict loop contexts absent")
            direct += not contexts
            for context in contexts:
                require({"source_expression", "ordinal_zero_based", "target", "value"} <= context.keys(), "strict operand truncated")
                require(type(context["ordinal_zero_based"]) is int and context["ordinal_zero_based"] >= 0, "strict native ordinal invalid")
            require(any(ref["path"] == path and ref["sha256"] == expected and type(ref.get("line")) is int
                        for ref in row["support_sources"]), "strict emitter line missing")
            for ref in row["support_sources"]:
                if ref.get("role") == "native-input-of-publication-fragment":
                    native_inputs[ref["path"]] = ref["sha256"]
        factories[prefix] = {"selected": len(population), "direct_declarations": direct,
                             "indexed_operand_records": len(population)-direct, "native_factory_emitted": emitter["emitted"],
                             "unsupported_fragment_errors": 0, "source": path, "sha256": expected}
    require(sum(f["selected"] for f in factories.values()) == len(strict), "unknown strict factory prefix")
    for path, expected in native_inputs.items():
        require(pins[path] == expected, "native factory input pin absent")
    for path in ("apoly/relative_composition_grammar.py", "apoly/residual_relift_reflection_grammar.py"):
        require(path in pins, "indirect executable reader pin absent")
    manifest = data(MANIFEST)
    calibration_ids = manifest["calibration_ids"]
    require(len(calibration_ids) == len(set(calibration_ids)) == 208, "prospective calibration allocation changed")
    cards = []
    for rid in calibration_ids:
        if rid not in output:
            row = source[rid]
            cards.append({"record_id": rid, "collection": row["collection"], "stratum": row["stratum"],
                          "selected_payload": row["payload"], "payload_sha256": row["payload_sha256"],
                          "review_complete": False, "disposition": "separate-coordinate-reader-packet-not-in-this-audit",
                          "mathematical_claim_verified": False, "fresh_mathematical_result": False,
                          "automatic_promotions": 0, "main_adjudication_status": "pending"})
            continue
        row = output[rid]
        cards.append({"record_id": rid, "collection": row["collection"], "stratum": row["stratum"],
                      "selected_payload": row["selected_payload"], "payload_sha256": row["payload_sha256"],
                      "packet": origins[rid], "packet_sha256": artifacts[origins[rid]],
                      "review_complete": True, "record_role_verified": row["record_role_verified"],
                      "kernel_id": row["kernel_id"], "disposition": row.get("disposition", row["kernel_id"]),
                      "retained_claim": row["retained_claim"], "retained_debt": row["retained_debt"],
                      "support_sources": row["support_sources"], "mathematical_claim_verified": False,
                      "fresh_mathematical_result": False, "automatic_promotions": 0, "main_adjudication_status": "pending"})
    artifacts.update({MANIFEST: file_sha(ROOT / MANIFEST), RECORDS: file_sha(ROOT / RECORDS)})
    common = {"selection_manifest_sha256": file_sha(ROOT / MANIFEST), "artifacts": artifacts,
              "started_utc": clock, "finished_utc": datetime.now(timezone.utc).isoformat(),
              "script_elapsed_seconds": time.monotonic()-start, "source_pins_checked": len(pins),
              "source_pin_union_sha256": digest(pins), "all_source_pins_unchanged": True,
              "supplemental_direct_script_pins": supplemental, "automatic_promotions": 0,
              "mathematical_claims_verified": 0, "fresh_mathematical_results": 0,
              "main_adjudication_status": "pending", "code_sha256": file_sha(ROOT / "apoly/theory261_bulk_finalize.py"),
              "argument_sha256": file_sha(ROOT / DOCUMENT), "historical_mathematical_generators_replayed": False}
    rejected = sorted(rid for rid, r in output.items() if r.get("disposition") == "reviewed-role-rejection")
    arity = sorted(rid for rid, r in output.items() if has_false_arity(r.get("retained_claim")))
    coordinate_refinements = {rid: r.get("advisory_refinements", []) for rid, r in output.items()
                              if r["collection"] == "coordinates" and r.get("advisory_refinements")}
    partition = {**common, "schema": "Theory261-advisory-final-partition-v1", "selected": len(source),
                 "completed_source_roles": len(output), "nonobserver_review_complete": 27440,
                 "residual_review_complete": 500, "coordinate_review_complete": 47 if with_coordinates else 0,
                 "coordinate_separate_lane": 0 if with_coordinates else 47, "unresolved_allocated_source_roles": 0,
                 "by_collection": dict(Counter(r["collection"] for r in output.values())),
                 "by_disposition": dict(Counter(r.get("disposition", r.get("kernel_id")) for r in output.values())),
                 "source_identity_rejection_ids": rejected, "unexecutable_arity_defect_ids": arity,
                 "coordinate_advisory_refinements": coordinate_refinements,
                 "role_supported_without_rejection": len(output)-len(rejected),
                 "interpretation": "source-role completion including interpreted rejections; not theorem proofs or root admission"}
    strict_receipt = {**common, "schema": "Theory261-native-strict-projection-audit-v1", "selected": len(strict),
                      "factories": factories, "native_input_pins": native_inputs,
                      "all_selected_payloads_preserved": True, "all_native_operand_contexts_preserved": True,
                      "strict_emitter_used_from_outset": True, "native_emitters_reexecuted_by_this_audit": False,
                      "proof_kind": "finite archival source projection, not the emitted witness's mathematical theorem"}
    calibration = {**common, "schema": "Theory261-source-role-calibration-v1", "selected": len(cards),
                   "source_roles_complete": sum(r["review_complete"] for r in cards), "records": cards,
                   "separate_coordinate_roles_not_in_this_audit": sum(not r["review_complete"] for r in cards),
                   "by_collection": dict(Counter(r["collection"] for r in cards)),
                   "independent_mathematical_proofs": 0,
                   "statistical_unit": "selected archival record; companion records may share a source family and proof",
                   "scope": "prospectively selected nested role cards, not an independent blind theorem trial"}
    if write:
        for filename, packet in ((("bulk-final-partition-v1.json" if with_coordinates else "bulk-nonobserver-partition-v1.json"), partition),
                                 (("bulk-native-strict-audit-with-coordinates-v1.json" if with_coordinates else "bulk-native-strict-audit-v1.json"), strict_receipt),
                                 (("bulk-calibration-v1.json" if with_coordinates else "bulk-calibration-partial-v1.json"), calibration)):
            install(PREFIX + filename, json_data(packet))
    print(json.dumps({k: v for k, v in partition.items() if k not in ("artifacts", "by_disposition", "coordinate_advisory_refinements")}, indent=2))
    return partition, strict_receipt, calibration


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    parser.add_argument("--coordinates", action="store_true")
    args = parser.parse_args()
    audit(args.write, args.coordinates)
