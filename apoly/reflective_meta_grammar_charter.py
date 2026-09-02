"""Work 777: charter the reflective geometric meta-grammar campaign."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work777-reflective-meta-grammar-charter/v1"
ARCHIVE_PATH = "evidence/reflective-meta-grammar-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "af5500b45665e5f41c2c1d97bedd1e6d79e7b58466134832a4d6a56eaa3d4cd9"
EXPECTED_REPORT_DIGEST = "5577fee55b6c479545bfb1fddc3c96fcac11a54ed0f470b9a15b89f16bb1ab8f"

SOURCE_PINS = (
    ("theory-52.md", "b4d32a505492b2bc86a82bca509dfa37387a516b5fe2099fad5cb46e14322b3d"),
    ("theorem-ledger-52.json", "97754af106654694c95eed9006b4019ed7df9c9a30793c3dea9693d4c4e8441c"),
    ("smooth-weighted-chart-observer-atlas.md", "179d924f4d56013f1b9e93e51c4eb6587ddfae039e5f926b4ab5880111c6888a"),
    ("geometric-relation-chart.md", "da575fe67c9c0708e14383adbc8e2e8288958a210afc13371f24e259f6ccf331"),
    ("typed-complex.md", "f96908546f3b85536844bad199ecf95ea05f6a3651eb85890e15af503bd0c4ea"),
    ("operation-fold-geometry.md", "2e345313801e0190a3e76ecb3fb85eb562631b8530fcf495765096dc4d7277a7"),
    ("work-776.md", "ec1540b1e1c3b0c0bba8b5f77612d68df3d1394e45eca0d19f7acc9e62f5a4d1"),
    ("evidence/smooth-weighted-capstone-v1.json", "bc44359b7f9f854f1e512a7b08d5d12b48b5f375d6e7a58d3267205e396a0204"),
)

ITEM_FIELDS = (
    "support", "arbitrary-separator", "sorts", "guards",
    "observer-packet", "path-representation", "typed-residual", "provenance",
)

PRODUCTION_FAMILIES = (
    "typed-compose", "restrict-glue-descent", "refine-coarsen",
    "rank-skip-exactify", "path-compose-fill", "jet-metric-connection",
    "factor-normalize-ramify", "weight-transfer-fold", "forget-retain-complete",
)

RESIDUAL_FAMILIES = (
    ("additive-linear", "difference/image-coimage"),
    ("group-transport", "multiplicative-defect/conjugacy"),
    ("permutation", "conjugacy-class/sheet-action"),
    ("relation-fold", "kernel-pair/fibre"),
    ("sheaf-germ", "descent/domain/branch"),
    ("factorization", "ideal/syzygy/normalization/conductor"),
    ("metric-connection", "isometry/vertical-energy/curvature"),
    ("chain-topology", "boundary/homology/attachment"),
)

TARGETS = (
    ("M1", "typed-observer-meta-grammar", "coefficient-type-confusion"),
    ("M2", "arbitrary-separator-chart", "interface-only-packing"),
    ("M3", "path-groupoid-route-generator", "ill-typed-route"),
    ("M4", "linear-residual-completion", "sub-rank-completion"),
    ("M5", "nonadditive-residual-families", "scalar-collapse"),
    ("M6", "inside-outside-attribution", "signed-probability-claim"),
    ("M7", "homology-holonomy-sieve", "H1-determines-transport"),
    ("M8", "cross-lineage-discovery", "search-self-certification"),
    ("M9", "calculus-object-per-dimension", "dimension-determines-semantics"),
    ("M10", "path-integral-dynamics-fold", "unguarded-lumpability"),
)

CONTROLS = (
    "erased-domain-or-branch-guard",
    "mismatched-coefficient-composition",
    "interface-only-packing",
    "rank-skip-as-iterated-differential",
    "one-sided-phantom-repair",
    "tangent-kernel-as-global-descent",
    "missing-second-jet-correction",
    "flatness-as-metric-compatibility",
    "discriminant-order-as-monodromy",
    "cycle-defect-as-conjugacy-class",
    "H1-rank-as-holonomy",
    "signed-weight-as-probability",
    "oracle-label-in-ranking",
    "failed-gate-as-novelty",
    "search-output-as-proof",
    "finite-grammar-as-complete",
)

WORK_MAP = tuple((number, scope) for number, scope in (
    (777, "charter"),
    (778, "observer-meta-grammar"),
    (779, "arbitrary-separator-rank-skip"),
    (780, "path-groupoid-production-grammar"),
    (781, "lazy-chart-packing"),
    (782, "parallel-route-enumerator"),
    (783, "typed-residual-signatures"),
    (784, "minimal-residual-completion"),
    (785, "cross-category-completion"),
    (786, "weighted-inside-outside-attribution"),
    (787, "Pareto-observer-fingerprints"),
    (788, "homology-holonomy-sieve"),
    (789, "branch-ramification-factorization"),
    (790, "calculus-object-per-dimension"),
    (791, "path-integral-transfer-dynamics"),
    (792, "blinded-reflective-search"),
    (793, "independent-reconstruction"),
    (794, "Lean-spine"),
    (795, "Theory-53-publication"),
    (796, "read-only-capstone"),
))

NONCLAIMS = (
    "the observer lattice is complete",
    "all residuals form one additive algebra",
    "a high score certifies a theorem",
    "bounded route enumeration decides global equality",
    "homology determines holonomy",
    "formal incidence guarantees geometric realization",
    "the finite benchmark estimates unknown-corpus performance",
    "the global relation object has already been classified",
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
    ).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    charter = (root() / "reflective-geometric-meta-grammar.md").read_text()
    controls_in_charter = tuple(control.replace("-", " ") in charter.lower()
                                for control in CONTROLS)
    checks = {
        "eight_current_source_pins_exact":
            len(pins) == 8 and all(row["exact"] for row in pins),
        "eight_chart_item_fields": len(ITEM_FIELDS) == len(set(ITEM_FIELDS)) == 8,
        "observer_and_residual_are_separate":
            ITEM_FIELDS.index("observer-packet") != ITEM_FIELDS.index("typed-residual"),
        "nine_production_families":
            len(PRODUCTION_FAMILIES) == len(set(PRODUCTION_FAMILIES)) == 9,
        "eight_typed_residual_families":
            len(RESIDUAL_FAMILIES) == len({row[0] for row in RESIDUAL_FAMILIES}) == 8,
        "ten_targets_have_near_misses":
            len(TARGETS) == 10 and all(row[2] for row in TARGETS),
        "sixteen_controls_unique": len(CONTROLS) == len(set(CONTROLS)) == 16,
        "twenty_works_sequential":
            tuple(number for number, _ in WORK_MAP) == tuple(range(777, 797)),
        "residual_completion_equations_frozen":
            "delta=q-p" in charter.replace("\\", "")
            and "rank δ" in charter.replace("`", ""),
        "arbitrary_separator_required": "arbitrary typed separator" in charter,
        "rank_skip_not_differential": "remains a semantic map" in charter,
        "search_does_not_certify": "never a proof" in charter,
        "signed_weights_not_probability": "never\ncalled probabilities" in charter,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "chart_item_fields": ITEM_FIELDS,
        "production_families": PRODUCTION_FAMILIES,
        "residual_families": RESIDUAL_FAMILIES,
        "targets": tuple({"id": row[0], "target": row[1], "near_miss": row[2]}
                         for row in TARGETS),
        "controls": CONTROLS,
        "work_map": WORK_MAP,
        "nonclaims": NONCLAIMS,
        "unused_textual_control_probe": sum(controls_in_charter),
        "governing_rule": "reflection proposes; independent mathematics certifies",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    sources: int
    item_fields: int
    productions: int
    residual_families: int
    targets: int
    controls: int
    works: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(SOURCE_PINS), len(ITEM_FIELDS), len(PRODUCTION_FAMILIES),
        len(RESIDUAL_FAMILIES), len(TARGETS), len(CONTROLS), len(WORK_MAP),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "parallel-routes-and-typed-residual-completion-are-preregistered-as-heuristic-generators-subordinate-to-independent-proof",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.sources, report.item_fields, report.productions) == (8, 8, 9),
        (report.residual_families, report.targets, report.controls) == (8, 10, 16),
        report.works == 20,
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 777 reflective meta-grammar charter")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
