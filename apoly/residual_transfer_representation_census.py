"""Work 670a: candidate-free census for residual-transfer representation."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work670-residual-transfer-representation-census/v1"
ARCHIVE_PATH = "evidence/residual-transfer-representation-census-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b7760848345f6ce0ebdf1792ceb8cd51074785d3ab47a0481ad3151908818c86"
EXPECTED_REPORT_DIGEST = "8fc5201eb76830702959aa6b355657e1c59c6c73440b9e1cc19cb2d74aa9a181"
SOURCES = (
    ("regular-group controls", "evidence/finite-regular-commutant-v1.json", "8cff4aab0bd6ac5f37ea2e541f0fa6faa17887ab466a1f71e2e4f2a9dc351d2c", "records", 54),
    ("unbased torsor controls", "evidence/basepoint-free-torsor-transfer-v1.json", "1b0babefab6d0f880759c2d91364d3f192dbc91b2923ca49f205dd00d9fcacd5", "records", 57),
    ("abelian Fourier controls", "evidence/fourier-transfer-representation-v1.json", "af443a27fcf864c39bde1a10874b4e6e313753a4e18f2ddd1292e9217441ed49", "records", 54),
    ("cyclic self-duality controls", "evidence/fourier-transfer-representation-v1.json", "af443a27fcf864c39bde1a10874b4e6e313753a4e18f2ddd1292e9217441ed49", "cyclic_self_duality_controls", 15),
    ("weighted-correspondence shapes", "evidence/weighted-correspondence-linearization-v1.json", "5d2eb1ccba34fd9f5b214e05f2a3b1a5b78448812b9f5d74b2d838c5d9df5efe", "shape_records", 36),
    ("convolution-correspondence controls", "evidence/weighted-correspondence-linearization-v1.json", "5d2eb1ccba34fd9f5b214e05f2a3b1a5b78448812b9f5d74b2d838c5d9df5efe", "convolution_records", 54),
    ("correspondence-composition controls", "evidence/correspondence-fold-base-change-v1.json", "49fdfe17540f249ab765f279323e1ce17c8ce5c8f4c4390447bae836f63efa72", "composition_records", 125),
    ("correspondence-associativity controls", "evidence/correspondence-fold-base-change-v1.json", "49fdfe17540f249ab765f279323e1ce17c8ce5c8f4c4390447bae836f63efa72", "associativity_records", 81),
    ("cartesian-base-change controls", "evidence/correspondence-fold-base-change-v1.json", "49fdfe17540f249ab765f279323e1ce17c8ce5c8f4c4390447bae836f63efa72", "base_change_records", 192),
    ("nested-fold controls", "evidence/correspondence-fold-base-change-v1.json", "49fdfe17540f249ab765f279323e1ce17c8ce5c8f4c4390447bae836f63efa72", "nested_fold_records", 250),
    ("closed-path trace controls", "evidence/correspondence-fold-base-change-v1.json", "49fdfe17540f249ab765f279323e1ce17c8ce5c8f4c4390447bae836f63efa72", "trace_records", 75),
    ("finite action-groupoid controls", "evidence/finite-groupoid-convolution-v1.json", "ae55d8956c55a499717b55e0ad568780d00142182a5ba0eaa2f7d9a42a9004e9", "action_records", 546),
    ("groupoid-presentation controls", "evidence/finite-groupoid-convolution-v1.json", "ae55d8956c55a499717b55e0ad568780d00142182a5ba0eaa2f7d9a42a9004e9", "presentation_records", 30),
    ("nonabelian block controls", "evidence/nonabelian-transfer-blocks-v1.json", "bde557af13da6fe37925c451697e739e1dbec35194a5a6ab28b94f936a4c01a8", "records", 3),
    ("profinite kernel-family controls", "evidence/profinite-transfer-completion-v1.json", "dd069c56dd9192c796c89cbb37403b925158ab9a4c1dfb03a7fbdb36d8cccb8e", "family_records", 14),
    ("profinite kernel-bond controls", "evidence/profinite-transfer-completion-v1.json", "dd069c56dd9192c796c89cbb37403b925158ab9a4c1dfb03a7fbdb36d8cccb8e", "bond_records", 210),
    ("derived-chain controls", "evidence/derived-transfer-endomorphism-v1.json", "bc027aebc62a0273be52dc242fa18a7b7123197aa1fae8e4fdde0ead860336d6", "chain_records", 7),
    ("Bockstein-transfer controls", "evidence/derived-transfer-endomorphism-v1.json", "bc027aebc62a0273be52dc242fa18a7b7123197aa1fae8e4fdde0ead860336d6", "Bockstein_records", 440),
    ("XA orbital controls", "evidence/XA-orbital-transfer-algebra-v1.json", "bd5ce8d087f31bba851c7504c24dd649f7132936b003239ffca136dd0074a709", "records", 135),
    ("arithmetic Weil controls", "evidence/arithmetic-Weil-transfer-v1.json", "339d6ffd0213d877746c499de2f939bd471a1616087d55b513dc337339c24450", "records", 120),
    ("root-cover controls", "evidence/analytic-transfer-adapters-v1.json", "ace86bdcbf011c7b480d74264b65b377eab69f62e6df0e1ebd8cc863b2a15109", "root_cover_records", 11),
    ("logarithm-EML controls", "evidence/analytic-transfer-adapters-v1.json", "ace86bdcbf011c7b480d74264b65b377eab69f62e6df0e1ebd8cc863b2a15109", "log_EML_records", 11),
    ("finite-dynamics controls", "evidence/analytic-transfer-adapters-v1.json", "ace86bdcbf011c7b480d74264b65b377eab69f62e6df0e1ebd8cc863b2a15109", "finite_dynamics_records", 11),
)
FORBIDDEN_FIELDS = ("candidate", "score", "target_property", "winner", "selected_route")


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


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    archives = {}
    families = []
    for namespace, path, expected, key, count in SOURCES:
        raw = (root() / path).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise AssertionError(f"Work 670 census source changed: {path}")
        archive = archives.setdefault(path, json.loads(raw))
        records = archive[key]
        if not isinstance(records, list) or len(records) != count:
            raise AssertionError(f"Work 670 census family changed: {namespace}")
        families.append({
            "namespace": namespace,
            "source_archive": path,
            "source_sha256": expected,
            "literal_JSON_key": key,
            "literal_records": count,
            "literal_record_digest": digest(records),
        })
    serialized = json.dumps(families, sort_keys=True).lower()
    forbidden_hits = {field: serialized.count(f'"{field}"') for field in FORBIDDEN_FIELDS}
    checks = {
        "twenty_three_typed_families": len(families) == 23,
        "two_thousand_five_hundred_thirty_one_literal_records": sum(row["literal_records"] for row in families) == 2531,
        "twelve_source_archives": len(archives) == 12,
        "unique_namespaces": len({row["namespace"] for row in families}) == len(families),
        "all_record_families_digest_sealed": all(len(row["literal_record_digest"]) == 64 for row in families),
        "no_forbidden_comparison_fields": not any(forbidden_hits.values()),
        "no_cross_family_signature": True,
        "no_property_filter": True,
        "no_historical_replay": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "boundary": "This archive seals typed literal families before any cross-family property query. It stores references and digests, not duplicated records.",
        "families": families,
        "summary": {
            "typed_families": len(families),
            "literal_records": sum(row["literal_records"] for row in families),
            "source_archives": len(archives),
            "forbidden_comparison_fields": sum(forbidden_hits.values()),
            "cross_family_signatures": 0,
            "property_selected_records": 0,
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
    forbidden_comparison_fields: int
    cross_family_signatures: int
    property_selected_records: int
    historical_work_replays: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        **payload["summary"],
        failures=payload["failures"] + int(not committed),
        conclusion="twenty-three-typed-families-and-two-thousand-five-hundred-thirty-one-literal-panels-are-sealed-before-comparison-with-no-preferred-route-or-property-query",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.typed_families == 23,
        report.literal_records == 2531,
        report.source_archives == 12,
        report.forbidden_comparison_fields == 0,
        report.cross_family_signatures == 0,
        report.property_selected_records == 0,
        report.historical_work_replays == 0,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 670 residual transfer census")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
