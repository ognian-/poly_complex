"""Work 737: publish the higher-corank relation-space theorem.

This publication checker consumes the frozen Work 723--736 archives.  It
does not import or execute their builders, reflective search, independent
checker, or attack harness.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work737-higher-corank-campaign-theorem/v1"
ARCHIVE_PATH = "evidence/higher-corank-campaign-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "72cd57cbeb1d45104140d44cdaad23fbc3c7f2832679d4e6e313f544f86a4c27"
EXPECTED_REPORT_DIGEST = "f2757cbf7544975f6b4a5759bb72c6744af97b2f311ac1a17019c5edc9b86f69"

EVIDENCE_PINS = (
    ("evidence/higher-corank-positive-geometry-charter-v1.json",
     "5ddc1ad304b20b412ff63532ddd6d8542b5b3e893846511087cf0791b28436bd"),
    ("evidence/dual-cone-adjoint-atlas-v1.json",
     "2027062e14b7b2b246ff713f52b7a148b3cdf30b4a949ec0d5710c6cf2f8f0d0"),
    ("evidence/gale-compound-adjoint-v1.json",
     "1d8cd14f27ac1aedf4f633ff860774296a47a6b541368663bdc80899ab92eb58"),
    ("evidence/secondary-adjoint-coherence-v1.json",
     "cfa3907dfebec1bc59097ac1a0f1886607e93254fb208b8e2a4e885c9c52fc40"),
    ("evidence/A632-positive-lift-fiber-v1.json",
     "57343ee989a1edb19e77e145760defae734aa54e9cf02920deaaed9f9200ffc6"),
    ("evidence/positive-adjoint-certificate-polytope-v1.json",
     "149a7840266f899d24a0e9f8e194e1bf0e2dda3558e263d00147f3c79a291009"),
    ("evidence/source-wall-Pluecker-adapter-v1.json",
     "c9ac43f2c5b9b46f095b21e5e0c8c240a3dd812d57d559bd9945e2c108ee50b1"),
    ("evidence/residue-relation-rank-transfer-v1.json",
     "d53cc552f18bc116a2fb4983440f9fbc4d926ecc37874037e39a60117c8b07fd"),
    ("evidence/projective-determinant-metric-residual-v1.json",
     "7fcdbcfda5c474c4bf15117cab170765a4f57df6d3ab0e08ec72d8d0eb330699"),
    ("evidence/higher-corank-lineage-synthesis-v1.json",
     "2cccec12a3e3c3044467274ebb71cc63f6a82648395a124aecdc341a0d6eb424"),
    ("evidence/higher-corank-relational-corpus-v1.json",
     "afb5cdcfc7fa95ab3640fbbf86fc1fa310a9bd9a6dfca720caa82ba142b89a6f"),
    ("evidence/higher-corank-reflective-visibility-v1.json",
     "555671cd8da63033956038e076858cbdbe3a74e0d8eff5063ac048f76a58896f"),
    ("evidence/higher-corank-independent-checker-v1.json",
     "5974da2a2b38685a89ca59ec92f234ee5b051bd4d60e68168c823706608583dd"),
    ("evidence/higher-corank-attacks-v1.json",
     "a383c79bdf87940ee4b181cb0dbaef8d01677af4270987989e520c8c49ec90d3"),
)

PUBLICATION_PINS = (
    ("theorem-ledger-49.json",
     "52b356ad728fbd0b5a01d1c16237d5bf4021eeaaf61ad12030a44162cd7a5375"),
    ("theory-50.md",
     "b56f10b92091104e7d26cef6090218d9cea9a31c9b2f426855e0296a27fe8288"),
    ("theorem-ledger-50.json",
     "90ddffeac97a45998d210c1cb1734fdc86562a4fa005196fb164adbfdceddd7e"),
    ("higher-corank-observer-atlas.md",
     "792d10f8be99cc115867307e292af70733e83370167bf241c0ea84860bb6363d"),
    ("typed-complex.md",
     "1070b521dd819c517c4cbb9c8bea841384bbe6798d9bb2bfe4e84007bed5a3d8"),
    ("operation-fold-geometry.md",
     "411f24ae652cec91a0a011c15218292eec6a0bab50ab69a154474be91145803e"),
    ("distortion-associahedral-atlas.md",
     "cbe39fb59927b0588945266138c351ecce0551cf7c3964d21b788b435bfb3cf1"),
    ("env-lean/EnvLean/HigherCorankAdjoint.lean",
     "0a33e6e50c9ee32e439b8b4721a3eb58b8dec64226bd13674899cce82a736870"),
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


def pin_rows(pins):
    rows = []
    for path, expected in pins:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    return tuple(rows)


def archive_digest_exact(payload):
    frozen = dict(payload)
    expected = frozen.get("archive_digest")
    frozen["archive_digest"] = ""
    return expected == digest(frozen)


FORBIDDEN_EXTENSIONS = (
    {
        "claim": "a chosen Gale matrix is canonical",
        "reason": "Gale basis change rescales complementary minors",
        "reopening": "retain the relation subspace and determinant line",
    },
    {
        "claim": "one relation vector constructs every adjoint",
        "reason": "the adjoint has degree equal to the full relation rank",
        "reopening": "use the top exterior relation line and Gale complements",
    },
    {
        "claim": "the positive presentation polytope is the secondary polytope",
        "reason": "an exact pentagon pair has one secondary image",
        "reopening": "retain the positive fold fiber",
    },
    {
        "claim": "presentation vertices are triangulations for every polygon",
        "reason": "the classification is finite through fresh n equals 9",
        "reopening": "prove the family statement or find a counterexample",
    },
    {
        "claim": "residue descends termwise in the positive monomial basis",
        "reason": "five surviving pentagon terms fail individual divisibility",
        "reopening": "construct a relation-aware coefficient map",
    },
    {
        "claim": "source, full affine, and physical wall relations coincide",
        "reason": "the exact A522 and A632 ranks differ",
        "reopening": "retain the typed source-to-wall adapter",
    },
    {
        "claim": "higher source corank still gives affine Pluecker walls",
        "reason": "the exact corank-two control has quadratic divisors",
        "reopening": "construct a nonlinear divisor relation object",
    },
    {
        "claim": "residual dimensions always add as full kernel dimensions",
        "reason": "only the reached intersection ker g cap im f transfers",
        "reopening": "use the exact linear residual sequence",
    },
    {
        "claim": "metric Gram data retains canonical orientation",
        "reason": "the Gram determinant squares the determinant line",
        "reopening": "carry orientation as a separate residual",
    },
    {
        "claim": "the relative and Koszul gradings already form a double complex",
        "reason": "a nontrivial relative chain map has not been constructed",
        "reopening": "test the signed total square on a boundary-secondary fixture",
    },
    {
        "claim": "raw EML syntax inherits associahedral equality",
        "reason": "raw EML remains nonassociative",
        "reopening": "compile guarded proved macros and retain source proofs",
    },
    {
        "claim": "reflective visibility is proof",
        "reason": "the external checker deferred, split, and rejected candidates",
        "reopening": "never; independent reconstruction remains mandatory",
    },
)


def evidence_payload():
    evidence_pins = pin_rows(EVIDENCE_PINS)
    publication_pins = pin_rows(PUBLICATION_PINS)
    archives = {
        path: json.loads((root() / path).read_text())
        for path, _ in EVIDENCE_PINS
    }
    predecessor48 = json.loads(
        (root() / "theorem-ledger-48.json").read_text()
    )
    predecessor49 = json.loads(
        (root() / "theorem-ledger-49.json").read_text()
    )
    ledger = json.loads((root() / "theorem-ledger-50.json").read_text())
    theory = (root() / "theory-50.md").read_text()
    atlas = (root() / "higher-corank-observer-atlas.md").read_text()
    typed = (root() / "typed-complex.md").read_text()
    fold = (root() / "operation-fold-geometry.md").read_text()
    distortion = (root() / "distortion-associahedral-atlas.md").read_text()

    records = ledger["records"]
    current_ids = {row["id"] for row in records}
    predecessor_ids = {
        row["id"] for row in predecessor48["records"] + predecessor49["records"]
    }
    allowed_dependencies = current_ids | predecessor_ids
    artifacts = tuple(
        artifact for row in records for artifact in row["artifacts"]
    )
    open_ids = tuple(
        row["id"] for row in records if row["status"].startswith("open")
    )
    corpus = archives[
        "evidence/higher-corank-relational-corpus-v1.json"
    ]
    search = archives[
        "evidence/higher-corank-reflective-visibility-v1.json"
    ]
    checker = archives[
        "evidence/higher-corank-independent-checker-v1.json"
    ]
    attacks = archives["evidence/higher-corank-attacks-v1.json"]
    checks = {
        "fourteen_evidence_pins_exact":
            len(evidence_pins) == 14
            and all(row["exact"] for row in evidence_pins),
        "eight_publication_pins_exact":
            len(publication_pins) == 8
            and all(row["exact"] for row in publication_pins),
        "all_archive_internal_digests_exact":
            all(archive_digest_exact(value) for value in archives.values()),
        "all_fourteen_archives_pass":
            all(value["failures"] == 0
                and value["check_count"] == value["passed"]
                for value in archives.values()),
        "campaign_has_234_inherited_checks":
            sum(value["check_count"] for value in archives.values()) == 234,
        "archive_identifiers_unique":
            len({value["identifier"] for value in archives.values()}) == 14,
        "ledger_schema_and_predecessor_exact":
            ledger["schema_version"] == 50
            and ledger["predecessor"] == "theorem-ledger-49.json"
            and ledger["theory"] == "theory-50.md"
            and ledger["atlas"] == "higher-corank-observer-atlas.md",
        "forty_two_sequential_records":
            len(records) == 42
            and tuple(row["id"] for row in records)
            == tuple(f"T50.{index}" for index in range(1, 43)),
        "all_dependencies_declared":
            all(set(row["dependencies"]) <= allowed_dependencies
                for row in records),
        "all_ledger_artifacts_exist":
            all((root() / path).exists() for path in artifacts),
        "six_open_frontiers_exact":
            open_ids == tuple(f"T50.{index}" for index in range(36, 42)),
        "layered_synthesis_promoted":
            next(row for row in records if row["id"] == "T50.42")["status"]
            == "promoted-layered-synthesis",
        "Gale_adapter_is_general_linear_algebra":
            next(row for row in records if row["id"] == "T50.4")["status"]
            == "proved-general-linear-algebra",
        "presentation_classification_is_finite":
            next(row for row in records if row["id"] == "T50.12")["status"]
            == "proved-finite-through-fresh-n9",
        "nonlinear_obstruction_is_exact":
            next(row for row in records if row["id"] == "T50.19")["status"]
            == "proved-exact-counterfixture",
        "Koszul_and_residual_theorems_promoted":
            next(row for row in records if row["id"] == "T50.31")["status"]
            == "proved-affine-full-rank-schema-plus-446-controls"
            and next(row for row in records
                     if row["id"] == "T50.32")["status"]
            == "proved-general-linear-algebra",
        "corpus_preceded_and_excluded_search":
            corpus["candidate_fields"] == []
            and corpus["candidate_scores"] == []
            and corpus["search_results"] == [],
        "reflection_claimed_no_proof_or_ingestion":
            all(row["truth_value"] is None
                and row["proof_object"] is None
                and not row["ingested"]
                for row in search["query_completions"]),
        "independent_verdict_counts_exact":
            checker["verdict_counts"]
            == {"promote": 4, "defer": 3, "split": 3, "reject": 1},
        "independent_checker_did_not_consume_scores":
            checker["independence_contract"]["visibility_score_use"] is False
            and checker["independence_contract"]["search_module_import"] is False,
        "attacks_and_controls_exact":
            len(attacks["adversarial_mutations"]) == 21
            and all(row["caught"] for row in attacks["adversarial_mutations"])
            and len(attacks["metamorphic_controls"]) == 6
            and all(row["survives"] for row in attacks["metamorphic_controls"]),
        "formal_spine_has_eighteen_theorems":
            attacks["formal_audit"]["theorem_count"] == 18
            and attacks["formal_audit"]["expected_theorems_exact"]
            and attacks["formal_audit"]["compiled_with_warnings_as_errors"]
            and not attacks["formal_audit"]["contains_proof_escape"],
        "theory_contains_decisive_relations":
            all(token in theory for token in (
                "\\det W_I=\\kappa",
                "d_K(a\\wedge z)=z",
                "\\ker g\\cap\\operatorname{im}f",
                "All 3,408 flip-facet squares",
                "quadratic Plücker divisors",
            )),
        "atlas_exposes_all_major_observers":
            all(token in atlas for token in (
                "Core packet",
                "Positive and secondary geometry",
                "Source-to-wall dimensional atlas",
                "Residue and fold atlas",
                "Metric gates",
                "Reopening atlas",
            )),
        "living_documents_integrated":
            "Post–Theory-50 relation-space packets" in typed
            and "Post–Theory-50 relation-space and Koszul" in fold
            and "Post–Theory-50 higher-corank observer row" in distortion,
        "twelve_forbidden_extensions_have_reopenings":
            len(FORBIDDEN_EXTENSIONS) == 12
            and all(row["reason"] and row["reopening"]
                    for row in FORBIDDEN_EXTENSIONS),
        "no_historical_replays":
            all(value.get("historical_work_replays", 0) == 0
                for value in archives.values()),
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "evidence_pins": evidence_pins,
        "publication_pins": publication_pins,
        "theory": "theory-50.md",
        "ledger": "theorem-ledger-50.json",
        "atlas": "higher-corank-observer-atlas.md",
        "publication_summary": {
            "campaign_works_consumed": 14,
            "campaign_checks_consumed": 234,
            "theorem_records": len(records),
            "scoped_or_verified_records": len(records) - len(open_ids),
            "open_frontiers": len(open_ids),
            "reflective_candidates": len(search["query_completions"]),
            "promoted_candidates": checker["verdict_counts"]["promote"],
            "deferred_candidates": checker["verdict_counts"]["defer"],
            "split_candidates": checker["verdict_counts"]["split"],
            "rejected_candidates": checker["verdict_counts"]["reject"],
            "attacks_caught": len(attacks["adversarial_mutations"]),
            "metamorphic_controls": len(attacks["metamorphic_controls"]),
            "formal_theorems": attacks["formal_audit"]["theorem_count"],
            "historical_work_replays": 0,
        },
        "forbidden_extensions": FORBIDDEN_EXTENSIONS,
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
    campaign_works: int
    inherited_checks: int
    theorem_records: int
    scoped_or_verified_records: int
    open_frontiers: int
    reflective_candidates: int
    promoted_candidates: int
    deferred_candidates: int
    split_candidates: int
    rejected_candidates: int
    attacks_caught: int
    metamorphic_controls: int
    formal_theorems: int
    forbidden_extensions: int
    historical_work_replays: int
    checks: int
    passed: int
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
    summary = payload["publication_summary"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        summary["campaign_works_consumed"],
        summary["campaign_checks_consumed"],
        summary["theorem_records"],
        summary["scoped_or_verified_records"],
        summary["open_frontiers"],
        summary["reflective_candidates"],
        summary["promoted_candidates"],
        summary["deferred_candidates"],
        summary["split_candidates"],
        summary["rejected_candidates"],
        summary["attacks_caught"],
        summary["metamorphic_controls"],
        summary["formal_theorems"],
        len(payload["forbidden_extensions"]),
        summary["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "Theory-50-promotes-the-full-wall-relation-space-and-its-determinant-"
        "line-as-the-adjoint-constructor-while-contextual-circuits-Koszul-"
        "fillers-positive-secondary-folds-linear-residual-transfer-and-"
        "guarded-ETP-EML-adapters-retain-their-distinct-scopes",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.campaign_works == 14,
        report.inherited_checks == 234,
        report.theorem_records == 42,
        (report.scoped_or_verified_records, report.open_frontiers) == (36, 6),
        report.reflective_candidates == 11,
        (report.promoted_candidates, report.deferred_candidates,
         report.split_candidates, report.rejected_candidates) == (4, 3, 3, 1),
        (report.attacks_caught, report.metamorphic_controls) == (21, 6),
        report.formal_theorems == 18,
        report.forbidden_extensions == 12,
        report.historical_work_replays == 0,
        report.checks == report.passed == 27,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 737 higher-corank campaign theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
