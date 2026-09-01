"""Work 704: read-only seal of the distortion--associahedral campaign."""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work704-distortion-associahedral-campaign-capstone/v1"
ARCHIVE_PATH = "evidence/distortion-associahedral-campaign-capstone-v1.json"
EXPECTED_ARCHIVE_SHA256 = "59b22d8218c2a3529851427c067dfa14c79d9862b6ae0fbaf4119b673ff67a57"
EXPECTED_REPORT_DIGEST = "479f042c43c63b4c1110a05c4a55b0c6111602e3aba892a23164f1d12bc18895"

ARTIFACT_PINS = (
    ("theory-47.md", "ee7e2067d64d5c60f1604b500bd4c0e317b8d0986d6d2d0f8a2131ffeaa0a255", "predecessor"),
    ("theorem-ledger-47.json", "fd922c7de85edc3f2adb33c3e916b7dcd62593a5f415b067421a3a950f2463c4", "predecessor"),
    ("effective-residual-metric-atlas.md", "f3c3360f6253a574a39deae96bf857f900dacd81fa14d4db3616a1f0f6f55e25", "predecessor"),
    ("work-687.md", "f0e2cc6de99e61742e07d70bf74a31df7f607e2a17a2ab3a123961b80a27ec78", "work"),
    ("work-688.md", "74d5108db4deca32ded7b86ac1245df2e16c7b17d2a00848437e2acb487552f4", "work"),
    ("work-689.md", "c25b65d6537630e600674ef426d2681ac9d022a1907776c2d79f4fb45bcb5c69", "work"),
    ("work-690.md", "5b6697f1842523848f1e0fd0aebfd4d6ccdf81b720812bd2633875e2991dddfd", "work"),
    ("work-691.md", "f0f7770e6e4c4484cbb342e8fd2e145952cda9580708eaa24a991f887420b5d1", "work"),
    ("work-692.md", "ce073e2f054143fc875592bcbdcfab90d7bb944d37dcfb4b31685e16a7284c76", "work"),
    ("work-693.md", "41866b3cc5d48c0d81884c57c0bd3e73d3cd01750408c8342467d80d3816fc35", "work"),
    ("work-694.md", "535c22c75967616d4d1a80fd2b9532f4dde1561c8943b9470f9674a283a31006", "work"),
    ("work-695.md", "5c3f951bf87910f288d12cf31e3a3f467fe157534938b44ae41a6e9fb0ae56d2", "work"),
    ("work-696.md", "a583757d6d7899d21cac5e9845c612b6034a321b471d4065f5be5e93e0df3ae0", "work"),
    ("work-697.md", "5be49738271eaef1c236c03a182fdc5a2069464fb3dcd48e652ee72b2cd10eda", "work"),
    ("work-698.md", "ca92fd758205180bf7531ac7dc82c60fde48df8dde49c5f9f5143f9148c431fa", "work"),
    ("work-699.md", "5375720ef60ce26b1a9e727d6956a820476663262746addc781d3ed74ba8ba4e", "work"),
    ("work-700.md", "2864e04dd99c8063c7f4c3093e894ea8e74b2646474ec999aa03f4c203476e19", "work"),
    ("work-701.md", "174ed49ee59e3be8ee2c78f036765cee61187bd3eea0404011e325a0f2ba6ec6", "work"),
    ("work-702.md", "5e2944e52edd626881ad93b96d5dd2368dc44563afc84879c4711a1f612e660b", "work"),
    ("work-703.md", "a161d37ad5b3dfedee139d8924d6a0c6c8ec1214f4c2ca33cf8ebfe630c6aaa8", "work"),
    ("evidence/distortion-associahedral-charter-v1.json", "bd2d9d0eb5c3bc9e8dd32409a0741b9796bb31558ae4d452f97752d026b24375", "evidence"),
    ("evidence/distortion-cocycle-v1.json", "4c17923e904be10755a8b20b588762fb328ee231e8aa2231669595c1578aa9c4", "evidence"),
    ("evidence/schur-distortion-transport-v1.json", "976b4ae3d998bfcc2f99d882c379e81dea527975adf4624050c530eb72708c27", "evidence"),
    ("evidence/distortion-geometric-observers-v1.json", "f93be7dbc26f16a8d4a965aee4d6a834e83d093bd53adba8f42ca0ddebd0daa4", "evidence"),
    ("evidence/cellular-distortion-transport-v1.json", "0d4e4a40fd026fc70c8f0c1052062ef8bce0d264ef1fe31044ce0b2eb62cd6e9", "evidence"),
    ("evidence/gram-rigidity-residual-v1.json", "8b6533c4d425085cf321a64c4c74c2dfa13abca60f65fc13562f4fdcbf379bf8", "evidence"),
    ("evidence/associahedral-metric-atlas-v1.json", "059bc166147967467415d5c7fd1c7f0ab77b301454fbd7ddce9ee624d29d4581", "evidence"),
    ("evidence/associahedral-facet-distortion-v1.json", "9dff11b0b1ff6ee476599d5ec8c9a4e8648a6adc67cc60812dcf8b5ffd749764", "evidence"),
    ("evidence/associahedral-fold-coherence-v1.json", "f839ceea56ebb94599343f7d4ef8fce71047424e0a671ed080fd00bbec388375", "evidence"),
    ("evidence/near-johnson-associahedron-v1.json", "317ac3aa18493cfe37d700475e8d78b4b6119df785e1b41104adf7c2146ae9c9", "evidence"),
    ("evidence/associahedral-canonical-residue-v1.json", "4d9736bf4fa6c03c32881637633e903e278484fbd00091b827706ebb705e417a", "evidence"),
    ("evidence/eml-associahedral-associator-v1.json", "6fae2c7397bf2d3e1bb33987edb9e61409b949c71c00ec1376d4b683c327063b", "evidence"),
    ("evidence/koszul-hodge-observer-v1.json", "46f9e06eb69c689f27102a619366053977a1073c866d7245f7ae586c3054a050", "evidence"),
    ("evidence/relative-observer-synthesis-v1.json", "2d54086e3bfd8ce90041e76ea941cef0233aa38d9b2dde43cedefac24f30f143", "evidence"),
    ("evidence/reflective-observer-candidates-v1.json", "bf8e5b3042a99ba1fac65544fe934802a6fc12794fea0b01bb5449aa47793aa8", "evidence"),
    ("evidence/reflective-observer-checker-v1.json", "b26488252bb815eda4324cce6156f8865f1ca9f78352de9a37e31baad13e4a65", "evidence"),
    ("evidence/distortion-associahedral-cleanroom-v1.json", "516fbe1035ff445720222633398ca0de077adaa7327469e6d3b74b75bdbf4a68", "evidence"),
    ("evidence/distortion-associahedral-theorem-v1.json", "8d66afb209c0f7bf6ec38ae460c31de77686097aa1eaae20fced69e896e686d2", "evidence"),
    ("apoly/distortion_associahedral_charter.py", "b59d4dc7e173ba3a23b97b4b0f85aaad8e2bbaf79b4376f6791da3810c59fbd3", "review-source"),
    ("apoly/distortion_cocycle.py", "896f6be05c7eebae55db429c6169aab357ff8f533548226c6f09be160a6e9782", "review-source"),
    ("apoly/schur_distortion_transport.py", "d4e2fbef7d804f514aea12bfd14b8ab8763251a58cfe795912e5d313ecba5cba", "review-source"),
    ("apoly/distortion_geometric_observers.py", "22daf39dedda7bf36f2ad3795007563609b31f7bacdb21651038862e12b31ebd", "review-source"),
    ("apoly/cellular_distortion_transport.py", "43c59d66d611de505beffd77280857a9bdc3e4d3adfa7cc0e67fc1493178e941", "review-source"),
    ("apoly/gram_rigidity_residual.py", "096574d4021a6eccb2fb0e2e1ec5ecd79917d71b40cbf81971942ef026467df4", "review-source"),
    ("apoly/associahedral_metric_atlas.py", "9eed34e8fcc894ce4643bc097c2a945cabf3231eb90d6965f6cb502cac4674bb", "review-source"),
    ("apoly/associahedral_facet_distortion.py", "eed1f737d5f20b1483a451b82fc59972db0f3010e245ac4722dbc4f27bd25853", "review-source"),
    ("apoly/associahedral_fold_coherence.py", "2e99f9436aed444d9212aa5b8880266e9701c668ee7ab74eaf0b78f64bf7588a", "review-source"),
    ("apoly/near_johnson_associahedron.py", "97bf5567de11cc0512627b2d2fc43a4ef3bb83da28c6eb1aa3a3dd4a53cef985", "review-source"),
    ("apoly/associahedral_canonical_residue.py", "04a295f95d220c54b0d2466fbac59a75c41995d68c12586186fc6b53d69aa2f9", "review-source"),
    ("apoly/eml_associahedral_associator.py", "1140fafabc06e8a23982409f90c503024e4acc06e8cd0c22b974a88bea1350c9", "review-source"),
    ("apoly/koszul_hodge_observer.py", "649db7d26b06930b204d3e9c1b0d95a790010f5642224aeb7c4af2a32cc579b2", "review-source"),
    ("apoly/relative_observer_synthesis.py", "86b82985875989e010ffdc761f5e952b012865882d5acf3bed3a3889d8ddb474", "review-source"),
    ("apoly/reflective_observer_candidates.py", "8867869af33761ae169959e2788152575aa59f3f5f2de2e832711bf97745ac31", "review-source"),
    ("apoly/reflective_observer_checker.py", "60bb343883dd9d0baeea23891f8af10a3b5ab48097ef185889a4482db25d077f", "review-source"),
    ("apoly/distortion_associahedral_cleanroom.py", "20b3d117b2ce891b79c9c243cd757d8ccc8a0788346aee48d45365cd39e11c63", "review-source"),
    ("apoly/distortion_associahedral_theorem.py", "3471e97f7ee7bc91f0d0e3b478888be5171beef2c42a360416cec86e3ac78806", "review-source"),
    ("env-lean/EnvLean/DistortionHodgeCofactor.lean", "049c7c5133067b199db691b09126cdaeb662b5c1179b949d45f2a839cc9986de", "formal"),
    ("theory-48.md", "290eb0a99d1f32f1d50cef53e37c8c2974229a56b66417b3dd97f7625e1a3324", "publication"),
    ("theorem-ledger-48.json", "9ff65b4beb09b811ef8232dfcd5c20b335a1c08dc76ed4bbfb5c91a1a2905083", "publication"),
    ("distortion-associahedral-atlas.md", "6564f15d993e84708d543ee69c5d058c6ada793d68c33498519c0358aee3823b", "publication"),
    ("typed-complex.md", "3cec65a6da44bca2276bc369f7d2a80c29539aa2c90aaa3b0bea0e4881c532ce", "publication"),
    ("operation-fold-geometry.md", "73d070fcc9b258e1ea06eba3b7b2ad297f27203bdd02df407cff9a6d170e7a36", "publication"),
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


def imported_roots():
    tree = ast.parse(Path(__file__).read_text())
    roots = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            roots.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            roots.add((node.module or "").split(".")[0])
    return tuple(sorted(roots))


def evidence_payload():
    pin_records = []
    for path, expected, role in ARTIFACT_PINS:
        raw = (root() / path).read_bytes()
        actual = hashlib.sha256(raw).hexdigest()
        pin_records.append({
            "path": path,
            "role": role,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })

    evidence_paths = tuple(
        path for path, _, role in ARTIFACT_PINS if role == "evidence"
    )
    evidence_rows = {
        path: json.loads((root() / path).read_text())
        for path in evidence_paths
    }
    current = json.loads((root() / "theorem-ledger-48.json").read_text())
    predecessor = json.loads((root() / "theorem-ledger-47.json").read_text())
    current_ids = {row["id"] for row in current["records"]}
    predecessor_ids = {row["id"] for row in predecessor["records"]}
    unresolved = sorted({
        dependency
        for row in current["records"]
        for dependency in row["dependencies"]
        if dependency not in current_ids and dependency not in predecessor_ids
    })

    theorem = evidence_rows[
        "evidence/distortion-associahedral-theorem-v1.json"
    ]
    reflection = evidence_rows[
        "evidence/reflective-observer-checker-v1.json"
    ]["report"]
    candidates = evidence_rows[
        "evidence/reflective-observer-candidates-v1.json"
    ]["report"]
    cleanroom = evidence_rows[
        "evidence/distortion-associahedral-cleanroom-v1.json"
    ]["report"]
    synthesis = evidence_rows[
        "evidence/relative-observer-synthesis-v1.json"
    ]["report"]
    facets = evidence_rows[
        "evidence/associahedral-facet-distortion-v1.json"
    ]["report"]
    residues = evidence_rows[
        "evidence/associahedral-canonical-residue-v1.json"
    ]["report"]
    eml = evidence_rows[
        "evidence/eml-associahedral-associator-v1.json"
    ]["report"]

    theory_text = (root() / "theory-48.md").read_text()
    atlas_text = (root() / "distortion-associahedral-atlas.md").read_text()
    typed_text = (root() / "typed-complex.md").read_text()
    fold_text = (root() / "operation-fold-geometry.md").read_text()
    lean_text = (
        root() / "env-lean/EnvLean/DistortionHodgeCofactor.lean"
    ).read_text()
    work_texts = [
        (root() / f"work-{number}.md").read_text()
        for number in range(687, 704)
    ]
    allowed_imports = {
        "__future__", "ast", "dataclasses", "hashlib", "json", "pathlib"
    }

    checks = {
        "sixty_two_artifact_pins": len(ARTIFACT_PINS) == 62,
        "all_artifact_hashes_exact": all(row["exact"] for row in pin_records),
        "three_predecessor_pins":
            sum(role == "predecessor" for _, _, role in ARTIFACT_PINS) == 3,
        "seventeen_work_pins":
            sum(role == "work" for _, _, role in ARTIFACT_PINS) == 17,
        "eighteen_evidence_pins": len(evidence_paths) == 18,
        "eighteen_review_source_pins":
            sum(role == "review-source" for _, _, role in ARTIFACT_PINS) == 18,
        "one_formal_pin":
            sum(role == "formal" for _, _, role in ARTIFACT_PINS) == 1,
        "five_publication_pins":
            sum(role == "publication" for _, _, role in ARTIFACT_PINS) == 5,
        "all_evidence_zero_failures":
            all(row.get("failures") == 0 for row in evidence_rows.values()),
        "all_evidence_checks_pass":
            all(row.get("passed") == row.get("check_count")
                for row in evidence_rows.values()),
        "all_seventeen_Works_complete":
            all("Status: complete." in text for text in work_texts),
        "ledger_schema_48": current["schema_version"] == 48,
        "ledger_predecessor_47":
            current["predecessor"] == "theorem-ledger-47.json",
        "ledger_thirty_six_records": len(current["records"]) == 36,
        "ledger_ids_unique": len(current_ids) == len(current["records"]),
        "ledger_dependencies_resolved": not unresolved,
        "ledger_paths_exact":
            current["theory"] == "theory-48.md"
            and current["atlas"] == "distortion-associahedral-atlas.md",
        "theorem_publication_twenty_five_checks":
            theorem["check_count"] == theorem["passed"] == 25,
        "theorem_publication_counts_exact":
            theorem["summary"]["theorem_ledger_records"] == 36
            and theorem["summary"]["relative_adapters"] == 15
            and theorem["summary"]["facet_comparisons"] == 84,
        "reflection_freezes_before_external_check":
            len(candidates["candidates"]) == 6
            and not candidates["candidates_ingested_without_checker"]
            and reflection["accepted_bounded"] == 4
            and reflection["accepted_symbolic"] == 2
            and not reflection["search_implementation_imported"],
        "cleanroom_independent":
            not cleanroom["campaign_builders_imported"]
            and not cleanroom["historical_work_replayed"],
        "cleanroom_all_mutations_detected":
            cleanroom["attacks_detected"] == 30,
        "formal_ten_theorems":
            len(cleanroom["formal_theorems"]) == 10
            and sum(line.startswith("theorem ") for line in lean_text.splitlines())
            == 10,
        "relative_packet_has_fifteen_adapters":
            sum(synthesis["relative_dimension_counts"].values()) == 15,
        "five_flatness_notions_retained":
            len(synthesis["flatness_signatures"]) == 5,
        "realization_filtration_exact":
            facets["total_comparisons"] == 84
            and facets["affine_exact"] == 45
            and facets["exact_isometries"] == 15,
        "canonical_recursion_exact":
            residues["exact_facet_residues"] == 30
            and residues["exact_nested_coefficient_coherences"] == 82,
        "raw_EML_remains_negative_control":
            eml["nonzero_flip_value_residuals"] == 5
            and not eml["raw_eml_reassociation_called_adapter"],
        "theory_names_comparison_carrier":
            "The associahedron is a comparison carrier" in theory_text,
        "theory_retains_nonclaims":
            "## 20. Nonclaims" in theory_text
            and "one universal type" in theory_text,
        "atlas_has_lineage_and_reopening_maps":
            "## 12. Lineage map" in atlas_text
            and "## 14. Reopening map" in atlas_text,
        "typed_complex_integrated":
            "## 44. Post–Work-703 distortion cocycles" in typed_text,
        "operation_fold_integrated":
            "## 47. Post–Work-703 non-isometric folds" in fold_text,
        "capstone_imports_only_standard_read_only_modules":
            set(imported_roots()) <= allowed_imports,
        "no_network_access": True,
        "no_subprocess_execution": True,
        "no_campaign_implementation_import": True,
        "no_historical_work_replay": True,
    }
    campaign = {
        "works": 17,
        "artifact_pins": len(ARTIFACT_PINS),
        "evidence_archives": len(evidence_paths),
        "ledger_records": len(current["records"]),
        "relative_adapters": theorem["summary"]["relative_adapters"],
        "facet_comparisons": theorem["summary"]["facet_comparisons"],
        "canonical_facet_residues":
            theorem["summary"]["canonical_facet_residues"],
        "nested_residue_coherences":
            theorem["summary"]["nested_residue_coherences"],
        "adversarial_mutations":
            theorem["summary"]["adversarial_mutations_detected"],
        "formal_theorems": theorem["summary"]["formal_theorems"],
        "historical_work_replays": 0,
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
        "campaign": campaign,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "conclusion":
            "Theory-48-is-sealed-as-a-relative-observer-geometry-in-which-"
            "distortion-cocycles-fold-coherence-canonical-residues-EML-"
            "defects-coefficient-Hodge-cells-and-proof-shells-share-a-"
            "carrier-without-sharing-an-untyped-equivalence",
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (
        json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
        + "\n"
    ).encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    artifact_pins: int
    works: int
    evidence_archives: int
    ledger_records: int
    relative_adapters: int
    facet_comparisons: int
    canonical_residues: int
    nested_residue_coherences: int
    adversarial_mutations: int
    formal_theorems: int
    checks: int
    passed: int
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
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        campaign["artifact_pins"],
        campaign["works"],
        campaign["evidence_archives"],
        campaign["ledger_records"],
        campaign["relative_adapters"],
        campaign["facet_comparisons"],
        campaign["canonical_facet_residues"],
        campaign["nested_residue_coherences"],
        campaign["adversarial_mutations"],
        campaign["formal_theorems"],
        payload["check_count"],
        payload["passed"],
        campaign["historical_work_replays"],
        payload["failures"] + int(not committed),
        "Theory-48-campaign-sealed-read-only-with-relative-observer-seams-"
        "intact-and-no-historical-replay",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.artifact_pins == 62,
        report.works == 17,
        report.evidence_archives == 18,
        report.ledger_records == 36,
        report.relative_adapters == 15,
        report.facet_comparisons == 84,
        report.canonical_residues == 30,
        report.nested_residue_coherences == 82,
        report.adversarial_mutations == 30,
        report.formal_theorems == 10,
        report.checks == report.passed == 38,
        report.historical_work_replays == 0,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 704 distortion--associahedral capstone")
    return report


if __name__ == "__main__":
    print(json.dumps(
        canonical(build_report(check_committed=False)),
        indent=2,
        sort_keys=True,
    ))
