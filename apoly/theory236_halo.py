#!/usr/bin/env python3
"""Conditioned four-client benchmark halo for Theory 236."""
from __future__ import annotations

import argparse
import json

from theory236_common import (ROOT, file_digest, finalize_panel, load, seal,
                              valid_digest, write_json)


UPDATES = {
    "HODGE-CYCLE-CLASS-PASSAGE": ("no-discharge", "the multiplicity-aware spectral client improves observer resolution but supplies no rational cycle-class map", "same-object rational cycle-class passage", "spectral equality persists without algebraic-cycle compatibility"),
    "HODGE-GLOBAL-CYCLE-SPAN": ("no-discharge", "no new algebraic cycle family is constructed", "a global spanning algebraic-cycle family", "the proposed family misses a primitive Hodge direction"),
    "HODGE-FILTERED-PERIOD": ("no-discharge", "the corpus adds filtration-sensitive candidates but no filtered period comparison", "coefficient-correct filtered period/nearby comparison", "the comparison fails a filtration or monodromy square"),
    "KAHLER-OFF-DIAGONAL-RESPONSE": ("higher-jet-local-strengthening", "Pascal deck actions give functorial response jets through order eight", "the actual off-diagonal response on the paper carrier", "one required off-diagonal matrix entry is absent or incompatible"),
    "KAHLER-NATIVE-GEOMETRIC-ARROW": ("tangent-gate-sharpened", "the policy tangent pilot distinguishes centered perturbations from native tangent directions", "a native geometric arrow with its monad and comparison data", "the arrow is only formal or violates the native tangent constraint"),
    "KAHLER-SAME-OBJECT-COMPARISON": ("no-discharge", "higher jets do not place the two constructions on one carrier", "a grading- and receiver-preserving same-object functor", "only decategorified coordinates agree"),
    "KAHLER-NONLINEAR-MOMENT": ("no-discharge", "no nonlinear moment correspondence is constructed", "the native nonlinear moment map and response comparison", "the proposed moment observer is not functorial on the carrier"),
    "LIE-EQUIVARIANT-CHAIN-MAP": ("second-congruence-stage-exact", "the positive-unipotent reduction U(Z/27) to U(Z/9) has exact order and fibre 81", "an incidence-, action-, stabilizer-, and augmentation-preserving affine-flag chain functor", "the functor erases two lifts in one congruence fibre or fails the boundary square"),
    "LIE-MEASURABLE-BOUNDARY-MAP": ("no-discharge", "finite congruence and automaton packets contain no measurable boundary map", "a measurable equivariant map with controlled exceptional set", "equivariance fails on positive measure"),
    "LIE-APARTMENT-GLOBALIZATION": ("residual-span-sharpened", "the closest parahoric source is now known to erase the first-congruence fibre", "a coefficient-correct span retaining all apartment overlaps and congruence local systems", "a shared panel or congruence fibre is identified incorrectly"),
    "LIE-COVOLUME-ARITHMETICITY": ("no-discharge", "no Haar covolume or ambient arithmeticity theorem is added", "ambient lattice, Haar measure, field, and rigidity extension", "a rank, lattice, or integrability hypothesis fails"),
    "COND-FINITE-FREE-COMPARISON": ("source-authorized-finite-free", "finite-free solid tensor comparison now matches the Z/27 rank-two by rank-three pilot", "instantiate the natural comparison on the full K(pi) complex", "the degree-one class is lost after the receiver map"),
    "COND-SOLID-BASE-CHANGE": ("correction-sensitive-trigger", "L-eta and two-sided derived-Tor guards now specify the missing completed square", "construct and commute the corrected derived square with the K(pi) Tor class", "omitting the correction changes cohomology or kills Tor_1"),
    "COND-TENSOR-LIMIT-EXCHANGE": ("unchanged-guarded", "finite-free underived comparison gives no arbitrary tensor-limit exchange", "a theorem with named completeness and nuclearity hypotheses", "tensor fails to commute with the selected inverse limit"),
    "COND-PERFECTOID-REALIZATION": ("unchanged-negative-guard", "no effective perfectoid tower descent is constructed", "untilt-, place-, completion-, and Sen-compatible descent", "the descent cocycle or Sen surjectivity fails"),
}


def build(write=False):
    manifest = load("benchmark-clients/manifest-v13.json")
    obligations = []
    for entry in manifest["clients"]:
        spec = load(entry["path"])
        for obligation in spec["hard_obligations"]:
            status, gain, remaining, falsifier = UPDATES[obligation["id"]]
            obligations.append({"client": spec["client_id"], "obligation_id": obligation["id"],
                                "expected_type": obligation["expected_type"],
                                "baseline_status": obligation["status"],
                                "conditioned_status": status, "Theory236_gain": gain,
                                "remaining_native_input": remaining, "falsifier": falsifier,
                                "hard_discharge": False})
    advances = [row for row in obligations if row["conditioned_status"] not in
                ("no-discharge", "unchanged-guarded", "unchanged-negative-guard")]
    attacks = [
        {"rank": 1, "client": "condensed-perfectoid", "target": "corrected derived K(pi) square", "trigger": "finite-free solid comparison and the L-eta correction are now both typed"},
        {"rank": 2, "client": "discrete-lie", "target": "congruence-residual affine-flag span", "trigger": "the second positive-unipotent stage and the exact erasure mechanism are both known"},
        {"rank": 3, "client": "categorical-kahler", "target": "off-diagonal response on the native carrier", "trigger": "higher response jets and a tangent validity gate are exact"},
        {"rank": 4, "client": "classical-hodge", "target": "multiplicity-aware filtered period observer", "trigger": "spectral multiplicity is now a demonstrated separator, though no cycle map exists"},
    ]
    result = seal({"schema": "Theory236-recurrent-benchmark-halo-v1",
                   "frozen_benchmark": {"path": "benchmark-clients/manifest-v13.json", "digest": manifest["digest"]},
                   "blind_packet": {"path": "theory236-blind-baseline.md", "sha256": file_digest("theory236-blind-baseline.md")},
                   "fresh_roles": ["paired Hodge/Kahler sentinel", "paired discrete-Lie/condensed sentinel", "blind exact mathematical scout", "blind ML skeptic"],
                   "conditioned_inputs": {path: load(path)["digest"] for path in
                                          ("theory236-response.json", "theory236-arithmetic.json", "theory236-dynamics.json", "theory236-corpus.json")},
                   "literature_packet": {"path": "theory236-corpus-report.md", "sha256": file_digest("theory236-corpus-report.md")},
                   "obligations": obligations, "ranked_deep_attacks": attacks,
                   "cross_client_synthesis": {"shared_gain": "higher response, congruence fibres, spectral multiplicity, and derived corrections now have exact local guards", "separator": "none supplies the benchmark's native global receiver", "grammar_request": "GuardedNativeComparison(local_packet, receiver, correction, hostile_projection)"},
                   "hard_discharges": 0, "automatic_promotions": 0})
    checks = {"manifest_v13_valid": valid_digest(manifest),
              "blind_packet_pinned": len(result["blind_packet"]["sha256"]) == 64,
              "four_fresh_roles": len(result["fresh_roles"]) == 4,
              "all_fifteen_obligations_once": len(obligations) == len({r["obligation_id"] for r in obligations}) == 15,
              "all_falsifiers_named": all(r["falsifier"] for r in obligations),
              "six_structural_advances": len(advances) == 6,
              "four_ranked_attacks": [r["rank"] for r in attacks] == [1, 2, 3, 4],
              "zero_hard_discharges": result["hard_discharges"] == 0,
              "zero_automatic_promotions": result["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": "Theory236-halo-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory236-halo.json", result)
        write_json(ROOT / "theory236-halo-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "obligations": len(result["obligations"]),
                      "advances": sum(r["conditioned_status"] not in ("no-discharge", "unchanged-guarded", "unchanged-negative-guard") for r in result["obligations"]),
                      "hard_discharges": result["hard_discharges"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
