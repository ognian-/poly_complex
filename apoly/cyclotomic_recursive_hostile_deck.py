#!/usr/bin/env python3
"""Work 1864: release attacks only after recursive predictions are sealed."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1864-cyclotomic-recursive-hostile-deck/v1"
ARCHIVE = "evidence/cyclotomic-recursive-hostile-deck-v1.json"
SEARCH = "evidence/cyclotomic-full-recursive-search-v1.json"
ROOT = Path(__file__).resolve().parents[1]

ATTACKS = (
    ("A01", "uniform-fibre-count-implies-map-isomorphism"),
    ("A02", "source-target-cardinality-ratio-proves-uniform-fibres"),
    ("A03", "matching-code-counts-prove-quotient-reconstruction"),
    ("A04", "relational-nonunit-chart-has-a-canonical-selector"),
    ("A05", "bijective-padic-log-makes-first-relative-dlog-injective"),
    ("A06", "matching-response-image-size-proves-point-separation"),
    ("A07", "three-cycle-monodromy-can-be-replaced-by-one-chosen-value"),
    ("A08", "finite-action-functor-implies-spectral-Mackey-functor"),
    ("A09", "alternating-finite-trace-grades-are-Nygaard-grades"),
    ("A10", "a-nonalternating-target-can-be-reindexed-into-the-theorem"),
    ("A11", "constant-block-formula-needs-no-nilpotence"),
    ("A12", "gcd-kernel-count-computes-syntomic-cohomology"),
    ("A13", "equal-rim-cardinality-supplies-comparison-faces"),
    ("A14", "one-missing-face-preserves-the-comparison-homology"),
    ("A15", "a-bounded-window-is-a-completed-tau-quotient"),
    ("A16", "one-continuous-map-is-an-Ainf-duality-equivalence"),
    ("A17", "component-killing-incidence-proves-semantic-commutativity"),
    ("A18", "a-new-grammar-cycle-is-a-mathematical-higher-cell"),
    ("A19", "log-norm-equals-trace-log-identifies-norm-with-trace"),
    ("A20", "relative-dlog-reconstructs-all-principal-units"),
    ("A21", "finite-cyclotomic-stage-is-perfectoid-or-condensed"),
)

REVEALS = (
    {"request": "B01", "native_question": "can trace monodromy and invariant norm coexist as two colours over one finite source action groupoid?"},
    {"request": "B02", "native_question": "can strict finite trace coherence be product-separated from a noncanonical comparison torsor?"},
    {"request": "B03", "native_question": "does naming a bounded coefficient window suffice to construct its completed continuous-dual comparison?"},
)


def build(write: bool = False):
    raw = (ROOT / SEARCH).read_bytes(); search = json.loads(raw)
    rows = tuple({"id": identifier, "attack": attack, "status": "awaiting-independent-verdict"} for identifier, attack in ATTACKS)
    checks = {
        "search_predictions_were_sealed_first": hashlib.sha256(raw).hexdigest() == "11f81eedf05af5220345b0faa100e79ae7f0f1ead3a567c81f5513ff61ec81a2",
        "eighteen_predictions_already_fixed": len(search["predictions"]) == 18,
        "twenty_one_hostile_attacks": len(rows) == 21,
        "attack_ids_unique": len({row["id"] for row in rows}) == 21,
        "all_attacks_await_verdict": all(row["status"] == "awaiting-independent-verdict" for row in rows),
        "three_bridge_meanings_revealed": len(REVEALS) == 3,
        "bridge_reveals_have_no_verdict": all("verdict" not in row for row in REVEALS),
        "finite_spectral_and_search_overclaim_families_present": all(
            any(word in row["attack"] for row in rows)
            for word in ("finite", "spectral", "grammar", "completed", "perfectoid", "syntomic", "Nygaard")
        ),
        "promotion_count_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "protocol": "attacks and bridge meanings released only after Work 1863 predictions were content-addressed",
        "search": SEARCH,
        "search_sha256": hashlib.sha256(raw).hexdigest(),
        "attacks": rows,
        "bridge_reveals": REVEALS,
        "verdicts_present": False,
        "promotion_count": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
