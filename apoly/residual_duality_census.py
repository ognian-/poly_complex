"""Work 652: candidate-free census for residual duality.

The census freezes literal probe families by hash-addressed reference.  It
computes family counts and independent literal digests, but no shared
signature, candidate relation, score, or target property.  Work 653 is the
first property-query stage.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work652-residual-duality-census/v1"
ARCHIVE_PATH = "evidence/residual-duality-census-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e7d4e1aca617dc09397eef66b249af7bcaaab651c2ee550798af3cb99640bba0"
EXPECTED_REPORT_DIGEST = "017e8ab7606e55d594b48f7f33c92cef08231fc422282228ad5bd488af7ac104"

SOURCE_PINS = (
    ("apoly/residual_groupoid_probe_grammar.py", "07f3d3a79a0cfd58c838c5b97323f3e7f81774920ded05e78d8e9e52fc67fe4d"),
    ("evidence/residual-groupoid-probe-grammar-v1.json", "759bad45182a94f78b2353cf19329ad0070e5b9fbbf5396bd1a1f00368d7d637"),
    ("apoly/integral_ETP_bockstein.py", "8a59ca2327e67781031a9004485f74e0b48c7dc3fdee903fb09cb7c3fe447a66"),
    ("evidence/integral-ETP-bockstein-v1.json", "fd37db76bfeeba73a0448f2d5237a3d5bd771779bfe021addf4297528f4abe9d"),
    ("apoly/XA_affine_envelope.py", "23cf7279c64119a98c3e2b6548834ab2081e65f541e79ac4dd4044d06c7e0208"),
    ("evidence/XA-affine-envelope-v1.json", "f57a67f0b210f95db9156ea868afd72a603df10e4b58fd19aadcb4c6d2e1b809"),
    ("apoly/discriminant_duality.py", "211af0b15e5d3ff445e500126adf48b33315fbdfb89c425f8fa370cee6adc182"),
    ("evidence/discriminant-duality-v1.json", "2d967147c2e467ad0ecb73ccdc357ffbafe038cc6a8e365fef5aefa0994a4fe8"),
    ("apoly/intrinsic_quadratic_characters.py", "9e0d93d764a7cdb8d69e0476a761964e01932e192659d64be33c0dc3f8aa71e8"),
    ("evidence/intrinsic-quadratic-characters-v1.json", "22e138a3386052c134867a1e1159826dc5c19f5ead61206ede1c39831ea3600a"),
    ("apoly/algebraic_inertia_cotangent.py", "8e442e82aa7d3a3ebd79387b3bbe2523eae71b5bc7e41fc6f6edee037cee12f3"),
    ("evidence/algebraic-inertia-cotangent-v1.json", "328c517e1afac03e6e6120a8ad3ccf129f32a38916fc1472a0046900a6c71270"),
    ("apoly/arithmetic_Gram_reflection.py", "b5e85c61f76a79f216f4120c5ac7275521951289fbefe74be1a755a5304d5df2"),
    ("evidence/arithmetic-Gram-reflection-v1.json", "d755730bfe681b1dcf068af2e50c14182dc6f4deadd02959315852fe5f92f5e0"),
    ("apoly/profinite_cylinder_integration.py", "ecd22fe132c709b4cc40920e4941edd0b0575f9cb20ab8fbc3afefe735596f99"),
    ("evidence/profinite-cylinder-integration-v1.json", "046f3c30f596788a97c63138016d2308ec051b1827175ea4edc139f26826e3a6"),
    ("apoly/intrinsic_transfer_traces.py", "c65fbdb4904ca2b827aa6f7e72a584cbe8b3cb9d59fd17c46219c71800490149"),
    ("evidence/intrinsic-transfer-traces-v1.json", "4659143a6fe09330985d67694df059001832f95b89234c100fa09cfaa5d5c659"),
)

# Family names are typed; sharing a count or digest would not identify types.
FAMILY_SPECS = (
    ("residual_groupoid/affine_actions", "evidence/residual-groupoid-probe-grammar-v1.json", "action_records", 546),
    ("integral_ETP/chain_complexes", "evidence/integral-ETP-bockstein-v1.json", "integral_complexes", 1226),
    ("integral_ETP/coefficient_records", "evidence/integral-ETP-bockstein-v1.json", "coefficient_records", 13486),
    ("XA/affine_torsor_panels", "evidence/XA-affine-envelope-v1.json", "records", 135),
    ("lattice/discriminant_modules", "evidence/discriminant-duality-v1.json", "lattice_records", 120),
    ("lattice/quadratic_characters", "evidence/intrinsic-quadratic-characters-v1.json", "records", 120),
    ("algebraic/inertia_cotangent_panels", "evidence/algebraic-inertia-cotangent-v1.json", "records", 112),
    ("arithmetic/Gram_embedding_matrices", "evidence/arithmetic-Gram-reflection-v1.json", "records", 15024),
    ("profinite/bonding_maps", "evidence/profinite-cylinder-integration-v1.json", "bonding_records", 20),
    ("profinite/continuous_characters", "evidence/profinite-cylinder-integration-v1.json", "character_records", 425),
    ("transfer/periodic_traces", "evidence/intrinsic-transfer-traces-v1.json", "trace_power_records", 88),
    ("transfer/tower_intertwiners", "evidence/intrinsic-transfer-traces-v1.json", "tower_compatibility_records", 8),
    ("transfer/quadratic_operators", "evidence/intrinsic-transfer-traces-v1.json", "quadratic_transfer_records", 120),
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
    raw = json.dumps(canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def load(path: str):
    return json.loads((root() / path).read_text())


def assert_sources() -> None:
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 652 source pin changed: {path}")


def literal_manifest():
    cache = {}
    rows = []
    for family, path, key, expected_count in FAMILY_SPECS:
        payload = cache.setdefault(path, load(path))
        records = payload[key]
        if not isinstance(records, list) or len(records) != expected_count:
            raise AssertionError(f"unexpected literal family: {family}")
        rows.append({
            "family": family,
            "source_archive": path,
            "json_key": key,
            "count": len(records),
            "literal_digest": digest(records),
            "seal_mode": "sha256-pinned-reference-plus-canonical-literal-digest",
        })
    return tuple(rows)


def evidence_payload():
    assert_sources()
    manifest = literal_manifest()
    counts = {row["family"]: row["count"] for row in manifest}
    exclusions = {
        "candidate": None,
        "score": None,
        "target_property": None,
        "cross_family_filter": None,
        "shared_signature": None,
        "property_selected_records": [],
        "named_control_admission": [],
        "historical_replays": [],
        "reason": "Work 653 is the first property-query and comparison stage",
    }
    checks = {
        "thirteen_typed_families": len(manifest) == 13,
        "thirty_one_thousand_four_hundred_thirty_literals": sum(counts.values()) == 31430,
        "all_expected_counts_exact": tuple(counts.values()) == tuple(spec[3] for spec in FAMILY_SPECS),
        "all_source_archives_current": all(load(path)["failures"] == 0 for path in sorted({spec[1] for spec in FAMILY_SPECS})),
        "all_source_identifiers_present": all(bool(load(path)["identifier"]) for path in sorted({spec[1] for spec in FAMILY_SPECS})),
        "all_literal_digests_sha256": all(len(row["literal_digest"]) == 64 for row in manifest),
        "all_namespaces_typed": all("/" in row["family"] for row in manifest),
        "affine_actions_complete": counts["residual_groupoid/affine_actions"] == 546,
        "integral_ETP_complexes_complete": counts["integral_ETP/chain_complexes"] == 1226,
        "integral_ETP_coefficients_complete": counts["integral_ETP/coefficient_records"] == 13486,
        "XA_panels_complete": counts["XA/affine_torsor_panels"] == 135,
        "discriminant_and_character_panels_parallel": counts["lattice/discriminant_modules"] == counts["lattice/quadratic_characters"] == 120,
        "algebraic_panels_complete": counts["algebraic/inertia_cotangent_panels"] == 112,
        "Gram_matrix_panel_complete": counts["arithmetic/Gram_embedding_matrices"] == 15024,
        "profinite_bonds_and_characters_complete": counts["profinite/bonding_maps"] == 20 and counts["profinite/continuous_characters"] == 425,
        "transfer_panels_complete": counts["transfer/periodic_traces"] == 88 and counts["transfer/tower_intertwiners"] == 8 and counts["transfer/quadratic_operators"] == 120,
        "no_candidate": exclusions["candidate"] is None,
        "no_score": exclusions["score"] is None,
        "no_target_property": exclusions["target_property"] is None,
        "no_cross_family_filter": exclusions["cross_family_filter"] is None,
        "no_shared_signature": exclusions["shared_signature"] is None,
        "no_property_selection": not exclusions["property_selected_records"],
        "no_named_control_admission": not exclusions["named_control_admission"],
        "no_historical_replay": not exclusions["historical_replays"],
    }
    payload = {
        "format_version": 1,
        "identifier": "Coh_poly/work652-residual-duality-census-evidence/v1",
        "source_pins": SOURCE_PINS,
        "seal_semantics": {
            "literal_storage": "source archive, addressed by exact SHA-256",
            "family_identity": "typed namespace plus JSON key plus canonical literal digest",
            "copied_literal_records": False,
            "reason_not_copied": "avoid duplicating 31,430 already frozen records without weakening their seal",
        },
        "manifest": manifest,
        "exclusions": exclusions,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(bool(value) for value in checks.values()),
        "failures": sum(not bool(value) for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence() -> None:
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    families: int
    literal_records: int
    checks: int
    passed: int
    failures: int
    candidate: None
    score: None
    target_property: None
    cross_family_filter: None
    copied_literal_records: bool
    historical_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        families=len(payload["manifest"]),
        literal_records=sum(row["count"] for row in payload["manifest"]),
        checks=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        candidate=None,
        score=None,
        target_property=None,
        cross_family_filter=None,
        copied_literal_records=False,
        historical_replays=0,
        conclusion="thirteen-typed-families-and-all-31430-literal-records-are-hash-sealed-before-any-cross-lineage-property-query",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.families == 13,
        report.literal_records == 31430,
        report.checks == report.passed == 24,
        report.candidate is report.score is report.target_property is report.cross_family_filter is None,
        not report.copied_literal_records,
        report.historical_replays == 0,
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    return report, checks


def main() -> int:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    report, checks = self_check(freeze_digest=not args.write, check_committed=True)
    print(json.dumps(canonical(report), indent=2, sort_keys=True))
    return 0 if all(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
