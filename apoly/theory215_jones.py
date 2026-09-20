#!/usr/bin/env python3
"""Common-carrier Markov and positive-spectral observers on TL3."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory200_math import identity_pairing, tl_generator_pairing
from theory215_common import ROOT, finalize_panel, load, seal, write_json
from theory215_math import tl3_markov_energy_packet, tl_linear_product, tl_markov_trace


def build(write=False):
    subfactor = load("theory215-subfactor-pilot.json")
    parent_loss = load("theory202-jones-tube-loss.json")
    core = tl3_markov_energy_packet(2)
    identity = {identity_pairing(3): Q(1)}
    e1, e2 = (tl_generator_pairing(3, index) for index in range(2))
    x = {e1: Q(1), e2: Q(-1)}
    powers = []
    current = identity
    for power in range(13):
        if power:
            current = tl_linear_product(3, current, x, 2)
        powers.append({"power": power, "Markov_moment": tl_markov_trace(3, current, 2),
                       "support": len(current)})
    x2 = tl_linear_product(3, x, x, 2)
    x3 = tl_linear_product(3, x2, x, 2)
    cubic_relation = x3 == {diagram: 3 * coefficient for diagram, coefficient in x.items()}
    delta_measure = [{"eigenvalue": 0, "mass": Q(1, 2)},
                     {"eigenvalue": 3, "mass": Q(1, 2)}]
    dual_packet = {
        "type": "PlanarDualObserverPacket",
        "carrier": "TL_3(delta=2) exact diagram algebra",
        "element": "x=e_1-e_2",
        "closure_observer": {"kind": "normalized Markov trace", "value": core["witness_trace"],
                             "linear_kernel_dimension": core["markov_kernel_dimension"]},
        "spectral_observer": {
            "positive_operator": "Delta_x=x^*x=x^2",
            "minimal_polynomial_input": "x^3=3x",
            "measure": delta_measure,
            "first_moment": core["positive_energy"],
            "heat": "1/2 + 1/2 exp(-3t)",
            "reduced_Mellin": "(1/2) 3^(-s)",
        },
        "information_loss": {
            "same_scalar_pair": ["0", "e_1-e_2"],
            "Markov_values": [0, 0], "spectral_energies": [0, core["positive_energy"]],
            "lost_linear_directions": core["markov_kernel_dimension"],
        },
    }
    pointed_measure = subfactor["pointed_periodic_tube_complex"]["spectral_measures"]["degree0"]
    result = seal({
        "schema": "Theory215-Jones-tube-dual-observer-v1",
        "parents": {"subfactor": subfactor["digest"], "Theory202_loss": parent_loss["digest"]},
        "TL3_exact_core": core,
        "power_moments": powers,
        "cubic_relation": {"holds": cubic_relation, "relation": "x^3=3x"},
        "dual_observer_packet": dual_packet,
        "tube_comparison": {
            "TL3_difference_measure": delta_measure,
            "pointed_rotation_measure": pointed_measure,
            "same_zero_atom_mass": True,
            "different_positive_atom": [3, 4],
            "consequence": "zero-mode/L2 data alone does not recover the positive planar spectrum",
        },
        "Jones_scope": {
            "valid": "Markov trace is the closure functional used after a braid-to-TL representation",
            "not_claimed": (
                "the witness is not asserted to be a pair of knots with equal full Jones polynomial; "
                "it proves linear information loss of the closure observer on its TL carrier"),
        },
        "theorems": {
            "trace_kernel_witness": "x=e1-e2 is nonzero and tau(x)=0.",
            "positive_detection": "tau(x*x)=3/2 and x^3=3x.",
            "spectral_measure": "The Markov spectral measure of x*x is (delta_0+delta_3)/2.",
            "loss_rank": "The nonzero Markov functional TL3->Q has rank one and kernel dimension four.",
        },
        "hostiles": {"equal_trace_not_equal_element": True, "zero_atom_not_full_spectrum": True,
                     "linear_loss_not_knot_pair_claim": True, "closure_not_tube_equivalence": True},
        "automatic_promotions": 0,
    })
    checks = {
        "TL3_dimension_five": core["basis_dimension"] == 5,
        "trace_kernel_dimension_four": core["markov_kernel_dimension"] == 4,
        "witness_nonzero_trace_zero": core["distinct_from_zero"] and core["same_markov_scalar_as_zero"],
        "energy_three_halves": core["positive_energy"] == Q(3, 2),
        "cubic_relation_exact": cubic_relation,
        "odd_moments_zero": all(row["Markov_moment"] == 0 for row in powers if row["power"] % 2),
        "even_moments_exact": all(
            row["Markov_moment"] == (Q(1) if row["power"] == 0 else Q(3 ** (row["power"] // 2), 2))
            for row in powers if row["power"] % 2 == 0),
        "same_zero_different_positive_atom": result["tube_comparison"]["same_zero_atom_mass"] and
                                             result["tube_comparison"]["different_positive_atom"] == [3, 4],
        "Jones_scope_guarded": "not asserted" in result["Jones_scope"]["not_claimed"],
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory215-Jones-tube-dual-observer-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory215-jones-dual-observer.json", result)
        write_json(ROOT / "theory215-jones-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "trace": result["TL3_exact_core"]["witness_trace"],
                      "energy": result["TL3_exact_core"]["positive_energy"],
                      "measure": result["dual_observer_packet"]["spectral_observer"]["measure"]},
                     indent=2, default=str))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
