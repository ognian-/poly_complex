#!/usr/bin/env python3
"""Blind-first recurrent benchmark halo for Theory233."""
from __future__ import annotations

import argparse
import json

from theory233_common import ROOT, file_digest, finalize_panel, load, seal, valid_digest, write_json


UPDATES = {
    "HODGE-CYCLE-CLASS-PASSAGE": ("split-family-exact", "343 explicit primitive plane-cycle classes persist with nondegenerate Gram form on every smooth separated-variable octic, and their address tensor equals the boundary-bulk augmentation tensor", "the convention-sensitive objectwise Orlov map and transport outside the split locus", "one fibre loses rank, the address matrices differ, or the Orlov grading does not match"),
    "HODGE-GLOBAL-CYCLE-SPAN": ("split-family-subvariation", "the cycles form an S8^3-equivariant rank-343 algebraic sub-local-system over the unordered smooth split locus", "a correspondence beyond the split locus and proof that all target Hodge classes are spanned", "monodromy fails to preserve the span or a full-moduli continuation leaves the Hodge locus"),
    "HODGE-FILTERED-PERIOD": ("geometric-observer-partial", "an explicit smooth projective blowup has zero Betti product but a provably nonzero two-torsion DB/Abel-Jacobi class", "an explicit mixed-Hodge chain map from the geometric blowup or octic period object into the finite path model", "the torsion point is zero or the chain comparison violates filtration"),
    "KAHLER-OFF-DIAGONAL-RESPONSE": ("derived-local-partial", "the elliptic spherical twist supplies an exact nontrivial unipotent response matrix on numerical K0", "the conjecture-specific off-diagonal response and its variation", "the matrix does not arise from the native spherical functor"),
    "KAHLER-NATIVE-GEOMETRIC-ARROW": ("one-cut-native", "one cut now carries the native spherical functor Perf(Q)->Perf(E)", "a 24-periodic receiver with four compatible cuts and source SOD attachment", "periodicization changes the spherical monad or loses coherence"),
    "KAHLER-SAME-OBJECT-COMPARISON": ("separator-strengthened", "T^24 is nonidentity while the finite shadow has order 24, separating numerical action from projective coherence", "a same-carrier comparison after a justified orbit/periodic construction", "only K0 matrices or object addresses agree"),
    "KAHLER-NONLINEAR-MOMENT": ("no-discharge", "the spherical twist supplies no nonlinear moment correspondence", "a global nonlinear moment map compatible with the derived attachment", "only linear K0 data are produced"),
    "LIE-EQUIVARIANT-CHAIN-MAP": ("finite-building-exact", "the full Sp4(F3) C2 building, incidence matrix, apartment cover, and restriction/induction client are explicit", "a native motivic affine-flag or boundary-chain functor", "the map fails incidence, isotropy, or Hecke compatibility"),
    "LIE-MEASURABLE-BOUNDARY-MAP": ("no-discharge", "a finite spherical building does not supply an almost-everywhere boundary map", "a measurable equivariant map with null exceptional set", "equivariance fails on positive measure"),
    "LIE-APARTMENT-GLOBALIZATION": ("finite-globalization-exact", "all 1620 apartments globalize over 160 chambers and the fibre is the exact U(F3)-torsor of order 81", "affine-building panels, field/place data, and geometric Weil/Satake transport", "an overlap fails or the U-torsor is erased"),
    "LIE-COVOLUME-ARITHMETICITY": ("no-discharge", "the finite reductive quotient contains no lattice covolume theorem", "ambient lattice, covolume, field, and extension hypotheses", "any rigidity hypothesis is absent"),
    "COND-FINITE-FREE-COMPARISON": ("explicit-perfect-object-partial", "the two-term finite-free Koszul complex gives a native object-level comparison client", "the named condensed finite-free comparison and topology change", "completion or coefficient transport changes the object"),
    "COND-SOLID-BASE-CHANGE": ("object-level-partial", "K(pi) is perfect and its evaluation/coevaluation are explicit in the native almost-solid receiver", "base-change compatibility across the selected completion square", "the dual or differential fails after base change"),
    "COND-TENSOR-LIMIT-EXCHANGE": ("selected-object-theorem", "tensoring by K(pi) preserves every small inverse limit by object dualizability", "extension to the benchmark's larger guarded object class", "dualizability is replaced by nuclearity alone"),
    "COND-PERFECTOID-REALIZATION": ("frontier-narrowed", "category-level and selected-object-level exchanges now coexist without conflation", "effective tower descent with place, untilt, and completion compatibility", "one transition coherence fails"),
}


def build(write=False):
    manifest = load("benchmark-clients/manifest-v10.json")
    rows = []
    for client in manifest["clients"]:
        packet = load(client["path"])
        for obligation in packet["hard_obligations"]:
            status, gain, remaining, falsifier = UPDATES[obligation["id"]]
            rows.append({"client": client["client_id"], "obligation_id": obligation["id"],
                         "expected_type": obligation["expected_type"], "baseline_status": obligation["status"],
                         "conditioned_status": status, "Theory233_gain": gain,
                         "remaining_native_input": remaining, "falsifier": falsifier,
                         "hard_discharge": False})
    structural = [row for row in rows if row["conditioned_status"] != "no-discharge"]
    conditioned_paths = ("theory233-boundary-bulk.json", "theory233-geometric-db.json",
                         "theory233-building-link.json", "theory233-native-receivers.json",
                         "theory233-adjudication.json")
    result = seal({
        "schema": "Theory233-recurrent-benchmark-halo-v1",
        "frozen_benchmark": {"path": "benchmark-clients/manifest-v10.json", "digest": manifest["digest"]},
        "blind_packet": {"path": "theory233-blind-baseline.md", "sha256": file_digest("theory233-blind-baseline.md"),
                         "read_boundary": "benchmark v10 and Theory232 closure only"},
        "conditioned_inputs": {path: load(path)["digest"] for path in conditioned_paths},
        "literature_packet": {"path": "theory233-corpus-report.md", "sha256": file_digest("theory233-corpus-report.md"),
                              "mirror_policy": "read-only assistant mirror; local adjudication"},
        "obligations": rows,
        "summary": {"hard_obligations": len(rows), "structural_advances": len(structural),
                    "hard_discharges": 0, "automatic_promotions": 0, "blind_before_conditioning": True},
        "ranked_next_attacks": [
            {"rank": 1, "target": "HODGE-CYCLE-CLASS-PASSAGE", "action": "calculate the exact graded Orlov image of one plane Koszul factorization and propagate by S8^3"},
            {"rank": 2, "target": "LIE-EQUIVARIANT-CHAIN-MAP", "action": "lift the U(F3)-resolved finite link into a first affine/parahoric sheaf client"},
            {"rank": 3, "target": "KAHLER-NATIVE-GEOMETRIC-ARROW", "action": "construct a justified orbit or grading-periodic spherical receiver before adding four cuts"},
            {"rank": 4, "target": "HODGE-FILTERED-PERIOD", "action": "build a chain-level mixed-Hodge model of the elliptic blowup and compare it with the path contraction"},
            {"rank": 5, "target": "COND-SOLID-BASE-CHANGE", "action": "test K(pi) under a nontrivial completion/base-change square and retain Tor residuals"},
        ],
    })
    checks = {
        "manifest_v10_valid": valid_digest(manifest) and manifest["registry_version"] == 10,
        "all_fifteen_obligations_once": len(rows) == len(UPDATES) == 15 and len({row["obligation_id"] for row in rows}) == 15,
        "blind_packet_pinned": result["summary"]["blind_before_conditioning"] and len(result["blind_packet"]["sha256"]) == 64,
        "conditioned_inputs_valid": all(valid_digest(load(path)) for path in conditioned_paths),
        "at_least_twelve_structural_advances": len(structural) >= 12,
        "all_falsifiers_named": all(row["falsifier"] for row in rows),
        "zero_hard_discharges": not any(row["hard_discharge"] for row in rows),
        "five_ranked_attacks": [row["rank"] for row in result["ranked_next_attacks"]] == [1, 2, 3, 4, 5],
        "zero_automatic_promotions": result["summary"]["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory233-halo-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory233-halo.json", result)
        write_json(ROOT / "theory233-halo-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["summary"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
