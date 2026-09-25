"""Append a main-admitted fifth tranche; no authority is inferred by this script.

Requires a root-authored, pinned theory261-reviewed-inputs.json. A proposal
manifest or pending advisory packet alone cannot authorize publication.
"""
from collections import Counter, defaultdict
import gzip
import json
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory257_merge import normalize, review_complete
from theory258_merge import read_rows
from theory261_bulk_selection import selected, MANIFEST

OLD = "adjudication/theory260/operational-records-v1.jsonl.gz"
NEW = "adjudication/theory261/operational-records-v1.jsonl.gz"
INPUTS = "theory261-reviewed-inputs.json"


def build():
    cfg = json.loads((ROOT / INPUTS).read_text())
    if cfg.get("main_source_review_complete") is not True:
        raise ValueError("explicit main adjudication required")
    for name in ("main_review", "strict_native_memory_audit", "rejection_classification"):
        spec = cfg[name]
        if file_sha(ROOT / spec["path"]) != spec["sha256"]:
            raise ValueError("main review or strict audit changed")
    audit = json.loads((ROOT / cfg["strict_native_memory_audit"]["path"]).read_text())
    if not all(audit.get(k) is True for k in (
        "all_selected_payloads_preserved", "all_native_operand_contexts_preserved",
        "strict_emitter_used_from_outset", "all_source_pins_unchanged")):
        raise ValueError("strict native predicate incomplete")
    manifest = json.loads((ROOT / MANIFEST).read_text())
    if file_sha(ROOT / OLD) != manifest["exclusion_pins"][OLD]:
        raise ValueError("excluded old registry changed")
    sample = selected()
    byid = {r["record_id"]: r for r in sample}
    decisions = defaultdict(list)
    for spec in cfg["inputs"]:
        if (file_sha(ROOT / spec["path"]) != spec["sha256"] or
                file_sha(ROOT / spec["main_review_argument"]) != spec["argument_sha256"]):
            raise ValueError("reviewed input or argument changed")
        seen = set()
        for row in read_rows(spec["path"]):
            rid = row["record_id"]
            if rid in seen or rid not in byid:
                raise ValueError("duplicate or outside selection " + rid)
            seen.add(rid)
            if (row.get("automatic_promotions") != 0 or
                    row.get("mathematical_claim_verified") is not False or
                    row.get("fresh_mathematical_result") is not False or
                    not review_complete(row, spec["path"])):
                raise ValueError("unadmitted source-role authority " + rid)
            if row.get("payload_sha256") != byid[rid]["payload_sha256"]:
                raise ValueError("selected payload digest mismatch " + rid)
            if row.get("selected_payload", row.get("coordinate_contract")) != byid[rid]["payload"]:
                raise ValueError("complete original payload not preserved " + rid)
            decisions[rid].append({"path": spec["path"], "sha256": spec["sha256"], "row": row})
    if set(decisions) != set(byid):
        raise ValueError("incomplete source-role review coverage")
    fresh = []
    for row in sample:
        record = normalize(row, decisions[row["record_id"]])
        record.update(campaign="Theory261",
            reviewed_by="Theory261 main integrator after exact family applicability and individual source review")
        fresh.append(record)
    old = read_rows(OLD)
    if (len(old) != 111948 or len(fresh) != 27987 or
            {r["id"] for r in old} & {r["id"] for r in fresh}):
        raise ValueError("tranche overlap or denominator changed")
    union = old + fresh
    if len({r["id"] for r in union}) != 139935:
        raise ValueError("union uniqueness failed")
    encode = lambda rows: gzip.compress("".join(json.dumps(r, sort_keys=True,
        separators=(",", ":")) + "\n" for r in rows).encode(), mtime=0)
    path = "adjudication/theory261/new-reviewed-records-v1.jsonl.gz"
    install(path, encode(fresh))
    install(NEW, encode(union))
    # Compare full parsed records after serialization, not merely IDs or counts.
    if read_rows(NEW)[:len(old)] != old:
        raise ValueError("old registry byte-semantic preservation failed")
    pin = lambda p: {"path": p, "sha256": file_sha(ROOT / p)}
    receipt = {"schema": "Theory261ReviewCoverage-v1", "new_selected": 27987,
        "new_reviewed": len(fresh), "new_incomplete": 0, "old_preserved": len(old),
        "combined_reviewed": len(union), "historical_denominator": 279845,
        "historical_remaining": 139910, "new_native_mathematical_checks": 0,
        "new_by_collection": dict(Counter(r["collection"] for r in fresh)),
        "disjoint": True, "old_rows_preserved_byte_semantically": True,
        "old_registry": pin(OLD), "new_registry": pin(path), "combined_registry": pin(NEW),
        "main_inputs": pin(INPUTS), "selection_manifest": pin(MANIFEST),
        "automatic_promotions": 0,
        "heldout_engine_registry": "supplied-input heldout; no fifth-tranche yield attribution",
        "scope": "complete selected source-role coverage, not re-proved mathematical claims or executable ports"}
    install("adjudication/theory261/coverage-v1.json", json_data(receipt))
    print({k: receipt[k] for k in ("new_reviewed", "combined_reviewed", "historical_remaining")})


if __name__ == "__main__":
    build()
