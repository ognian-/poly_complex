"""Work 721: publish the scoped amplituhedron positive-fold theorem."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work721-amplituhedron-campaign-theorem/v1"
ARCHIVE_PATH = "evidence/amplituhedron-campaign-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f900dcca71a1b8b76bf8705a9bf9e40ad41b39d014734b7f6ca137fb7891e6e2"
EXPECTED_REPORT_DIGEST = "61cdf96b44cb27d5090630af3aa2a23719accf1233f8ae294f8842e418dbbfa1"

EVIDENCE_PINS = (
    ("evidence/amplituhedron-reflection-charter-v1.json", "562506dddf9d3035c15193a65d89bfa8d1caccad04fda69f3e973162452847b6"),
    ("evidence/cyclic-amplituhedron-atlas-v1.json", "24cd62f383c79e62d0f62b4b2d26bd1d2ff478b3e7f3c349c9865a39c52176db"),
    ("evidence/oriented-cyclic-canonical-forms-v1.json", "e62f257ecbc42a4a2fbc08061a7b9d5793ee63071682a8cac05499f1c56e489f"),
    ("evidence/minimal-amplituhedron-circuit-fiber-v1.json", "ad9f33e2ea8ea42d772fd7b5fa9b222de8a812756ce955e179f7eaacc0ed4811"),
    ("evidence/A522-positive-lift-fiber-v1.json", "25063a24aea391ae4967b0c60fb99b5e1b008be193a614106a8314286658560d"),
    ("evidence/A522-fiber-canonical-form-v1.json", "d11d3e2c1ea759081969b52a2e30e10af9d93062d6dc3693b296140382e7db90"),
    ("evidence/amplituhedron-effective-residual-naturality-v1.json", "e8720e83cb755a25b5b9879329e721c19662ff53b3180eea2959468d6b439e87"),
    ("evidence/cyclic-triangulation-higher-coherence-v1.json", "6d4df8b143861e831e3caed12c58eeca7d44c94f59a1cd75aa32d05ee99fa6d4"),
    ("evidence/oriented-residue-Hodge-complex-v1.json", "a61422df3cc0a549b3f326b417bbc1f37d36275b553bdbad37ed1d4182f28fff"),
    ("evidence/projective-canonical-metric-gate-v1.json", "7f54c5a0594b72c2ea22a38b903df33fff7a8b4e7768c05e0dda0df5d3a9a53b"),
    ("evidence/corank-one-Hodge-circuit-theorem-v1.json", "631f02c65dfcf1301c3899d8beeb9fac91e1a9548fc8d29010cd4b2aacdc1658"),
    ("evidence/amplituhedron-lineage-synthesis-v1.json", "c9274e2d919032a5b4cf0365c1933cec5ea982ad901d5e8156269b8eb3ce2baa"),
    ("evidence/amplituhedron-relational-corpus-v1.json", "f7ff480e342777efbf8d023b07a0dfbf2b5d385d59d48ac3357b20cc73c2c353"),
    ("evidence/amplituhedron-reflective-candidates-v1.json", "94e1e644b11ffbe4473561aec861bb6d03108e050838e7c0c262a2e98d33a201"),
    ("evidence/amplituhedron-reflective-checker-v1.json", "52d0d60c6384c644a4ab957b3bcf410d2c3fc52b00223265aeba5e2c0705e2d7"),
    ("evidence/amplituhedron-wall-circuit-attacks-v1.json", "02ae3137e9076d9ff1d5e7c02aaf873ebc1434936dfa40b90f885e1ae0954e0b"),
)

PUBLICATION_PINS = (
    ("theorem-ledger-48.json", "9ff65b4beb09b811ef8232dfcd5c20b335a1c08dc76ed4bbfb5c91a1a2905083"),
    ("theory-49.md", "2ab56d935d7fdaff4ccb61ec7b2421316bed6f86562d956d2a047084dabe9c2d"),
    ("theorem-ledger-49.json", "52b356ad728fbd0b5a01d1c16237d5bf4021eeaaf61ad12030a44162cd7a5375"),
    ("amplituhedron-observer-atlas.md", "e1a31b25e8b8d73f9c0eb810102a75b6fe8534e02b58eaca4d2b988a288a75ad"),
    ("typed-complex.md", "41002a1a6a587472793d9c48019da15f0144dff9cd33211a8facdff6186b04d1"),
    ("operation-fold-geometry.md", "78e027b069ea00cadbdbc1bede9d0681b0926899f795c1ec36df08f141abccba"),
    ("distortion-associahedral-atlas.md", "f473ca02dc31df27e2027921d677c53f9a183ea91514658f05c7b4309dfa9cd9"),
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
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


FORBIDDEN_EXTENSIONS = (
    {
        "claim": "all amplituhedron fibers are classified",
        "reason": "only cyclic k=1 panels and one A(5,2,2) fiber were constructed",
        "reopening": "a typed family theorem or additional genuinely higher-k fixtures",
    },
    {
        "claim": "every source Pluecker zero is a canonical pole",
        "reason": "six inactive A(5,2,2) functions are coprime to the four-factor canonical denominator",
        "reopening": "a proved divisor pushforward criterion",
    },
    {
        "claim": "total lift dimension equals map corank or adjoint degree",
        "reason": "the A(5,2,2) values are two versus one",
        "reopening": "a corrected formula retaining k-row multiplicity",
    },
    {
        "claim": "one linear circuit half gives every polygon adjoint",
        "reason": "a pentagon adjoint is quadratic while every affine wall combination is linear",
        "reopening": "a construction from the full relation space",
    },
    {
        "claim": "source and active-wall circuits are one object",
        "reason": "their A(5,2,2) arities and attachment types are five and four",
        "reopening": "an explicit typed chain or functorial adapter",
    },
    {
        "claim": "canonical persistence implies affine or metric persistence",
        "reason": "the tested nonaffine projective chart preserves canonical forms while distorting lengths and angles",
        "reopening": "a restricted rigid projective sector",
    },
    {
        "claim": "metric volume reconstructs canonical orientation",
        "reason": "Gram determinant sees the square of the Jacobian",
        "reopening": "a retained determinant-line orientation field",
    },
    {
        "claim": "common associahedral incidence makes raw EML associative",
        "reason": "E(E(0,1),1)=e but E(0,E(1,1))=0",
        "reopening": "a guarded derived macro with value, branch, domain, and jet equality",
    },
    {
        "claim": "Hodge/simplex notation is already a native ETP proof object",
        "reason": "no ETP interpretation or proof constructor was supplied",
        "reopening": "an explicit native interpretation and typechecked constructor",
    },
    {
        "claim": "reflective visibility is proof",
        "reason": "three of eight candidates were false and one remained untyped",
        "reopening": "never; reflection remains upstream of an external checker",
    },
)


def evidence_payload():
    evidence_pins = pin_rows(EVIDENCE_PINS)
    publication_pins = pin_rows(PUBLICATION_PINS)
    archives = {path: json.loads((root() / path).read_text())
                for path, _ in EVIDENCE_PINS}
    ledger48 = json.loads((root() / "theorem-ledger-48.json").read_text())
    ledger49 = json.loads((root() / "theorem-ledger-49.json").read_text())
    theory = (root() / "theory-49.md").read_text()
    atlas = (root() / "amplituhedron-observer-atlas.md").read_text()
    typed = (root() / "typed-complex.md").read_text()
    fold = (root() / "operation-fold-geometry.md").read_text()
    predecessor_ids = {row["id"] for row in ledger48["records"]}
    records = ledger49["records"]
    current_ids = {row["id"] for row in records}
    allowed_dependencies = predecessor_ids | current_ids
    artifacts = tuple(artifact for row in records for artifact in row["artifacts"])
    checker = archives["evidence/amplituhedron-reflective-checker-v1.json"]
    attacks = archives["evidence/amplituhedron-wall-circuit-attacks-v1.json"]
    candidates = archives["evidence/amplituhedron-reflective-candidates-v1.json"]
    corpus = archives["evidence/amplituhedron-relational-corpus-v1.json"]
    checks = {
        "all_evidence_pins_exact": all(row["exact"] for row in evidence_pins),
        "all_publication_pins_exact": all(row["exact"] for row in publication_pins),
        "all_sixteen_archives_pass":
            all(value["failures"] == 0
                and value["check_count"] == value["passed"]
                for value in archives.values()),
        "campaign_has_316_inherited_checks":
            sum(value["check_count"] for value in archives.values()) == 316,
        "ledger_schema_and_predecessor_exact":
            ledger49["schema_version"] == 49
            and ledger49["predecessor"] == "theorem-ledger-48.json"
            and ledger49["theory"] == "theory-49.md"
            and ledger49["atlas"] == "amplituhedron-observer-atlas.md",
        "thirty_six_sequential_records":
            len(records) == 36
            and tuple(row["id"] for row in records)
            == tuple(f"T49.{index}" for index in range(1, 37)),
        "all_dependencies_declared":
            all(set(row["dependencies"]) <= allowed_dependencies
                for row in records),
        "all_artifacts_exist": all((root() / path).exists() for path in artifacts),
        "one_open_frontier_only":
            tuple(row["id"] for row in records
                  if row["status"].startswith("open")) == ("T49.36",),
        "generic_wall_adjoint_promoted":
            next(row for row in records if row["id"] == "T49.26")["status"]
            == "proved-generic-positive-quadrilateral",
        "positive_certificate_fold_promoted":
            next(row for row in records if row["id"] == "T49.28")["status"]
            == "proved-A522-plus-corank-one-schema",
        "dimension_bridge_bounded":
            next(row for row in records if row["id"] == "T49.29")["status"]
            == "proved-five-fixture-only",
        "corpus_preceded_search":
            corpus["queries_executed"] == 0
            and not corpus["candidate_fields"]
            and not corpus["candidate_scores"],
        "search_claimed_no_proofs_or_ingestion":
            candidates["proofs_claimed"] == 0
            and candidates["auto_ingested_candidates"] == 0,
        "checker_verdict_is_four_three_one":
            (sum(row["ingestion"].startswith("promote")
                 for row in checker["verdicts"]),
             sum(row["ingestion"] == "reject" for row in checker["verdicts"]),
             sum(row["ingestion"] == "defer" for row in checker["verdicts"]))
            == (4, 3, 1),
        "all_attacks_and_controls_decisive":
            len(attacks["adversarial_mutations"]) == 14
            and all(row["caught"] for row in attacks["adversarial_mutations"])
            and len(attacks["metamorphic_controls"]) == 5
            and all(row["survives"] for row in attacks["metamorphic_controls"]),
        "formal_spine_has_twelve_theorems":
            attacks["formal_audit"]["theorem_count"] == 12
            and attacks["formal_audit"]["expected_theorems_exact"]
            and not attacks["formal_audit"]["contains_sorry"]
            and not attacks["formal_audit"]["contains_admit"],
        "theory_contains_decisive_equations":
            all(token in theory for token in (
                "C(T_+)-C(T_-)",
                "300h_{01}+150h_{12}",
                "\\dim\\ker W^{\\mathsf T}",
                "reflection increases visibility",
            )),
        "atlas_contains_all_lineages_and_gates":
            all(token in atlas for token in (
                "Generic quadrilateral wall-circuit theorem",
                "Positive certificate fibers",
                "Higher coherence",
                "Geometry gates",
                "Reflection verdict",
            )),
        "typed_complex_integration_present":
            "Post–Work-720 positive folds and wall-relation objects" in typed,
        "operation_fold_integration_present":
            "Post–Work-720 amplituhedra as positive operation folds" in fold,
        "ten_forbidden_extensions_have_reopenings":
            len(FORBIDDEN_EXTENSIONS) == 10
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
        "theory": "theory-49.md",
        "ledger": "theorem-ledger-49.json",
        "atlas": "amplituhedron-observer-atlas.md",
        "publication_summary": {
            "campaign_works_consumed": 16,
            "campaign_checks_consumed": 316,
            "theorem_records": len(records),
            "scoped_or_verified_records": len(records) - 1,
            "open_frontiers": 1,
            "reflective_candidates": len(candidates["candidates"]),
            "promoted_candidates": 4,
            "rejected_candidates": 3,
            "deferred_candidates": 1,
            "attacks_caught": len(attacks["adversarial_mutations"]),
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
    promoted_candidates: int
    rejected_candidates: int
    deferred_candidates: int
    attacks_caught: int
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
        summary["promoted_candidates"],
        summary["rejected_candidates"],
        summary["deferred_candidates"],
        summary["attacks_caught"],
        summary["formal_theorems"],
        len(payload["forbidden_extensions"]),
        summary["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "Theory-49-promotes-a-typed-positive-fold-packet-whose-generic-"
        "quadrilateral-wall-Hodge-circuit-is-the-canonical-adjoint-and-"
        "whose-A522-wall-relation-also-directs-positive-factorization-fibers-"
        "while-preserving-source-wall-canonical-metric-EML-and-ETP-boundaries",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.campaign_works == 16,
        report.inherited_checks == 316,
        report.theorem_records == 36,
        (report.scoped_or_verified_records, report.open_frontiers) == (35, 1),
        (report.promoted_candidates, report.rejected_candidates,
         report.deferred_candidates) == (4, 3, 1),
        report.attacks_caught == 14,
        report.formal_theorems == 12,
        report.forbidden_extensions == 10,
        report.historical_work_replays == 0,
        report.checks == report.passed == 23,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 721 amplituhedron campaign theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
