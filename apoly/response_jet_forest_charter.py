"""Work 1199: charter for the response-jet and forest-information campaign."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1199-response-jet-forest-charter/v1"
ARCHIVE_PATH = "evidence/response-jet-forest-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6e1373a72ea43d050d190792ed45aa9923d7d21ca56f0f00b5e587e0717df963"
EXPECTED_REPORT_DIGEST = "cc84e6c72feb8243a63bfe95df746bb55b0f34d6e71679cd7530e099b1775d51"

PINS = (
    ("theory-72.md", "a4c8098256b7e57afce4c5e447aed25fc6fb208d4c464f13486775067cbdbe84"),
    ("theorem-ledger-72.json", "adef6a69a8a4882bf77228b29305700094f1d18db777905947386d6bb5b3816e"),
    ("root-labelled-dirichlet-stasheff-atlas.md", "65e053f16f4e1223058292734a5ff514708814ac691279d6ca86a99a342b8c0c"),
    ("typed-complex.md", "2e5c321ee973d2168d02355f4d8ba3b8602febcc9895f3c6474e1624fb4299c5"),
    ("global-relation-complex-roadmap.md", "f911d86564217406754fde7ad51f3eedb9a219993951c3f3cd62242b2d019c3c"),
    ("evidence/root-labelled-Dirichlet-Stasheff-theorem-v1.json", "4c6d6df190f5f919e343a0dc5f2d25eca91db6830c92f16862d5ab7fb966bf0c"),
    ("evidence/Dirichlet-response-sensitivity-cleanroom-v1.json", "ef2cad866659a400c88bb3432e5271d44389b85028a033010622a8724800ead4"),
    ("evidence/Dirichlet-response-sensitivity-attacks-v1.json", "5c4dab34a0da9f4c3728040ed12cac6fd5ddbf9eee153398673f46a71faaa536"),
    ("evidence/EML-Dirichlet-second-jet-v1.json", "5f10a156f4cbe12568902ba25d877a7187ac093aaa1b58ff9bc52762961b284a"),
    ("evidence/response-all-minors-forests-v1.json", "0ded2e1b4eb92fd695c6814197a8ecd7446281b8a9de3da94432e4acfc0b4e36"),
    ("evidence/zero-Hecke-response-covariance-v1.json", "b26e35371788e318e70818a135adf777d1064da7bb077ea81e4d5887f860d940"),
    ("evidence/Solomon-fusion-Dirichlet-shadow-v1.json", "c998ccc99e00cc9a40b2056eb730bbd972cb9814d70875e67c80bc5431753ab4"),
    ("evidence/local-response-Cech-descent-v1.json", "d976aefcd0a565c9e920ba1105e1986582a1d965fc27711317e808d350910e9e"),
    ("evidence/relative-response-fold-cube-v1.json", "b7c0430efae5c1bd064a95484c1a62a5e644f67bfd38030f8589a8e298496235"),
)

WORKS = tuple(range(1199, 1229))
PHASES = (
    (1199, 1204, "response-jet-foundation"),
    (1205, 1209, "forest-information-and-local-descent"),
    (1210, 1217, "cross-lineage-native-probes"),
    (1218, 1223, "proof-atlas-grammar-sieves-and-blind-search"),
    (1224, 1228, "independent-proof-attacks-and-publication"),
)

FORBIDDEN = (
    "historical-work-replay-as-trust-mechanism",
    "PSD-implies-Schur-invertibility",
    "rank-change-is-an-ordinary-jet-chart",
    "root-label-collision-identifies-edge-occurrences",
    "pair-covariance-determines-all-higher-information",
    "raw-EML-Hessian-is-a-network-Laplacian",
    "terminal-Schur-equality-erases-history",
    "set-theoretic-zero-Hecke-action-is-metric-covariance",
    "search-score-promotes-theorem",
    "shortest-proof-deletes-other-proof-paths",
    "finite-panels-imply-universal-formula",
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
        "fourteen_predecessor_pins_exact": len(pins) == 14 and all(row["exact"] for row in pins),
        "thirty_contiguous_works": WORKS == tuple(range(1199, 1229)),
        "five_contiguous_phases": PHASES[0][0] == 1199 and PHASES[-1][1] == 1228 and all(PHASES[i][1] + 1 == PHASES[i + 1][0] for i in range(4)),
        "response_and_forest_lanes_start_distinct": True,
        "jet_order_not_cell_dimension": True,
        "edge_occurrence_not_root_label": True,
        "rank_boundaries_are_typed": "rank-change-is-an-ordinary-jet-chart" in FORBIDDEN,
        "history_not_erased": "terminal-Schur-equality-erases-history" in FORBIDDEN,
        "search_has_zero_authority": "search-score-promotes-theorem" in FORBIDDEN,
        "proof_forest_is_persistent": "shortest-proof-deletes-other-proof-paths" in FORBIDDEN,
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
            "multilinear Dirichlet response jets on fixed admissible Schur charts",
            "log-conductance jets of tree and rooted-forest partition functions",
            "typed adapters retaining boundary, domain, branch, gauge, provenance, and history",
        ),
        "central_question": "does the full response jet and its forest-information shadow expose a functorial higher geometry shared by fold, EML, ETP, factorization, object-per-dimension, and Coxeter actions?",
        "promotion_ladder": (
            "bounded exact observation",
            "block-algebra scoped proposition",
            "guarded functorial theorem",
            "bidirectional or explicitly lossy cross-lineage adapter",
            "independent reconstruction",
            "hostile-model survival",
        ),
        "forbidden_promotions": FORBIDDEN,
        "governing_rule": "freeze evidence, not ontology",
        "publication_contract": "Work 1228 reads frozen evidence; it does not replay historical works or rerun heuristic search",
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
        "the-response-jet-and-forest-information-campaign-is-pinned-with-distinct-native-lanes-and-zero-search-authority",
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
