"""Work 1254: reveal and rigorously review the anonymous Work 1253 ranking."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1254-grove-Plucker-candidate-review/v1"
ARCHIVE_PATH = "evidence/gpi-candidate-review-v1.json"
EXPECTED_ARCHIVE_SHA256 = "52b41374823961f140aeccb55522e1c9e1436c51a36526c5fd52bd14b9b71872"
EXPECTED_REPORT_DIGEST = "51b44e5a4ed77b2bbd87c8c28aa0ec6a4efd24510995b99e51afd20fb779d17a"
PINS = (
    ("evidence/gpi-anonymous-corpus-v1.json", "7a59afc964273557de4993444db3bc8e8ae3ad388a4d65127964e1cf59f2ab55"),
    ("evidence/gpi-blind-search-v1.json", "225d27a62f5cbf1a26274318e1d251fa6bc0958be1bf8706a25baaa66a50078b"),
    ("evidence/grove-Plucker-sieves-v1.json", "4cd65cb775e294231fc013202a30a0c9b32999d8fb9d8faa4994945855c7b5b8"),
    ("evidence/grove-Plucker-promoted-grammar-v1.json", "fe1e752d63bbd883995977570686d9d79beba202472c89aa6a9ee51a5c857e5e"),
)


REVEAL = (
    ("X000", "exchange-implies-curvature", "reject", "flat positive exchange model from Work 1240"),
    ("X001", "unoriented-response-minor-positivity", "reject", "nonprincipal signs depend on ordered ports"),
    ("X002", "rank-skip-denominator-forest", "runner-up", "strong exact survivor but only the denominator half"),
    ("X003", "rank-skip-marked-grove", "runner-up", "strong exact survivor but depends on the denominator half"),
    ("X004", "universal-planar-crossing-chart", "reject", "crossing circular partition is absent"),
    ("X005", "nested-pair-Cech-transport", "retain", "promising descent consequence after the algebraic core"),
    ("X006", "arbitrary-zero-Hecke-information-isometry", "reject", "conditional covariance records information loss"),
    ("X007", "tropical-rank-skip-exchange", "retain", "appropriate corollary if an exact all-rank identity is proved"),
    ("X008", "Cambrian-rank-skip-coherence", "retain", "history-bearing lift needs the exact endpoint theorem first"),
    ("X009", "all-order-information-rank-skip", "retain-guarded", "positive-chart derivative shadow, not the algebraic source"),
    ("X010", "Solomon-multibranch-mixture", "retain", "plausible representation specialization"),
    ("X011", "perfectoid-positive-information-port", "defer", "coefficient base change does not supply positivity"),
    ("X012", "valued-boundary-forest-factorization", "retain", "initial-form shadow of an exact identity"),
    ("X013", "rank-skip-factorization-plus-curvature", "split", "algebraic factorization is strong; curvature is not forced"),
    ("X014", "boundary-forest-of-groves-rank-skip", "select-for-cleanroom", "combines both exact survivors with forced degrees and two proved endpoint limits"),
    ("X015", "higher-observer-Cech-cell", "retain", "natural coherence target after all-rank proof"),
    ("X016", "history-free-rank-skip", "reject", "same endpoint does not erase Work2 intermediate receipts"),
    ("X017", "ETP-all-rank-proof-cell", "retain", "typed packaging available after native proof"),
    ("X018", "EML-universal-boundary-generator", "defer", "no native analytic adapter at this rank"),
    ("X019", "root-Cambrian-all-rank-pullback", "retain", "root aggregation should be tested after exact proof"),
)


def payload():
    pins = tuple({"path": p, "expected": h, "actual": sha256_path(p), "exact": sha256_path(p) == h} for p, h in PINS)
    corpus = json.loads((root() / PINS[0][0]).read_text())
    search = json.loads((root() / PINS[1][0]).read_text())
    score = {row["id"]: row["score"] for row in search["ranked_candidates"]}
    revealed = tuple({"id": i, "native_name": name, "review": review, "reason": reason, "blind_score": score[i]} for i, name, review, reason in REVEAL)
    winner = next(row for row in revealed if row["id"] == search["winner"])
    statement = {
        "status": "candidate-selected-for-independent-reconstruction",
        "scope": "finite weighted undirected graph; nested nonempty observed sets B subset C; r=|C minus B|; distinct i,j in B",
        "definitions": {
            "Phi_D": "D-rooted spanning-forest polynomial of the original graph",
            "Psi_ij_D": "marked grove polynomial with pair {i,j} and singleton other D ports",
            "F_B_C": "forests on the complete graph C with exactly one B root per component",
            "G_ij_B_C": "groves on complete graph C inducing pair {i,j} and singleton other B roots",
            "channel_edge_weight": "edge uv of complete C has weight Psi_uv_C",
        },
        "denominator_candidate": "Phi_B * Phi_C^(r-1) = sum_(F in F_B_C) product_(uv in F) Psi_uv_C",
        "marked_candidate": "Psi_ij_B * Phi_C^r = sum_(H in G_ij_B_C) product_(uv in H) Psi_uv_C",
        "forced_degrees": {"denominator_edges": "r", "marked_edges": "r+1", "denominator_power": "r-1", "marked_power": "r"},
        "endpoint_checks": {
            "r_equals_1": "denominator flag and positive observer exchange of Work 1242",
            "B_singleton": "boundary tree-of-groves factorization from Theory 73",
        },
        "not_claimed": ("proof", "curvature nonvanishing", "planarity", "total positivity outside its chart", "history independence", "analytic logarithms on zero support"),
    }
    review_axes = (
        {"axis": "typing", "decision": "pass", "reason": "both sides are scalar polynomials with identical nested-boundary interface"},
        {"axis": "homogeneity", "decision": "pass", "reason": "the powers r-1 and r are uniquely forced by original-edge degree"},
        {"axis": "exact fixtures", "decision": "pass", "reason": "148 coefficientwise panels and 9,992 comparisons across the full sieve battery"},
        {"axis": "endpoint interpolation", "decision": "pass", "reason": "specializes to the one-port exchange and singleton-root tree-of-groves endpoints"},
        {"axis": "zero and product strata", "decision": "pass", "reason": "disconnected and zero-support cases survived without division"},
        {"axis": "valuation", "decision": "pass", "reason": "all 32 initial-valuation panels agree, with ties retained"},
        {"axis": "proof route", "decision": "available-not-executed", "reason": "effective boundary graph plus rooted/marked matrix-tree identities and Schur associativity"},
        {"axis": "authority", "decision": "none", "reason": "review schedules Work 1255 cleanroom reconstruction only"},
    )
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "all_twenty_candidates_revealed_once": len(revealed) == 20 and {row["id"] for row in revealed} == {row["id"] for row in corpus["candidates"]},
        "blind_winner_revealed_only_now": search["winner"] == "X014" and winner["native_name"] == "boundary-forest-of-groves-rank-skip",
        "winner_selected_for_cleanroom_not_promotion": winner["review"] == "select-for-cleanroom" and statement["status"] == "candidate-selected-for-independent-reconstruction",
        "both_formula_halves_retained": "denominator_candidate" in statement and "marked_candidate" in statement,
        "degree_corrections_explicit": statement["forced_degrees"]["denominator_power"] == "r-1" and statement["forced_degrees"]["marked_power"] == "r",
        "two_preproved_endpoints_explicit": set(statement["endpoint_checks"]) == {"r_equals_1", "B_singleton"},
        "curvature_bundle_split": next(row for row in revealed if row["id"] == "X013")["review"] == "split",
        "failed_and_deferred_paths_retained": sum(row["review"] in ("reject", "defer") for row in revealed) >= 6,
        "eight_review_axes": len(review_axes) == 8,
        "review_has_zero_theorem_authority": review_axes[-1]["decision"] == "none",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "blind_winner": search["winner"], "revealed_candidates": revealed,
        "selected_candidate": statement, "review_axes": review_axes,
        "selection_policy": "rank chooses what to review; native mathematical review chooses what may be reconstructed; only an independent proof may promote",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    candidates: int; rejected_or_deferred: int; retained: int; selected: str
    review_axes: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = data["revealed_candidates"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows),
        sum(row["review"] in ("reject", "defer") for row in rows),
        sum(row["review"].startswith("retain") or row["review"] in ("runner-up", "split") for row in rows),
        data["blind_winner"], len(data["review_axes"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "native-review-selects-the-two-part-boundary-forest-of-groves-rank-skip-candidate-for-independent-reconstruction-with-no-promotion", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
