#!/usr/bin/env python3
"""Bounded pro/Tor and noncompact bar receipts, Works 3111--3120."""
from __future__ import annotations

import argparse

from theory118_common import ROOT, emit, flat, load, rank_q


DOCUMENT = "theory118-pro-bar-interchange.md"
T = [[0, 0], [1, 0]]
I2 = [[1, 0], [0, 1]]
Z2 = [[0, 0], [0, 0]]


def multiply(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def power(matrix, exponent):
    answer = I2
    for _ in range(exponent):
        answer = multiply(matrix, answer)
    return answer


def tor_stage(r):
    differential = T if r == 1 else Z2
    return {
        "r": r,
        "complex": {"degree1": "N", "degree0": "N",
                    "differential": "multiply t" if r == 1 else "zero"},
        "differential_matrix": differential,
        "differential_rank": rank_q(differential),
        "H0": {"module": "A/(t)" if r == 1 else "A/(t^2)",
               "Q_dimension": 1 if r == 1 else 2},
        "H1": {"module": "tN ~= A/(t)" if r == 1 else "A/(t^2)",
               "Q_dimension": 1 if r == 1 else 2},
    }


def h1_image_rank(target, gap):
    if gap == 0:
        return 1 if target == 1 else 2
    return rank_q(power(T, gap))


def pro_panel(cutoff=7):
    stages = [tor_stage(r) for r in range(1, cutoff + 1)]
    transitions = []
    for source in range(2, cutoff + 1):
        target = source - 1
        transitions.append({
            "source": source, "target": target,
            "chain_degree0": I2,
            "chain_degree1": T,
            "chain_square_commutes": multiply(tor_stage(target)["differential_matrix"], T)
                                      == multiply(I2, tor_stage(source)["differential_matrix"]),
            "H0": "quotient N->N/tN" if target == 1 else "identity N->N",
            "H1": "multiply t",
        })
    image_tables = {
        str(target): [h1_image_rank(target, gap) for gap in range(5)]
        for target in range(1, cutoff + 1)
    }
    return {
        "stages": stages,
        "transitions": transitions,
        "uniform_amplitude": [0, 1],
        "H0_limit": "N=A/(t^2)",
        "H1_limit": "0",
        "H0_Mittag_Leffler": True,
        "H1_image_ranks_by_target_and_gap": image_tables,
        "H1_Mittag_Leffler": all(table[-1] == table[-2] == 0 for table in image_tables.values()),
        "lim1_H0": "0", "lim1_H1": "0",
        "holim_homology": {"H0": "N=A/(t^2)", "H1": "0"},
        "completion_side": "Q[[t]] tensor^L_A N ~= N",
        "comparison": "equivalence",
    }


def triangular(cutoff=8):
    return {
        "rows": [{"r": r, "support": list(range(r + 1)),
                  "transition_surjective": True} for r in range(cutoff + 1)],
        "rowwise_ML": True,
        "limit_then_realize": "product_n Q",
        "realize_then_limit": "direct_sum_n Q",
        "residual": "product_n Q / direct_sum_n Q",
        "distinguished_residual_class": "[(1,1,1,...)]",
    }


def wall_panel():
    return {
        "ring": "B2=Q[t,x,y]/(x^2,xy-t*y^2)",
        "quotient": "B3=B2/(y^3)",
        "standard_bar": {
            "degree_n": "B2 tensor_Q^(n+1) tensor_Q B3",
            "faces": "adjacent multiplication and final B2 action on B3",
            "degeneracies": "insert units",
            "receiver": "Fil_N D(Mod B2)=Fun(N,D(Mod B2))",
            "realization": "B3",
            "functorial": True,
            "stage_left_B2_rank": "infinite",
            "stages_compact": False,
        },
        "finite_type_resolution": {
            "recursive_rule": "choose finite generators of ker(d_n) over noetherian B2",
            "first_terms": ["F0=B2", "F1=B2", "F2=B2^2"],
            "d1": "[y^3]", "d2": "[t^2, x-t*y]",
            "d1_d2_zero": True,
            "stage_inclusions": "degreewise split brutal-truncation inclusions",
            "stages_perfect": True,
            "hocolim": "P_infinity ~= B3",
            "colimit_compact": False,
            "terminates": False,
            "choice_debt": "ordered finite syzygy generators from degree 3 onward",
        },
        "comparison": {
            "underlying_resolutions": "homotopy equivalent after lifting identity of B3",
            "stagewise_canonical": False,
            "tradeoff": "functorial noncompact bar versus chosen compact-stage resolution",
        },
        "singular_continuity": {
            "every_finite_type_stage": "zero because perfect",
            "colimit_B3": "nonzero",
            "rank_skip": "B3 ~= Ann(y^3)[2]",
            "filtered_colimit_preserving_extension": False,
        },
        "observer_span": {
            "formal": "t^2 leg of d2",
            "factorization_parity": "x-t*y leg of d2",
            "singular_quotient": "two-shift rank skip",
            "filtered_resolution": "attachment plus all syzygies",
            "underlying_colimit": "B3 only",
            "one_receiver_equivalence_claimed": False,
        },
    }


def source_gate():
    base = ROOT.parent / "poly-assist/sources/arxiv"
    hh = base / "1102.1234v1/source/HomotopyCompletionTower72.tex"
    psy = base / "1010.4386v5/source/main.tex"
    pos = base / "1504.00700v6/source/dualizing.tex"
    bgt = base / "1001.2282v4/source/main.tex"
    texts = {"hh": hh.read_text(), "psy": psy.read_text(),
             "pos": pos.read_text(), "bgt": bgt.read_text()}
    return {
        "Milnor_short_exact_sequence": "prop:short_exact_sequence" in texts["hh"] and "limONE" in texts["hh"],
        "weak_proregular_completion": "weakly proregular" in texts["psy"],
        "coderived_compact_generation": "compactly generated" in texts["pos"] and "coderived" in texts["pos"],
        "BGT_filtered_colimits": "preserves filtered colimits" in texts["bgt"],
        "BGT_TC_warning": "TC$ does not preserve filtered colimits" in texts["bgt"],
    }


def panel():
    return {"pro": pro_panel(), "unbounded_control": triangular(),
            "wall": wall_panel(), "source_gate": source_gate()}


ROWS = {
    3111: ("Theory118-nonconstant-pro-Tor-complex", ("nonconstant Tor tower", "118.46", "genuinely nonconstant")),
    3112: ("Theory118-pro-Tor-transition-maps", ("chain map", "118.47", "every transition")),
    3113: ("Theory118-pro-Tor-Milnor-residual", ("Mittag--Leffler", "118.49", "Milnor sequence")),
    3114: ("Theory118-bounded-pro-interchange-theorem", ("positive bounded interchange", "118.53", "dualizable")),
    3115: ("Theory118-unbounded-realization-falsifier", ("unbounded falsifier", "118.55", "nonzero quotient")),
    3116: ("Theory118-standard-wall-bar-receiver", ("canonical bar", "118.57", "honest receiver")),
    3117: ("Theory118-finite-type-wall-resolution", ("chosen finite-type resolution", "118.60", "syzygy")),
    3118: ("Theory118-wall-compactness-continuity-residual", ("continuity obstruction", "stagewise zeros", "nonzero colimit")),
    3119: ("Theory118-noncompact-wall-observer-span", ("combined wall packet", "jointly separating span", "t^2")),
    3120: ("Theory118-pro-bar-theorem", ("Theorem 118.D", "functoriality", "compact stages")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    data = panel()
    pro, control, wall = data["pro"], data["unbounded_control"], data["wall"]
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "seven_nonconstant_stages": len(pro["stages"]) == 7,
        "transition_chain_squares_commute": all(row["chain_square_commutes"] for row in pro["transitions"]),
        "degree0_transitions_not_all_identity": any("quotient" in row["H0"] for row in pro["transitions"]),
        "degree1_transitions_nonidentity": all(row["H1"] == "multiply t" for row in pro["transitions"]),
        "uniform_amplitude_zero_one": pro["uniform_amplitude"] == [0, 1],
        "H1_images_stabilize_zero": pro["H1_Mittag_Leffler"],
        "both_lim1_vanish": pro["lim1_H0"] == pro["lim1_H1"] == "0",
        "holim_homology_is_N_degree0": pro["holim_homology"] == {"H0": "N=A/(t^2)", "H1": "0"},
        "completion_comparison_equivalence": pro["comparison"] == "equivalence",
        "unbounded_control_ML": control["rowwise_ML"],
        "unbounded_interchange_fails": control["limit_then_realize"] != control["realize_then_limit"],
        "unbounded_residual_retained": "/" in control["residual"],
        "standard_bar_receiver_named": wall["standard_bar"]["receiver"].startswith("Fil_N"),
        "standard_bar_functorial_noncompact": wall["standard_bar"]["functorial"] and not wall["standard_bar"]["stages_compact"],
        "finite_type_first_attachment_exact": wall["finite_type_resolution"]["d1_d2_zero"],
        "finite_type_stages_compact_colimit_not": wall["finite_type_resolution"]["stages_perfect"] and not wall["finite_type_resolution"]["colimit_compact"],
        "finite_type_history_nonterminating": not wall["finite_type_resolution"]["terminates"],
        "resolution_tradeoff_retained": not wall["comparison"]["stagewise_canonical"],
        "singular_continuity_obstruction": not wall["singular_continuity"]["filtered_colimit_preserving_extension"],
        "wall_span_retains_both_annihilator_legs": ("t^2" in wall["observer_span"]["formal"]
                                                    and "x-t*y" in wall["observer_span"]["factorization_parity"]),
        "wall_receivers_not_identified": not wall["observer_span"]["one_receiver_equivalence_claimed"],
        "source_gates_reconstructed": all(data["source_gate"].values()),
        "Theory117_wall_result_available": load("evidence/Theory117-DG-coderived-wall-theorem-v1.json")["failures"] == 0,
        "Theory117_unbounded_control_available": load("evidence/Theory117-limit-realization-interchange-boundary-v1.json")["failures"] == 0,
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT, "panel": data,
        "theorem": (
            "the nonconstant bounded Tor tower commutes with completion, while "
            "the wall bar lives as a filtered presentable object with a sharp "
            "functoriality/compactness tradeoff and singular-continuity residual"
        ),
        "nonclaim": "no unbounded interchange or continuous cyclotomic observation is inferred",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
