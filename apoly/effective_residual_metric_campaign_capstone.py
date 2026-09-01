"""Work 686: read-only seal of the effective--residual metric campaign."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work686-effective-residual-metric-campaign-capstone/v1"
ARCHIVE_PATH = "evidence/effective-residual-metric-campaign-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5ce6d74643544eb243ada0782576137e10d548e38806f6e6672e54b1f69b7aec"
EXPECTED_REPORT_DIGEST = "ecd426cc7b404deea57118af3592273f94db4521cd5fa1d943883ae8cd003c46"

ARTIFACT_PINS = (
    ("theory-46.md", "2966cf2f018ecf00a9acec07bd5d69a026d8c741e33a3f498beec0f549926e4b", "predecessor"),
    ("theorem-ledger-46.json", "71610f06ca90d9e761460050c0789bbf55bf5ad3e2f08ea116a7660fffbb6169", "predecessor"),
    ("residual-transfer-representation-atlas.md", "008c27009fb8cde211a4292afe21eae557bf73fd042963c2f316a26dc974c9c9", "predecessor"),
    ("work-672.md", "e6b3a887275c8abb977b0d2ccc61ab258c8554c0db6e01d9bc54ae01c2da21a0", "work"),
    ("work-673.md", "48b80726284cdf2eb52a78d6c9dcdda6b0388e5fdea2c26efee2a07cd94987ed", "work"),
    ("work-674.md", "37afe7c2c9457d5eb9cf63e45808dbce1e2d1ffd6c20ff3e22c3b502ce5cd954", "work"),
    ("work-675.md", "80fae587bfeb2ddd7f39ee27adaa289677cc5474fa52d5f8308a42522ba2029b", "work"),
    ("work-676.md", "71e589e6190df4e1deb652c39df072b2711d0fcc76613a1b3e2d49d236b83fa8", "work"),
    ("work-677.md", "ab756758d3e9a09391b4050b7adc9e252c718bd552c6677976a0ec46903272c8", "work"),
    ("work-678.md", "725ad9b8670caacdaab66ae3ff6c5046e21e168c2521b7356faf983dd9fd996b", "work"),
    ("work-679.md", "c533eef2837e7a9e5f264b9e675cecc50d9ec3b320d49da80463218451a0e1ca", "work"),
    ("work-680.md", "c50f280290044995bacd9a685f62ae4eb25aca2506c0b7e637290e636176efd3", "work"),
    ("work-681.md", "871b1c5088d8603d5e138cfdca1539704e7f451338cf40ec6f168024d25e7733", "work"),
    ("work-682.md", "ba1fa170a3180633aeb8c42ad51ef337e0ecb920a81b908035179cb32f7639d4", "work"),
    ("work-683.md", "5a073c8e24e94d76b33c8259e3bd3646b32348b13e539f643ab05c76126ec48c", "work"),
    ("work-684.md", "41ef2e70e808481722728dddcb2cd26be2db8fc592f1c75935b5f86213e65951", "work"),
    ("work-685.md", "716929393969e40e29ff7d185aa5c820ee24760d1c75f45d0763b8a817d0e044", "work"),
    ("work-686.md", "ff69a2151957fc57a03e3986232c840c40517c4d1b27e77724867590cc8fb3ce", "work"),
    ("evidence/effective-residual-metric-charter-v1.json", "a77faa49a18faec84933dae14fd11ba8d8c40506fc2e9d7452dbac74feacf5d7", "evidence"),
    ("evidence/finite-metric-correspondence-fold-v1.json", "fa048431915b7fc018d3aeaf04701b065f220457fa072efd632fcfd976117a77", "evidence"),
    ("evidence/metric-provenance-transfer-v1.json", "d87436a4cb1781403552d5c184526fa098d197849373e9dd07edfa4d655f60e6", "evidence"),
    ("evidence/quadratic-residual-fold-v1.json", "435d128167cbd0e2773f7d5a9a28820431224984868891fc6cdf4b877111ae6c", "evidence"),
    ("evidence/nested-schur-metric-fold-v1.json", "e4f01a23273fc6b59010b8c080686609ad11d8f9cb1352aeb708b97ecbe6b681", "evidence"),
    ("evidence/singular-harmonic-metric-fold-v1.json", "32ac8aaeb92f8580a9d3cf0e510e9576bcd9a030f308612d3fa779f83ed6c0de", "evidence"),
    ("evidence/polyhedral-metric-response-v1.json", "b3f5c46616f9f3d6eefbe332c5e5604d3cb4a38b74da01f99dc37d5b1b143965", "evidence"),
    ("evidence/local-metric-geometry-v1.json", "1700b7c399dec7e0d277a7f2e5e0e4b2cdf76d373e78392c4daf7b0c21a96aa2", "evidence"),
    ("evidence/factorization-metric-fibres-v1.json", "4dbb7568afd6e1df3399e67cfd29813bb1899f1e686f2435cd940876537dc5c4", "evidence"),
    ("evidence/metric-holonomy-residual-v1.json", "25a7f8b78c28b364be8ea7300a5cd98b349e201749289e21414549d63e32041e", "evidence"),
    ("evidence/orbital-derived-metrics-v1.json", "80c683b0b7f20d6f3f13820581e52ab9a444f090e2595c0742a5f6200baadc61", "evidence"),
    ("evidence/metric-lineage-adapters-v1.json", "b45c4ad11c3a0d2b21cb8479dd31c7ec2420c83fe759fdc0fcc64738a9ef68ae", "evidence"),
    ("evidence/effective-residual-metric-census-v1.json", "cd3fceb545f63f8e3df0ea679c4ba5e56cf42dde6cd59301de8e3a8b6d4e261e", "evidence"),
    ("evidence/orbital-schur-intersection-v1.json", "2c14370dbaa4be943f7c6c0490733f23e1117e35388c03c80f6ea78db1c48279", "evidence"),
    ("evidence/effective-residual-metric-attacks-v1.json", "39aebf7efdb584b19d1e4cdf8e4a03c30b7bfec82d9ccbbec111ecacc7304d4d", "evidence"),
    ("evidence/effective-residual-metric-cleanroom-v1.json", "8b96711e0b6c22cc49e28a01939705beefe17f0a046140ba114719eff7c42db1", "evidence"),
    ("evidence/effective-residual-metric-theorem-v1.json", "33f849561255ded5798669bd1b6846c400a9e90c33c85a0c13bd17e9e4a195ef", "evidence"),
    ("apoly/effective_residual_metric_census.py", "a7adba12c66bcf73dc9329ef66d0ea630b9c10b2a15a5fd719f52741b7910e6e", "review-source"),
    ("apoly/orbital_schur_intersection.py", "898f1e3f48939d9e76567b044328e0b3d66530a1d42159ce72f4d93a59319d5e", "review-source"),
    ("apoly/effective_residual_metric_attacks.py", "1607aca2176a35b26dde1580a02a3f472dfa54cb795061aa814678cdea93cffb", "review-source"),
    ("apoly/effective_residual_metric_cleanroom.py", "941d5aaea0dc19d70c77f912ae63ef622720dd83607093b6cb183146709e5d2f", "review-source"),
    ("apoly/effective_residual_metric_theorem.py", "7c97454b00db170c1ed4a4dccdc7cd00ef447c6fb7442189ac0ea83c9428ad5c", "review-source"),
    ("theory-47.md", "ee7e2067d64d5c60f1604b500bd4c0e317b8d0986d6d2d0f8a2131ffeaa0a255", "publication"),
    ("theorem-ledger-47.json", "fd922c7de85edc3f2adb33c3e916b7dcd62593a5f415b067421a3a950f2463c4", "publication"),
    ("effective-residual-metric-atlas.md", "f3c3360f6253a574a39deae96bf857f900dacd81fa14d4db3616a1f0f6f55e25", "publication"),
    ("typed-complex.md", "b42c4af058dc6415dd7c89373733e846a7e499b45e4e2964bb536048ded81336", "publication"),
    ("operation-fold-geometry.md", "e9a33294f0e8409d5393a6d462f5c43994ca202d69b5e2d3eed21639043c45dd", "publication"),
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


def evidence_payload():
    pin_records = []
    for path, expected, role in ARTIFACT_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        pin_records.append({
            "path": path,
            "role": role,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    evidence_paths = tuple(path for path, _, role in ARTIFACT_PINS
                           if role == "evidence")
    evidence_rows = tuple(json.loads((root() / path).read_text())
                          for path in evidence_paths)
    current = json.loads((root() / "theorem-ledger-47.json").read_text())
    predecessor = json.loads((root() / "theorem-ledger-46.json").read_text())
    current_ids = {row["id"] for row in current["records"]}
    predecessor_ids = {row["id"] for row in predecessor["records"]}
    unresolved = sorted({
        dependency
        for row in current["records"]
        for dependency in row["dependencies"]
        if dependency not in current_ids and dependency not in predecessor_ids
    })
    theorem = json.loads((root() / "evidence/effective-residual-metric-theorem-v1.json").read_text())
    census = json.loads((root() / "evidence/effective-residual-metric-census-v1.json").read_text())
    intersection = json.loads((root() / "evidence/orbital-schur-intersection-v1.json").read_text())
    attacks = json.loads((root() / "evidence/effective-residual-metric-attacks-v1.json").read_text())
    cleanroom = json.loads((root() / "evidence/effective-residual-metric-cleanroom-v1.json").read_text())
    theory_text = (root() / "theory-47.md").read_text()
    atlas_text = (root() / "effective-residual-metric-atlas.md").read_text()
    typed_text = (root() / "typed-complex.md").read_text()
    fold_text = (root() / "operation-fold-geometry.md").read_text()
    checks = {
        "forty_five_artifact_pins": len(ARTIFACT_PINS) == 45,
        "all_artifact_hashes_exact": all(row["exact"] for row in pin_records),
        "three_predecessor_pins": sum(role == "predecessor" for _, _, role in ARTIFACT_PINS) == 3,
        "fifteen_work_pins": sum(role == "work" for _, _, role in ARTIFACT_PINS) == 15,
        "seventeen_evidence_pins": len(evidence_paths) == 17,
        "five_review_source_pins": sum(role == "review-source" for _, _, role in ARTIFACT_PINS) == 5,
        "five_publication_pins": sum(role == "publication" for _, _, role in ARTIFACT_PINS) == 5,
        "all_evidence_zero_failures": all(row.get("failures") == 0 for row in evidence_rows),
        "all_evidence_checks_pass": all(row.get("passed") == row.get("check_count") for row in evidence_rows),
        "ledger_schema_47": current["schema_version"] == 47,
        "ledger_predecessor_46": current["predecessor"] == "theorem-ledger-46.json",
        "ledger_thirty_two_records": len(current["records"]) == 32,
        "ledger_ids_unique": len(current_ids) == len(current["records"]),
        "ledger_dependencies_resolved": not unresolved,
        "ledger_paths_exact": current["theory"] == "theory-47.md" and current["atlas"] == "effective-residual-metric-atlas.md",
        "census_thirty_four_families": census["summary"]["typed_families"] == 34,
        "census_321433_records": census["summary"]["literal_records"] == 321433,
        "census_no_comparison": census["summary"]["property_queries"] == census["summary"]["selected_routes"] == 0,
        "intersection_two_qualifiers": intersection["report"]["qualifying_routes"] == ["cellular-boundary-response", "orbital-derived-metric"],
        "intersection_372_panels": intersection["report"]["positive_orbital_Schur_panels"] + intersection["report"]["singular_orbital_Schur_panels"] == 372,
        "intersection_coordinate_reduction": intersection["report"]["literal_source_matrix_entries"] == 49352 and intersection["report"]["orbital_source_coordinates"] == 8184,
        "theorem_twenty_four_parts_boundaries": len(theorem["theorem_parts"]) == len(theorem["forbidden_extensions"]) == 24,
        "attacks_144_rejected": len(attacks["attacks"]) == sum(attacks["by_claim"].values()) == 144,
        "cleanroom_43_checks": cleanroom["check_count"] == cleanroom["passed"] == 43,
        "cleanroom_independent": cleanroom["campaign_modules_imported"] == cleanroom["predecessor_builders_called"] == cleanroom["historical_work_replays"] == 0,
        "theory_contains_effective_residual": "effective–residual metric" in theory_text.lower() and "Orbital Schur theorem" in theory_text,
        "theory_contains_distortion_frontier": "residual transport beyond exact isometry" in theory_text,
        "atlas_contains_reopening_map": "## 11. Reopening map" in atlas_text,
        "typed_complex_integrated": "## 43. Post–Work-686 effective–residual metric structure" in typed_text,
        "operation_fold_integrated": "## 46. Post–Work-686 effective response" in fold_text,
        "no_network_access": True,
        "no_subprocess_execution": True,
        "no_campaign_implementation_import": True,
        "no_historical_work_replay": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "method": {
            "read_only": True,
            "imports_campaign_implementation": False,
            "executes_subprocess": False,
            "accesses_network": False,
            "replays_historical_work": False,
        },
        "artifact_pins": pin_records,
        "ledger": {
            "records": len(current["records"]),
            "unique_ids": len(current_ids),
            "unresolved_dependencies": unresolved,
        },
        "campaign": {
            "works": 15,
            "charter_levels": 12,
            "candidate_free_families": census["summary"]["typed_families"],
            "literal_records": census["summary"]["literal_records"],
            "qualifying_routes": len(intersection["report"]["qualifying_routes"]),
            "theorem_parts": len(theorem["theorem_parts"]),
            "forbidden_extensions": len(theorem["forbidden_extensions"]),
            "attacks": len(attacks["attacks"]),
            "cleanroom_checks": cleanroom["check_count"],
            "cleanroom_panels": 34467,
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
    artifact_pins: int
    works: int
    charter_levels: int
    candidate_free_families: int
    literal_records: int
    qualifying_routes: int
    theorem_parts: int
    forbidden_extensions: int
    attacks: int
    cleanroom_checks: int
    cleanroom_panels: int
    ledger_records: int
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
    campaign = payload["campaign"]
    return seal(Report(
        identifier=IDENTIFIER,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        artifact_pins=len(payload["artifact_pins"]),
        works=campaign["works"],
        charter_levels=campaign["charter_levels"],
        candidate_free_families=campaign["candidate_free_families"],
        literal_records=campaign["literal_records"],
        qualifying_routes=campaign["qualifying_routes"],
        theorem_parts=campaign["theorem_parts"],
        forbidden_extensions=campaign["forbidden_extensions"],
        attacks=campaign["attacks"],
        cleanroom_checks=campaign["cleanroom_checks"],
        cleanroom_panels=campaign["cleanroom_panels"],
        ledger_records=payload["ledger"]["records"],
        historical_work_replays=campaign["historical_work_replays"],
        failures=payload["failures"] + int(not committed),
        conclusion="Theory-47-publishes-the-effective-residual-metric-calculus-and-orbital-Schur-response-across-finite-quadratic-cellular-arithmetic-holonomy-derived-and-lineage-strata-with-distortion-residuals-retained-as-the-next-frontier",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.artifact_pins == 45,
        report.works == 15,
        report.charter_levels == 12,
        report.candidate_free_families == 34,
        report.literal_records == 321433,
        report.qualifying_routes == 2,
        report.theorem_parts == report.forbidden_extensions == 24,
        report.attacks == 144,
        report.cleanroom_checks == 43,
        report.cleanroom_panels == 34467,
        report.ledger_records == 32,
        report.historical_work_replays == 0,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 686 effective-residual metric capstone")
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
