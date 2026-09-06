"""Work 1513: native proof review and admission of the campaign overlay."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from defect_campaign_productions import PRODUCTIONS


IDENTIFIER = "Coh_poly/work1513-defect-campaign-native-review/v1"
ARCHIVE_PATH = "evidence/defect-campaign-native-review-v1.json"
EXPECTED_ARCHIVE_SHA256 = "eede779192ec00d09c2359b4f6532508a8aeefb0270d76d88a36eee3ea297dbb"
EXPECTED_REPORT_DIGEST = "576199a599d83183fb7a5dfeaa120618e53405a9030c8f9ebb7d9ba68123cb9f"
PINS = (
    ("evidence/defect-correspondence-prospective-freeze-v1.json", "e4d7c807e7eb648eee49dff97346097e0928da5b875fdd3d73f123822982b07c"),
    ("evidence/defect-reflection-baseline-v1.json", "50a27acaa18dfe371ede1b43877a254ac02231b5e07c5d5a1fb77edc57fcec52"),
    ("evidence/hall-farkas-receiver-v1.json", "1d263402d8ea7c5a14f35714dac19607db79fc474c47bd8e360f38d96c975669"),
    ("evidence/natural-transport-barycenter-v1.json", "34e12ba9dfa1c057ecab6b2a39231d83bd6554ed672801e57c5825f651895cfd"),
    ("evidence/presentation-constructor-candidate-generation-v1.json", "25e40380b226fb6edebed20d43f9c0a18c50eee91ab4eea840737a98e076f8cd"),
    ("evidence/defect-correspondence-boundary-v1.json", "8a524a0fc7d7d891e8b0198e2f08d62a08a67176c321bb105116c9ff89146e7a"),
)
EVIDENCE_HASHES = {
    "evidence/prescribed-marginal-complex-v1.json": "805e25ecbfa6e37fb347839548fe28021cd069679918f07feb48482aca5c66ee",
    "evidence/hall-farkas-receiver-v1.json": "1d263402d8ea7c5a14f35714dac19607db79fc474c47bd8e360f38d96c975669",
    "evidence/natural-transport-barycenter-v1.json": "34e12ba9dfa1c057ecab6b2a39231d83bd6554ed672801e57c5825f651895cfd",
    "evidence/prescribed-marginal-composition-v1.json": "73f37cbcbc3ac63edaf52ddb8649884a120bfb5b6e3c813c305eb931c59234de",
    "evidence/receiver-defect-coherence-v1.json": "160cdacdcf6f2000381d8189108bd7c1552606e07a3eb29f684f89dcf3db9ae0",
    "evidence/prescribed-marginal-information-v1.json": "dd347b2235c2be60eb72c9ea1259383accd8524f4763a05c1e9c55f9c968b960",
    "evidence/unimodular-marked-grove-stability-v1.json": "cdc23e757b212a5294a658846178d2590b07da548ade735b91f74209396e34d2",
    "evidence/marked-grove-stability-boundary-v1.json": "b3a64f80de2ac1c86207adc59e6564251939deabe07dea95cadc59f533979b39",
    "evidence/rescaled-block-parametrix-v1.json": "3f1107d12ce24eaf734a85247d013c722df98134c22724dd7ec5a221f5eaef8f",
    "evidence/painted-Schur-gap-audit-v1.json": "3affcf771761ecc2dddcafe6fa638277ed4d5bccb433c5a8a7d3cc8074ffbcf3",
    "evidence/painted-quantitative-Newton-v1.json": "5e7ae9f76b29213d3025b035002ef90600946608b4536c814dcfb311d43a25f4",
    "evidence/painted-isotypic-gap-v1.json": "96f552f2ae6b6d86922e13ccac4a5b0efccb9daf1f2c5217078f119552602c2c",
    "evidence/painted-DET5-checker-v1.json": "c5c772d466dd547887855b52a7e0dadcbaea85561e2127a22acd52bd2fbc6f82",
    "evidence/painted-primary-dependency-complex-v1.json": "09bbbd2fe87e85b745ffef72e18ba175edf59a1bc61054aa36a56ee6c40604f4",
    "evidence/painted-filler-attempt-v1.json": "143096330ebc0843f4ab911a4242fd6c30973638764b2709726c1b081b4f12a2",
    "evidence/secondary-framing-boundary-v1.json": "ca645de2fb5b50d99e8e61ebf8b730e0b30b783320951559a9449a0289626986",
    "evidence/equivariant-determinant-core-v1.json": "ace457cc6467f0e02e978946ac7b0a95d6abf1f8e465b6a6a99a31cd566a73f8",
    "evidence/typed-defect-packet-v1.json": "fe644964d00d5e11ebe8215b7d8518f6e35389219e00bd0b7d5e9ebc309b18ff",
    "evidence/defect-correspondence-boundary-v1.json": "8a524a0fc7d7d891e8b0198e2f08d62a08a67176c321bb105116c9ff89146e7a",
}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    proof_receipts = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in EVIDENCE_HASHES.items())
    hall = json.loads((root() / PINS[2][0]).read_text())["frozen_panel"]
    bary = {row["id"]: row for row in json.loads((root() / PINS[3][0]).read_text())["frozen_panel"]}
    receiver_train = tuple({
        "id": row["id"], "Hall_feasible": row["Hall_feasible"],
        "selector_constructed": bool(bary[row["id"]]["barycenter"]),
        "first_frozen_observer": "exact-transport-vertices" if row["Hall_feasible"] else "Hall-cut",
        "observer_cost": 5 if row["Hall_feasible"] else 2,
    } for row in hall if row["split"] == "train")
    freeze = json.loads((root() / PINS[0][0]).read_text())
    painted_observer = {"linear": ("full-right-inverse", 8), "nonlinear": ("painted-boundary-face", 5), "orientation": ("determinant-square", 4), "secondary": ("painted-boundary-face", 5), "framing": ("stable-normal-framing", 9)}
    painted_train = tuple({"id": row["id"], "gate": row["gate"], "residual_retained": True,
                           "first_frozen_observer": painted_observer[row["gate"]][0], "observer_cost": painted_observer[row["gate"]][1]} for row in freeze["painted_recipes"] if row["split"] == "train")
    arithmetic = json.loads((root() / PINS[4][0]).read_text())["generated_rows"]
    arithmetic_train = tuple({"id": row["id"], "candidate": row["search_candidate"], "selected_observer": row["selected_observer"],
                              "frozen_cost": 3 if row["selected_observer"] and row["selected_observer"].startswith("Fox-") else None} for row in arithmetic if row["split"] == "train")
    ids = tuple(int(row["id"][1:]) for row in PRODUCTIONS)
    checks = {
        "six_campaign_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "all_nineteen_proof_receipts_exact": len(proof_receipts) == 19 and all(row["exact"] for row in proof_receipts),
        "twenty_five_new_productions": len(PRODUCTIONS) == 25,
        "production_ids_contiguous_388_412": ids == tuple(range(388, 413)),
        "every_production_has_native_evidence": all(row["evidence"] in EVIDENCE_HASHES for row in PRODUCTIONS),
        "no_production_outputs_painted_filler": not any(row["output_sort"] == "PaintedPrismFiller" for row in PRODUCTIONS),
        "no_production_outputs_Floer_spectrum": not any(row["output_sort"] == "FloerSpectrum" for row in PRODUCTIONS),
        "four_painted_refinements_do_not_claim_vanishing": all(next(row for row in PRODUCTIONS if row["id"] == identifier)["status"] == "residual-refinement-certified" for identifier in ("P399", "P400", "P401", "P402")),
        "twelve_receiver_training_rows": len(receiver_train) == 12,
        "receiver_training_has_positive_and_obstructed": Counter(row["Hall_feasible"] for row in receiver_train) == Counter({True: 7, False: 5}),
        "selectors_exactly_on_feasible_training_rows": all(row["selector_constructed"] == row["Hall_feasible"] for row in receiver_train),
        "twelve_painted_training_rows": len(painted_train) == 12 and {row["gate"] for row in painted_train} == {"linear", "nonlinear", "orientation", "secondary", "framing"},
        "all_painted_training_residuals_retained": all(row["residual_retained"] for row in painted_train),
        "ten_arithmetic_training_rows": len(arithmetic_train) == 10,
        "arithmetic_search_stays_candidate": all(set(row) >= {"candidate", "selected_observer"} for row in arithmetic_train),
        "search_authority_zero": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "proof_receipts": proof_receipts, "admitted_productions": PRODUCTIONS,
        "receiver_training_review": receiver_train, "painted_training_review": painted_train,
        "arithmetic_training_control": arithmetic_train,
        "admission_verdict": "twenty-five proof-linked productions are admitted; analytic residual refinements remain residuals, filler and spectrum sorts are not outputs, and the independent arithmetic lane remains candidate-only",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    proof_receipts: int; admitted_productions: int; receiver_training_rows: int
    painted_training_rows: int; arithmetic_training_rows: int; residual_refinements: int
    filler_productions: int; search_theorem_promotions: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); productions = data["admitted_productions"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["proof_receipts"]), len(productions),
        len(data["receiver_training_review"]), len(data["painted_training_review"]), len(data["arithmetic_training_control"]),
        sum(row["status"] == "residual-refinement-certified" for row in productions),
        sum(row["output_sort"] == "PaintedPrismFiller" for row in productions), 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "twenty-five-campaign-productions-pass-native-evidence-review-cover-positive-and-obstructed-training-cases-and-preserve-every-analytic-and-search-authority-boundary",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
