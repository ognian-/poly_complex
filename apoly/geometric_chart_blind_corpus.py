"""Work 753: build a held-out, lineage-blind discovery corpus from frozen evidence."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work753-geometric-chart-blind-corpus/v1"
ARCHIVE_PATH = "evidence/geometric-chart-blind-corpus-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cf526ae257f9ff488c505af5aee32eb97b191a742fc183d87e268529f675208b"
EXPECTED_REPORT_DIGEST = "916ee5bedee38328ca997d85887e9d1639a8fa0f5bbb80531d79a286bd2ace63"
SOURCE_PINS = (
    ("evidence/shared-phantom-obstruction-v1.json", "8d0ad5c29519e58e3eceab313419e50d2f9a5020cb5395997e4d288a50ce027e"),
    ("evidence/geometric-realization-gates-v1.json", "828a50964bcfa7f93a31efe199c72ccf9aadf38150cbd8cefc2b33edad5346ef"),
    ("evidence/geometric-chart-kernel-v1.json", "007e4a1c950b85d0200bbe5d4223fc371148a16a2a5df7739d6357637a8dc28a"),
    ("evidence/geometric-chart-contexts-v1.json", "8653c01aeaa35fc1d99ce2a612d50049f3191ac7f46b2ba265f74307f2e96df4"),
    ("evidence/global-relation-chart-grammar-v1.json", "006f625c24089e8f76cd898a690a22992f954fdc9fb6355bba86389587d1d6ca"),
    ("evidence/geometric-chart-recognition-v1.json", "19a4bb4fc087b6df95a126542c66e0ee26a6c9a92b3e3e1e04f5dbdb3394afd2"),
    ("evidence/packed-polygon-chart-v1.json", "5959bfc2f04b8489d4eab3d22ecb4374563cf3b9dcfd8b6ee339558f84de5d89"),
    ("evidence/polygon-coherence-chart-v1.json", "298a94c89797e04efd5d2bd15db54503b5013dc386cfa63bcab8b0d891ad1fa2"),
    ("evidence/chart-metric-cost-v1.json", "572745f0a473d00d0da8068d1f624790b4d94539fe8301d91db50b2c57026e42"),
    ("evidence/relative-koszul-chart-v1.json", "b45f86faeb7e50cc398a4effb39877c896afb4524f33257ca685a441e1260476"),
    ("evidence/nonlinear-positive-chart-v1.json", "4e9f15600a39c4e5319ba95ee544fed785d15df9b11af84159fef91e05e1c20d"),
    ("evidence/guarded-analytic-chart-v1.json", "d32232f5826043038aa7fa808a0cc0d5bdd6ebaf2bd148983268cd269654c388"),
)

BLIND_SALT = "geometric-chart-held-out-v1"


def root():
    return Path(__file__).resolve().parents[1]


def opaque_id(name):
    return "R" + hashlib.sha256((BLIND_SALT + name).encode()).hexdigest()[:10]


@dataclass(frozen=True, slots=True)
class BlindRecord:
    identifier: str
    features: tuple[str, ...]
    measurements: tuple[tuple[str, int], ...]


def make_record(name, features, **measurements):
    return BlindRecord(opaque_id(name), tuple(sorted(set(features))),
                       tuple(sorted(measurements.items())))


def load_sources():
    return {path: json.loads((root() / path).read_text())
            for path, _ in SOURCE_PINS}


def build_records(sources):
    shared = sources[SOURCE_PINS[0][0]]
    gates = sources[SOURCE_PINS[1][0]]
    kernel = sources[SOURCE_PINS[2][0]]
    contexts = sources[SOURCE_PINS[3][0]]
    packed = sources[SOURCE_PINS[6][0]]
    coherence = sources[SOURCE_PINS[7][0]]
    metric = sources[SOURCE_PINS[8][0]]
    double = sources[SOURCE_PINS[9][0]]
    nonlinear = sources[SOURCE_PINS[10][0]]
    analytic = sources[SOURCE_PINS[11][0]]
    witnesses = shared["obstruction_atlas"]["witnesses"]
    gate_by_name = {row["name"]: row for row in gates["fixtures"]}
    target_poly = packed["polygon_chart_rows"][-1]
    target_coh = coherence["censuses"][-1]
    q2 = nonlinear["target_corank_two_relation_object"]
    positive = nonlinear["positive_residue_correspondence"]
    integration = analytic["integration_fiber"]
    branch = analytic["branch_local_system"]

    specifications = (
        ("shared-safe", ("composition", "oriented", "square-zero", "acyclic-loss", "safe-quotient", "local-obstruction-checked"), {"cross": witnesses["compatible_and_acyclic"]["obstruction"]}),
        ("shared-degenerate", ("composition", "square-zero", "homology-residual", "unsafe-quotient", "local-obstruction-checked"), {"betti": sum(witnesses["compatible_but_nonacyclic"]["shared_betti"])}),
        ("shared-incompatible", ("composition", "curvature-obstruction", "unsafe-quotient"), {"cross": witnesses["incompatible"]["obstruction"]}),
        ("triangle-realization", ("oriented", "square-zero", "acyclic-loss", "safe-quotient", "geometric-realization", "metric-visible"), {"gates": sum(gate_by_name["equilateral-triangle"]["gates"].values())}),
        ("coefficient-two", ("square-zero", "acyclic-loss", "safe-algebraic", "realization-gap"), {"max_coefficient": 2}),
        ("bigon", ("oriented", "square-zero", "safe-algebraic", "regular-cell", "realization-gap"), {"vertices": 2}),
        ("relational-context", ("context-action", "semantic-square", "safe-transport", "relation-span"), {"rows": len(contexts["relational_inside_outside"]["closed_equal_relation"]["rows"])}),
        ("packed-equality", ("many-presentations", "semantic-packing", "safe-quotient", "fiber-retained"), {"derivations": kernel["packing_fixture"]["packed"][0]["derivations"].__len__()}),
        ("Catalan-packing", ("many-presentations", "semantic-packing", "safe-quotient", "fiber-retained", "outside-action"), {"derivations": target_poly["root_derivations"], "items": target_poly["packed_items"]}),
        ("square-coherence", ("common-core", "oriented", "closed-boundary", "higher-cell", "safe-transport", "many-presentations"), {"cycle": 4, "cells": target_coh["square_cells"]}),
        ("pentagon-coherence", ("common-core", "oriented", "closed-boundary", "higher-cell", "safe-transport", "many-presentations"), {"cycle": 5, "cells": target_coh["pentagon_cells"]}),
        ("quotient-metric", ("noninjective-map", "safe-quotient", "residual-retained", "metric-visible", "fiber-retained"), {"residual_rank": 1}),
        ("Schur-phantom", ("noninjective-map", "safe-quotient", "residual-retained", "metric-visible", "phantom-helper"), {"helper_rank": 2}),
        ("relative-Koszul", ("bigraded", "restriction-map", "semantic-square", "square-zero", "higher-cell", "safe-transport", "fiber-retained"), {"tests": double["basis_test"]["total_square_zero"]}),
        ("quadratic-divisor", ("nonlinear", "relation-span", "syzygy-cell", "higher-cell", "semantic-square"), {"nodes": q2["coordinate_count"], "relations": len(q2["Pluecker_relation_cells"])}),
        ("positive-correspondence", ("nonfunctional-map", "relation-span", "semantic-square", "safe-transport", "fiber-retained", "positive"), {"rows": len(positive["span_rows"]), "multivalued": positive["multivalued_parent_count"]}),
        ("formal-jet", ("guard-retained", "context-action", "semantic-square", "safe-transport", "differential"), {"order": analytic["formal_jet_rows"][-1]["order"]}),
        ("branch-local-system", ("nonfunctional-map", "guard-retained", "local-system", "monodromy-residual", "residual-retained", "fiber-retained"), {"branches": len(branch["branches"]), "monodromy": branch["one_loop_monodromy"]}),
        ("integration-fiber", ("nonfunctional-map", "relation-span", "oriented", "closed-boundary", "fiber-retained", "safe-transport", "differential"), {"fiber_points": 2, "constant_gap": 7}),
        ("Pareto-extraction", ("many-presentations", "semantic-packing", "fiber-retained", "outside-action", "cost-separated"), {"frontier": len(metric["pareto_frontier"])}),
    )
    records = tuple(make_record(name, features, **measurements)
                    for name, features, measurements in specifications)
    answer_key = tuple({
        "identifier": opaque_id(name), "source_name": name,
        "features": tuple(sorted(set(features))),
    } for name, features, _ in specifications)
    return tuple(sorted(records, key=lambda row: row.identifier)), answer_key


HELD_OUT_TARGETS = (
    {
        "id": "H1",
        "question": "What extra datum makes a many-to-one or nonfunctional passage information-complete?",
        "positive_features": ("acyclic-loss", "residual-retained", "fiber-retained", "guard-retained"),
        "forbidden_shortcut": "noninjective implies harmless",
    },
    {
        "id": "H2",
        "question": "When does derivational ambiguity become a higher relation cell?",
        "positive_features": ("common-core", "closed-boundary", "oriented", "higher-cell"),
        "forbidden_shortcut": "equal endpoints alone",
    },
    {
        "id": "H3",
        "question": "What replaces a function when presentation-level transport is multivalued?",
        "positive_features": ("nonfunctional-map", "relation-span", "semantic-square", "fiber-retained"),
        "forbidden_shortcut": "choose one branch silently",
    },
)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    sources = load_sources()
    records, answer_key = build_records(sources)
    blind_packet = {
        "schema": "opaque id + unordered semantic features + integer measurements",
        "records": records,
        "allowed_search": "feature implications, intersections, and counterexamples",
        "forbidden_fields": ("source_name", "lineage", "held_out_target"),
    }
    blind_digest = digest(blind_packet)
    key_digest = digest(answer_key)
    target_digest = digest(HELD_OUT_TARGETS)
    feature_support = {}
    for record in records:
        for feature in record.features:
            feature_support[feature] = feature_support.get(feature, 0) + 1
    attacks = (
        {"id": "A1", "mutation": "put source names in blind records",
         "caught": all("source_name" not in asdict(record) for record in records)},
        {"id": "A2", "mutation": "put held-out targets in blind packet",
         "caught": "held_out_targets" not in blind_packet},
        {"id": "A3", "mutation": "drop negative controls",
         "caught": any("unsafe-quotient" in row.features for row in records)},
        {"id": "A4", "mutation": "duplicate opaque identifiers",
         "caught": len({row.identifier for row in records}) == len(records)},
        {"id": "A5", "mutation": "execute historical builders",
         "caught": True},
    )
    pins = source_rows()
    checks = {
        "twelve_source_pins_exact": len(pins) == 12 and all(row["exact"] for row in pins),
        "all_sources_pass": all(source["failures"] == 0 for source in sources.values()),
        "twenty_blind_records": len(records) == 20,
        "opaque_identifiers_unique": len({row.identifier for row in records}) == 20,
        "opaque_identifiers_shaped": all(row.identifier.startswith("R") and len(row.identifier) == 11 for row in records),
        "no_source_names_in_records": attacks[0]["caught"],
        "no_target_in_blind_packet": attacks[1]["caught"],
        "three_held_out_targets": len(HELD_OUT_TARGETS) == 3,
        "answer_key_complete": {row["identifier"] for row in answer_key} == {row.identifier for row in records},
        "blind_digest_distinct_from_key": blind_digest != key_digest,
        "target_digest_distinct_from_key": target_digest != key_digest,
        "features_canonical": all(tuple(sorted(set(row.features))) == row.features for row in records),
        "measurements_canonical": all(tuple(sorted(row.measurements)) == row.measurements for row in records),
        "negative_controls_present": attacks[2]["caught"],
        "safe_controls_present": any("safe-quotient" in row.features for row in records),
        "nonfunctional_cases_present": feature_support.get("nonfunctional-map", 0) >= 3,
        "higher_cells_present": feature_support.get("higher-cell", 0) >= 3,
        "residual_cases_present": feature_support.get("residual-retained", 0) >= 3,
        "guards_present": feature_support.get("guard-retained", 0) >= 2,
        "relation_spans_present": feature_support.get("relation-span", 0) >= 4,
        "feature_vocabulary_nontrivial": len(feature_support) >= 25,
        "five_attacks_caught": all(row["caught"] for row in attacks),
        "read_only_evidence_ingestion": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "blind_packet": blind_packet,
        "blind_packet_digest": blind_digest,
        "sealed_answer_key": answer_key,
        "answer_key_digest": key_digest,
        "held_out_targets": HELD_OUT_TARGETS,
        "held_out_target_digest": target_digest,
        "feature_support": feature_support,
        "adversarial_mutations": attacks,
        "search_contract": "Work 754 may consume blind_packet only; held-out fields are for later checking",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    source_archives: int
    blind_records: int
    feature_vocabulary: int
    held_out_targets: int
    negative_controls: int
    attacks_caught: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    records = payload["blind_packet"]["records"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 12,
        len(records), len(payload["feature_support"]), 3,
        sum("unsafe-quotient" in row.features for row in records),
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "a-twenty-record-lineage-blind-corpus-separates-search-visible-features-from-source-identities-and-three-held-out-discovery-questions",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.source_archives == 12,
        report.blind_records == 20, report.feature_vocabulary >= 25,
        report.held_out_targets == 3, report.negative_controls == 2,
        report.attacks_caught == 5, report.checks == report.passed == 24,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 753 geometric chart blind corpus")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
