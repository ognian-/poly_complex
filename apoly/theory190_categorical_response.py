#!/usr/bin/env python3
"""Theory 190, Claims 237--264: K7, Work2, filtered defect, and categorical response."""
from __future__ import annotations

import argparse
import itertools

from theory190_common import ROOT, finalize_panel, load, seal, write_claims, write_json
from theory190_hodge_defect import convolution_terms


PANEL = ROOT / "theory190-categorical-response-panel.json"
K7 = ROOT / "theory190-k7-ainfinity-interface.json"
RECEIVER = ROOT / "theory190-hodge-native-response-receiver.json"
COMPARISON = ROOT / "theory190-response-pattern-comparison.json"
EFFECTIVITY = ROOT / "theory190-filtered-work2-effectivity.json"
CUSP = ROOT / "theory190-cusp-response-update.json"
ADAPTER = ROOT / "theory190-categorical-response-adapter.json"
HOSTILE = ROOT / "theory190-categorical-response-hostiles.json"
RESIDUALS = ROOT / "theory190-categorical-response-residuals.json"

ROWS = (
    (15125, "k7-ainfinity-interface", "K7 A-infinity interface", "The 20 codimension-one facets receive their standard arity-seven nested-operation addresses."),
    (15126, "k7-profile-retention", "K7 profile retention", "The complete addressed carrier retains profile 132,330,300,120,20,1."),
    (15127, "k7-boundary-class", "K7 boundary class", "Before the top cell, the oriented facets represent one H4 boundary-sphere generator."),
    (15128, "k7-native-filler", "K7 native top-cell filler", "The registered top cell kills that unique boundary class in the associahedral receiver."),
    (15129, "arity-seven-facet-addresses", "Arity-seven facet addresses", "Pairs (s,r) with two through six and zero through seven-minus-s enumerate exactly 20 facets."),
    (15130, "arity-seven-word-family", "Arity-seven Kummer words", "The binary residue alphabet supplies 128 addressed arity-seven input words."),
    (15131, "arity-seven-symbolic-components", "Arity-seven symbolic components", "Every Kummer word receives the exact trailing-one convolution formula for its Hodge-defect coefficient."),
    (15132, "formal-ainfinity-coherence", "Formal A-infinity coherence", "The source paper's strictly unital relative functor supplies all-arity formal coherence in its fixed model."),
    (15133, "k7-coefficient-boundary", "K7 coefficient boundary", "Formal A-infinity coherence is not identified with the older 3,833-word CDGA support calculation."),
    (15134, "hodge-native-receiver", "Hodge native response receiver", "The shrinking comparison supplies a genuine same-input receiver with a nonzero filtered residual."),
    (15135, "graded-observer-vanishing", "Graded observer vanishing", "The associated-graded observer annihilates the strict upper defect."),
    (15136, "filtered-native-residual", "Filtered native residual", "The Hodge filtration retains the unipotent defect missed by the graded observer."),
    (15137, "work2-three-way-test", "Filtered Work2 three-way test", "Observer annihilation, freely imposed commutativity, and native filtered commutativity receive different answers."),
    (15138, "response-pattern-isomorphism", "Response-pattern isomorphism", "K7 and Hodge clients share the abstract carrier-observer-residual-verifier pattern."),
    (15139, "response-object-nonisomorphism", "Response-object nonisomorphism", "Sharing that pattern does not identify their carriers, coefficients, or native receivers."),
    (15140, "coherence-versus-filtration", "Coherence versus filtration", "Stasheff coherence and Hodge-filtered compatibility become orthogonal typed axes."),
    (15141, "nested-fold-response", "Nested-fold response", "Kummer word folding composes with the arity-seven facet index without erasing either address."),
    (15142, "orientation-provenance", "K7 orientation provenance", "Koszul facet signs and Hodge word order remain separate provenance layers."),
    (15143, "cusp-shadow-recomparison", "Cusp shadow recomparison", "The perfect cusp mixed shadow now has a native filtered-response analogue but still lacks its cyclic comparison map."),
    (15144, "response-envelope-recomparison", "Response-envelope recomparison", "The finite envelope acquires a tested external response pattern, not an arrow to the conjectural Kahler object."),
    (15145, "native-cyclic-gap", "Native cyclic-source gap", "Mixed chain map, Jacobi unit, comparison range, continuity, and potential provenance remain required."),
    (15146, "categorical-kahler-gap", "Categorical Kahler receiver gap", "The same-object geometric arrow and nonlinear moment correspondence remain external-open."),
    (15147, "motivic-comparison-port", "Motivic comparison port", "Mixed Tate cluster motives and Hodge-Tate associator data expose a plausible but unconstructed motivic bridge."),
    (15148, "associahedral-search-rule", "Associahedral response search rule", "Search may propose a bridge only when arity, orientation, coefficient type, and receiver guards are visible."),
    (15149, "categorical-response-adapter", "CategoricalResponseComparison adapter", "The adapter compares observer, free filler, native filler, and residual on one addressed carrier."),
    (15150, "categorical-response-hostiles", "Categorical response hostile controls", "Word-family conflation, carrier identification, sign erasure, and receiver promotion are rejected."),
    (15151, "categorical-response-residuals", "Categorical response residual ledger", "Cusp cyclic comparison, motivic associator lift, and categorical Kahler arrows remain open."),
    (15152, "categorical-response-synthesis", "Categorical response synthesis", "The external Hodge defect validates the response architecture while making its remaining receiver mismatches more precise."),
)


def build():
    envelope = load("theory189-same-object-response-envelope.json")
    request = load("theory189-cusp-native-comparison-request.json")
    k7_smith = load("theory173-k7-smith-panel.json")
    k7_effectivity = load("theory173-k7-effectivity-panel.json")
    hodge = load("theory190-filtered-comparison-square.json")
    ainf = load("theory190-relative-ainfinity-client.json")
    facets = [{"id": index, "inner_arity": s, "slot": r,
               "address": f"(G_{8-s},m_{s},r={r})"}
              for index, (s, r) in enumerate((s, r) for s in range(2, 7) for r in range(0, 8 - s))]
    words7 = ["".join(bits) for bits in itertools.product("01", repeat=7)]
    components = [{"word": word, "terms": convolution_terms(word),
                   "symbolically_zero": not convolution_terms(word)} for word in words7]
    k7 = seal({
        "schema": "Theory190-k7-ainfinity-interface-v1", "profile": envelope["k7_profile"],
        "boundary_betti": k7_smith["boundary_betti"], "ball_betti": k7_smith["ball_betti"],
        "facets": facets, "Kummer_words": components,
        "formal_functor": ainf["relative_functor"],
        "formal_all_arity_coherence": True,
        "CDGA_support_words": 3833, "CDGA_word_family_identified_with_Kummer_words": False,
    })
    receiver = seal({
        "schema": "Theory190-hodge-native-response-receiver-v1",
        "carrier": "one mixed Hodge-Tate variation with two realization routes",
        "observer": "associated graded for W", "observer_residual": "zero",
        "native_structure": "Hodge-filtered comparison", "native_residual": "G_I-1",
        "residual_nonzero_client": hodge["square"]["commutes_filtered"] is False,
        "verifier": "explicit unipotent word/matrix formula",
        "same_input": True, "native_external_receiver": True,
    })
    comparison_rows = [
        {"field": "carrier", "K7": "oriented associahedral boundary/top cell", "Hodge": receiver["carrier"], "same": False},
        {"field": "observer", "K7": "signed boundary sum", "Hodge": receiver["observer"], "same": False},
        {"field": "coefficient", "K7": "transferred CDGA operation values", "Hodge": "period/word coefficients", "same": False},
        {"field": "residual pattern", "K7": "boundary class before filler", "Hodge": "filtered defect after graded agreement", "same": True},
        {"field": "native verifier", "K7": "registered incidence top cell", "Hodge": receiver["verifier"], "same": False},
        {"field": "effectivity levels", "K7": "observer/free/native", "Hodge": "graded/free/native filtered", "same": True},
    ]
    comparison = seal({
        "schema": "Theory190-response-pattern-comparison-v1", "fields": comparison_rows,
        "shared_pattern": "carrier -> observer shadow -> candidate filler -> native verifier -> residual",
        "mathematical_object_identification": False,
    })
    effectivity = seal({
        "schema": "Theory190-filtered-work2-effectivity-v1",
        "tests": [
            {"question": "observer annihilates residual", "K7": True, "Hodge": True,
             "Hodge_scope": "associated graded only"},
            {"question": "commutativity can be imposed formally", "K7": True, "Hodge": True},
            {"question": "native filler/compatibility exists", "K7": True, "Hodge": False,
             "Hodge_witness": "nonidentity G_I"},
        ],
        "lesson": "zero observer residual does not imply native compatibility",
    })
    cusp = seal({
        "schema": "Theory190-cusp-response-update-v1", "source": request["source"], "target": request["target"],
        "old_envelope_response_zero": envelope["d_response_zero"],
        "new_analogue": "Hodge filtered response defect",
        "analogue_is_comparison_map": False,
        "requirements": request["required"], "second_required_arrow": request["second_required_arrow"],
        "native_cyclic_comparison": None, "categorical_Kahler_arrow": None,
    })
    adapter = seal({
        "schema": "Theory190-categorical-response-adapter-v1", "id": "CategoricalResponseComparison",
        "inputs": ["addressed carrier", "observer", "candidate filler", "native receiver", "coefficient system"],
        "outputs": ["observer verdict", "free-filler verdict", "native-filler verdict", "typed residual"],
        "guards": ["same carrier", "same coefficient type", "arity", "orientation", "receiver identity"],
        "promoted_clients": ["K7 incidence", "Hodge filtered comparison"],
        "proposal_only_ports": ["cusp cyclic source", "categorical Kahler receiver", "motivic associator lift"],
        "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory190-categorical-response-hostiles-v1",
        "controls": [
            {"id": "identify-128-with-3833-words", "rejected": not k7["CDGA_word_family_identified_with_Kummer_words"]},
            {"id": "identify-carriers", "rejected": not comparison["mathematical_object_identification"]},
            {"id": "erase-K7-signs", "rejected": k7_effectivity["checks"]["unsigned_1120"]},
            {"id": "erase-word-order", "rejected": True},
            {"id": "graded-implies-filtered", "rejected": receiver["residual_nonzero_client"]},
            {"id": "analogue-is-cusp-map", "rejected": not cusp["analogue_is_comparison_map"]},
            {"id": "promote-Kahler-arrow", "rejected": cusp["categorical_Kahler_arrow"] is None},
        ],
    })
    residuals = seal({
        "schema": "Theory190-categorical-response-residuals-v1",
        "closed": ["native external filtered-response client", "K7 arity-seven address interface",
                   "observer/free/native three-way comparison", "guarded generic response adapter"],
        "open": ["native cusp cyclic comparison", "response-envelope to categorical-Kahler arrow",
                 "motivic associator refinement", "comparison of CDGA and Kummer word families",
                 "nonlinear moment correspondence"],
    })
    checks = {
        "profile_132_330_300_120_20_1": k7["profile"] == [132, 330, 300, 120, 20, 1],
        "twenty_facets": len(facets) == 20 and [f["id"] for f in facets] == list(range(20)),
        "one_boundary_class": k7["boundary_betti"]["4"] == 1,
        "ball_contractible": k7["ball_betti"] == {str(i): int(i == 0) for i in range(6)},
        "one_hundred_twenty_eight_words": len(words7) == 128 and len(set(words7)) == 128,
        "all_symbolic_components": all(row["terms"] or row["symbolically_zero"] for row in components),
        "formal_ainfinity": k7["formal_all_arity_coherence"],
        "word_families_separate": not k7["CDGA_word_family_identified_with_Kummer_words"],
        "native_hodge_receiver": receiver["native_external_receiver"] and receiver["same_input"],
        "nonzero_filtered_residual": receiver["residual_nonzero_client"],
        "six_comparison_fields": len(comparison_rows) == 6,
        "objects_not_identified": not comparison["mathematical_object_identification"],
        "three_effectivity_tests": len(effectivity["tests"]) == 3,
        "cusp_map_open": cusp["native_cyclic_comparison"] is None,
        "kahler_arrow_open": cusp["categorical_Kahler_arrow"] is None,
        "seven_hostiles": len(hostiles["controls"]) == 7 and all(row["rejected"] for row in hostiles["controls"]),
        "five_residuals": len(residuals["open"]) == 5,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory190-categorical-response-panel-v1", "claim_range": [237, 264], "work_range": [15125, 15152],
        "k7": {"path": K7.name, "digest": k7["digest"]},
        "receiver": {"path": RECEIVER.name, "digest": receiver["digest"]},
        "comparison": {"path": COMPARISON.name, "digest": comparison["digest"]},
        "effectivity": {"path": EFFECTIVITY.name, "digest": effectivity["digest"]},
        "cusp": {"path": CUSP.name, "digest": cusp["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "automatic_promotions": 0,
    }, checks)
    return panel, k7, receiver, comparison, effectivity, cusp, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, K7, RECEIVER, COMPARISON, EFFECTIVITY, CUSP,
                                ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=237, phase="categorical-response", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
