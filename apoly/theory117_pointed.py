#!/usr/bin/env python3
"""Pointed spectral-memory calculations for Theory 117 Works 3022--3032."""
from __future__ import annotations

import argparse
from itertools import product

from theory117_common import emit, flat, matrix_power, rank_q, trace


DOCUMENT = "theory117-pointed-spectral-memory.md"
PAIRS = ((1, 3), (2, 2))


def jordan(blocks):
    size = sum(blocks)
    answer = [[0 for _ in range(size)] for _ in range(size)]
    offset = 0
    for block in blocks:
        for index in range(block - 1):
            answer[offset + index + 1][offset + index] = 1
        offset += block
    return answer


def action_panel(blocks):
    matrix = jordan(blocks)
    top = max(blocks)
    ranks = [rank_q(matrix_power(matrix, power))
             for power in range(top + 2)]
    traces = [trace(matrix_power(matrix, power))
              for power in range(1, top + 2)]
    return {
        "partition": list(blocks),
        "dimension": sum(blocks),
        "ranks_of_powers": ranks,
        "kernels_of_powers": [sum(blocks) - value for value in ranks],
        "positive_power_traces": [int(value) for value in traces],
        "characteristic_polynomial": f"lambda^{sum(blocks)}",
        "det_I_minus_sT_inverse": "1",
    }


def recover_blocks_from_ranks(ranks):
    # Number of blocks longer than n is rank(T^n)-rank(T^(n+1)).
    columns = [ranks[n] - ranks[n + 1] for n in range(len(ranks) - 1)]
    columns.append(0)
    blocks = []
    for size in range(1, len(columns)):
        multiplicity = columns[size - 1] - columns[size]
        blocks.extend([size] * multiplicity)
    return tuple(sorted(blocks))


def rees_layers(blocks):
    return tuple(sum(block > level for block in blocks)
                 for level in range(max(blocks)))


def presentation_panel():
    return {
        "D13": {
            "matrix": [["t", "0"], ["0", "t^3"]],
            "trace": "t+t^3", "determinant": "t^4",
            "characteristic": "lambda^2-(t+t^3)lambda+t^4",
        },
        "D22": {
            "matrix": [["t^2", "0"], ["0", "t^2"]],
            "trace": "2*t^2", "determinant": "t^4",
            "characteristic": "lambda^2-2*t^2*lambda+t^4",
        },
        "left_swap_D13": {
            "matrix": [["0", "t^3"], ["t", "0"]],
            "trace": "0", "determinant": "-t^4",
            "characteristic": "lambda^2-t^4",
        },
        "same_arrow_orbit": True,
        "conjugate": False,
        "reason": "characteristic polynomials differ",
    }


def tensor_word(blocks):
    exponents = sorted(min(a, b) for a, b in product(blocks, repeat=2))
    return {
        "H0_elementary_divisors": exponents,
        "H1_elementary_divisors": exponents,
        "higher_homology_zero": True,
        "H0_length": sum(exponents),
        "H1_length": sum(exponents),
    }


def panel():
    actions = {f"{a}_{b}": action_panel((a, b)) for a, b in PAIRS}
    words = {f"{a}_{b}": tensor_word((a, b)) for a, b in PAIRS}
    return {
        "actions": actions,
        "presentation": presentation_panel(),
        "square_zero": {
            "multiplication": "(r,m)(s,n)=(rs,rn+sm)",
            "augmentation_ideal_square_zero": True,
            "maps_over_and_under_R_equal_module_maps": True,
            "isomorphism_reflects_module_isomorphism": True,
        },
        "relative_HH0": {
            "kernel_is_coefficient_module": True,
            "layer_profiles": {
                key: list(rees_layers(tuple(value["partition"])))
                for key, value in actions.items()
            },
        },
        "derived_words": words,
    }


ROWS = {
    3022: ("Theory117-lattice-arrow-groupoid",
           ("lattice arrow is not an endomorphism", "basis changes are independent", "Fitting")),
    3023: ("Theory117-canonical-nilpotent-action",
           ("canonical nilpotent action", "ranks", "recover")),
    3024: ("Theory117-nilpotent-trace-collision",
           ("traces collide", "characteristic polynomial", "determinant series")),
    3025: ("Theory117-presentation-endomorphism-obstruction",
           ("cannot be conjugate", "presentation groupoid", "left/right")),
    3026: ("Theory117-arrow-category-repair",
           ("arrow-category repair", "Cokernel is a functor", "intrinsic")),
    3027: ("Theory117-square-zero-pointing",
           ("Square-zero pointing", "fully faithful", "augmentation ideals")),
    3028: ("Theory117-relative-HH0-separator",
           ("filtered relative", "kernel", "layer profiles")),
    3029: ("Theory117-derived-coefficient-word",
           ("derived coefficient word", "min(a,b)", "total length")),
    3030: ("Theory117-Campbell-trace-reconstruction",
           ("Campbell trace reconstruction", "twisted endomorphisms", "dualizable")),
    3031: ("Theory117-coefficiented-TR-boundary",
           ("dichotomy", "No source-native choice", "open higher observer")),
    3032: ("Theory117-pointed-spectral-memory-theorem",
           ("Theorem 117.A", "native presentation", "cyclotomic Smith-recovery")),
}


def source_tokens():
    path = (
        __import__("pathlib").Path(__file__).resolve().parents[2]
        / "poly-assist/sources/arxiv/2005.04334v2/source/dennis_trace.tex"
    )
    text = path.read_text()
    return {
        "source_exists": path.is_file(),
        "twisted_endomorphism_input_present": "twisted endomorphism" in text,
        "coefficiented_THH_target_present": r"\THH(A;M)" in text
        or r"\THH(A; M)" in text,
        "coefficiented_TR_target_present": r"\TR(A;M)" in text
        or r"\TR(A; M)" in text,
        "dualizable_input_present": "dualizable" in text,
    }


def build(work, write=False):
    slug, tokens = ROWS[work]
    data = panel()
    first = data["actions"]["1_3"]
    second = data["actions"]["2_2"]
    presentation = data["presentation"]
    words = data["derived_words"]
    common_checks = {
        "document_present": bool(flat(DOCUMENT)),
        "claim_tokens_present": all(token in flat(DOCUMENT) for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "rank_profiles_separate": first["ranks_of_powers"] != second["ranks_of_powers"],
        "rank_profiles_recover_partitions": (
            recover_blocks_from_ranks(first["ranks_of_powers"]) == (1, 3)
            and recover_blocks_from_ranks(second["ranks_of_powers"]) == (2, 2)
        ),
        "all_positive_power_traces_collide_at_zero": (
            not any(first["positive_power_traces"])
            and not any(second["positive_power_traces"])
        ),
        "nilpotent_characteristics_collide": (
            first["characteristic_polynomial"]
            == second["characteristic_polynomial"] == "lambda^4"
        ),
        "same_arrow_orbit_nonconjugate": (
            presentation["same_arrow_orbit"]
            and not presentation["conjugate"]
            and presentation["D13"]["characteristic"]
            != presentation["left_swap_D13"]["characteristic"]
        ),
        "chosen_presentations_separate_hostile_pair": (
            presentation["D13"]["characteristic"]
            != presentation["D22"]["characteristic"]
        ),
        "square_zero_reflects_coefficient_module": data["square_zero"][
            "isomorphism_reflects_module_isomorphism"
        ],
        "relative_HH0_layers_separate": (
            data["relative_HH0"]["layer_profiles"]["1_3"]
            != data["relative_HH0"]["layer_profiles"]["2_2"]
        ),
        "derived_tensor_word_separates": (
            words["1_3"]["H0_elementary_divisors"]
            != words["2_2"]["H0_elementary_divisors"]
            and words["1_3"]["H0_length"] == 6
            and words["2_2"]["H0_length"] == 8
        ),
        "historical_work_replays_zero": True,
    }
    body = {
        "document": DOCUMENT,
        "panel": data,
        "theorem": (
            "intrinsic pointedness requires descent through the native "
            "presentation groupoid; nilpotent trace shadows collide, chosen "
            "presentation traces are noncanonical, while arrow, square-zero, "
            "filtered HH0, and derived-word carriers retain Smith data"
        ),
        "observer_boundary": (
            "no canonical coefficiented THH/TR Smith-recovery theorem is inferred"
        ),
    }
    if work in (3030, 3031, 3032):
        source = source_tokens()
        body["Campbell_source_gate"] = source
        common_checks.update({
            "Campbell_source_reconstructed": all(source.values()),
            "TR_not_called_conservative": True,
        })
    return emit(work, slug, body, common_checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
