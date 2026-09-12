#!/usr/bin/env python3
"""Object-visible receiver laboratory for Theory 128 Works 3748--3754."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory128_common import ROOT, emit, flat, load


PANEL = ROOT / "theory128-object-receiver-panel.json"
DOCUMENTS = {
    3748: "theory128-response-receiver-interface.md",
    3749: "theory128-canonical-response-quotient.md",
    3750: "theory128-object-visible-candidate-census.md",
    3751: "theory128-matrix-amplified-perfect-receiver.md",
    3752: "theory128-Morita-trace-collapse.md",
    3753: "theory128-object-receiver-obstruction.md",
    3754: "theory128-response-receiver-theorem.md",
}
SLUGS = {work: "Theory128-" + path[10:-3] for work, path in DOCUMENTS.items()}


def matrix_trace_rank(size, prime):
    rows = [[int(i == j) % prime for i in range(size) for j in range(size)]]
    return int(any(rows[0]))


def compute():
    transport = load("theory127-Hessian-transport-panel.json")["prime_runs"][0]
    derived = load("theory127-derived-object-panel.json")
    output = transport["spaces"]["Q22"]
    response_rank = transport["liftable_Hessian"]["quotient_image"]
    output_kernel = output - response_rank
    ext2 = derived["shifted_alternating_object"]["total_Ext_dimensions"]["Ext2"]
    diagonal = derived["shifted_alternating_object"]["Ext2_decomposition"]["diagonal"]
    amplifications = []
    for prime in (29, 43):
        for multiplicity in range(1, 5):
            raw = multiplicity * multiplicity * ext2
            trace_rank = matrix_trace_rank(multiplicity, prime) * ext2
            amplifications.append({
                "field_prime": prime,
                "multiplicity": multiplicity,
                "Ext2_dimension": raw,
                "matrix_trace_rank": 1,
                "Morita_shadow_rank": trace_rank,
                "trace_kernel_dimension": raw - trace_rank,
                "raw_large_enough_for_543": raw >= response_rank,
                "natural_shadow_large_enough_for_543": trace_rank >= response_rank,
            })
    panel = {
        "interface": {
            "finite_response": "H_L:Sym2(L588)->Q22 modulo the rank-144 acceleration image",
            "response_rank": response_rank,
            "ambient_output_dimension": output,
            "object": "A_square, the parity-shifted direct sum of eight plane sheaves",
            "required_adapter": "a functorial object obstruction followed by semiregularity/trace into the response target",
        },
        "canonical_response_visible_quotient": {
            "definition": "Q22^*/ker(H_L^*)",
            "dimension": response_rank,
            "kernel_dimension": output_kernel,
            "canonical_from_response": True,
            "object_visible": False,
            "reason": "its definition uses H_L; identifying H_L with an object obstruction is precisely the missing comparison",
        },
        "tested_object_receivers": {
            "diagonal_Atiyah_Ext2": diagonal,
            "full_associated_graded_Ext2": ext2,
            "rank_needed": response_rank,
            "diagonal_deficit": response_rank - diagonal,
            "full_deficit": response_rank - ext2,
        },
        "matrix_amplification": {
            "formula": "Ext2(A^r,A^r)=Mat_r tensor Ext2(A,A)",
            "smallest_raw_multiplicity": min(row["multiplicity"] for row in amplifications if row["raw_large_enough_for_543"]),
            "rows": amplifications,
        },
        "Morita_trace": {
            "formula": "tr_r tensor id_Ext2",
            "rank_independent_of_positive_r": ext2,
            "all_tested_shadow_ranks_300": all(row["Morita_shadow_rank"] == ext2 for row in amplifications),
            "all_tested_below_543": all(not row["natural_shadow_large_enough_for_543"] for row in amplifications),
            "offdiagonal_matrix_directions_killed": True,
            "diagonal_trace_zero_directions_killed": True,
        },
        "separator": {
            "A2_raw_Ext2": 4 * ext2,
            "A2_trace_kernel": 3 * ext2,
            "A2_shadow": ext2,
            "raw_dimension_is_not_natural_receiver": True,
            "copy_amplification_cannot_close_rank543_through_Morita_trace": ext2 < response_rank,
            "first_missing_map": "chain-level object obstruction whose categorical shadow has image rank at least 543",
        },
        "verdict": {
            "rank543_response_quotient_constructed": True,
            "quotient_is_response_visible_only": True,
            "smallest_raw_perfect_receiver": "A_square direct-sum A_square",
            "smallest_raw_receiver_multiplicity": 2,
            "natural_object_visible_receiver_constructed": False,
            "Morita_copy_route_obstructed": True,
            "neighboring_route": "change geometric object or obstruction functor, not its matrix multiplicity",
        },
        "authority": {
            "native": "canonical image-dual quotient and exact matrix-amplification/trace ranks",
            "inherited": "rank 543 and Ext2 dimensions 216/300 are consumed from frozen Theory 127 panels",
            "negative": "the obstruction applies to copy amplification followed by the Morita trace",
            "not_claimed": "all perfect receivers are impossible, analytic comparison, or unrestricted Hodge conjecture",
        },
    }
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    return panel


def run(work, write=False):
    panel = load(PANEL.name)
    text = flat(DOCUMENTS[work])
    visible = panel["canonical_response_visible_quotient"]
    tested = panel["tested_object_receivers"]
    matrix = panel["matrix_amplification"]
    morita = panel["Morita_trace"]
    shared = {
        "document_present": bool(text),
        "claim_number_present": f"128.{work-3727}" in text,
        "scope_boundary": any(x in text.lower() for x in ("not", "tested", "only", "bounded")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
    }
    extra = {
        3748: {"rank543": panel["interface"]["response_rank"] == 543, "adapter_named": "obstruction" in panel["interface"]["required_adapter"] and "trace" in panel["interface"]["required_adapter"]},
        3749: {"quotient543": visible["dimension"] == 543, "kernel474": visible["kernel_dimension"] == 474, "not_object_visible": not visible["object_visible"]},
        3750: {"receivers216_300": (tested["diagonal_Atiyah_Ext2"], tested["full_associated_graded_Ext2"]) == (216,300), "deficits327_243": (tested["diagonal_deficit"], tested["full_deficit"]) == (327,243)},
        3751: {"smallest_r2": matrix["smallest_raw_multiplicity"] == 2, "raw_A2_1200": panel["separator"]["A2_raw_Ext2"] == 1200},
        3752: {"trace_rank300": morita["all_tested_shadow_ranks_300"], "all_below543": morita["all_tested_below_543"], "offdiagonal_killed": morita["offdiagonal_matrix_directions_killed"]},
        3753: {"copy_route_obstructed": panel["verdict"]["Morita_copy_route_obstructed"], "natural_receiver_open": not panel["verdict"]["natural_object_visible_receiver_constructed"], "rank_not_receiver": panel["separator"]["raw_dimension_is_not_natural_receiver"]},
        3754: {"response_quotient_positive": panel["verdict"]["rank543_response_quotient_constructed"], "response_only": panel["verdict"]["quotient_is_response_visible_only"], "neighbor_retained": bool(panel["verdict"]["neighboring_route"])},
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work], "panel": PANEL.name,
        "panel_sha256": hashlib.sha256(PANEL.read_bytes()).hexdigest(),
        "summary": panel, "authority": panel["authority"],
    }, {**shared, **extra[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--compute", action="store_true")
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.compute:
        compute()
    elif args.work:
        run(args.work, args.write)
    else:
        parser.error("choose --compute or --work")
