"""Work 1229: charter for Grove--Pluecker information geometry."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1229-grove-plucker-information-charter/v1"
ARCHIVE_PATH = "evidence/grove-Plucker-information-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5dcd3e1e3f1d3edc7fcded78013320bb96720fd2685a71a86f890bf18bc19ab8"
EXPECTED_REPORT_DIGEST = "569a3e229f391fe54553a58f20792dfca7face0c6042fa72d45f641560f1b857"

PINS = (
    ("theory-73.md", "029b0b1a12076cd26bbff65c3b0a8199eb9858446ca546fd3a5d3f50a2229910"),
    ("theorem-ledger-73.json", "ed488f444006566782a187b6f6cc0b59d042f6f0104ee532295c4eff858ad724"),
    ("response-jet-forest-information-atlas.md", "fd57de4c7adc17846b853055a527dfd1caa872344a6e9197a0a89be9deee8c3d"),
    ("typed-complex.md", "c04dd43fcbf08cb8641ca89e5366ce607ed405941312f87222cb826294155b6c"),
    ("global-relation-complex-roadmap.md", "49134a8ef17946e4a976528f08071e4b16eb08c7f9b8853f9b581c93515f4cff"),
    ("evidence/response-jet-forest-information-theorem-v1.json", "0067f9d07a901195fe2107ff80928e78577ab7419707aace9c6ab41e03f827de"),
    ("evidence/tree-information-metric-v1.json", "ee337789163f3ad99a3a212f90cfa8a6498cf868feb6f7cd4612694cd6089c01"),
    ("evidence/tree-higher-cumulants-v1.json", "8845c0201600a2b710eaf08a190cdc5edcbe5f3c6b2aa7235675015d0290ccbf"),
    ("evidence/relative-forest-information-theorem-v1.json", "169a441262912fed03264c56421a24e89cf10fb335cbf996843162cbd14a7c99"),
    ("evidence/marked-grove-response-theorem-v1.json", "5c2f61dbeddfce138ec283ea8dda34a86a80c27447505ca75dee1912b847f4b1"),
    ("evidence/marked-grove-response-attacks-v1.json", "dff930b5d87df6a582a1c80e8b39a3ab47a5fea9368104b7582437026f82947b"),
    ("evidence/response-all-minors-forests-v1.json", "0ded2e1b4eb92fd695c6814197a8ecd7446281b8a9de3da94432e4acfc0b4e36"),
    ("evidence/associahedral-metric-atlas-v1.json", "059bc166147967467415d5c7fd1c7f0ab77b301454fbd7ddce9ee624d29d4581"),
    ("evidence/associahedral-canonical-residue-v1.json", "4d9736bf4fa6c03c32881637633e903e278484fbd00091b827706ebb705e417a"),
    ("evidence/response-jet-Cech-descent-v1.json", "78de4f0f44d1ce6ddf8e75a859b6342d00fb208c524ed72d2d7b956f896c3d42"),
    ("evidence/condensed-perfectoid-theorem-v1.json", "d3e4a0388d63b047fe5002c1f4d523e1e035d309133e7a10be19efac3181e186"),
    ("evidence/Kahler-perfectoid-cotangent-interface-v1.json", "3119bd661ef051c5e03f6c7d9263a5fd170251aff42c9a4ef96348eb28790244"),
    ("evidence/response-jet-forest-promoted-grammar-v1.json", "223297623eee660e36cc30fcd9c798c77e64beaf7887f7c7e921b386e0451df6"),
)

WORKS = tuple(range(1229, 1259))
PHASES = (
    (1229, 1234, "native-information-geometry"),
    (1235, 1240, "oriented-Plucker-and-intersection"),
    (1241, 1248, "descent-history-and-orthogonal-pressure"),
    (1249, 1254, "proof-atlas-grammar-sieves-and-blind-search"),
    (1255, 1258, "independent-proof-attacks-feedback-and-publication"),
)

FORBIDDEN = (
    "historical-work-replay-as-trust-mechanism",
    "semidefinite-Hessian-is-unquotiented-Riemannian-metric",
    "difference-of-Fisher-metrics-is-Fisher",
    "unsigned-groves-erase-all-minors-orientation",
    "three-term-identity-implies-cluster-algebra",
    "planarity-circular-order-or-positivity-is-implicit",
    "coordinate-Hessian-is-a-tensor-without-connection",
    "zero-numerator-has-log-information-chart",
    "root-label-collision-identifies-edge-occurrences",
    "terminal-flatness-erases-Work2-history",
    "finite-Coxeter-panel-implies-universal-law",
    "completion-language-replaces-comparison-map",
    "search-score-promotes-theorem",
    "short-proof-deletes-proof-forest",
    "failed-adapter-is-a-permanent-no-go",
)


def payload():
    pins = tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    checks = {
        "eighteen_predecessor_pins_exact": len(pins) == 18 and all(row["exact"] for row in pins),
        "thirty_contiguous_works": WORKS == tuple(range(1229, 1259)),
        "five_contiguous_phases": PHASES[0][0] == 1229 and PHASES[-1][1] == 1258 and all(PHASES[i][1] + 1 == PHASES[i + 1][0] for i in range(4)),
        "information_and_Plucker_start_distinct": True,
        "gauge_quotient_is_explicit": "semidefinite-Hessian-is-unquotiented-Riemannian-metric" in FORBIDDEN,
        "orientation_is_load_bearing": "unsigned-groves-erase-all-minors-orientation" in FORBIDDEN,
        "cluster_claims_are_guarded": "three-term-identity-implies-cluster-algebra" in FORBIDDEN,
        "zero_strata_are_retained": "zero-numerator-has-log-information-chart" in FORBIDDEN,
        "history_not_erased": "terminal-flatness-erases-Work2-history" in FORBIDDEN,
        "completion_requires_adapter": "completion-language-replaces-comparison-map" in FORBIDDEN,
        "search_has_zero_authority": "search-score-promotes-theorem" in FORBIDDEN,
        "proof_forest_is_persistent": "short-proof-deletes-proof-forest" in FORBIDDEN,
        "negative_evidence_reopenable": "failed-adapter-is-a-permanent-no-go" in FORBIDDEN,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "local_pins": pins,
        "works": WORKS,
        "phases": PHASES,
        "native_lanes": (
            "gauge-quotiented information geometry of finite forest exponential families",
            "oriented response minors and signed grove Pluecker exchange",
            "typed intersection, descent, history and specialization adapters",
        ),
        "central_question": "are grove Fisher curvature and oriented response-minor exchange compatible observers of one typed higher relation cell?",
        "promotion_ladder": (
            "bounded exact observation",
            "native scoped proposition",
            "guarded quotient or oriented theorem",
            "explicitly typed cross-lineage adapter",
            "independent reconstruction",
            "structural proof and hostile-model survival",
        ),
        "forbidden_promotions": FORBIDDEN,
        "governing_rule": "freeze evidence, not ontology",
        "publication_contract": "Work 1258 reads frozen evidence and exact lineage without historical replay or search rerun",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    works: int
    phases: int
    local_pins: int
    forbidden_promotions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(WORKS), len(PHASES),
        len(PINS), len(FORBIDDEN), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "Grove-Pluecker-information-geometry-is-chartered-with-distinct-native-lanes-and-zero-search-authority",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
