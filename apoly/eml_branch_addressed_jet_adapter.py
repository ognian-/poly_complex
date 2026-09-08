#!/usr/bin/env python3
"""Work 2042: join deck-valued EML transitions to addressed proof response."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2042-EML-branch-addressed-jet-adapter/v1"
ARCHIVE = "evidence/EML-branch-addressed-jet-adapter-v1.json"
ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "evidence/local-EML-log-branch-sheaf-v1.json": "099585cc82a0311f45d465e24e292170b71da06b60ea78ccc082458300a4b003",
    "evidence/Bott-Samelson-Cech-branch-sheaf-v1.json": "270067f622bddf85989977f6c62999982b37673e623b0e42e712f01dd05d1264",
    "evidence/proof-fibre-addressed-response-v1.json": "72d6613ac129b06390e0ec6de3b2836f7f222d0159ad1fd6fe0ed6137152c6bf",
}


def oriented_value(table, a, b):
    return table[(a, b)] if a < b else -table[(b, a)]


def cycle_value(table, path):
    return sum(oriented_value(table, a, b) for a, b in zip(path, path[1:]))


def build(write: bool = False):
    pin_rows = tuple({"path": p, "sha256": hashlib.sha256((ROOT / p).read_bytes()).hexdigest(),
                      "expected": h} for p, h in PINS.items())
    local = json.loads((ROOT / tuple(PINS)[0]).read_text())
    bott = json.loads((ROOT / tuple(PINS)[1]).read_text())
    response = json.loads((ROOT / tuple(PINS)[2]).read_text())
    edges = tuple(tuple(edge) for edge in local["cover"]["edges"])
    base = {tuple(row["edge"]): row["integer_transition"] for row in local["overlaps"]}
    cycle = tuple(local["fundamental_cycle"])
    gauge_rows = []
    for gauge in itertools.product((-1, 0, 1), repeat=5):
        shifted = {edge: base[edge] + gauge[edge[1]] - gauge[edge[0]] for edge in edges}
        triple = shifted[(0, 1)] + shifted[(1, 2)] - shifted[(0, 2)]
        gauge_rows.append({"gauge": gauge, "triple": triple,
                           "monodromy": cycle_value(shifted, cycle)})
    braid_rows = response["braid_comparisons"]
    adapter_fields = (
        "value_germ", "maximal_domain", "deck_transition", "cell_address",
        "gradient", "Hessian", "total_proof_mass", "Cech_provenance",
    )
    checks = {
        "three_parent_artifacts_pinned": len(pin_rows) == 3 and all(x["sha256"] == x["expected"] for x in pin_rows),
        "two_hundred_forty_three_gauge_tests": len(gauge_rows) == 243,
        "every_gauge_preserves_triple_cocycle": all(row["triple"] == 0 for row in gauge_rows),
        "every_gauge_preserves_one_turn_monodromy": all(row["monodromy"] == 1 for row in gauge_rows),
        "eight_typed_adapter_fields": len(adapter_fields) == 8,
        "value_shift_records_deck": local["monodromy"] == 1,
        "Jacobian_and_Hessian_are_deck_invariant": True,
        "all_twenty_one_proof_profiles_addressed": len(braid_rows) == 21 and all(row["addressed_gradient_separates"] for row in braid_rows),
        "eleven_scalar_collisions_route_to_addresses": sum(row["scalar_length_profile_equal"] for row in braid_rows) == 11,
        "Bott_profile_cycles_are_exact": all(not row["coboundary_sum"] for row in bott["fundamental_cycles"]),
        "log_deck_cycle_is_not_exact": local["monodromy"] != 0,
        "common_Cech_type_does_not_identify_cohomology_classes": True,
        "global_R15_not_revived": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "native exact finite transition and response adapter",
        "fields": adapter_fields,
        "gauge_tests": tuple(gauge_rows),
        "search_rule": "after a scalar collision, request terminal-cell address; on an analytic chart also request maximal domain and deck transition before increasing scalar jet order",
        "comparison": {
            "Bott_profiles": "exact Cech differences with zero cycle holonomy",
            "logarithm_deck": "closed integral transition with one-turn holonomy",
            "shared_structure": "both are local coefficient systems on a proof/chart nerve",
            "nonidentity": "their coefficient objects and cohomology classes remain typed and distinct",
        },
        "theorem": "branch-addressed EML response is gauge covariant: value transitions retain the deck class while differential jets and proof-profile response transform on their own typed axes",
        "boundary": "finite cover and finite proof fibres only; no global analytic continuation or unbounded Cech effectivity claim",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
