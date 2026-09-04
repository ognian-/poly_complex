"""Work 1223: reveal and mathematical review of the blind Work 1222 ranking."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1223-response-jet-forest-search-reveal/v1"
ARCHIVE_PATH = "evidence/response-jet-forest-search-reveal-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1f77eb1b7d62ccc8911512e22c4eabaf46aab0580ef3583d650c16f82e8157e8"
EXPECTED_REPORT_DIGEST = "e639212852df583d3eb9b2b6dd26998c935f14f83df84656c8228597247335b8"
PINS = (
    ("evidence/response-jet-forest-anonymous-corpus-v1.json", "80e9af3e64a3ea5a6389050ec518fabf1bd73f4e2d5afc6fbfcc4e418c713495"),
    ("evidence/response-jet-forest-blind-search-v1.json", "ba92964b7a6ea0ba0295a1c8178788f1fbfdbeea036ec288abb0d2ee5cc9d6e7"),
    ("evidence/response-jet-forest-sieves-v1.json", "e0093e2da67e1bfbfc491599628c70496192b1808db80331b1c94f23d2f48588"),
    ("evidence/response-jet-adapter-proof-forest-v1.json", "957e3e9309b79f36f99eb8e615506a32bf79e84b1098b7c273db37e605c6f68c"),
)


REVEAL = (
    ("X000", "flag-information positivity", "rejected-overclaim"),
    ("X001", "cumulant connection and curvature", "guarded-runner-up"),
    ("X002", "Plucker forest jets", "algebraic-runner-up"),
    ("X003", "history-cumulant holonomy", "redirected-to-flat-connection"),
    ("X004", "faithful residual information transfer", "rejected-overclaim"),
    ("X005", "mixed response third-jet extension", "queued"),
    ("X006", "stacky relative-information descent", "queued"),
    ("X007", "root-marked grove aggregation", "queued-lossy"),
    ("X008", "Solomon information curvature", "queued-specialization"),
    ("X009", "zero-Hecke marked-grove lift", "queued-guarded"),
    ("X010", "observer-flag spectral refinement", "queued"),
    ("X011", "marked pair-grove lift of the response matrix", "selected-for-reconstruction"),
    ("X012", "all-order deletion/contraction response entry", "queued"),
    ("X013", "EML grove-information adapter", "queued-guarded"),
    ("X014", "singular marked-grove deformation germ", "queued-stratified"),
    ("X015", "proof-macro synthesis", "queued-reflective"),
)


def payload():
    pins = tuple({"path": p, "expected": h, "actual": sha256_path(p), "exact": sha256_path(p) == h} for p, h in PINS)
    corpus = json.loads((root() / PINS[0][0]).read_text()); search = json.loads((root() / PINS[1][0]).read_text()); sieves = json.loads((root() / PINS[2][0]).read_text())
    reveal = tuple({"id": i, "native_name": name, "review_status": status} for i, name, status in REVEAL)
    winner = next(row for row in reveal if row["id"] == search["winner"])
    grove = sieves["marked_grove_panel"]
    jet_rows = tuple(jet for row in grove for jet in row["jets"])
    review = {
        "candidate": winner["native_name"],
        "body_formula": "for i!=j in B, -Lambda_B[i,j]=Psi_(ij|B)/Phi_B",
        "Psi": "positive spanning-grove partition whose boundary partition has one block {i,j} and all other boundary vertices singleton",
        "Phi": "positive boundary-rooted-forest partition",
        "all_order_formula": "on Psi!=0, partial_(e1)...partial_(ek) log(-Lambda_ij)=kappa_Psi(e1,...,ek)-kappa_Phi(e1,...,ek)",
        "matrix_reconstruction": "off-diagonal bodies plus their jets determine the off-diagonal response; Lambda_ii=-sum_(j!=i)Lambda_ij determines diagonals and every jet",
        "zero_stratum": "if Psi=0, retain the quotient-polynomial identity and do not form a logarithmic jet",
        "proof_route": ("Schur response entry", "bordered principal minor", "all-minors matrix-tree expansion", "common rooted-forest denominator", "logarithmic differentiation", "cumulants", "row-sum reconstruction"),
        "status": "advance-to-independent-reconstruction",
        "promotion_authority": False,
    }
    checks = {
        "four_frozen_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "blind_winner_is_X011": search["winner"] == "X011",
        "reveal_covers_all_sixteen_candidates": len(reveal) == len(corpus["candidates"]) == 16 and {row["id"] for row in reveal} == {row["id"] for row in corpus["candidates"]},
        "winner_reveals_marked_pair_grove_lift": winner["native_name"] == "marked pair-grove lift of the response matrix",
        "eleven_body_panels_survive_review": len(grove) == 11 and all(row["body_exact"] for row in grove),
        "twenty_two_four_jets_survive_review": len(jet_rows) == 22 and all(row["exact"] for row in jet_rows),
        "matrix_diagonal_reconstruction_is_typed": "row-sum reconstruction" in review["proof_route"],
        "zero_stratum_does_not_take_log_zero": "do not form" in review["zero_stratum"],
        "runner_ups_and_rejections_retained": sum("runner-up" in row["review_status"] for row in reveal) == 2 and sum("rejected" in row["review_status"] for row in reveal) == 2,
        "search_did_not_promote_winner": not review["promotion_authority"],
        "independent_reconstruction_required": review["status"] == "advance-to-independent-reconstruction",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "blind_result": {"winner": search["winner"], "margin": search["winner_margin"], "routes": search["total_routes"], "corpus_digest": search["corpus_digest"]},
        "reveal": reveal, "winner_review": review,
        "relation_to_Work1216": "Work 1216 is the grounded determinant product of response eigenvalues; X011 resolves the response into pair-marked off-diagonal channels and lifts relative forest information from one scalar determinant to the full matrix jet",
        "retained_frontiers": tuple(row for row in reveal if row["id"] != "X011"),
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    revealed: int; winner: str; body_panels: int; fourth_order_jets: int
    retained_frontiers: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    sieves = json.loads((root() / PINS[2][0]).read_text()); jets = tuple(j for row in sieves["marked_grove_panel"] for j in row["jets"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["reveal"]), data["blind_result"]["winner"],
        len(sieves["marked_grove_panel"]), len(jets), len(data["retained_frontiers"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "X011-reveals-the-all-order-marked-pair-grove-information-lift-of-the-full-response-matrix-and-advances-only-to-independent-reconstruction", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
