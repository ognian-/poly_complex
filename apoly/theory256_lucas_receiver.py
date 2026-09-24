#!/usr/bin/env python3
"""Scoped Theory192 -> Theory193 Lucas packet and hostile receiver checks."""

from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path

from theory192_lucas_nplus1 import make_packet
from theory193_recursive_lucas import arithmetic_checks, recursive_verify


ROOT = Path(__file__).resolve().parents[1]


def compute() -> dict:
    source = json.loads((ROOT / "theory192-lucas-n-plus-one-certificates.json").read_text())
    rows = {row["N"]: row for row in source["odd_prime_clients"]}
    assert 3 in rows and 5 in rows
    packets = {3: rows[3], 5: rows[5]}

    positive = recursive_verify(5, packets)
    reproduced = make_packet(5) == rows[5]
    incomplete = deepcopy(packets)
    incomplete[5]["factorization_N_plus_1"] = [row for row in packets[5]["factorization_N_plus_1"] if row["prime"] != 3]
    factor_product_guard = not arithmetic_checks(incomplete[5])["product"]
    incomplete_rejected = not recursive_verify(5, incomplete)
    child_rejected = not recursive_verify(5, {5: packets[5]})

    assert positive and reproduced and factor_product_guard
    assert incomplete_rejected and child_rejected
    return {
        "schema": "Theory256-Lucas-bounded-receiver-v1",
        "N": 5,
        "source_packet_reproduced": reproduced,
        "receiver_accepted_complete_packet": positive,
        "missing_factor_breaks_product": factor_product_guard,
        "receiver_rejected_missing_factor": incomplete_rejected,
        "receiver_rejected_missing_child": child_rejected,
        "automatic_promotions": 0,
    }


def main() -> None:
    print(json.dumps(compute(), sort_keys=True))


if __name__ == "__main__":
    main()
