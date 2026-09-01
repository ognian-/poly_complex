"""Work 684a: candidate-free effective--residual metric census.

The census seals hash-addressed generated families from Works 673--683.  It
contains no cross-family property, route, score, or selection.  The companion
Work 684 query is allowed to inspect this archive only after its bytes are
frozen.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work684-effective-residual-metric-census/v1"
ARCHIVE_PATH = "evidence/effective-residual-metric-census-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cd3fceb545f63f8e3df0ea679c4ba5e56cf42dde6cd59301de8e3a8b6d4e261e"
EXPECTED_REPORT_DIGEST = "fa8519500ea3a0fd0cc2030d88fbcca02f4f5ea391949b587ac60e73c0c6f18a"
SOURCE_ARCHIVES = (
    ("evidence/finite-metric-correspondence-fold-v1.json", "fa048431915b7fc018d3aeaf04701b065f220457fa072efd632fcfd976117a77"),
    ("evidence/metric-provenance-transfer-v1.json", "d87436a4cb1781403552d5c184526fa098d197849373e9dd07edfa4d655f60e6"),
    ("evidence/quadratic-residual-fold-v1.json", "435d128167cbd0e2773f7d5a9a28820431224984868891fc6cdf4b877111ae6c"),
    ("evidence/nested-schur-metric-fold-v1.json", "e4f01a23273fc6b59010b8c080686609ad11d8f9cb1352aeb708b97ecbe6b681"),
    ("evidence/singular-harmonic-metric-fold-v1.json", "32ac8aaeb92f8580a9d3cf0e510e9576bcd9a030f308612d3fa779f83ed6c0de"),
    ("evidence/polyhedral-metric-response-v1.json", "b3f5c46616f9f3d6eefbe332c5e5604d3cb4a38b74da01f99dc37d5b1b143965"),
    ("evidence/local-metric-geometry-v1.json", "1700b7c399dec7e0d277a7f2e5e0e4b2cdf76d373e78392c4daf7b0c21a96aa2"),
    ("evidence/factorization-metric-fibres-v1.json", "4dbb7568afd6e1df3399e67cfd29813bb1899f1e686f2435cd940876537dc5c4"),
    ("evidence/metric-holonomy-residual-v1.json", "25a7f8b78c28b364be8ea7300a5cd98b349e201749289e21414549d63e32041e"),
    ("evidence/orbital-derived-metrics-v1.json", "80c683b0b7f20d6f3f13820581e52ab9a444f090e2595c0742a5f6200baadc61"),
    ("evidence/metric-lineage-adapters-v1.json", "b45c4ad11c3a0d2b21cb8479dd31c7ec2420c83fe759fdc0fcc64738a9ef68ae"),
)

# A path ending in a list is counted by length.  A path ending in a scalar is
# counted by that scalar.  Adapter entries are sealed separately rather than
# collapsed into one cross-lineage family.
FAMILY_SPECS = (
    ("finite-metric/source-fixtures", 0, ("report", "fixtures"), 4438),
    ("provenance/quotient-paths", 1, ("report", "quotient_paths"), 62916),
    ("provenance/path-assignments", 1, ("report", "path_assignment_terms"), 186984),
    ("provenance/nested-fold-cases", 1, ("report", "nested_fold_cases"), 13748),
    ("quadratic/positive-forms", 2, ("report", "forms"), 378),
    ("quadratic/nested-cases", 3, ("report", "nested_cases"), 560),
    ("quadratic/gauge-cases", 3, ("report", "gauge_cases"), 378),
    ("quadratic/base-change-cases", 3, ("report", "block_base_change_cases"), 378),
    ("quadratic/hostile-mixing-cases", 3, ("report", "hostile_mixing_cases"), 378),
    ("singular/positive-semidefinite-forms", 4, ("report", "forms"), 154),
    ("singular/nested-fold-cases", 4, ("report", "nested_singular_cases"), 288),
    ("singular/range-failure-controls", 4, ("report", "range_failure_controls"), 4),
    ("polyhedral/graph-response-fixtures", 5, ("report", "graph_fixtures"), 33),
    ("polyhedral/simplicial-complexes", 5, ("report", "simplicial_complexes"), 5),
    ("polyhedral/path-Morse-collapses", 5, ("report", "path_morse_collapses"), 21),
    ("local-geometry/simplices", 6, ("report", "simplices"), 60),
    ("local-geometry/attachment-controls", 6, ("report", "attachment_controls"), 14),
    ("local-geometry/cone-fans", 6, ("report", "cone_fans"), 6),
    ("factorization/raw-integral-matrices", 7, ("report", "raw_full_rank_matrices"), 15024),
    ("factorization/marked-orbits", 7, ("report", "marked_signed_permutation_orbits"), 406),
    ("factorization/unmarked-base-fibres", 7, ("report", "unmarked_metric_realization_base_fibres"), 386),
    ("holonomy/triangle-transports", 8, ("report", "triangle_transport_assignments"), 512),
    ("holonomy/metric-length-triples", 8, ("report", "metric_length_triples"), 52),
    ("holonomy/two-face-transports", 8, ("report", "two_face_transport_assignments"), 32768),
    ("orbital/invariant-finite-metrics", 9, ("report", "realized_invariant_metrics"), 275),
    ("orbital/metric-chain-panels", 9, ("report", "metric_chain_panels"), 324),
    ("adapter/poly", 10, ("report", "adapters", 0, "source_records"), 27),
    ("adapter/fold", 10, ("report", "adapters", 1, "source_records"), 378),
    ("adapter/factorization", 10, ("report", "adapters", 2, "source_records"), 406),
    ("adapter/object-per-dimension", 10, ("report", "adapters", 3, "source_records"), 3),
    ("adapter/ETP", 10, ("report", "adapters", 4, "source_records"), 36),
    ("adapter/EML", 10, ("report", "adapters", 5, "source_records"), 45),
    ("adapter/path", 10, ("report", "adapters", 6, "source_records"), 32),
    ("adapter/reflection", 10, ("report", "adapters", 7, "source_records"), 16),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def resolve(value, path):
    for key in path:
        value = value[key]
    return value


def load_sources():
    sources = []
    for path, expected in SOURCE_ARCHIVES:
        raw = (root() / path).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise AssertionError(f"Work 684 census source changed: {path}")
        payload = json.loads(raw)
        if payload["failures"] != 0:
            raise AssertionError(f"Work 684 failed source archive: {path}")
        sources.append(payload)
    return tuple(sources)


def manifest_rows():
    sources = load_sources()
    rows = []
    for namespace, source_index, field_path, expected_count in FAMILY_SPECS:
        payload = sources[source_index]
        value = resolve(payload, field_path)
        count = len(value) if isinstance(value, list) else int(value)
        if count != expected_count:
            raise AssertionError(f"Work 684 family changed: {namespace}")
        report = payload["report"]
        rows.append({
            "namespace": namespace,
            "source_archive": SOURCE_ARCHIVES[source_index][0],
            "source_sha256": SOURCE_ARCHIVES[source_index][1],
            "source_identifier": report["identifier"],
            "count_path": tuple(field_path),
            "literal_records": count,
            "family_seal": digest({
                "namespace": namespace,
                "source_archive_digest": payload["archive_digest"],
                "source_report_digest": report["digest"],
                "count_path": field_path,
                "literal_records": count,
            }),
        })
    return tuple(rows)


def evidence_payload():
    rows = manifest_rows()
    exclusions = {
        "candidate": None,
        "score": None,
        "target_property": None,
        "cross_family_signature": None,
        "selected_route": None,
        "property_query": None,
        "historical_replays": (),
        "next_stage": "orbital_schur_intersection loads this sealed archive",
    }
    checks = {
        "thirty_four_typed_families": len(rows) == 34,
        "three_hundred_twenty_one_thousand_four_hundred_thirty_three_records": sum(row["literal_records"] for row in rows) == 321433,
        "eleven_source_archives": len(SOURCE_ARCHIVES) == 11,
        "unique_namespaces": len({row["namespace"] for row in rows}) == len(rows),
        "all_family_seals_sha256": all(len(row["family_seal"]) == 64 for row in rows),
        "all_sources_failure_free": True,
        "no_candidate": exclusions["candidate"] is None,
        "no_score": exclusions["score"] is None,
        "no_target_property": exclusions["target_property"] is None,
        "no_cross_family_signature": exclusions["cross_family_signature"] is None,
        "no_selected_route": exclusions["selected_route"] is None,
        "no_property_query": exclusions["property_query"] is None,
        "no_historical_replay": not exclusions["historical_replays"],
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "boundary": (
            "Hash-addressed generated families are sealed before any "
            "cross-family property query. Counts are not type identifications."
        ),
        "source_archives": SOURCE_ARCHIVES,
        "families": rows,
        "exclusions": exclusions,
        "summary": {
            "typed_families": len(rows),
            "literal_records": sum(row["literal_records"] for row in rows),
            "source_archives": len(SOURCE_ARCHIVES),
            "property_queries": 0,
            "selected_routes": 0,
            "historical_work_replays": 0,
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    typed_families: int
    literal_records: int
    source_archives: int
    property_queries: int
    selected_routes: int
    historical_work_replays: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        **payload["summary"],
        failures=payload["failures"] + int(not committed),
        conclusion=(
            "thirty-four-typed-families-and-321433-generated-records-are-"
            "hash-sealed-before-comparison-with-no-route-property-or-replay"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.typed_families == 34,
        report.literal_records == 321433,
        report.source_archives == 11,
        report.property_queries == report.selected_routes == 0,
        report.historical_work_replays == 0,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 684 effective residual metric census")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2,
                     sort_keys=True))
