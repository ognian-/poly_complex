#!/usr/bin/env python3
"""Work 2519: seal the fold metric residual theorem."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from relative_presentation_descent_common import emit

ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "evidence/Fold-quotient-metric-v1.json": "375d1e6c2b3fb5107e674cff98882d0937f98f6f8602f6325e3c87f343fa5441",
    "evidence/Fold-singular-residual-packet-v1.json": "2328cf4d73c838391691301d39e23ec42b5588c8d1627823ff7768c1d5b2bcc8",
    "evidence/Fold-metric-nonclassification-v1.json": "aa81631a89a7e3dd92a3b96d0b610ea47c92e271dcb461c200b23f4232bbdda9",
    "evidence/ETP-occurrence-metric-fold-v1.json": "47262d23dd0103a8ffbe4178dd4691f529f1cb07b5beae9ae10c9b3df6f0b20f",
    "evidence/EML-jet-transversality-v1.json": "cf655aef9c3195e8175408d100a9d5cc6a7d2bc7efca7fcd6850969271ee1850",
    "evidence/Fold-metric-cocycle-v1.json": "c8ca301f0b00a85fae7dcfcf4d7a5ddbdbcc3ed149c6fd375a7f6c3dd02fff5c",
}


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    parents = {path: json.loads((ROOT / path).read_text()) for path in PINS}
    quotient = parents["evidence/Fold-quotient-metric-v1.json"]
    packet = parents["evidence/Fold-singular-residual-packet-v1.json"]
    nonclass = parents["evidence/Fold-metric-nonclassification-v1.json"]
    etp = parents["evidence/ETP-occurrence-metric-fold-v1.json"]
    eml = parents["evidence/EML-jet-transversality-v1.json"]
    cocycle = parents["evidence/Fold-metric-cocycle-v1.json"]
    text = (ROOT / "fold-metric-residual-theorem.md").read_text()
    checks = {
        "six_receipts_content_pinned": all(sha(path) == digest for path, digest in PINS.items()),
        "six_receipts_pass": all(row["failures"] == 0 for row in parents.values()),
        "Q17_answer_guarded_yes": quotient["answer_Q17"].startswith("yes"),
        "four_fold_controls_quantified": len(packet["folds"]) == 4,
        "Q18_answer_marked_no": nonclass["answer_Q18"].startswith("negative"),
        "ETP_loss_is_variance": "within-fibre variance" in etp["theorem"],
        "ETP_fixture_energy_split": tuple(row["numerator"] // row["denominator"]
                                             for row in etp["fixture"]["energy_split"]) == (24, 16, 8),
        "Q19_answer_needs_transversality": "transversality" in eml["answer_Q19"],
        "EML_composite_rank_drop_exact": eml["rank_drop"]["composite_Jacobian"] == 0,
        "metric_cocycle_promoted": "R(B A" in cocycle["composition_law"],
        "theorem_retains_polar_sidecar": "polar" in text,
        "theorem_retains_Hessian_boundary": "Hessian" in text,
        "no_metric_claim_from_untyped_incidence": "does not create a metric" in text,
    }
    return emit(2519, "Fold-metric-residual-theorem", {
        "parents": tuple(PINS),
        "statement": {
            "coimage": "metric transport makes coimage-to-image an isometry",
            "fixed_frame": "nonzero singular values quantify length/volume anisotropy and zero values remain kernel data",
            "classification": "spectrum is unmarked; Gram is source-marked; polar partial isometry restores target orientation",
            "composition": "R(BA)=R(A)+A*R(B)A",
            "ETP": "inverse-multiplicity label metric makes occurrence folding a quotient isometry with variance residual",
            "EML": "first jets need image--kernel transversality in addition to value-domain guards",
        },
        "prospective_answers": {"Q17": "guarded theorem", "Q18": "marked counterexample plus unmarked theorem",
                                "Q19": "counterexample plus corrected theorem"},
        "promotion": "folds carry metric data functorially only after the metric, observer frame, and transversality sort are explicit",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
