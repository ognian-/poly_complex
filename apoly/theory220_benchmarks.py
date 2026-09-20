#!/usr/bin/env python3
"""Observer/formal/native benchmark halo across five mature lineages."""
from __future__ import annotations

import argparse
import json

from theory220_common import ROOT, finalize_panel, load, seal, write_json


def rung(name, observer, formal, native, evidence, missing, scope):
    return {
        "lane": name,
        "observer": observer,
        "formal_filler": formal,
        "native_realization": native,
        "evidence": evidence,
        "native_missing": missing,
        "scope": scope,
    }


def build(write=False):
    parents = {
        "fold": load("theory220-fuss-fold.json")["digest"],
        "completion": load("theory220-completion.json")["digest"],
        "determinant": load("theory220-determinant.json")["digest"],
        "Hodge": load("theory192-scoped-hodge-cycle-client.json")["digest"],
        "Kahler": load("theory192-same-object-adapter.json")["digest"],
        "Lie": load("theory199-superrigidity-filler-separation.json")["digest"],
    }
    rows = [
        rung("finite-annular-pairing-receiver", "loop/identity trace laws pass",
             "action-groupoid algebra and residual-complete ternary fold exist",
             "positive normal trace and finite von Neumann closure constructed",
             ["theory220-fuss-fold.json", "theory220-completion.json"],
             ["full Fuss planar action", "Bisch--Jones standard-invariant comparison"],
             "native only in the finite alternating-pairing receiver"),
        rung("classical-Hodge-divisor-sector", "selected rational Hodge class is addressed",
             "a scoped boundary-divisor/Chow lift is constructed",
             "native for the frozen Mbar_0,8 divisor client only",
             ["theory192-scoped-hodge-cycle-client.json"],
             ["general cycle-class surjectivity", "higher-codimension Chow lift"],
             "does not prove the classical Hodge conjecture"),
        rung("categorical-Kahler", "same-object response and polarization observers align",
             "adapter square and residual object are explicit",
             "open for the paper's general categorical conjectures",
             ["theory192-same-object-adapter.json"],
             ["off-diagonal response", "nonlinear moment correspondence", "global native comparison"],
             "response equality is not categorical equivalence"),
        rung("discrete-Lie-superrigidity", "Cartan and overlap defects are typed",
             "A2 apartment horns and formal building fillers are addressed",
             "open until a measurable global building map induces an ambient homomorphism",
             ["theory199-superrigidity-filler-separation.json"],
             ["measurable boundary map", "apartment globalization", "algebraic extension theorem"],
             "small or vanishing local defect alone is not superrigidity"),
        rung("spectral-Fox-determinant", "heat, Mellin, zeta and log moments agree",
             "midpoint atomic determinant tower converges with an explicit bound",
             "native reduced determinant is constructed for the compact uniform client",
             ["theory219-nonatomic.json", "theory220-determinant.json"],
             ["degreewise closed Hilbert-chain Laplacians", "alternating L2-torsion sum"],
             "determinant completion is not L2 torsion"),
    ]
    separators = [
        {"source": "finite-annular-pairing-receiver", "target": "Fuss standard invariant",
         "reason": "residual reconstruction and finite completion omit the full planar tangle action"},
        {"source": "classical-Hodge-divisor-sector", "target": "general classical Hodge",
         "reason": "one native divisor lift does not provide higher-codimension surjectivity"},
        {"source": "categorical-Kahler", "target": "native categorical equivalence",
         "reason": "observer agreement does not create the missing comparison morphism"},
        {"source": "discrete-Lie-superrigidity", "target": "ambient representation",
         "reason": "formal apartment fillers need measurable and algebraic globalization"},
        {"source": "spectral-Fox-determinant", "target": "L2 torsion",
         "reason": "a single reduced determinant is not a degreewise Hilbert-chain invariant"},
    ]
    result = seal({
        "schema": "Theory220-native-receiver-benchmark-halo-v1",
        "parents": parents, "ladders": rows, "cross_lane_separators": separators,
        "common_theorem": (
            "Observer vanishing, existence of a formal filler, and native realization are three "
            "distinct typed predicates. No arrow between them is admitted without receiver-specific data."),
        "positive_native_controls": ["finite-annular-pairing-receiver",
                                     "classical-Hodge-divisor-sector",
                                     "spectral-Fox-determinant"],
        "open_native_controls": ["categorical-Kahler", "discrete-Lie-superrigidity"],
        "search_use": "calibrated benchmark halo with positive, conditional, and hostile endpoints",
        "authority": "cross-client synthesis; each rung inherits authority from named evidence",
        "automatic_promotions": 0,
    })
    checks = {
        "five_lanes": len(rows) == 5,
        "all_three_rungs_named": all(row["observer"] and row["formal_filler"] and row["native_realization"]
                                     for row in rows),
        "all_native_debt_explicit": all(row["native_missing"] for row in rows),
        "five_separators": len(separators) == 5,
        "positive_and_open_controls": len(result["positive_native_controls"]) == 3
                                      and len(result["open_native_controls"]) == 2,
        "all_evidence_exists": all((ROOT / path).exists() for row in rows for path in row["evidence"]),
        "no_universal_promotion": "No arrow" in result["common_theorem"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory220-native-receiver-benchmark-halo-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory220-benchmarks.json", result)
        write_json(ROOT / "theory220-benchmarks-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "lanes": [row["lane"] for row in result["ladders"]],
                      "native_controls": result["positive_native_controls"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
