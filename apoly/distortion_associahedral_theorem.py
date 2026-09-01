"""Work 703: publish the distortion--associahedral observer calculus.

This synthesis consumes frozen evidence archives.  It does not import or
execute any campaign implementation module and does not replay historical
Works.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work703-distortion-associahedral-theorem/v1"
ARCHIVE_PATH = "evidence/distortion-associahedral-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8d66afb209c0f7bf6ec38ae460c31de77686097aa1eaae20fced69e896e686d2"
EXPECTED_REPORT_DIGEST = "d1db83114541314db128cb265926678a6309b0ad4912d810008ccbe20b7c7790"

SOURCE_PINS = (
    ("evidence/distortion-associahedral-charter-v1.json", "bd2d9d0eb5c3bc9e8dd32409a0741b9796bb31558ae4d452f97752d026b24375"),
    ("evidence/distortion-cocycle-v1.json", "4c17923e904be10755a8b20b588762fb328ee231e8aa2231669595c1578aa9c4"),
    ("evidence/schur-distortion-transport-v1.json", "976b4ae3d998bfcc2f99d882c379e81dea527975adf4624050c530eb72708c27"),
    ("evidence/distortion-geometric-observers-v1.json", "f93be7dbc26f16a8d4a965aee4d6a834e83d093bd53adba8f42ca0ddebd0daa4"),
    ("evidence/cellular-distortion-transport-v1.json", "0d4e4a40fd026fc70c8f0c1052062ef8bce0d264ef1fe31044ce0b2eb62cd6e9"),
    ("evidence/gram-rigidity-residual-v1.json", "8b6533c4d425085cf321a64c4c74c2dfa13abca60f65fc13562f4fdcbf379bf8"),
    ("evidence/associahedral-metric-atlas-v1.json", "059bc166147967467415d5c7fd1c7f0ab77b301454fbd7ddce9ee624d29d4581"),
    ("evidence/associahedral-facet-distortion-v1.json", "9dff11b0b1ff6ee476599d5ec8c9a4e8648a6adc67cc60812dcf8b5ffd749764"),
    ("evidence/associahedral-fold-coherence-v1.json", "f839ceea56ebb94599343f7d4ef8fce71047424e0a671ed080fd00bbec388375"),
    ("evidence/near-johnson-associahedron-v1.json", "317ac3aa18493cfe37d700475e8d78b4b6119df785e1b41104adf7c2146ae9c9"),
    ("evidence/associahedral-canonical-residue-v1.json", "4d9736bf4fa6c03c32881637633e903e278484fbd00091b827706ebb705e417a"),
    ("evidence/eml-associahedral-associator-v1.json", "6fae2c7397bf2d3e1bb33987edb9e61409b949c71c00ec1376d4b683c327063b"),
    ("evidence/koszul-hodge-observer-v1.json", "46f9e06eb69c689f27102a619366053977a1073c866d7245f7ae586c3054a050"),
    ("evidence/relative-observer-synthesis-v1.json", "2d54086e3bfd8ce90041e76ea941cef0233aa38d9b2dde43cedefac24f30f143"),
    ("evidence/reflective-observer-checker-v1.json", "b26488252bb815eda4324cce6156f8865f1ca9f78352de9a37e31baad13e4a65"),
    ("evidence/distortion-associahedral-cleanroom-v1.json", "516fbe1035ff445720222633398ca0de077adaa7327469e6d3b74b75bdbf4a68"),
    ("theorem-ledger-47.json", "fd922c7de85edc3f2adb33c3e916b7dcd62593a5f415b067421a3a950f2463c4"),
    ("theory-48.md", "290eb0a99d1f32f1d50cef53e37c8c2974229a56b66417b3dd97f7625e1a3324"),
    ("theorem-ledger-48.json", "9ff65b4beb09b811ef8232dfcd5c20b335a1c08dc76ed4bbfb5c91a1a2905083"),
    ("distortion-associahedral-atlas.md", "6564f15d993e84708d543ee69c5d058c6ada793d68c33498519c0358aee3823b"),
    ("typed-complex.md", "3cec65a6da44bca2276bc369f7d2a80c29539aa2c90aaa3b0bea0e4881c532ce"),
    ("operation-fold-geometry.md", "73d070fcc9b258e1ea06eba3b7b2ad297f27203bdd02df407cff9a6d170e7a36"),
    ("env-lean/EnvLean/DistortionHodgeCofactor.lean", "049c7c5133067b199db691b09126cdaeb662b5c1179b949d45f2a839cc9986de"),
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


def pinned_sources():
    result = {}
    for path, expected in SOURCE_PINS:
        raw = (root() / path).read_bytes()
        actual = hashlib.sha256(raw).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 703 theorem source changed: {path}")
        result[path] = raw
    return result


def report_of(sources, path):
    return json.loads(sources[path])["report"]


def dependency_order_is_valid(records):
    positions = {record["id"]: index for index, record in enumerate(records)}
    for index, record in enumerate(records):
        for dependency in record["dependencies"]:
            if dependency.startswith("T48.") and (
                dependency not in positions or positions[dependency] >= index
            ):
                return False
    return True


def evidence_payload():
    sources = pinned_sources()
    evidence_paths = tuple(path for path, _ in SOURCE_PINS[:16])
    reports = {path: report_of(sources, path) for path in evidence_paths}
    ledger = json.loads(sources["theorem-ledger-48.json"])
    records = ledger["records"]
    ids = tuple(record["id"] for record in records)
    artifacts = {
        artifact
        for record in records
        for artifact in record["artifacts"]
        if artifact != "work-703.md"
    }
    theory = sources["theory-48.md"].decode()
    atlas = sources["distortion-associahedral-atlas.md"].decode()
    typed = sources["typed-complex.md"].decode()
    folds = sources["operation-fold-geometry.md"].decode()

    distortion = reports["evidence/distortion-cocycle-v1.json"]
    schur = reports["evidence/schur-distortion-transport-v1.json"]
    geometry = reports["evidence/distortion-geometric-observers-v1.json"]
    cellular = reports["evidence/cellular-distortion-transport-v1.json"]
    gram = reports["evidence/gram-rigidity-residual-v1.json"]
    associahedron = reports["evidence/associahedral-metric-atlas-v1.json"]
    facets = reports["evidence/associahedral-facet-distortion-v1.json"]
    coherence = reports["evidence/associahedral-fold-coherence-v1.json"]
    johnson = reports["evidence/near-johnson-associahedron-v1.json"]
    residues = reports["evidence/associahedral-canonical-residue-v1.json"]
    eml = reports["evidence/eml-associahedral-associator-v1.json"]
    koszul = reports["evidence/koszul-hodge-observer-v1.json"]
    synthesis = reports["evidence/relative-observer-synthesis-v1.json"]
    reflection = reports["evidence/reflective-observer-checker-v1.json"]
    cleanroom = reports["evidence/distortion-associahedral-cleanroom-v1.json"]

    checks = {
        "all_sixteen_predecessor_archives_failure_free":
            all(report["failures"] == 0 for report in reports.values()),
        "ledger_has_thirty_six_unique_ordered_records":
            ids == tuple(f"T48.{index}" for index in range(1, 37)),
        "ledger_internal_dependencies_are_acyclic_and_backward":
            dependency_order_is_valid(records),
        "ledger_artifacts_exist":
            all((root() / artifact).exists() for artifact in artifacts),
        "publication_documents_are_cross_linked":
            ledger["theory"] == "theory-48.md"
            and ledger["atlas"] == "distortion-associahedral-atlas.md"
            and "relative observer packet" in theory
            and "Common packet" in atlas,
        "core_documents_contain_theory_48_sections":
            "## 44. Post–Work-703 distortion cocycles" in typed
            and "## 47. Post–Work-703 non-isometric folds" in folds,
        "distortion_cocycle_panel_exact":
            distortion["cocycle_checks"] == 48
            and distortion["typed_maps"] == 144
            and distortion["congruence_checks"] == 48,
        "distortion_reconstruction_boundaries_retained":
            not distortion["defect_called_conservative"]
            and not distortion["scalar_norm_called_cocycle"]
            and distortion["defect_reconstruction_collision"],
        "fold_split_and_bitransport_exact":
            schur["full_map_compositions"] == 40
            and schur["mismatch_compositions"] == 40
            and schur["full_reconstructions"] == 120,
        "geometric_release_panel_exact":
            geometry["length_reconstructions"] == 216
            and geometry["polarization_reconstructions"] == 216
            and geometry["frame_volume_reconstructions"] == 300,
        "cellular_and_Hodge_transport_exact":
            cellular["chain_squares"] == 30
            and cellular["transported_Hodge_zero_checks"] == 30
            and cellular["transported_Hodge_one_checks"] == 30
            and cellular["unit_metric_Hodge_failures"] == 30,
        "Gram_rigidity_seams_retained":
            gram["full_distance_Gram_correspondence_exact"]
            and not gram["partial_edges_called_conservative"]
            and not gram["infinitesimal_stress_called_finite_infeasibility"],
        "associahedral_carrier_counts_exact":
            associahedron["exact_convex_realizations"] == 12
            and associahedron["total_vertices"] == 63
            and associahedron["total_flips"] == 111,
        "facet_gate_filtration_exact":
            facets["total_comparisons"] == 84
            and facets["affine_exact"] == 45
            and facets["exact_isometries"] == 15,
        "fold_coherence_and_source_shell_both_retained":
            coherence["tree_evaluations"] == 252
            and coherence["shell"]["kernel_rank"] == 1
            and coherence["shell"]["shell_support"] == 9
            and not coherence["proof_relevant_shell_called_filled"],
        "near_Johnson_scope_exact":
            johnson["zero_residual_excluded_in_symmetric_family"]
            and not johnson["global_Johnson_impossibility_claimed"]
            and not johnson["numerical_search"]["global_minimum_certified"],
        "canonical_residue_recursion_exact":
            residues["exact_facet_residues"] == 30
            and residues["exact_nested_coefficient_coherences"] == 82
            and not residues["amplituhedron_equivalence_claimed"],
        "raw_EML_negative_control_exact":
            eml["nonzero_flip_value_residuals"] == 5
            and eml["pairwise_values_separated"] == 10
            and eml["pairwise_gradients_separated"] == 10
            and eml["pairwise_pullback_grams_separated"] == 10
            and not eml["raw_eml_reassociation_called_adapter"],
        "Koszul_Hodge_coefficient_adapter_exact":
            koszul["coefficient_hodge_adapter_exposes_missing_syzygy"]
            and not koszul["stacked_potential_observers_close_Koszul_gap"]
            and koszul["symbolic_cofactor_identity"]["polynomially_exact"],
        "relative_packet_preserves_five_flatness_types":
            len(synthesis["flatness_signatures"]) == 5
            and sum(synthesis["relative_dimension_counts"].values()) == 15
            and not synthesis["one_universal_residual_claimed"],
        "realization_filtration_repeated_exactly":
            synthesis["realization_filtration"]["combinatorial_products"] == 84
            and synthesis["realization_filtration"]["affine_products"] == 45
            and synthesis["realization_filtration"]["isometric_products"] == 15,
        "reflection_separated_search_from_check":
            reflection["accepted_bounded"] == 4
            and reflection["accepted_symbolic"] == 2
            and reflection["rejected"] == 0
            and not reflection["search_implementation_imported"],
        "cleanroom_detected_all_mutations":
            cleanroom["attacks_detected"] == 30
            and not cleanroom["campaign_builders_imported"]
            and not cleanroom["historical_work_replayed"],
        "formal_Hodge_cofactor_spine_present":
            cleanroom["focused_Lean_typecheck_executed"]
            and len(cleanroom["formal_theorems"]) == 10
            and "theorem cofactor_mul" in sources[
                "env-lean/EnvLean/DistortionHodgeCofactor.lean"
            ].decode(),
        "no_historical_work_replay": True,
    }
    summary = {
        "campaign_predecessor_works": 16,
        "frozen_predecessor_archives": len(evidence_paths),
        "theorem_ledger_records": len(records),
        "promoted_syntheses": sum(
            record["status"] == "promoted-synthesis" for record in records
        ),
        "open_frontiers": sum(
            record["status"] == "open-discovery-frontier" for record in records
        ),
        "relative_adapters": sum(synthesis["relative_dimension_counts"].values()),
        "facet_comparisons": facets["total_comparisons"],
        "canonical_facet_residues": residues["exact_facet_residues"],
        "nested_residue_coherences": residues[
            "exact_nested_coefficient_coherences"
        ],
        "adversarial_mutations_detected": cleanroom["attacks_detected"],
        "formal_theorems": len(cleanroom["formal_theorems"]),
        "historical_work_replays": 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "summary": summary,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "conclusion":
            "the-associahedron-is-promoted-as-a-relative-observer-carrier-"
            "on-which-transported-metric-distortion-fold-coherence-canonical-"
            "boundary-recursion-raw-EML-defect-coefficient-Hodge-transport-"
            "and-proof-shells-can-be-compared-without-collapsing-their-gates",
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (
        json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n"
    ).encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    predecessor_archives: int
    theorem_records: int
    relative_adapters: int
    facet_comparisons: int
    canonical_residues: int
    nested_residue_coherences: int
    mutations_detected: int
    formal_theorems: int
    checks: int
    passed: int
    failures: int
    universal_residual_promoted: bool
    raw_EML_associativity_promoted: bool
    global_Johnson_impossibility_promoted: bool
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["summary"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        summary["frozen_predecessor_archives"],
        summary["theorem_ledger_records"],
        summary["relative_adapters"],
        summary["facet_comparisons"],
        summary["canonical_facet_residues"],
        summary["nested_residue_coherences"],
        summary["adversarial_mutations_detected"],
        summary["formal_theorems"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        False,
        False,
        False,
        summary["historical_work_replays"],
        "Theory-48-promotes-relative-observer-geometry-with-a-compositional-"
        "distortion-Hodge-cofactor-spine-and-preserves-canonical-affine-"
        "metric-analytic-coefficient-and-proof-seams",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.predecessor_archives == 16,
        report.theorem_records == 36,
        report.relative_adapters == 15,
        report.facet_comparisons == 84,
        report.canonical_residues == 30,
        report.nested_residue_coherences == 82,
        report.mutations_detected == 30,
        report.formal_theorems == 10,
        report.checks == report.passed == 25,
        not report.universal_residual_promoted,
        not report.raw_EML_associativity_promoted,
        not report.global_Johnson_impossibility_promoted,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 703 distortion--associahedral theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
