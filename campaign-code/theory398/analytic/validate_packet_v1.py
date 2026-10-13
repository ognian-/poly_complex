"""Validate current lane coverage, provenance and authority boundaries.

This is a packet validator, not an independent reconstruction of the mathematics.
The construction scripts and their exact checks remain the mathematical probes.
"""
from pathlib import Path
import ast
import hashlib
import json

D = Path(__file__).resolve().parent
ROOT = D.parents[2]


def read(path):
    return json.loads(path.read_text())


def pin(path):
    data = path.read_bytes()
    return {"path": str(path.relative_to(ROOT)), "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest()}


def main():
    assignment = read(ROOT / "campaign-code/theory398/root/assignment-analytic-v1.json")
    coverage = read(ROOT / assignment["inputs"]["current_coverage"]["path"])
    packet = read(D / "advisory-packet-v1.json")
    rows = read(D / "binding-handoff-v1.json")["rows"]
    assert len(rows) == 950
    expected = dict(zip(assignment["binding_row_indices"], assignment["binding_pairs"]))
    actual = {r["current_assignment_row_index"]: [r["commitment_id"], r["facet_id"]]
              for r in rows}
    assert actual == expected
    for row in rows:
        index = row["current_assignment_row_index"]
        original = coverage["rows"][index]
        assert row["binding_index"] == index
        for field in ["original_question", "original_completion_test", "original_parent_question",
                      "original_parent_completion_test", "all_context_indices",
                      "registered_required_producer", "reopening_conditions"]:
            assert row[field] == original.get(field), (index, field)
        assert row["automatic_promotions"] == 0
        assert not row["facet_closed"] and not row["broader_parent_closed"]
        assert not row["independent_experiment_per_binding"]
        assert row["next_exact_test"] and row["remaining_operand"]

    tests = read(D / "per-test-results-v1.json")["records"]
    assert {r["ordinal"] for r in tests} == {r["ordinal"] for r in assignment["tests"]}
    assert len(tests) == 21
    for row in tests:
        assert not row["native_composition"] and not row["whole_parent_closed"]
        assert row["root_adoption_required"] and row["changed_pass"]
    facets = read(D / "facet-results-v1.json")["facets"]
    parents = read(D / "parent-results-v1.json")["parents"]
    assert len(facets) == 257 and len(parents) == 17
    assert {f["facet_id"] for f in facets} == {r["facet_id"] for r in rows}
    assert {p["commitment_id"] for p in parents} == {r["commitment_id"] for r in rows}
    sources = read(D / "source-actions-v1.json")
    assert {r["source_action_ordinal"] for r in sources["rows"]} == set(assignment["literal_source_action_ordinals"])
    assert len(sources["rows"]) == 12 and len(sources["supplemental_rows"]) == 8
    consumers = read(D / "discovery-consumer-results-v1.json")["rows"]
    pair = lambda r: (r["discovery_id"], r["consumer_test_ordinal"])
    assert {pair(r) for r in consumers} == {pair(r) for r in assignment["additional_accepted_scope"]["mandatory_current_discovery_pairs"]}
    assert len(consumers) == 90
    assert not read(D / "literal-completion-audit-v1.json")["whole_literal_binding_completion_candidates"]
    assert packet["automatic_promotions"] == 0 and packet["checked_service_admissions"] == 0

    pins = {}
    def walk(value):
        if isinstance(value, dict):
            if isinstance(value.get("path"), str) and "sha256" in value:
                path = Path(value["path"])
                if not path.is_absolute():
                    path = ROOT / path
                key = (str(path), value["sha256"])
                if key not in pins:
                    data = path.read_bytes()
                    assert hashlib.sha256(data).hexdigest() == value["sha256"], str(path)
                    if "bytes" in value:
                        assert len(data) == value["bytes"], str(path)
                    pins[key] = True
            for item in value.values():
                walk(item)
        elif isinstance(value, list):
            for item in value:
                walk(item)

    json_count = 0
    for path in sorted(D.glob("*.json")):
        if path.name in {"validation-v1.json", "seal-v1.json"}:
            continue
        walk(read(path))
        json_count += 1
    scripts = list(D.glob("*.py"))
    for path in scripts:
        ast.parse(path.read_text(), filename=str(path))
    files = [p for p in D.iterdir() if p.is_file()]
    assert all(p.stat().st_size < 100_000_000 for p in files)
    effort = read(D / "effort-v1.json")
    assert effort["paper_implementation_units"] == 35
    assert effort["substantive_units"] == 55
    assert effort["paper_implementation_fraction"] >= .25
    probes = read(D / "five-scale-probes-v1.json")
    assert probes["positive_changed_cells"] == 6
    assert probes["mathematical_guard_rejections"] == 11
    assert probes["parser_rejections"] == 4
    result = {
        "schema": "Theory398AnalyticPacketValidation-v1", "passed": True,
        "mathematical_independence_claim": False,
        "scope": "coverage, literal predicates, all embedded file digests, syntax and authority guards",
        "counts": packet["counts"], "distinct_embedded_pins_checked": len(pins),
        "json_files_parsed": json_count, "python_files_parsed": len(scripts),
        "all_files_below_100MB": True, "paper_implementation_units": 35,
        "substantive_effort_units": 55, "checked_service_probe_counts": [6, 11, 4],
        "automatic_promotions": 0, "native_composition": False,
        "advisory": pin(D / "advisory-packet-v1.json"),
        "validator": pin(Path(__file__).resolve())
    }
    (D / "validation-v1.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ["passed", "distinct_embedded_pins_checked", "json_files_parsed", "python_files_parsed"]}))


if __name__ == "__main__":
    main()
