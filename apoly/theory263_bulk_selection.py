"""Freeze a sixth disjoint historical tranche and probe source-role predicates.

The selected bytes and applicability packets are not main adjudication, manual
per-record review, mathematical reproof, or permission to install atlas rows.
The mirror and historical sources are read-only. Outputs are append-only.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import gzip
import json
from pathlib import Path
import re
import sqlite3
import sys

from theory257_adjudication import (
    ROOT, COLLECTIONS, ERAS, EXPECTED, SourceReader, canonical, digest, era,
    file_sha, install, json_data,
)

BASELINE = "c8c47569e3a0f4c495f30f99e07b3e9d25bd68f9"
SEED = "Theory263-sixth-disjoint-stratified-source-role-frame-2026-09-25-v1"
PRIOR = "adjudication/theory262/coverage-v1.json"
MANIFEST = "adjudication/theory263/selection-frame-v1.json"
RECORDS = "adjudication/theory263/selection-frame-records-v1.jsonl.gz"
FAMILIES = "adjudication/theory263/selection-frame-families-v1.json"
CHECKS = "adjudication/theory263/selection-frame-rule-checks-v1.jsonl.gz"
EXCEPTIONS = "adjudication/theory263/selection-frame-exceptions-v1.json"
PROBE = "adjudication/theory263/selection-frame-probe-v1.json"
TARGET = 27987


def read_json(path):
    return json.loads((ROOT / path).read_text())


def read_gzip(path):
    with gzip.open(ROOT / path, "rt") as source:
        return [json.loads(line) for line in source]


def exclusion():
    coverage = read_json(PRIOR)
    if coverage["historical_population"] != 279845 or coverage["combined_reviewed"] != 139959:
        raise ValueError("prior historical denominator changed")
    spec = coverage["combined_registry"]
    if file_sha(ROOT / spec["path"]) != spec["sha256"]:
        raise ValueError("prior registry hash changed")
    old = read_gzip(spec["path"])
    excluded = {(row["collection"], row["id"]) for row in old}
    if len(old) != 139959 or len(excluded) != len(old) or len({r["id"] for r in old}) != len(old):
        raise ValueError("prior registry count or global uniqueness failed")
    pins = {PRIOR: file_sha(ROOT / PRIOR), spec["path"]: spec["sha256"]}
    union = set()
    for campaign in range(257, 262):
        mp = f"adjudication/theory{campaign}/selection-manifest-v1.json"
        filename = "selected-records-v1.jsonl.gz" if campaign == 257 else "selection-records-v1.jsonl.gz"
        path = f"adjudication/theory{campaign}/{filename}"
        manifest = read_json(mp)
        if file_sha(ROOT / path) != manifest["selected_records_sha256"]:
            raise ValueError("historical selection pin changed")
        rows = read_gzip(path)
        pairs = {(r["collection"], r["record_id"]) for r in rows}
        if len(rows) != TARGET or len(pairs) != TARGET or pairs & union:
            raise ValueError("prior stratified selection duplicates or overlap")
        union |= pairs
        pins[mp], pins[path] = file_sha(ROOT / mp), file_sha(ROOT / path)
    targeted_path = "adjudication/theory262/targeted-frame.json"
    targeted = read_json(targeted_path)
    if file_sha(ROOT / targeted_path) != coverage["frame_sha256"]:
        raise ValueError("targeted frame pin changed")
    pairs = {(r["collection"], r["record_id"]) for r in targeted["records"]}
    if len(pairs) != 24 or pairs & union:
        raise ValueError("targeted addition overlap/count failed")
    union |= pairs
    pins[targeted_path] = file_sha(ROOT / targeted_path)
    if union != excluded:
        raise ValueError("registry is not exactly five frozen selections plus targeted 24")
    return excluded, pins


def choose(rows, quotas, excluded):
    buckets = defaultdict(list)
    pairs, ids = set(), set()
    for row in rows:
        pair = row["collection"], row["record_id"]
        if pair in pairs or row["record_id"] in ids:
            raise ValueError("global census ID duplication")
        pairs.add(pair)
        ids.add(row["record_id"])
        if pair not in excluded:
            buckets[row["collection"], row["stratum"]].append(
                {**row, "selection_key": digest([SEED, *pair])})
    if not excluded <= pairs:
        raise ValueError("excluded registry is not within historical census")
    chosen, strata = [], []
    for quota in quotas:
        key = quota["collection"], quota["era"]
        eligible = sorted(buckets[key], key=lambda r: (r["selection_key"], r["record_id"]))
        target = quota["selected"]
        if len(eligible) < target:
            raise ValueError("stratum capacity exhausted; reviewed reallocation required")
        selected_rows = eligible[:target]
        chosen.extend(selected_rows)
        strata.append({"collection": key[0], "era": key[1],
            "historical_population": quota["population"],
            "previously_selected": quota["population"] - len(eligible),
            "eligible_population": len(eligible), "selected": target,
            "conditional_inclusion_fraction": [target, len(eligible)],
            "selection_keys_digest": digest([r["selection_key"] for r in selected_rows])})
    return chosen, strata


def family_profile(rows):
    buckets = defaultdict(list)
    for row in rows:
        payload = row["payload"]
        evidence = payload.get("evidence", "")
        key = (row["collection"], row["source_address"]["path"],
               digest(sorted(payload)), canonical(payload.get("role")),
               canonical(evidence))
        buckets[key].append(row)
    families = []
    for key, members in sorted(buckets.items(), key=lambda item: (-len(item[1]), item[0])):
        families.append({"family_id": digest(key), "collection": key[0],
            "source_path": key[1], "payload_schema_sha256": key[2],
            "declared_role": json.loads(key[3]), "evidence_hint": json.loads(key[4]),
            "count": len(members), "record_ids": sorted(r["record_id"] for r in members),
            "authority": "structural source grouping only; not a mathematical family or reviewed contract"})
    return {"schema": "Theory263StructuralSourceFamilies-v1", "selected_count": len(rows),
        "source_file_count": len({r["source_address"]["path"] for r in rows}),
        "structural_family_count": len(families), "families": families,
        "by_collection": dict(sorted(Counter(r["collection"] for r in rows).items())),
        "by_assistant_hint": dict(sorted(Counter(r["assistant_family_hint"] or "" for r in rows).items())),
        "by_source_path": dict(sorted(Counter(r["source_address"]["path"] for r in rows).items())),
        "mathematical_claims_verified": 0, "automatic_promotions": 0}


def prepare(database):
    prior = read_json("adjudication/theory257/selection-manifest-v1.json")
    excluded, pins = exclusion()
    database = Path(database).resolve()
    if file_sha(database) != prior["assistant_input"]["sha256"]:
        raise ValueError("historical census bytes changed")
    connection = sqlite3.connect(database.as_uri() + "?mode=ro", uri=True)
    try:
        rows = [{"record_id": rid, "collection": collection,
                 "source_address": json.loads(address), "stratum": era(json.loads(address)),
                 "assistant_family_hint": family}
                for rid, collection, address, family in connection.execute(
                    "select doc_id,collection,source_json,family from docs")]
    finally:
        connection.close()
    if Counter(r["collection"] for r in rows) != Counter(EXPECTED):
        raise ValueError("census collection denominator changed")
    expected_strata = Counter({(q["collection"], q["era"]): q["population"] for q in prior["strata"]})
    if Counter((r["collection"], r["stratum"]) for r in rows) != expected_strata:
        raise ValueError("census strata changed")
    chosen, strata = choose(rows, prior["strata"], excluded)
    reader, sample = SourceReader(), []
    for row in sorted(chosen, key=lambda r: (r["source_address"]["path"], r["source_address"]["ordinal"], r["collection"])):
        payload, locator = reader.hydrate(row)
        sample.append({**row, "source_locator": locator, "payload": payload,
            "payload_sha256": digest(payload),
            "preparation_status": "source-occurrence-verified-not-adjudicated"})
    if len(sample) != TARGET or any((r["collection"], r["record_id"]) in excluded for r in sample):
        raise ValueError("new tranche count or disjointness failure")
    if any(file_sha(ROOT / path) != sha for path, sha in reader.pins.items()):
        raise ValueError("native source changed during hydration")
    if file_sha(database) != prior["assistant_input"]["sha256"]:
        raise ValueError("historical census changed during selection")
    calibration = []
    for collection in COLLECTIONS:
        for epoch in ERAS:
            bucket = sorted((r for r in sample if (r["collection"], r["stratum"]) == (collection, epoch)),
                            key=lambda r: digest([SEED, "calibration", r["record_id"]]))
            calibration.extend(r["record_id"] for r in bucket[:8])
    install(RECORDS, gzip.compress("".join(canonical(r) + "\n" for r in sample).encode(), mtime=0))
    install(FAMILIES, json_data(family_profile(sample)))
    manifest = {"schema": "Theory263SixthDisjointStratifiedFrame-v1", "baseline_commit": BASELINE,
        "historical_census_records": sum(EXPECTED.values()), "population_by_collection": EXPECTED,
        "eligible_records": len(rows) - len(excluded), "excluded_count": len(excluded),
        "exclusion_equals_five_prior_selections_plus_targeted24": True, "exclusion_pins": pins,
        "selection_seed": SEED, "selection_algorithm": "fresh SHA256-key order after all prior registry exclusions; inherited 26 fixed quotas",
        "sampling_interpretation": "conditional deterministic hash selection; source companions are correlated, not independent theorems",
        "historical_era_label_note": "110-149 includes historical Theory109", "strata": strata,
        "selected_count": len(sample), "selected_records": RECORDS,
        "selected_records_sha256": file_sha(ROOT / RECORDS),
        "sample_payloads_digest": digest([[r["collection"], r["record_id"], r["payload_sha256"]] for r in sample]),
        "structural_families": {"path": FAMILIES, "sha256": file_sha(ROOT / FAMILIES)},
        "calibration_ids": calibration, "calibration_status": "frozen, not individually read or adjudicated",
        "source_pins": reader.pins,
        "selection_code_pins": {p: file_sha(ROOT / ("adjudication/theory263/selection-frame-code-v1.py"
            if p == "apoly/theory263_bulk_selection.py" and (ROOT / "adjudication/theory263/selection-frame-code-v1.py").exists()
            else p)) for p in (
            "apoly/theory263_bulk_selection.py", "apoly/theory257_adjudication.py")},
        "baseline_publication_pins": {p: file_sha(ROOT / p) for p in (
            "theory262-publication-v2.json", "atlas-deltas/theory262/atlas/manifest-v2.json",
            "atlas-deltas/theory262/grammar-manifest.json") if (ROOT / p).exists()},
        "assistant_input": {"path": str(database), "sha256": file_sha(database), "role": "read-only historical selection frame"},
        "mathematically_adjudicated_at_preparation": 0, "individually_manually_reviewed_at_preparation": 0,
        "automatic_promotions": 0, "authority": "selection and exact native source occurrence only"}
    install(MANIFEST, json_data(manifest))
    print(json.dumps({"selected": len(sample), "excluded": len(excluded), "strata": len(strata),
        "sources": len(reader.pins), "calibration": len(calibration), "records_sha256": file_sha(ROOT / RECORDS)}, indent=2))


def selected():
    manifest = read_json(MANIFEST)
    if file_sha(ROOT / RECORDS) != manifest["selected_records_sha256"]:
        raise ValueError("frozen selected payloads changed")
    return read_gzip(RECORDS)


def probe():
    """Run existing guarded predicates, withholding all observer/admission work."""
    from theory257_role_kernels import SnapshotSources
    from theory257_route_history_kernels import RouteHistoryKernels
    from theory257_early_route_kernels import EarlyRouteKernels
    from theory257_middle_route_kernels import MiddleRouteKernels
    from theory257_registration_kernels import RegistrationKernels
    from theory257_late_route_kernels import LateRouteKernels
    from theory257_canonical_route_scopes import CanonicalRouteScopes
    from theory257_noncanonical_higher import LaterHigher
    from theory258_bulk_review import accepted, review as initial_review
    from theory258_bulk_histories import eligible_history, eligible_canonical
    from theory258_bulk_tail import Tail, CanonicalTail
    from theory258_bulk_native_memory import FACTORIES
    from theory260_bulk_review import StrictMemory, snapshot, ERRORS, DOCS

    class AllocatedHigher(CanonicalTail):
        def __init__(self, rows):
            self.s = SnapshotSources()
            self.arrays, self.trees, self.input_cache = {}, {}, {}
            self.ids = {r["record_id"] for r in rows if r["collection"] == "higher_cells" and r["stratum"] == "canonical-base"}
            self.s.raw(MANIFEST)

    class AllocatedTail(Tail):
        def __init__(self, rows):
            super().__init__([])
            self.canonical = AllocatedHigher(rows)

    def checked(row, verdict, stage):
        if not accepted(verdict) or verdict.get("payload_sha256", row["payload_sha256"]) != row["payload_sha256"]:
            raise ValueError("predicate widened authority or changed selected payload")
        result = {k: v for k, v in verdict.items() if k not in ("review_complete", "semantic_review_complete")}
        return {**result, "collection": row["collection"], "stratum": row["stratum"],
            "source_address": row["source_address"], "source_locator": row["source_locator"],
            "payload_sha256": row["payload_sha256"], "selected_payload": row["payload"],
            "source_rule_matched": True, "semantic_review_complete": False,
            "individually_manually_reviewed": False, "main_adjudication_status": "pending",
            "campaign_authority": "advisory inherited source-role predicate match, not individual manual review",
            "fresh_mathematical_result": False, "mathematical_claim_verified": False,
            "automatic_promotions": 0, "probe_stage": stage}

    allrows = selected()
    observers = [r for r in allrows if r["collection"] in {"residual_signatures", "coordinates"}]
    rows = [r for r in allrows if r["collection"] not in {"residual_signatures", "coordinates"}]
    byid = {r["record_id"]: r for r in rows}
    manifest_sha = file_sha(ROOT / MANIFEST)
    first, failures, pins = initial_review(rows)
    decisions = [checked(byid[v["record_id"]], v, "inherited-role-declaration") for v in first]
    todo = {v["record_id"]: v for v in failures}
    history, early, middle = RouteHistoryKernels(), EarlyRouteKernels(), MiddleRouteKernels()
    registration, canonical_scopes = RegistrationKernels(), CanonicalRouteScopes()
    late = LateRouteKernels(record_ids=[r["record_id"] for r in rows if r["record_id"] in todo and r["collection"] == "proof_routes"])
    higher, later, memory, tail = AllocatedHigher(rows), LaterHigher(), StrictMemory(), AllocatedTail(rows)
    engines = (history, early, middle, registration, canonical_scopes, late, higher, later, memory, tail)
    exceptions = []
    for row in rows:
        if row["record_id"] not in todo:
            continue
        candidates = []
        if eligible_history(history, row):
            candidates.append(history)
        candidates.extend(engine for engine in (early, middle, registration) if engine.matches(row))
        if eligible_canonical(canonical_scopes, row):
            candidates.append(canonical_scopes)
        match = re.search(r"atlas-deltas/theory(\d+)/", row["source_address"]["path"])
        if row["collection"] == "proof_routes" and match and 150 <= int(match[1]) <= 253:
            candidates.append(late)
        if row["collection"] == "higher_cells":
            candidates.append(higher if row["stratum"] == "canonical-base" else later)
        if row["collection"] == "proof_routes" and row["stratum"] == "canonical-base" and row["record_id"].split("-")[0] in FACTORIES:
            candidates.append(memory)
        candidates.append(tail)
        attempts = []
        for engine in candidates:
            try:
                verdict = engine.adjudicate(row)
                decisions.append(checked(row, verdict, type(engine).__name__))
                break
            except ERRORS as error:
                attempts.append({"reader": type(engine).__name__, "reason": str(error)})
        else:
            exceptions.append({**todo[row["record_id"]], "attempts": attempts, "selected_payload": row["payload"]})
    for engine in engines:
        snapshot(pins, getattr(engine, "sources", getattr(engine, "s", None)))
    snapshot(pins, tail.canonical.s)
    if file_sha(ROOT / MANIFEST) != manifest_sha or len(decisions) + len(exceptions) != len(rows):
        raise ValueError("changed frame or failed predicate partition")
    if len({r["record_id"] for r in decisions}) != len(decisions):
        raise ValueError("duplicate rule-checked occurrence")
    install(CHECKS, gzip.compress("".join(canonical(r) + "\n" for r in sorted(decisions, key=lambda r: r["record_id"])).encode(), mtime=0))
    install(EXCEPTIONS, json_data({"schema": "Theory263ExplicitSourceRoleExceptions-v1",
        "nonobserver_exceptions": sorted(exceptions, key=lambda r: r["record_id"]),
        "observer_allocation": [{"record_id": r["record_id"], "collection": r["collection"],
            "source_address": r["source_address"], "source_locator": r["source_locator"],
            "payload_sha256": r["payload_sha256"], "selected_payload": r["payload"],
            "status": "withheld-for-observer-specific-interpretation"} for r in observers],
        "automatic_promotions": 0, "main_adjudication_status": "pending"}))
    modules = {m.__file__ for name, m in sys.modules.items()
               if name.startswith(("theory257_", "theory258_", "theory259_", "theory260_bulk", "theory263_bulk")) and getattr(m, "__file__", None)}
    modules.add(__file__)
    summary = {"schema": "Theory263AdvisorySourceRoleProbe-v1", "selected": len(allrows),
        "nonobserver_allocation": len(rows), "source_role_rule_checked": len(decisions),
        "explicit_nonobserver_exceptions": len(exceptions),
        "observer_withheld": dict(sorted(Counter(r["collection"] for r in observers).items())),
        "by_collection": dict(sorted(Counter(r["collection"] for r in decisions).items())),
        "by_kernel": dict(sorted(Counter(r.get("kernel_id", "role-rejection") for r in decisions).items())),
        "by_stage": dict(sorted(Counter(r["probe_stage"] for r in decisions).items())),
        "exceptions_by_collection": dict(sorted(Counter(r["collection"] for r in exceptions).items())),
        "strict_emitters": {k: {"emitted": len(e.rows), "errors": e.errors} for k, e in memory.emitters.items()},
        "selected_records": RECORDS, "selected_records_sha256": file_sha(ROOT / RECORDS),
        "selection_manifest_sha256": manifest_sha, "source_pins": pins,
        "code_pins": {str(Path(p).resolve().relative_to(ROOT)): file_sha(p) for p in sorted(modules)},
        "argument_pins": {p: file_sha(ROOT / p) for p in DOCS},
        "artifacts": {p: file_sha(ROOT / p) for p in (CHECKS, EXCEPTIONS)},
        "main_family_adjudications": 0, "individually_manually_reviewed": 0,
        "mathematical_claims_verified": 0, "fresh_mathematical_results": 0,
        "automatic_promotions": 0, "registry_additions": 0,
        "authority": "automatic applicability of inherited exact source-role arguments; main judgment pending"}
    install(PROBE, json_data(summary))
    print(json.dumps({k: v for k, v in summary.items() if not k.endswith("pins") and k not in ("by_kernel", "artifacts")}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("prepare", "probe"))
    parser.add_argument("--database", default=str(ROOT.parent / "wiring-assist/batch-006-search.sqlite"))
    args = parser.parse_args()
    prepare(args.database) if args.command == "prepare" else probe()
