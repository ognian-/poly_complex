"""Work 1800: adversarial review of the polynomial/factorization/matroid gate."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from cotangent_ramification_common import root

IDENTIFIER = "Coh_poly/work1800-hyperfield-factorization-gate-review/v1"
ARCHIVE_PATH = "evidence/hyperfield-factorization-gate-review-v1.json"

EVIDENCE = (
    "evidence/sign-Krasner-hyperfield-ladder-v1.json",
    "evidence/tropical-hyperfield-Newton-v1.json",
    "evidence/sign-hyperpolynomial-associativity-v1.json",
    "evidence/hyperroot-lift-obstruction-v1.json",
    "evidence/sign-Descartes-multiplicity-v1.json",
    "evidence/signed-tropical-collision-shadow-v1.json",
    "evidence/Pluecker-hyperfield-ladder-v1.json",
    "evidence/triangle-Bergman-hyperfield-reconstruction-v1.json",
    "evidence/matroid-coefficient-shadow-separation-v1.json",
)

REQUIRED_CONTROLS = (
    "not an ordinary polynomial-ring coefficient substitution",
    "not a selected root lift or a factorization",
    "does not manufacture a real root or source factor",
    "needs a discriminant/order or deeper residue packet",
    "not a converse realizability theorem",
    "weak and strong matroids over general hyperfields/tracts remain distinct notions",
)


def load(path):
    raw = (root() / path).read_bytes()
    return json.loads(raw), hashlib.sha256(raw).hexdigest()


def build(write=False):
    rows = tuple((path, *load(path)) for path in EVIDENCE)
    corpus = "\n".join(json.dumps(data, sort_keys=True) for _, data, _ in rows)
    checks = {
        "nine_predecessor_certificates": len(rows) == 9,
        "every_certificate_closed": all(data["failures"] == 0 for _, data, _ in rows),
        "every_certificate_has_theorem": all(bool(data.get("theorem")) for _, data, _ in rows),
        "every_certificate_sealed": all(bool(data.get("archive_digest")) for _, data, _ in rows),
        "no_historical_replay_requested": all(data.get("historical_work_replays", 0) == 0 for _, data, _ in rows),
        "associativity_obstruction_retained": "not associative" in corpus,
        "root_lift_obstruction_retained": "converse fails" in corpus,
        "collision_separator_retained": "discriminant" in corpus,
        "Bergman_reconstruction_present": "three balanced rays" in corpus,
        "all_six_forbidden_promotions_blocked": all(control in corpus for control in REQUIRED_CONTROLS),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "the polynomial/factorization/matroid gate closes with forward coefficient transports and four strict non-reconstruction controls",
        "reviewed_artifacts": tuple({"path": path, "sha256": digest,
                                     "identifier": data["identifier"]}
                                    for path, data, digest in rows),
        "promoted_results": (
            "sign-to-Krasner is a strict coefficient information map",
            "Newton lower-hull ties are tropical root relations in the exact panels",
            "the U(2,4) Pluecker relation transports through exact, sign, Krasner, and tropical views",
            "the U(2,3) Bergman tripod is reconstructed from its tropical circuit relation",
        ),
        "retained_obstructions": (
            "naive hyperpolynomial convolution is nonassociative",
            "a quotient hyperroot need not lift to a root of the fixed source polynomial",
            "sign multiplicity need not realize a real root",
            "signed tropical first-order data need not classify collision type",
            "support and trivial valuation do not recover a labelled chirotope",
        ),
        "next_gate": "controlled collision geometry and higher-rank/non-source BGP transport",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
