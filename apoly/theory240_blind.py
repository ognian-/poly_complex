#!/usr/bin/env python3
"""Freeze the pre-corpus blind halo, Hodge attacker, and skeptic packets."""
from __future__ import annotations

import argparse
import json

from theory240_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    parent = load("benchmark-clients/manifest-v17.json")
    result = seal({
        "schema": "Theory240-blind-wall-crossing-packet-v1",
        "baseline_commit": "6f5a36f7a77b187094e799a034965b8377324c81",
        "blind_input_registry_digest": parent["digest"],
        "corpus_forbidden": True,
        "roles": {
            "halo_sentinel": "all four clients inspected; only classical Hodge has a direct typed trigger",
            "Hodge_attacker": "instantiated the Theory122 collision transport at (d,m)=(8,2) and identified a rank-49 algebraic vanishing packet",
            "skeptic": "rejected the total-A1, rank-one, untyped-specialization, Hilbert-properness, relative-Orlov, and higher-Chow degree shortcuts",
        },
        "decisive_correction": {
            "root_cover": "u^2=t is an A1 collision of two root labels",
            "fourfold_local_model": "x^2+y1^8+y2^8+y3^8+y4^8=t",
            "Milnor_number": 2401,
            "primitive_address_change": [343, 294],
            "lost_anti_invariant_rank": 49,
            "minus_one_spectrum_bands": {"4": 35, "12": 231, "20": 35},
            "algebraic_packet_position": "49 dimensions inside the 231-dimensional middle band",
            "correct_comparison_shape": "invariant ordinary-Chow square plus a rank-49 anti-invariant vanishing residual",
        },
        "ranked_inputs": [
            {"id": "SameCollisionLMHSInstantiation", "rank": 1, "blind_status": "nearly executable with mixed exact/source authority"},
            {"id": "RelativeChowSpecialization", "rank": 2, "blind_status": "explicit sublattice executable; full square falsified and must carry a residual"},
            {"id": "GlobalOrlovFamily", "rank": 3, "blind_status": "relative Koszul precursor exists; family functor and ch2 comparison remain open"},
            {"id": "AdmissibleHigherChowCycle", "rank": 4, "blind_status": "exceptional precycle suggested; degree, tame-symbol, admissibility, and regulator debts remain"},
            {"id": "ProperRelativeCycleCorrespondence", "rank": 5, "blind_status": "local proper closure exists; the codimension-36 full-moduli wall remains"},
        ],
        "receiver_cube": [
            "CH^2(X_0)", "H^4(X_0)", "IH^4(X_0)",
            "H^4_near(X_t)", "H^4_van(X_0)",
        ],
        "higher_Chow_degree_guard": {
            "regulator": "CH^p(X,n) -> H_D^(2p-n)(X,Q(p))",
            "localization": "CH^q(X_eta,n) -> CH^(q-1)(X_0,n-1)",
            "consequence": "CH^2(X_eta,1) lands in CH^1(X_0); a boundary into CH^2(X_0) requires CH^3(X_eta,1)",
        },
        "hostile_controls": [
            "recompute the total local Milnor algebra and reject mu=1",
            "verify 343 to 294 and the rank-49 kernel before any jet repair",
            "separate cycle, Chow, ordinary, intersection, nearby, and vanishing receivers",
            "ordinary specialization to zero cannot erase a nonzero nearby packet without a residual",
            "Hilbert properness extends an existing family but cannot make a codimension-36 incidence component dominant",
            "a numerical matrix-factorization match is not a relative Orlov functor",
            "check both localization and regulator degrees for every higher-Chow proposal",
            "keep Q(2), F^2 to F^0, weight 4 to 0, and the (2 pi i)^2 convention explicit",
            "observer vanishing, free filling, native incidence filling, and native semantic filling remain distinct",
        ],
        "benchmark_halo": {
            "classical-Hodge": "deep prospective lane triggered; no obligation discharged",
            "categorical-Kahler": "no-op unless a native relative Orlov wall functor on the same carrier appears",
            "discrete-Lie": "no-op; no action groupoid or equivariant chain map",
            "condensed-perfectoid": "no-op; no completed finite-free tower or tensor-limit comparison",
        },
        "nonclaims": [
            "an A1 fourfold singularity or one-dimensional vanishing cohomology",
            "a rank-one collision loss or Hermite completion as Chow specialization",
            "that the 49 algebraic vectors exhaust the 301-dimensional minus-one eigenspace",
            "that Hilbert properness manufactures cycles on generic nonsplit octics",
            "that fibrewise matrix factorizations provide a relative Orlov equivalence",
            "that a closed precycle is an admissible nonzero regulator class",
            "benchmark discharge, global nonsplit spanning, or the classical Hodge conjecture",
        ],
        "automatic_promotions": 0,
    })
    checks = {
        "three_blind_roles": len(result["roles"]) == 3,
        "corpus_forbidden": result["corpus_forbidden"],
        "Milnor_2401": result["decisive_correction"]["Milnor_number"] == 2401,
        "ranks_343_294_49": result["decisive_correction"]["primitive_address_change"] == [343, 294] and result["decisive_correction"]["lost_anti_invariant_rank"] == 49,
        "five_ranked_inputs": len(result["ranked_inputs"]) == 5,
        "five_receivers": len(result["receiver_cube"]) == 5,
        "nine_hostiles": len(result["hostile_controls"]) == 9,
        "all_four_halo_clients": len(result["benchmark_halo"]) == 4,
        "only_Hodge_triggered": sum("triggered" in value for value in result["benchmark_halo"].values()) == 1,
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory240-blind-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory240-blind.json", result)
        write_json(ROOT / "theory240-blind-computation-panel.json", panel)
        (ROOT / "theory240-blind.md").write_text(
            "# Theory 240 blind wall-crossing packet\n\n"
            "Three independent pre-corpus roles agree that the root collision is not an A1 "
            "singularity of the fourfold.  The exact local carrier has Milnor number 2401, while "
            "the explicit primitive plane lattice changes from rank 343 to 294 and loses a "
            "rank-49 anti-invariant block.  The correct comparison target is therefore an "
            "invariant ordinary-Chow square together with a rank-49 vanishing residual.\n\n"
            "The blind halo triggers only the classical-Hodge client.  Categorical Kähler, "
            "discrete-Lie, and condensed-perfectoid remain honest no-ops until their named typed "
            "interfaces appear.  No literature was inspected and no claim was promoted.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "Milnor": result["decisive_correction"]["Milnor_number"],
        "lost_rank": result["decisive_correction"]["lost_anti_invariant_rank"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
