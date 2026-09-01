"""Work 671: read-only seal of the residual-transfer representation campaign."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work671-residual-transfer-representation-campaign-capstone/v1"
ARCHIVE_PATH = "evidence/residual-transfer-representation-campaign-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "63d036d5599725349d2147b0822deacb4ae2f08c6f4e3dda61f10fd71ae7b116"
EXPECTED_REPORT_DIGEST = "f763c92e9fd488a912b5cc76d7c78a5a901df92944517e5212d5f5b6513b3b6b"

ARTIFACT_PINS = (
    ("theory-45.md", "edc441236ec02528690630f99728d68948d2101c9a0dc7baa5ac2184e725071e", "predecessor"),
    ("theorem-ledger-45.json", "855aaa7ff4d6ac59c92dfdf70ce41969670abe7e415717c2672475a171118ea5", "predecessor"),
    ("residual-groupoid-duality-atlas.md", "586572e861385f43ae7dc8d639c492cbe9fceb0b4886a3b67cd63c06da325589", "predecessor"),
    ("work-657.md", "7f809158b03f4c82419993ee108697028a1f771c8f2a4a55c2e76b25cbdb50b0", "work"),
    ("work-658.md", "d01c72085b7cc1b7077c58f57cddf10053c7645f75ddfa27d0be256cf3f7467f", "work"),
    ("work-659.md", "2bb5e88b109a1437a988264a085efc15a6bae8e5d16fa0d8b50f4728fbd5b762", "work"),
    ("work-660.md", "f3dce107b6736961cbfceebc9e03556c956c608a643af8241634f87cfc3ffe6e", "work"),
    ("work-661.md", "55ba6b2bac9e00c8f5220ee12362ffd67974d38b5451e846728ecab364da369e", "work"),
    ("work-662.md", "8cc5594207b3add9d3b4910cc3f675b8ab160b1a9a11d7e46593be244437ff4d", "work"),
    ("work-663.md", "1493cf4c8ddb558d2ab544dd19418e32fc1ba4922b494b8e07124f6c62d6a6f3", "work"),
    ("work-664.md", "4107a501c8847916076e88288c185feae589bc8629f8b001a24f8e2a1be733fc", "work"),
    ("work-665.md", "c8e3c35c6438b585fdb2d23e3ea3a60cbf445039ac4997cdcec4dd53d3695f54", "work"),
    ("work-666.md", "b21d368efccf701960f8695e42830f5572dcdcc0ef1b5268bf9951b67b2691dc", "work"),
    ("work-667.md", "7f7f48a9f7eb45a20659502f4efaa7e351c7f43ecfe6ff901ad024a1df05bc79", "work"),
    ("work-668.md", "59a2dbe00dd4fac99c87e25633924dacf55d16e8fd147221b1982c9e27aa378f", "work"),
    ("work-669.md", "6120ade092cf6cdeb91facca1382d47a2fad64d66bc1196e40359bcd884b241a", "work"),
    ("work-670.md", "8801c27a31742792ad2545068a28c38336fba7c254e9714798e44024750df6a3", "work"),
    ("work-671.md", "314925debf9e9cbd3077b9983cfdcc1e7abf41f17d3271976f02103c121a1543", "work"),
    ("evidence/residual-transfer-representation-charter-v1.json", "85489b0837c6a8e833a6d408eb477009ccd3df25bc52ac6d5ee338b995334571", "evidence"),
    ("evidence/finite-regular-commutant-v1.json", "8cff4aab0bd6ac5f37ea2e541f0fa6faa17887ab466a1f71e2e4f2a9dc351d2c", "evidence"),
    ("evidence/basepoint-free-torsor-transfer-v1.json", "1b0babefab6d0f880759c2d91364d3f192dbc91b2923ca49f205dd00d9fcacd5", "evidence"),
    ("evidence/fourier-transfer-representation-v1.json", "af443a27fcf864c39bde1a10874b4e6e313753a4e18f2ddd1292e9217441ed49", "evidence"),
    ("evidence/weighted-correspondence-linearization-v1.json", "5d2eb1ccba34fd9f5b214e05f2a3b1a5b78448812b9f5d74b2d838c5d9df5efe", "evidence"),
    ("evidence/correspondence-fold-base-change-v1.json", "49fdfe17540f249ab765f279323e1ce17c8ce5c8f4c4390447bae836f63efa72", "evidence"),
    ("evidence/finite-groupoid-convolution-v1.json", "ae55d8956c55a499717b55e0ad568780d00142182a5ba0eaa2f7d9a42a9004e9", "evidence"),
    ("evidence/nonabelian-transfer-blocks-v1.json", "bde557af13da6fe37925c451697e739e1dbec35194a5a6ab28b94f936a4c01a8", "evidence"),
    ("evidence/profinite-transfer-completion-v1.json", "dd069c56dd9192c796c89cbb37403b925158ab9a4c1dfb03a7fbdb36d8cccb8e", "evidence"),
    ("evidence/derived-transfer-endomorphism-v1.json", "bc027aebc62a0273be52dc242fa18a7b7123197aa1fae8e4fdde0ead860336d6", "evidence"),
    ("evidence/XA-orbital-transfer-algebra-v1.json", "bd5ce8d087f31bba851c7504c24dd649f7132936b003239ffca136dd0074a709", "evidence"),
    ("evidence/arithmetic-Weil-transfer-v1.json", "339d6ffd0213d877746c499de2f939bd471a1616087d55b513dc337339c24450", "evidence"),
    ("evidence/analytic-transfer-adapters-v1.json", "ace86bdcbf011c7b480d74264b65b377eab69f62e6df0e1ebd8cc863b2a15109", "evidence"),
    ("evidence/residual-transfer-representation-census-v1.json", "b7760848345f6ce0ebdf1792ceb8cd51074785d3ab47a0481ad3151908818c86", "evidence"),
    ("evidence/residual-transfer-representation-review-v1.json", "2a41b2ec8faad30da7bad0542dd243dfcc8c74c61b4be5b2bceec3111b89bf84", "evidence"),
    ("evidence/residual-transfer-representation-cleanroom-v1.json", "b6181d269c4da7e1d0d35f63f3147a5fb66fd4eeb719ab7be9d370daeee1d5d0", "evidence"),
    ("apoly/residual_transfer_representation_census.py", "8afec32e8811926de9f8bd613ce37d030ecf79c8477813b97b86ca2ec2c244ff", "review-source"),
    ("apoly/residual_transfer_representation_review.py", "0e1f4b394387b286ebd25799f337a6b6a696476de9316fd297b55eadeeaac8f9", "review-source"),
    ("apoly/residual_transfer_representation_cleanroom.py", "da99dbece9da1fcf726f6d6071290157c431c7b537ca4a02438562a5e02e4a34", "review-source"),
    ("theory-46.md", "2966cf2f018ecf00a9acec07bd5d69a026d8c741e33a3f498beec0f549926e4b", "publication"),
    ("theorem-ledger-46.json", "71610f06ca90d9e761460050c0789bbf55bf5ad3e2f08ea116a7660fffbb6169", "publication"),
    ("residual-transfer-representation-atlas.md", "008c27009fb8cde211a4292afe21eae557bf73fd042963c2f316a26dc974c9c9", "publication"),
    ("typed-complex.md", "cc5a52efbd768d60a89233cc61f3c7655ba14017dc9ce5c62c34847244eba7d3", "publication"),
    ("operation-fold-geometry.md", "a89bafa82d1d0b6cc5e015136fb2075836b6dd78e7c08bc698f44a35c3176b68", "publication"),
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


def digest(value):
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
    evidence_paths = [path for path, _, role in ARTIFACT_PINS if role == "evidence"]
    evidence_rows = [json.loads((root() / path).read_text()) for path in evidence_paths]
    current = json.loads((root() / "theorem-ledger-46.json").read_text())
    predecessor = json.loads((root() / "theorem-ledger-45.json").read_text())
    current_ids = {row["id"] for row in current["records"]}
    predecessor_ids = {row["id"] for row in predecessor["records"]}
    unresolved = sorted({
        dependency
        for row in current["records"]
        for dependency in row["dependencies"]
        if dependency not in current_ids and dependency not in predecessor_ids
    })
    review = json.loads((root() / "evidence/residual-transfer-representation-review-v1.json").read_text())
    census = json.loads((root() / "evidence/residual-transfer-representation-census-v1.json").read_text())
    cleanroom = json.loads((root() / "evidence/residual-transfer-representation-cleanroom-v1.json").read_text())
    theory = (root() / "theory-46.md").read_text()
    atlas = (root() / "residual-transfer-representation-atlas.md").read_text()
    typed = (root() / "typed-complex.md").read_text()
    fold = (root() / "operation-fold-geometry.md").read_text()
    checks = {
        "forty_two_artifact_pins": len(ARTIFACT_PINS) == 42,
        "all_artifact_hashes_exact": all(row["exact"] for row in pin_records),
        "three_predecessor_pins": sum(role == "predecessor" for _, _, role in ARTIFACT_PINS) == 3,
        "fifteen_work_pins": sum(role == "work" for _, _, role in ARTIFACT_PINS) == 15,
        "sixteen_evidence_pins": len(evidence_paths) == 16,
        "three_review_source_pins": sum(role == "review-source" for _, _, role in ARTIFACT_PINS) == 3,
        "five_publication_pins": sum(role == "publication" for _, _, role in ARTIFACT_PINS) == 5,
        "all_evidence_zero_failures": all(row.get("failures") == 0 for row in evidence_rows),
        "all_evidence_checks_pass": all(row.get("passed") == row.get("check_count") for row in evidence_rows),
        "ledger_schema_46": current["schema_version"] == 46,
        "ledger_predecessor_45": current["predecessor"] == "theorem-ledger-45.json",
        "ledger_thirty_eight_records": len(current["records"]) == 38,
        "ledger_ids_unique": len(current_ids) == len(current["records"]),
        "ledger_dependencies_resolved": not unresolved,
        "ledger_publication_paths_exact": current["theory"] == "theory-46.md" and current["atlas"] == "residual-transfer-representation-atlas.md",
        "census_twenty_three_families": census["summary"]["typed_families"] == 23,
        "census_two_thousand_five_hundred_thirty_one_records": census["summary"]["literal_records"] == 2531,
        "census_no_comparison": census["summary"]["forbidden_comparison_fields"] == census["summary"]["cross_family_signatures"] == 0,
        "review_nine_complete_routes": review["summary"]["representation_complete_routes"] == 9,
        "review_thirty_two_theorem_parts": review["summary"]["theorem_parts"] == 32,
        "review_one_hundred_ninety_two_attacks": review["summary"]["attacks"] == review["summary"]["attacks_rejected"] == 192,
        "review_eight_candidates": review["summary"]["candidate_constructors"] == 8,
        "review_candidates_not_promoted": review["checks"]["no_candidate_in_promotion"],
        "cleanroom_seventy_nine_checks": cleanroom["check_count"] == cleanroom["passed"] == 79,
        "cleanroom_no_campaign_imports": cleanroom["method"]["imports_project_package"] is False,
        "cleanroom_no_evidence_reads": cleanroom["method"]["reads_campaign_evidence"] is False,
        "cleanroom_no_historical_replays": cleanroom["method"]["executes_historical_work"] is False,
        "theory_contains_orbital_Hom": "Orbital Hom theorem" in theory and "OK-1" in theory,
        "theory_contains_orbital_derived": "Orbital-derived object per dimension" in theory and "D-1" in theory,
        "theory_separates_representation_selection": "classifying all allowed transfers" in theory,
        "atlas_contains_reopening_map": "## 11. Reopening map" in atlas,
        "typed_complex_integrated": "## 42. Post–Work-671 orbital transfer" in typed,
        "operation_fold_integrated": "## 45. Post–Work-671 orbital operation-fold geometry" in fold,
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
            "universality_levels": 9,
            "candidate_free_families": census["summary"]["typed_families"],
            "literal_panels": census["summary"]["literal_records"],
            "representation_complete_routes": review["summary"]["representation_complete_routes"],
            "proved_constructors": review["summary"]["proved_constructors"],
            "candidate_constructors": review["summary"]["candidate_constructors"],
            "promoted_routes": review["summary"]["promoted_routes"],
            "theorem_parts": review["summary"]["theorem_parts"],
            "attacks": review["summary"]["attacks"],
            "cleanroom_checks": cleanroom["check_count"],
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
    universality_levels: int
    candidate_free_families: int
    literal_panels: int
    representation_complete_routes: int
    proved_constructors: int
    candidate_constructors: int
    promoted_routes: int
    theorem_parts: int
    attacks: int
    cleanroom_checks: int
    ledger_records: int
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
    campaign = payload["campaign"]
    return seal(Report(
        identifier=IDENTIFIER,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        artifact_pins=len(payload["artifact_pins"]),
        works=campaign["works"],
        universality_levels=campaign["universality_levels"],
        candidate_free_families=campaign["candidate_free_families"],
        literal_panels=campaign["literal_panels"],
        representation_complete_routes=campaign["representation_complete_routes"],
        proved_constructors=campaign["proved_constructors"],
        candidate_constructors=campaign["candidate_constructors"],
        promoted_routes=campaign["promoted_routes"],
        theorem_parts=campaign["theorem_parts"],
        attacks=campaign["attacks"],
        cleanroom_checks=campaign["cleanroom_checks"],
        ledger_records=payload["ledger"]["records"],
        historical_work_replays=campaign["historical_work_replays"],
        failures=payload["failures"] + int(not committed),
        conclusion="Theory-46-publishes-orbital-kernel-representation-with-correspondence-groupoid-profinite-derived-XA-Weil-branch-and-finite-zeta-strata-under-exact-evidence-and-open-positive-reopening-triggers",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.artifact_pins == 42,
        report.works == 15,
        report.universality_levels == 9,
        report.candidate_free_families == 23,
        report.literal_panels == 2531,
        report.representation_complete_routes == 9,
        report.proved_constructors == 35,
        report.candidate_constructors == 8,
        report.promoted_routes == 19,
        report.theorem_parts == 32,
        report.attacks == 192,
        report.cleanroom_checks == 79,
        report.ledger_records == 38,
        report.historical_work_replays == 0,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 671 residual transfer representation capstone")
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
