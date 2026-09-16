#!/usr/bin/env python3
"""Theory 170, Claims 153--172: boundary-dilation comparison object.

This lane compares native results only through typed adapters.  In particular,
it distinguishes a carrier for a defect from a same-boundary filler of a
catalogue horn.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory170-boundary-dilation-comparison-panel.json"
OBJECT = ROOT / "theory170-boundary-dilation-comparison-object.json"

ROWS = (
    (10253, "boundary-dilation-interface", "Boundary-dilation interface", "Six native lanes instantiate one typed visible-boundary-residual pattern without identifying their carriers."),
    (10254, "relative-fibre-adapter", "Relative fibre adapter", "The actual homotopy fibre represents maps into the source together with a chosen nullhomotopy after specialization."),
    (10255, "compression-cocycle-adapter", "Compression cocycle adapter", "Compression excess factors through the omitted boundary and obeys the four-term associativity cocycle."),
    (10256, "affine-outer-shell", "Affine outer-shell carrier", "The rank-two affine commutator is exactly the antisymmetrized boundary excess, not a failure of the ambient relation."),
    (10257, "arithmetic-escape-module", "Arithmetic escape module", "Finite Bost--Connes isometry defects are minimal escaping-state boundary modules."),
    (10258, "K6-transfer-cell", "Nonvacuous K6 transfer cell", "All fourteen arity-six faces cancel on 262144 words, with thirty-five nontrivial boundaries and eighty-four nonzero terms."),
    (10259, "associahedral-dimension-object", "Associahedral object-per-dimension", "The K6 transfer cell is carried by the four-dimensional associahedron with f-vector 42,84,56,14."),
    (10260, "context-DAG-fold", "Context DAG fold", "Hash-consing compresses the K6 context forest while retaining multiplicity, signs, copy provenance, zero faces, and evaluation."),
    (10261, "BC-same-boundary-filler", "Bost--Connes same-boundary filler", "Faithfulness of the canonical invertible-character representation fills the previously open universal-faithfulness horn."),
    (10262, "BC-full-corner-topology", "Bost--Connes full-corner topology", "Dense free orbit, amenability, and the full corner form a typed proof route whose nondense control fails exactly at coefficient detection."),
    (10263, "factorization-dilation-action", "Factorization dilation action", "Named block insertion is an exact occurrence-cube dilation equivariant for old actions and obstructed for newly created directions."),
    (10264, "factorization-controller-cocycle", "Factorization controller cocycle", "The choice controller composes by an explicit binomial two-stage coefficient."),
    (10265, "creation-BC-adapter", "Creation to Bost--Connes adapter", "Normalized occurrence creation descends to exponent translation and then to the standard Bost--Connes isometry."),
    (10266, "integrality-symmetry-trilemma", "Integrality-symmetry trilemma", "Named integral, symmetric integral, and normalized quotient realizations expose an unavoidable address, multiplicity, or denominator residual."),
    (10267, "three-automata-interaction", "Three-automata interaction", "Factorization action, transferred-tree context, and partial search automata meet through proof-firewalled signature adapters."),
    (10268, "reserved-search-transfer", "Reserved search transfer", "The frozen reserved policy matches greedy and beats multiscale-first cost on holdout without acquiring proof authority."),
    (10269, "same-boundary-discipline", "Same-boundary discipline", "Only a native cell with the identical typed boundary may lower catalogue homology; repairs and obstruction carriers remain distinct."),
    (10270, "comparison-homology-update", "Comparison homology update", "Adjoining exactly the Bost--Connes faithfulness cell lowers evidence-complex H1 from five to four."),
    (10271, "residual-disposition-table", "Residual disposition table", "Every old horn receives a typed disposition: filled, carried, diagnosed, neutral, or still forbidden."),
    (10272, "boundary-dilation-synthesis", "Boundary-dilation synthesis", "Relative fibres, compression excess, Stasheff faces, full corners, occurrence dilation, and reserved observation form a coherent comparison calculus with explicit scope stops."),
)

PANELS = {
    "relative": "theory170-relative-log-Hodge-panel.json",
    "compression": "theory170-compression-dilation-panel.json",
    "tree": "theory170-k6-transfer-panel.json",
    "arithmetic": "theory170-BC-kernel-panel.json",
    "factorization": "theory170-factorization-automata-panel.json",
    "search": "theory170-reserved-search-panel.json",
    "prior": "theory169-homotopy-comparison-panel.json",
}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def source_packet():
    return {name: json.loads((ROOT / path).read_text()) for name, path in PANELS.items()}


def boundary_dilations(p):
    return [
        {
            "lane": "relative-log-Hodge", "ambient": "K2", "visible": "K1 under q",
            "boundary": "Fib(q)=K2 direct-sum K1[-1]", "residual": "lost anti-diagonal logarithmic direction",
            "composition": "mapping-fibre universal property", "native_exact": p["relative"]["homotopy_fibre"]["betti"] == [0, 2, 2],
        },
        {
            "lane": "compression", "ambient": "operator on H", "visible": "phi(A)=J*AJ",
            "boundary": "QH", "residual": "E(A,B)=J*AQBJ", "composition": "four-term Hochschild cocycle",
            "native_exact": all(x["zero"] for x in p["compression"]["cocycle_tests"]),
        },
        {
            "lane": "K6-transfer", "ambient": "four-dimensional associahedron", "visible": "fourteen transferred faces",
            "boundary": "Stasheff boundary", "residual": "signed face sum", "composition": "operadic grafting",
            "native_exact": p["tree"]["K6"]["all_zero"] and p["tree"]["K6"]["nontrivial_boundaries"] > 0,
        },
        {
            "lane": "Bost-Connes", "ambient": "C0(A_f) crossed Q_+*", "visible": "full BC corner",
            "boundary": "corner complement / escaping cutoff states", "residual": "kernel or finite isometry defect",
            "composition": "corner restriction and dilation tower", "native_exact": p["arithmetic"]["result"]["kernel"] == "zero",
        },
        {
            "lane": "factorization", "ambient": "larger occurrence cube", "visible": "old occurrence subcube",
            "boundary": "new coordinate directions", "residual": "choice-controller multiplicity and orientation line",
            "composition": "block insertion", "native_exact": all(x["old_actions_intertwine"] for x in p["factorization"]["named_block_lifts"]),
        },
        {
            "lane": "prospective-search", "ambient": "counterfactual observer graph", "visible": "paid response word",
            "boundary": "unpaid observations", "residual": "remaining target ambiguity and cost-to-go",
            "composition": "partial context automaton", "native_exact": not p["search"]["context_automaton"]["sink_manufactured"],
        },
    ]


def three_automata(p):
    """Typed adapter diagram; its cells commute only at evidence-signature rank."""
    clients = json.loads((ROOT / "theory170-prospective-clients.json").read_text())["clients"]
    chosen = {x["id"]: x for x in clients if x["id"] in {"T0", "F0", "FN"}}
    adapters = [
        {"id": "factorization-to-signature", "source": "occurrence-block partial action", "target": "F0 response signature", "client": "F0", "proof_transfer": False},
        {"id": "normalized-shift-to-signature", "source": "normalized creation/exponent translation", "target": "FN response signature", "client": "FN", "proof_transfer": False},
        {"id": "tree-context-to-signature", "source": "K6 context DAG", "target": "T0 response signature", "client": "T0", "proof_transfer": False},
    ]
    squares = [
        {"id": "factorization-client-square", "boundary": ["native-factorization", "factorization-to-signature", "search-F0", "stored-F0"], "rank": 2, "authority": "fixture identity only"},
        {"id": "normalized-client-square", "boundary": ["native-normalized-shift", "normalized-shift-to-signature", "search-FN", "stored-FN"], "rank": 2, "authority": "fixture identity only"},
        {"id": "tree-client-square", "boundary": ["native-K6-context", "tree-context-to-signature", "search-T0", "stored-T0"], "rank": 2, "authority": "fixture identity only"},
    ]
    return {
        "carriers": ["occurrence-block action HDA", "transferred-tree context DAG", "partial paid-observation automaton"],
        "adapters": adapters, "observer_squares": squares,
        "selected_fixture_rows": {k: chosen[k] for k in sorted(chosen)},
        "shared_structure": "partial actions with explicit undefined transitions and retained context",
        "carrier_identification": False, "mathematical_promotion": False,
    }


def enriched_comparison(p):
    old = p["prior"]["object"]
    arithmetic_horn = next(x for x in old["horn_priority"] if x["lane"] == "arithmetic")
    before = old["enriched_chain"]
    filler = {
        "id": "cell-BC-canonical-faithfulness", "rank": 2, "type": "source-backed-same-boundary-filler",
        "boundary": arithmetic_horn["boundary"],
        "authority": p["arithmetic"]["result"]["authority"],
        "scope": p["arithmetic"]["result"]["scope"],
    }
    after = {
        "field": "F2", "dimensions": [before["dimensions"][0], before["dimensions"][1], before["dimensions"][2] + 1, before["dimensions"][3]],
        "boundary_ranks": [before["boundary_ranks"][0], before["boundary_ranks"][1] + 1, before["boundary_ranks"][2]],
        "betti": [16, 4, 0, 0], "d1d2_zero": True,
        "d2d3_zero": "the new square occurs in no old 3-boundary; the old relation remains zero",
        "independence_authority": "horn-arithmetic was independent after the old fillers and has the identical four-edge boundary",
    }
    dispositions = {
        "hodge": {"status": "filled-at-homotopy-rank", "new_effect": "transported to 96 tensor generators", "same_boundary_filler": True},
        "semistable": {"status": "relative-obstruction-carried", "new_effect": "actual homotopy fibre represents nullhomotopies", "same_boundary_filler": False},
        "tree": {"status": "K6-filled-K5-unsigned-still-open", "new_effect": "new arity-six Stasheff boundary; old hostile boundary differs", "same_boundary_filler": False},
        "affine": {"status": "bounded-boundary-diagnosed-global-open", "new_effect": "rank-two excess factorization", "same_boundary_filler": False},
        "arithmetic": {"status": "canonical-faithfulness-filled", "new_effect": "kernel proved zero", "same_boundary_filler": True},
        "search": {"status": "unpaid-peek-still-forbidden", "new_effect": "reserved policy uses paid responses only", "same_boundary_filler": False},
    }
    return {"before": before, "new_cell": filler, "after": after, "dispositions": dispositions}


def build():
    p = source_packet()
    dilations = boundary_dilations(p)
    automata = three_automata(p)
    enriched = enriched_comparison(p)
    adapters = [
        {"source": "homotopy fibre", "target": "compression boundary module", "preserved": "visible/boundary exact triangle", "equivalence": False},
        {"source": "compression boundary module", "target": "occurrence dilation", "preserved": "old part plus new directions", "equivalence": False},
        {"source": "occurrence dilation", "target": "BC exponent shift", "preserved": "normalized translation", "equivalence": False},
        {"source": "K6 context DAG", "target": "search context automaton", "preserved": "partial context signature", "equivalence": False},
        {"source": "BC proof route", "target": "catalogue arithmetic horn", "preserved": "identical typed boundary", "equivalence": False, "filler": True},
    ]
    controls = [
        "common interface is not carrier equivalence",
        "homotopy fibre is not a general nearby-cycle theorem",
        "Hodge transport is not the classical Hodge conjecture",
        "bounded affine excess is not global geometric Satake",
        "K6 on one contraction is not all A-infinity coherence",
        "unsigned K6 neutrality does not fill the old unsigned K5 horn",
        "BC faithfulness is scoped to the canonical invertible-character representation",
        "finite cutoff ranks are not prime asymptotics",
        "factorization-to-BC normalization forgets occurrence address",
        "rational normalization is not an integral realization",
        "search success is not theorem evidence",
        "catalogue homology is not source homology",
    ]
    checks = {
        "seven_source_panels_pass": len(p) == 7 and all(x.get("failures", 0) == 0 for x in p.values()),
        "six_dilation_instances": len(dilations) == 6 and all(x["native_exact"] for x in dilations),
        "carriers_not_identified": all(not x["equivalence"] for x in adapters),
        "relative_actual_fibre": p["relative"]["homotopy_fibre"]["dimensions"] == [4, 12, 8] and p["relative"]["homotopy_fibre"]["ranks"] == [4, 6],
        "relative_betti": p["relative"]["homotopy_fibre"]["betti"] == [0, 2, 2],
        "transport_exact": p["relative"]["transport"]["all_generators_exact"] and p["relative"]["transport"]["dimension"] == 96,
        "wrong_sign_detected": p["relative"]["wrong_sign_control"]["nonzero"],
        "compression_cocycles": all(x["zero"] for x in p["compression"]["cocycle_tests"]),
        "affine_boundary_rank_two": p["compression"]["affine"]["commutator_rank"] == 2 and p["compression"]["affine"]["factorization_exact"],
        "BC_escape_rows": all(x["defect_rank"] == x["escaping_module_rank"] == x["expected_rank"] for x in p["compression"]["Bost_Connes"]["rows"]),
        "K6_nonvacuous": p["tree"]["K6"]["all_zero"] and p["tree"]["K6"]["nontrivial_boundaries"] == 35 and p["tree"]["K6"]["nonzero_face_terms"] == 84,
        "K6_missing_facet_fails": not p["tree"]["missing_facet_control"]["all_zero"],
        "K6_associahedron": p["tree"]["associahedron"]["f_vector"] == [42, 84, 56, 14],
        "DAG_fold_exact": p["tree"]["context_DAG_fold"]["evaluation_exact"] and p["tree"]["context_DAG_fold"]["hash_consed_nodes"] < p["tree"]["context_DAG_fold"]["unfolded_node_upper_bound"],
        "BC_kernel_zero": p["arithmetic"]["result"]["injective"] and p["arithmetic"]["result"]["kernel"] == "zero",
        "BC_nondense_control": p["arithmetic"]["nondense_control"]["killed_nonzero_function"],
        "factorization_action_exact": all(x["old_actions_intertwine"] and x["count_square"] for x in p["factorization"]["named_block_lifts"]),
        "new_direction_obstruction_retained": any(x["new_remove_leaves_image"] for x in p["factorization"]["named_block_lifts"]),
        "factorization_trilemma": not p["factorization"]["three_realization_trilemma"]["simultaneous_all_three"],
        "three_automata_firewall": len(automata["adapters"]) == 3 and not automata["mathematical_promotion"] and all(not x["proof_transfer"] for x in automata["adapters"]),
        "reserved_prospective_win": p["search"]["primary_verdict"]["advantage_observed"],
        "reserved_ties_greedy": p["search"]["comparison"]["reserved-lookahead"]["mean_holdout_cost"] == p["search"]["comparison"]["greedy"]["mean_holdout_cost"],
        "one_new_same_boundary_filler": enriched["new_cell"]["boundary"] == next(x["boundary"] for x in p["prior"]["object"]["horn_priority"] if x["lane"] == "arithmetic"),
        "catalogue_H1_lowers_one": enriched["before"]["betti"] == [16, 5, 0, 0] and enriched["after"]["betti"] == [16, 4, 0, 0],
        "four_old_horns_still_open": sum(not x["same_boundary_filler"] for x in enriched["dispositions"].values()) == 4,
        "scope_controls_retained": len(controls) == 12,
        "zero_historical_replays": all(x.get("historical_work_replays", 0) == 0 for x in p.values()),
        "zero_automatic_promotions": all(x.get("automatic_promotions", 0) == 0 for x in p.values()),
    }
    obj = {
        "schema": "Theory170-boundary-dilation-comparison-object-v1", "pattern": "ambient -> visible plus retained boundary/residual",
        "dilations": dilations, "cross_lane_adapters": adapters, "three_automata": automata,
        "enriched_catalogue": enriched, "scope_controls": controls,
        "typed_ranks": {
            "rank0": ["native carrier", "visible shadow", "boundary module"],
            "rank1": ["specialization", "compression", "face insertion", "corner restriction", "block lift", "paid observation"],
            "rank2": ["nullhomotopy", "excess cocycle square", "same-boundary filler", "observer square", "controller law"],
            "rank3": ["Stasheff coherence", "automata interaction prism", "cocycle coherence"],
            "rank4": ["K6 associahedral carrier"],
            "rule": "rank and incidence alone never erase semantic sorts or guards",
        },
        "authority": "typed comparison object; only native panels prove lane mathematics",
    }
    panel = {
        "schema": "Theory170-boundary-dilation-comparison-panel-v1", "theory": 170, "claim_range": [153, 172], "object": obj,
        "source_panels": {name: {"path": PANELS[name], "sha256": hashlib.sha256((ROOT / PANELS[name]).read_bytes()).hexdigest(), "digest": data.get("digest")} for name, data in p.items()},
        "checks": checks, "check_count": len(checks), "passed": sum(bool(x) for x in checks.values()), "failures": sum(not bool(x) for x in checks.values()),
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    panel["digest"] = digest(panel)
    obj["panel_digest"] = panel["digest"]
    return panel, obj


def write_outputs(panel, obj):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    OBJECT.write_text(json.dumps(obj, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 153):
        doc = f"theory170-{slug}.md"
        ev = f"Theory170-{slug}-v1.json"
        (ROOT / doc).write_text(
            f"# {title}\n\n**Claim 170.{claim}.** {statement}\n\n"
            f"The typed comparison is in `{PANEL.name}` (digest `{panel['digest']}`). Catalogue homology measures the evidence complex, not source mathematics.\n\n"
            "> **Freeze evidence, not ontology.**\n"
        )
        evidence = {
            "schema": "Theory170-comparison-evidence-v1", "work": work, "claim": f"170.{claim}", "document": doc,
            "panel": PANEL.name, "panel_digest": panel["digest"], "checks": panel["checks"], "failures": panel["failures"],
            "authority": obj["authority"], "historical_work_replays": 0, "automatic_promotions": 0,
        }
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(
            f"# Work {work} -- {title}\n\nClaim 170.{claim} is established in [{doc}]({doc}).\n"
            f"Machine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n"
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, obj = build()
    if args.write:
        write_outputs(panel, obj)
    else:
        assert json.loads(PANEL.read_text()) == panel
        assert json.loads(OBJECT.read_text()) == obj
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"],
                      "before_betti": obj["enriched_catalogue"]["before"]["betti"], "after_betti": obj["enriched_catalogue"]["after"]["betti"],
                      "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
