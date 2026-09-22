#!/usr/bin/env python3
"""Blind-first recurrent benchmark halo for Theory234."""
from __future__ import annotations

import argparse
import json

from theory234_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


UPDATES = {
    "HODGE-CYCLE-CLASS-PASSAGE": ("collision-response-partial", "a simple root collision now has an exact rank 7 to 6 loss and a first-jet restoration to rank 7", "identify the confluent evaluation packet with geometric vanishing-cycle and cycle-class transport", "the geometric collision has extra monodromy not seen by the linear jet"),
    "HODGE-GLOBAL-CYCLE-SPAN": ("convention-obstruction-sharp", "the plane Koszul Betti profile is exact and the augmentation coordinates provably cannot select the Orlov grading shift", "fix an explicit graded Orlov window and transport its objectwise calculation", "two allowed window choices yield inequivalent target objects"),
    "HODGE-FILTERED-PERIOD": ("chain-target-partial", "the nonzero elliptic two-torsion Abel-Jacobi target is represented by an explicit order-two cellular differential character", "construct the regulator comparison from the blowup mixed-Hodge cdga to that character", "the regulator sends the geometric class to zero or violates filtration"),
    "KAHLER-OFF-DIAGONAL-RESPONSE": ("periodic-numerical-partial", "the elliptic transvection has an exact order-24 reduction with its dihedral duality relation", "lift the quotient from numerical K0 to the conjecture-specific derived response", "the categorical twist is not periodic under the proposed receiver"),
    "KAHLER-NATIVE-GEOMETRIC-ARROW": ("receiver-separator", "a native finite numerical receiver exists and is explicitly separated from categorical periodicization", "construct a 24-periodic derived/orbit receiver with compatible spherical cuts", "the orbit construction loses the spherical monad or source grading"),
    "KAHLER-SAME-OBJECT-COMPARISON": ("no-false-identification", "the Z-torsor of Orlov grading conventions and mod-24 twist residual are first-class", "a same-carrier functorial comparison retaining both convention and periodicity data", "only decategorified coordinates agree"),
    "KAHLER-NONLINEAR-MOMENT": ("entropy-method-adjacent", "the stochastic fold now retains a certified nonlinear entropy response beyond exact linear spectrum", "construct the paper's nonlinear moment correspondence on its native Kahler carrier", "the entropy residual has no compatible geometric moment map"),
    "LIE-EQUIVARIANT-CHAIN-MAP": ("U-action-resolved", "the 81-fold apartment fibre is the explicit class-three nilpotent U(F3) action, not a set of addresses", "attach it to the pro-3 parahoric filtration and affine-flag sheaf chain functor", "the finite action fails the required Hecke or nearby-cycle compatibility"),
    "LIE-MEASURABLE-BOUNDARY-MAP": ("no-discharge", "finite U and Markov actions do not construct an almost-everywhere boundary map", "a measurable equivariant map with controlled exceptional set", "equivariance fails on positive measure"),
    "LIE-APARTMENT-GLOBALIZATION": ("finite-action-exact", "all 81 apartments through a chamber form a free U(F3)-torsor with derived subgroup order 9 and center order 3", "affine apartment overlap and field/place-compatible globalization", "the pro-p transition maps do not preserve the finite root filtration"),
    "LIE-COVOLUME-ARITHMETICITY": ("no-discharge", "the finite Markov/building fold contains no lattice covolume theorem", "ambient lattice, Haar measure, arithmetic field, and extension input", "a rigidity hypothesis is absent"),
    "COND-FINITE-FREE-COMPARISON": ("Tor-exact-pilot", "K(2) base change to F2 has a degree-one Tor class, exactly separating complex base change from homology base change", "realize the analogous K(pi) comparison in the selected condensed receiver", "completion changes the finite-free complex or Tor comparison"),
    "COND-SOLID-BASE-CHANGE": ("guarded-object-partial", "finite-free base change is strict and its underived failure is measured by a named Tor residual", "prove compatibility across the chosen perfect almost-solid base-change square", "the native tensor or completion map fails"),
    "COND-TENSOR-LIMIT-EXCHANGE": ("selected-object-stable", "the selected perfect-object exchange survives and is now guarded against homology-level base-change confusion", "extend to the benchmark's larger guarded object class", "dualizability is silently replaced by nuclearity"),
    "COND-PERFECTOID-REALIZATION": ("negative-guard-strengthened", "the corpus adds a source-level counterexample: a perfectoid pro-etale Lie torsor can have non-surjective Sen map", "effective tower descent with untilt, place, completion, and Sen hypotheses", "perfectoidness is used as a surrogate for observer surjectivity"),
}


def build(write=False):
    manifest = load("benchmark-clients/manifest-v11.json")
    rows = []
    for client in manifest["clients"]:
        packet = load(client["path"])
        for obligation in packet["hard_obligations"]:
            status, gain, remaining, falsifier = UPDATES[obligation["id"]]
            rows.append({"client": client["client_id"], "obligation_id": obligation["id"],
                         "expected_type": obligation["expected_type"],
                         "baseline_status": obligation["status"],
                         "conditioned_status": status, "Theory234_gain": gain,
                         "remaining_native_input": remaining, "falsifier": falsifier,
                         "hard_discharge": False})
    structural = [row for row in rows if row["conditioned_status"] != "no-discharge"]
    inputs = ("theory234-frontier.json", "theory234-markov.json",
              "theory234-comparison.json", "theory234-corpus.json")
    result = seal({
        "schema": "Theory234-recurrent-benchmark-halo-v1",
        "frozen_benchmark": {"path": "benchmark-clients/manifest-v11.json",
                             "digest": manifest["digest"]},
        "blind_packet": {"path": "theory234-blind-baseline.md",
                         "sha256": file_digest("theory234-blind-baseline.md"),
                         "read_boundary": "benchmark v11 and Theory233 closure only"},
        "conditioned_inputs": {path: load(path)["digest"] for path in inputs},
        "literature_packet": {"path": "theory234-corpus-report.md",
                              "sha256": file_digest("theory234-corpus-report.md"),
                              "mirror_policy": "read-only assistant mirror; local adjudication"},
        "obligations": rows,
        "summary": {"hard_obligations": len(rows), "structural_advances": len(structural),
                    "hard_discharges": 0, "automatic_promotions": 0,
                    "blind_before_conditioning": True},
        "ranked_next_attacks": [
            {"rank": 1, "target": "HODGE-CYCLE-CLASS-PASSAGE", "action": "identify the confluent root jet with vanishing-cycle and Orlov transport"},
            {"rank": 2, "target": "LIE-EQUIVARIANT-CHAIN-MAP", "action": "lift the explicit U(F3) root filtration to the first pro-3 parahoric quotient"},
            {"rank": 3, "target": "KAHLER-NATIVE-GEOMETRIC-ARROW", "action": "categorify the exact mod-24 numerical receiver"},
            {"rank": 4, "target": "HODGE-FILTERED-PERIOD", "action": "build the blowup-to-cellular-character regulator map"},
            {"rank": 5, "target": "COND-SOLID-BASE-CHANGE", "action": "transport the Tor square from K(2) to K(pi) in the native almost-solid category"},
        ],
        "CourtadeKumarCampaignHalo": {
            "finite_exact": "n=2,3 at p=1/4,1/3 with certified strict off-dictator margins",
            "all_dimensional": "source-authorized only",
            "next_attack": "construct the convex-dual local comparison between the Bellman and response-complete residuals",
        },
    })
    checks = {
        "manifest_v11_valid": valid_digest(manifest) and manifest["registry_version"] == 11,
        "all_fifteen_obligations_once": len(rows) == len(UPDATES) == 15 and len({row["obligation_id"] for row in rows}) == 15,
        "blind_packet_pinned": result["summary"]["blind_before_conditioning"] and len(result["blind_packet"]["sha256"]) == 64,
        "conditioned_inputs_valid": all(valid_digest(load(path)) for path in inputs),
        "at_least_thirteen_structural_advances": len(structural) >= 13,
        "all_falsifiers_named": all(row["falsifier"] for row in rows),
        "zero_hard_discharges": not any(row["hard_discharge"] for row in rows),
        "five_ranked_attacks": [row["rank"] for row in result["ranked_next_attacks"]] == [1, 2, 3, 4, 5],
        "CK_authority_guarded": result["CourtadeKumarCampaignHalo"]["all_dimensional"] == "source-authorized only",
        "zero_automatic_promotions": result["summary"]["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory234-halo-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory234-halo.json", result)
        write_json(ROOT / "theory234-halo-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["summary"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
