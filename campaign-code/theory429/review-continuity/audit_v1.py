"""Bounded independent coverage audit of the frozen Theory429 lane packets.

Checks evidence joins and exact preservation; does not prove mathematics or
count a join as research.  Only this review directory is written.
"""
import collections
import gzip
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "campaign-code/theory429"
OUT = Path(__file__).resolve().parent
CACHE = {}
PINS = {}
FAILURES = []


def read(path):
    p = Path(path)
    p = p if p.is_absolute() else ROOT / p
    p = p.resolve()
    if p not in CACHE:
        raw = p.read_bytes()
        PINS[str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p)] = {
            "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()
        }
        CACHE[p] = json.loads(gzip.decompress(raw) if p.suffix == ".gz" else raw)
    return CACHE[p]


def pointer(obj, ptr):
    for token in ptr.split("/")[1:]:
        token = token.replace("~1", "/").replace("~0", "~")
        obj = obj[int(token)] if isinstance(obj, list) else obj[token]
    return obj


def key(row, kind):
    r = row.get("exact_inherited_consumer", row)
    if kind == "literal":
        ref = r["current_binding"]
        return ref["manifest"]["sha256"], ref["json_pointer"]
    ident = r.get(kind + "_id", r.get("identity", r.get("question_id", r.get("persistent_question_id"))))
    if kind == "discussion":
        ident = r.get("question_id", ident)
    if ident is None:
        # Discussion records consistently retain the exact original question.
        ref = r.get("exact_question", r.get("current"))
        ident = json.dumps(ref, sort_keys=True)
    return str(ident), int(r["consumer_test_ordinal"])


SPECS = {
    "root": ["per-test-results-v1.json", "tests", "literal-results-v1.json", "source-consumer-results-v1.json", "discovery-consumer-results-v1.json", "discussion-consumer-results-v1.json"],
    "analytic": ["per-test-results-v1.json", "tests", "literal-results-v1.json.gz", "source-consumer-results-v1.json.gz", "discovery-consumer-results-v1.json.gz", "discussion-consumer-results-v1.json"],
    "geometry": ["per-test-passes-v1.json.gz", "rows", "literal-binding-passes-v1.json.gz", "source-consumer-passes-v1.json.gz", "discovery-consumer-passes-v1.json.gz", "discussion-consumer-passes-v1.json.gz"],
    "integral-history": ["per-test-results-v1.json", "rows", "literal-bindings-v1.json.gz", "source-consumer-passes-v1.json.gz", "discovery-consumer-passes-v1.json.gz", "discussion-consumer-passes-v1.json.gz"],
}


def main():
    role_counts = {}
    unions = collections.defaultdict(set)
    all_tests = []
    audit_objects = []
    for role, spec in SPECS.items():
        view = read(BASE / "opening-engineering/projection-v1" / (role + "-view-v1.json"))
        tests = read(BASE / role / spec[0])[spec[1]]
        got = [x["ordinal"] for x in tests]
        if sorted(got) != view["ordinals"]:
            FAILURES.append([role, "test ordinal mismatch", got, view["ordinals"]])
        all_tests += got
        audit_objects += tests
        counts = {"tests": len(tests)}
        for kind, filename in zip(["literal", "source", "discovery", "discussion"], spec[2:]):
            rows = read(BASE / role / filename)["rows"]
            expected = view["literal_obligations" if kind == "literal" else "current_" + kind + "_consumers"]
            actual_set = {key(r, kind) for r in rows}
            expected_set = {key(r, kind) for r in expected}
            if actual_set != expected_set:
                FAILURES.append([role, kind, "consumer mismatch", sorted(expected_set - actual_set), sorted(actual_set - expected_set)])
            if len(rows) != len(actual_set):
                FAILURES.append([role, kind, "duplicate consumer rows"])
            unions[kind].update(actual_set)
            counts[kind] = len(rows)
            audit_objects += rows
        role_counts[role] = counts
    if sorted(all_tests) != list(range(1, 90)):
        FAILURES.append(["test union", sorted(all_tests)])

    # Exact pins and pointer existence, once per distinct reference. No recursive
    # historical replay: read only artifacts named directly by current packets.
    refs = {}
    def walk(x):
        if isinstance(x, dict):
            if "manifest" in x and "json_pointer" in x and isinstance(x["manifest"], dict):
                m = x["manifest"]
                if all(k in m for k in ["path", "bytes", "sha256"]):
                    refs[(m["path"], x["json_pointer"], m["sha256"])] = m
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(audit_objects)
    for (path, ptr, digest), m in refs.items():
        try:
            p = Path(path)
            p = (p if p.is_absolute() else ROOT / p).resolve()
            body = read(p)
            pin = PINS[str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p)]
            if pin != {"bytes": m["bytes"], "sha256": digest}:
                FAILURES.append(["reference pin", path, ptr, pin, m])
            pointer(body, ptr)
        except Exception as e:
            FAILURES.append(["reference failure", path, ptr, repr(e)])

    prior = read("campaign-code/theory428/publication-engineering/assembled-v4/complete-binding-supplement.json.gz")
    binding_rows = prior["rows"]
    if len(binding_rows) != 2272:
        FAILURES.append(["incoming binding count", len(binding_rows)])
    completed = read("campaign-code/theory428/publication-engineering/root-inputs-v4/completed-scoped-operands.json")
    qualifications = read("campaign-code/theory428/publication-engineering/root-inputs-v4/reviewed-record-receiver-qualifications.json")
    contexts = read("campaign-code/theory410/review-continuity/complete-context-inventory-v1.json")

    new_questions = []
    for name in ["root/new-discovery-questions-v2.json", "analytic/new-discovery-questions-v1.json", "geometry/new-persistent-questions-v1.json", "integral-history/new-discoveries-v1.json"]:
        data = read(BASE / name)
        rows = data.get("questions", data.get("rows", []))
        for row in rows:
            consumers = row.get("consumer_test_ordinals", row.get("tests", []))
            if not consumers or not set(consumers).issubset(set(range(1, 90))):
                FAILURES.append(["new question consumers", name, row.get("id"), consumers])
            new_questions.append({"id": row.get("id"), "consumers": consumers, "source": name})

    output = {
        "schema": "Theory429IndependentContinuityStructureAudit-v1",
        "status": "PASS" if not FAILURES else "FAIL",
        "role_counts": role_counts,
        "union_counts": {k: len(v) for k, v in unions.items()},
        "exact_test_union": len(all_tests),
        "direct_distinct_references_validated": len(refs),
        "incoming_completed_scoped_operand_schema": list(completed),
        "incoming_qualification_schema": list(qualifications),
        "context_inventory_schema": list(contexts),
        "new_questions": new_questions,
        "failures": FAILURES,
        "input_pins": [{"path": p, **v} for p, v in sorted(PINS.items())],
        "generated_join_execution_credit": 0,
        "mathematical_authority": "Reference consistency only; substantive review is separate.",
        "automatic_promotions": 0,
    }
    (OUT / "structural-audit-v1.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({k: output[k] for k in ["status", "role_counts", "union_counts", "exact_test_union", "direct_distinct_references_validated"]}, indent=2))
    print("Failure count:", len(FAILURES))


if __name__ == "__main__":
    main()
