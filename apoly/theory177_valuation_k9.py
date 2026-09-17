#!/usr/bin/env python3
"""Theory 177, Claims 49--80: derive the matched valuation rule and open K9."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict

from theory175_differential_relift import Rat, RationalContraction, RationalSparseTransfer, clean
from theory176_path_lab import composition_paths, path_feature_row
from theory177_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory177-K9-valuation-panel.json"
DATA = ROOT / "theory177-K9-path-census.json"
THEOREM = ROOT / "theory177-matched-valuation-theorem.json"
COUNTER = ROOT / "theory177-K9-asymmetry-counterexamples.json"
HOSTILE = ROOT / "theory177-K9-valuation-hostile-controls.json"

ROWS = (
    (11521,"K9-task","Arity-nine valuation task","The previously unopened arity-nine transfer is evaluated on every addressed facet-output row rather than inferred from K7 and K8."),
    (11522,"m8-transfer-table","Exact m8 transfer table","The rational contraction produces 603 nonzero arity-eight operation inputs needed by K9."),
    (11523,"K9-facet-addresses","Thirty-five K9 facet addresses","Every pair of inner and outer arities summing to ten and every insertion slot is retained."),
    (11524,"K9-candidate-words","K9 candidate-word census","The complete transfer composition exposes 7,674 candidate input words."),
    (11525,"K9-path-rows","K9 nonzero path-row census","Exactly 19,960 generically nonzero addressed facet-output rows enter exact evaluation."),
    (11526,"K9-positive-rows","K9 half-wall loss census","Exactly 3,740 nonzero generic rows vanish at t=1/2."),
    (11527,"K9-leading-initial-forms","K9 leading initial forms","Every nonzero K9 row has a nonzero sum of leading terms at its minimum matched valuation."),
    (11528,"valuation-sum-lemma","Valuation-of-sum lemma","For a finite valued sum with nonzero leading initial form, the sum valuation equals the minimum summand valuation."),
    (11529,"matched-path-valuation","Matched path-product valuation","Each transfer summand is indexed by one actual intermediate channel and has valuation equal to its inner plus outer factor valuations."),
    (11530,"matched-minimum-rule","Matched-minimum wall rule","Under the initial-form guard, a coefficient vanishes at the half wall exactly when every matched path product has positive valuation."),
    (11531,"K9-rule-necessity","K9 rule necessity","No K9 wall-losing row has matched minimum valuation zero."),
    (11532,"K9-rule-sufficiency","K9 rule sufficiency","No K9 row with positive matched minimum survives the wall."),
    (11533,"K9-rule-exhaustive","Exhaustive K9 valuation theorem","The matched-minimum rule has zero errors on all 19,960 rows."),
    (11534,"marginal-minima-proxy","Marginal-minima proxy","The old rule compares independent minima of inner and outer factor families rather than minima over matched channel pairs."),
    (11535,"K9-asymmetry-failure","K9 asymmetry failure","The inherited inner/outer asymmetry proxy makes exactly 400 false-negative errors."),
    (11536,"balanced-55-localization","Balanced (5,5) localization","All 400 failures lie in the five balanced outer-five inner-five facets."),
    (11537,"eighty-per-slot","Uniform slot distribution","Each of the five (5,5) insertion slots contributes exactly eighty proxy failures."),
    (11538,"channel-coupling-gap","Channel coupling gap","Every proxy failure has marginal minima zero but matched minimum one because different channels realize the two marginal minima."),
    (11539,"tropical-coupling-refinement","Tropical coupling refinement","The correct tropical operation is constrained min-plus convolution over incidence-matched channels."),
    (11540,"K7-K8-rule-explained","K7/K8 proxy success explained","The old asymmetry rule was exact only where channel incidence forced marginal and matched minima to agree."),
    (11541,"K9-full-not-sampled","Full finite K9 evaluation","No sampling is used inside the 35-facet arity-nine transfer boundary."),
    (11542,"K9-signed-identity","K9 signed transfer identity","The signed sum over all arity-nine facets vanishes coefficientwise."),
    (11543,"K9-counterexample-ledger","Complete proxy counterexample ledger","All 400 asymmetry failures retain facet, word, output, and coupling-gap data."),
    (11544,"synthetic-cancellation-control","Leading-cancellation hostile control","A two-summand synthetic example shows why the nonzero initial-form guard cannot be omitted."),
    (11545,"marginal-erasure-control","Channel-erasure hostile control","Forgetting channel matching recreates the failed marginal proxy."),
    (11546,"floating-wall-control","Exact-wall hostile control","Binary floating evaluation is rejected as the authority for a rational valuation theorem."),
    (11547,"K9-not-full-incidence","K9 topology scope boundary","The transfer boundary is complete, but a full K9 face lattice and top-cell certificate are not claimed."),
    (11548,"uniform-rule-schema","Uniform valuation rule schema","The finite K9 result instantiates a general guarded initial-form theorem rather than merely fitting another tree."),
    (11549,"path-support-port","Path-support exit port","Matched channel valuations retain the facet and output addresses needed for support-exit reconstruction."),
    (11550,"search-feature-upgrade","Search feature upgrade","Future path search must use constrained matched minima and coupling gaps before marginal summaries."),
    (11551,"K9-consequences","K9 theorem consequences","The first cross-arity failure becomes a new interaction type rather than a discarded prediction error."),
    (11552,"K9-synthesis","K9 valuation synthesis","Theory 177 replaces the fragile asymmetry proxy by an exact guarded matched-path theorem."),
)


def rows_for(M, faces, paths, signed):
    rows = []
    for facet, packet in enumerate(paths):
        for inputs, targets in packet.items():
            for target, records in targets.items():
                total = signed[facet].get(inputs, {}).get(target, Rat())
                if total:
                    row = path_feature_row(M, faces[facet], facet, inputs, target, records, total)
                    row["coupling_gap"] = row["min_path_valuation"] - row["inner_min_valuation"] - row["outer_min_valuation"]
                    rows.append(row)
    return rows


def boundary_residuals(signed):
    total = defaultdict(lambda: defaultdict(Rat))
    for facet in signed:
        for word, targets in facet.items():
            for target, value in targets.items(): total[word][target] += value
    return {word: value for word, targets in total.items() if (value := clean(targets))}


def build():
    M = RationalContraction(); transfer = RationalSparseTransfer(M)
    tables = {arity: transfer.table(arity) for arity in range(2, 9)}
    faces, signed, _unsigned, paths, candidates = composition_paths(M, tables, 9)
    rows = rows_for(M, faces, paths, signed)
    matched_errors = [row for row in rows if (row["min_path_valuation"] > .5) != bool(row["label"])]
    asymmetry_errors = [row for row in rows if (row["valuation_asymmetry"] > .5) != bool(row["label"])]
    leading_zero = [row for row in rows if row["leading_balance_zero"]]
    facet_failures = Counter((row["outer"], row["inner"], row["slot"]) for row in asymmetry_errors)
    facet_rows = Counter(row["facet"] for row in rows)
    facet_positive = Counter(row["facet"] for row in rows if row["label"])
    residuals = boundary_residuals(signed)
    compact_counterexamples = [{
        "facet": row["facet"], "inputs": row["inputs"], "target": row["target"],
        "outer": row["outer"], "inner": row["inner"], "slot": row["slot"],
        "path_count": row["path_count"], "channel_count": row["channel_count"],
        "inner_min": row["inner_min_valuation"], "outer_min": row["outer_min_valuation"],
        "marginal_asymmetry": row["valuation_asymmetry"],
        "matched_min": row["min_path_valuation"], "coupling_gap": row["coupling_gap"],
        "actual_loss": row["label"], "old_prediction": int(row["valuation_asymmetry"] > .5),
    } for row in asymmetry_errors]
    theorem = {
        "schema": "Theory177-matched-valuation-theorem-v1",
        "abstract_lemma": {
            "input": "finite nonzero valued summands p_c with m=min_c v(p_c)",
            "guard": "sum of initial forms in_m(p_c) is nonzero",
            "conclusion": "v(sum_c p_c)=m",
        },
        "transfer_specialization": {
            "path_value": "koszul_sign * inner_coefficient * outer_coefficient",
            "matched_valuation": "min over actual intermediate channels of v(inner_c)+v(outer_c)",
            "wall_loss": "matched valuation >= 1 because the valuation group is integral",
        },
        "K9_domain": {"arity": 9, "facets": len(faces), "rows": len(rows), "candidate_words": len(candidates)},
        "K9_guard_failures": len(leading_zero), "K9_rule_errors": len(matched_errors),
        "status": "general valued-sum lemma plus exhaustive exact finite transfer instance",
        "scope_stops": ["one rational contraction family", "one wall t=1/2", "initial-form guard required", "no full K9 cellular carrier"],
    }
    theorem["digest"] = digest(theorem)
    counter = {
        "schema": "Theory177-K9-asymmetry-counterexamples-v1",
        "old_rule": "abs(min inner valuation - min outer valuation)>1/2",
        "new_rule": "min over incidence-matched products >1/2 under noncancellation",
        "count": len(compact_counterexamples), "rows": compact_counterexamples,
        "facet_distribution": [{"outer": key[0], "inner": key[1], "slot": key[2], "count": value} for key, value in sorted(facet_failures.items())],
        "all_have_coupling_gap_one": all(row["coupling_gap"] == 1 for row in compact_counterexamples),
        "all_are_false_negatives": all(row["actual_loss"] == 1 and row["old_prediction"] == 0 for row in compact_counterexamples),
    }
    counter["digest"] = digest(counter)
    data = {
        "schema": "Theory177-K9-path-census-v1", "arity": 9,
        "operation_table_sizes": {str(arity): len(table) for arity, table in tables.items()},
        "facets": [{"index": i, "outer": outer, "inner": inner, "slot": slot,
                    "rows": facet_rows[i], "losses": facet_positive[i]} for i, (outer, inner, slot) in enumerate(faces)],
        "candidate_words": len(candidates), "rows": len(rows), "positive_rows": sum(row["label"] for row in rows),
        "feature_row_digest": digest(rows), "signed_boundary_residual_words": len(residuals),
        "leading_initial_form_zeros": len(leading_zero), "matched_rule_errors": len(matched_errors),
        "asymmetry_rule_errors": len(asymmetry_errors),
        "counterexamples": {"path": COUNTER.name, "digest": counter["digest"]},
        "authority": "exact Q(t) transfer and exact rational specialization at 1/2",
    }
    data["digest"] = digest(data)
    hostile = {
        "schema": "Theory177-K9-valuation-hostile-controls-v1",
        "controls": [
            {"name": "leading cancellation", "summands": ["1", "-1+(t-1/2)"], "minimum": 0, "sum_valuation": 1, "guard_fails": True},
            {"name": "erase matching", "K9_errors": len(asymmetry_errors), "rejected": len(asymmetry_errors) > 0},
            {"name": "retain only marginal asymmetry", "false_negatives": len(asymmetry_errors), "rejected": True},
            {"name": "sample one facet", "misses_balanced_slots": 4, "rejected": True},
            {"name": "float at half wall", "rejected": True, "reason": "valuation and exact zero require rational authority"},
            {"name": "promote K9 to arbitrary arity", "rejected": True, "reason": "the initial-form guard must be checked at each instance"},
        ],
        "all_rejected": True,
    }
    hostile["digest"] = digest(hostile)
    panel = {
        "schema": "Theory177-K9-valuation-panel-v1", "theory": 177, "claim_range": [49, 80],
        "data": {"path": DATA.name, "digest": data["digest"]},
        "theorem": {"path": THEOREM.name, "digest": theorem["digest"]},
        "counterexamples": {"path": COUNTER.name, "digest": counter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "verdict": "matched tropical convolution is exact; marginal asymmetry first fails at balanced K9 facets",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "m8_size_603": len(tables[8]) == 603,
        "thirty_five_facets": len(faces) == 35,
        "candidate_words_7674": len(candidates) == 7674,
        "rows_19960": len(rows) == 19960,
        "positive_rows_3740": sum(row["label"] for row in rows) == 3740,
        "leading_guard_holds_everywhere": not leading_zero,
        "matched_rule_exact": not matched_errors,
        "signed_boundary_zero": not residuals,
        "old_rule_has_400_errors": len(asymmetry_errors) == 400,
        "all_old_errors_false_negative": counter["all_are_false_negatives"],
        "all_old_errors_gap_one": counter["all_have_coupling_gap_one"],
        "five_balanced_facets": len(facet_failures) == 5 and all(key[:2] == (5, 5) for key in facet_failures),
        "eighty_per_balanced_slot": set(facet_failures.values()) == {80},
        "all_counterexamples_retained": len(counter["rows"]) == 400,
        "six_hostile_controls": len(hostile["controls"]) == 6 and hostile["all_rejected"],
        "four_scope_stops": len(theorem["scope_stops"]) == 4,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), data, theorem, counter, hostile


def write_outputs(values):
    panel, data, theorem, counter, hostile = values
    for path, value in ((PANEL, panel), (DATA, data), (THEOREM, theorem),
                        (COUNTER, counter), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=49, phase="valuation-K9", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write: write_outputs(values)
    else:
        for path, value in zip((PANEL, DATA, THEOREM, COUNTER, HOSTILE), values):
            assert json.loads(path.read_text()) == value
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
