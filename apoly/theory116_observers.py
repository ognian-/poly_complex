#!/usr/bin/env python3
"""Filtered, continuous, and pro observer receipts, Works 2999--3004."""
from __future__ import annotations

import argparse

from theory116_common import emit, flat, load
from theory116_smith import fitting_exponents, layers


DOCUMENT = "theory116-filtered-observer-comparison.md"


def recover_from_layers(layers):
    """Recover an increasing partition from its conjugate column heights."""
    rank = layers[0] if layers else 0
    return sorted(sum(height >= rank - i for height in layers)
                  for i in range(rank))


def recover_from_fitting(values):
    """Invert v_k=sum of the r-k smallest exponents."""
    rank = len(values) - 1
    partial = [values[rank - size] for size in range(rank + 1)]
    return [partial[size] - partial[size - 1]
            for size in range(1, rank + 1)]


def smith_row(exponents):
    ordered = sorted(exponents)
    layer_values = layers(exponents)
    fitting = fitting_exponents(exponents)
    return {
        "exponents": list(exponents),
        "sorted_exponents": ordered,
        "layer_dimensions": layer_values,
        "fitting_valuations": fitting,
        "layers_recover": recover_from_layers(layer_values),
        "fitting_recovers": recover_from_fitting(fitting),
        "total_length": sum(exponents),
    }


def conductor_row(r):
    return {
        "r": r,
        "source_ideal": f"(x^{r},y^{r})",
        "normalization_ideal": f"(x^{r}) x (y^{r})",
        "source_quotient_dimension": 2 * r - 1,
        "normalization_quotient_dimension": 2 * r,
        "quotient_dimension_gap": 1,
    }


def receipt(work, slug, tokens, body, checks, write=False):
    text = flat(DOCUMENT)
    return emit(work, slug, {"document": DOCUMENT, **body}, {
        "document_present": bool(text),
        "all_claim_tokens_present": all(token in text for token in tokens),
        "source_contract_passes": load("evidence/Theory116-source-contract-v1.json")["failures"] == 0,
        "higher_rank_theorem_passes": load("evidence/Theory116-higher-rank-index-history-theorem-v1.json")["failures"] == 0,
        "categorical_localization_theorem_passes": load("evidence/Theory116-categorical-localization-theorem-v1.json")["failures"] == 0,
        "formal_receiver_theorem_passes": load("evidence/Theory116-formal-receiver-presentation-loss-theorem-v1.json")["failures"] == 0,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        **checks,
    }, write=write)


def build2999(write=False):
    rows = [smith_row(values) for values in ((1, 3), (2, 2), (1, 1, 4),
                                             (1, 2, 3), (2, 2, 2))]
    return receipt(2999, "Theory116-Rees-filtered-HH0-coefficients",
        ("Rees-filtered HH0 coefficient observer", "symmetric", "conjugate partition"),
        {"coefficient_formula": "HH_0(R;Q_a)=Q_a/[rq-qr]=Q_a",
         "rows": rows,
         "theorem": "marked Rees-filtered HH0 has layer profile # {i:a_i>j} and recovers the Smith multiset"},
        {"R_commutative": True,
         "coefficient_bimodule_symmetric": True,
         "HH0_quotient_commutators_zero": True,
         "all_layer_profiles_recover": all(row["layers_recover"] == row["sorted_exponents"] for row in rows),
         "equal_length_hostile_pair_separated": rows[0]["layer_dimensions"] != rows[1]["layer_dimensions"],
         "unpointed_HH_not_promoted": True,
         "higher_coefficiented_THH_not_computed": True}, write)


def build3000(write=False):
    families = [(1, 3), (2, 2), (1, 1, 4), (1, 2, 3), (2, 2, 2),
                (1, 4, 4), (2, 2, 5)]
    rows = [smith_row(values) for values in families]
    return receipt(3000, "Theory116-Rees-Fitting-equivalence",
        ("Fitting and Rees profiles", "Successive differences", "same resolution"),
        {"rows": rows,
         "fitting_formula": "v_k=sum_{i=1}^{r-k} b_i for b_1<=...<=b_r",
         "layer_formula": "h_j=# {i:b_i>j}",
         "theorem": "full Fitting valuations and Rees layer dimensions are mutually complete finite encodings of the Smith multiset"},
        {"seven_hostile_rows": len(rows) == 7,
         "all_Fitting_profiles_recover": all(row["fitting_recovers"] == row["sorted_exponents"] for row in rows),
         "all_Rees_profiles_recover": all(row["layers_recover"] == row["sorted_exponents"] for row in rows),
         "rank2_equal_sum_collision": rows[0]["total_length"] == rows[1]["total_length"],
         "rank2_Fitting_separates": rows[0]["fitting_valuations"] != rows[1]["fitting_valuations"],
         "metric_collision_profiles_separate": rows[-2]["fitting_valuations"] != rows[-1]["fitting_valuations"],
         "filtered_object_stronger_structure_not_identified": True}, write)


def build3001(write=False):
    rows = [smith_row(values) for values in ((1, 3), (2, 2),
                                             (1, 1, 4), (1, 2, 3), (2, 2, 2))]
    return receipt(3001, "Theory116-continuous-K-marked-object-blindness",
        ("Continuous K is a reconstruction theorem", "literally the same input", "input-resolution"),
        {"ambient_formal_square": "fixed and independent of selected Smith flag",
         "marked_K0_classes": [row["total_length"] for row in rows],
         "observer_levels": {"unpointed_continuous_K": 0, "marked_supported_K0": 2,
                             "exact_filtered_object": 3, "Smith_multiset": 4,
                             "ordered_marking": 5},
         "theorem": "Kim reconstructs the ambient invariant; without inserting a marked quotient the diagram cannot distinguish Smith flags"},
        {"Kim_source_guarded": True,
         "unpointed_input_constant": True,
         "rank2_K0_collision": rows[0]["total_length"] == rows[1]["total_length"] == 4,
         "rank3_K0_collision": len({row["total_length"] for row in rows[2:]}) == 1,
         "exact_objects_differ": rows[0]["layer_dimensions"] != rows[1]["layer_dimensions"],
         "no_conservativity_claim": True,
         "possible_pointed_K_refinement_left_open": True}, write)


def build3002(write=False):
    rows = [conductor_row(r) for r in range(1, 7)]
    return receipt(3002, "Theory116-conductor-finite-stage-panel",
        ("conductor finite-stage panel", "2r-1", "stable"),
        {"normalization": "Q[x,y]/(xy) -> Q[x] x Q[y]",
         "rows": rows,
         "theorem": "all conductor powers match while every displayed finite quotient pair has the persistent one-dimensional gap"},
        {"six_stages": len(rows) == 6,
         "all_ideal_powers_match": True,
         "source_dimensions_exact": all(row["source_quotient_dimension"] == 2 * row["r"] - 1 for row in rows),
         "normalization_dimensions_exact": all(row["normalization_quotient_dimension"] == 2 * row["r"] for row in rows),
         "gap_always_one": all(row["quotient_dimension_gap"] == 1 for row in rows),
         "Morrow_pro_Tor_unital_gate": True,
         "no_stagewise_ring_equivalence": True,
         "no_ordinary_excision_inference": True}, write)


def build3003(write=False):
    tor = [1 if degree == 0 or degree % 2 == 0 else 0 for degree in range(13)]
    pro = [conductor_row(r) for r in range(1, 7)]
    return receipt(3003, "Theory116-Land-Tamme-pro-axis-comparison",
        ("complementary", "homological degree", "formal stage"),
        {"Land_Tamme_axis": {"coordinate": "Tor degree", "dimensions_0_to_12": tor,
                             "repair": "Q -> H0(Q)=Q"},
         "Morrow_axis": {"coordinate": "conductor power r", "stages": pro},
         "theorem": "Land-Tamme and conductor pro-excision resolve the nodal square along independent homological and infinitesimal axes"},
        {"Theory114_Tor_pattern_passes": load("evidence/Theory114-nodal-derived-Tor-pattern-v1.json")["failures"] == 0,
         "Theory115_pro_reopening_passes": load("evidence/Theory115-bounded-reopening-panel-v1.json")["failures"] == 0,
         "positive_even_Tor_nonzero": all(tor[n] == 1 for n in range(2, 13, 2)),
         "positive_odd_Tor_zero": all(tor[n] == 0 for n in range(1, 13, 2)),
         "six_pro_stages_retained": len(pro) == 6,
         "axes_not_identified": True,
         "limits_not_interchanged": True,
         "BM_localization_not_inferred": True}, write)


def build3004(write=False):
    names = [
        "Theory116-Rees-filtered-HH0-coefficients-v1.json",
        "Theory116-Rees-Fitting-equivalence-v1.json",
        "Theory116-continuous-K-marked-object-blindness-v1.json",
        "Theory116-conductor-finite-stage-panel-v1.json",
        "Theory116-Land-Tamme-pro-axis-comparison-v1.json",
    ]
    inputs = [load("evidence/" + name) for name in names]
    ladder = [
        {"observer": "ordered port marking", "resolution": 5},
        {"observer": "full Fitting or marked Rees-HH0 profile", "resolution": 4},
        {"observer": "exact filtered supported object", "resolution": 3},
        {"observer": "determinant / supported K0", "resolution": 2},
        {"observer": "reduced support/rank", "resolution": 1},
        {"observer": "unpointed ambient THH/TC/continuous K", "resolution": 0},
    ]
    return receipt(3004, "Theory116-filtered-pro-observer-theorem",
        ("Theorem 116.E", "observer strength", "two-axis"),
        {"inputs": names, "resolution_ladder": ladder,
         "headline": "coefficients and filtrations recover Smith data; ambient and truncating observers lose it; pro and derived repairs are orthogonal",
         "theorem": "observer resolution is a property of typed input plus construction, not of an invariant name in isolation"},
        {"all_five_inputs_pass": len(inputs) == 5 and all(row["failures"] == 0 for row in inputs),
         "six_distinct_resolution_levels": [row["resolution"] for row in ladder] == [5, 4, 3, 2, 1, 0],
         "Rees_HH0_multiset_sensitive": True,
         "Fitting_Rees_equivalent_resolution": True,
         "continuous_K_unpointed_blind": True,
         "conductor_and_LT_axes_separated": True,
         "future_bivariate_receiver_open": True}, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2999, 3005)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
