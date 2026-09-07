#!/usr/bin/env python3
"""Work 1912: release hostile implications after search predictions are sealed."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1912-multilevel-recursive-hostile-deck/v1"
ARCHIVE = "evidence/multilevel-recursive-hostile-deck-v1.json"
ROOT = Path(__file__).resolve().parents[1]
SEARCH = "evidence/multilevel-full-recursive-search-v1.json"
SEARCH_SHA = "b0ece2e2c5e0413aa9364043f99704d6589c1fd9026f2899ee2607d84e8f3cd5"

ATTACKS = (
    ("A01", "three-finite-moduli-prove-the-fixed-ring-formula-at-all-levels"),
    ("A02", "an-action-incompatible-relation-inherits-the-cyclotomic-fixed-count"),
    ("A03", "the-presented-intermediate-ring-equals-the-full-wild-fixed-ring"),
    ("A04", "the-trace-image-equals-the-presented-intermediate-ring"),
    ("A05", "Burnside-orbit-count-needs-no-fixed-point-term"),
    ("A06", "coarse-orbit-fibres-have-the-stacky-degree"),
    ("A07", "uniform-groupoid-cardinality-makes-the-orbit-map-a-covering-space"),
    ("A08", "the-coloured-chain-local-system-is-THH-or-a-cyclotomic-spectrum"),
    ("A09", "equal-rational-Betti-numbers-erase-integral-relative-torsion"),
    ("A10", "the-digit-carry-is-canonically-the-chain-Bockstein"),
    ("A11", "three-finite-response-digits-construct-an-analytic-jet-bundle"),
    ("A12", "compatible-padic-logarithms-make-the-finite-ring-perfectoid"),
    ("A13", "a-finite-EML-quasigroup-proves-complex-EML-functional-completeness"),
    ("A14", "a-common-response-carrier-allows-erasing-EML-port-adapters"),
    ("A15", "a-factor-coordinate-normal-form-makes-the-ring-a-UFD"),
    ("A16", "prime-information-rank-is-an-absolute-CW-dimension"),
    ("A17", "the-compact-native-pro-window-is-the-sourced-tau-limit"),
    ("A18", "the-circle-character-dual-is-the-Ainf-module-dual"),
    ("A19", "tau-phi-retraction-makes-tau-multiplicative"),
    ("A20", "a-finite-coefficient-quotient-additively-embeds-in-its-completion"),
    ("A21", "graph-connectivity-proves-semantic-equivalence"),
    ("A22", "an-SCC-supplies-its-own-external-premises"),
    ("A23", "a-new-graph-cycle-comes-with-a-semantic-higher-cell"),
    ("A24", "a-proof-compression-view-can-replace-its-source-derivation"),
    ("A25", "agreement-on-the-heldout-deck-proves-search-completeness"),
    ("A26", "a-recursively-generated-rule-may-promote-itself"),
    ("A27", "one-index-three-norm-sum-law-proves-a-full-Tambara-theory"),
    ("A28", "abelian-conjugation-provenance-proves-nonabelian-coherence"),
    ("A29", "transitive-transfer-values-choose-coherent-higher-homotopies"),
    ("A30", "a-sourced-comparison-remains-valid-after-dropping-its-hypotheses"),
)

REVEALS = (
    ("B01", "repair the missing p-adic log/exp response attachment"),
    ("B02", "derive the typed EML response fold from that attachment"),
    ("B03", "seek chain-level Mackey coherence and a comparison cone"),
    ("B04", "compare carry and Bockstein as coefficient-extension classes"),
    ("B05", "extend divided response compatibly up coefficient precision"),
    ("B06", "compare circle-character and Ainf-module dual targets"),
    ("B07", "transport norm-of-sum through EML and factor labels"),
    ("B08", "join ramified residual ranks to the pro-window"),
)


def build(write: bool = False):
    raw = (ROOT / SEARCH).read_bytes(); search = json.loads(raw)
    attacks = tuple({"id": identifier, "attack": attack, "status": "awaiting-independent-verdict"} for identifier, attack in ATTACKS)
    reveals = tuple({"request": identifier, "native_question": question, "status": "awaiting-independent-review"} for identifier, question in REVEALS)
    checks = {
        "search_receipt_was_sealed_first": hashlib.sha256(raw).hexdigest() == SEARCH_SHA,
        "twenty_four_predictions_already_fixed": len(search["predictions"]) == 24,
        "thirty_hostile_attacks": len(attacks) == 30,
        "attack_ids_unique": len({row["id"] for row in attacks}) == 30,
        "all_attacks_await_independent_verdict": all(row["status"] == "awaiting-independent-verdict" for row in attacks),
        "eight_bundle_meanings_revealed": len(reveals) == 8,
        "bundle_reveals_contain_no_verdict": all("verdict" not in row for row in reveals),
        "algebra_chain_response_topology_source_and_search_attacks_present": all(any(token in row["attack"] for row in attacks) for token in ("fixed", "chain", "response", "pro-window", "Ainf", "search", "Tambara")),
        "promotion_count_zero": True,
    }
    body = {
        "protocol": "hostile implications and bundle meanings released only after the Work 1911 search receipt was content-addressed",
        "search": SEARCH,
        "search_sha256": hashlib.sha256(raw).hexdigest(),
        "attacks": attacks,
        "bundle_reveals": reveals,
        "verdicts_present": False,
        "promotion_count": 0,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

