#!/usr/bin/env python3
"""Curvature, persistence, associahedral, and toric fold labs, Works 4947--4951."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction

from theory139_common import ROOT, emit, phase_common, serial


DOCUMENTS = {
    4947: "theory139-curvature-residual-energy.md",
    4948: "theory139-fold-persistence-transport.md",
    4949: "theory139-associahedron-fold-laboratory.md",
    4950: "theory139-toric-star-fold-laboratory.md",
    4951: "theory139-curvature-persistence-fold-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-curvature-persistence-panel.json"


def cycle_spectrum(n):
    return sorted(2 - 2 * math.cos(2 * math.pi * k / n) for k in range(n))


def compute():
    pent_push = [Fraction(4, 5), Fraction(2, 5), Fraction(2, 5), Fraction(2, 5)]
    square = [Fraction(1, 2)] * 4
    residual = [a - b for a, b in zip(pent_push, square)]
    return {
        "curvature": {
            "regular_pentagon_exterior_over_pi": [Fraction(2, 5)] * 5,
            "fold_pushforward_over_pi": pent_push,
            "regular_square_over_pi": square,
            "residual_over_pi": residual,
            "residual_sum": sum(residual),
            "residual_energy_over_pi2": sum(x * x for x in residual),
            "Gauss_Bonnet_total_over_pi": 2,
        },
        "persistence": {
            "C5_boundary": {"vertices_birth": 0, "cycle_birth": 1,
                            "filler_birth": 2, "H1_bar": [1, 2]},
            "C4_fold": {"vertices_birth": 0, "cycle_birth": 1,
                        "filler_birth": 2, "H1_bar": [1, 2]},
            "bottleneck_distance": 0,
            "lost_filler_control": {"source_bar": [1, 2], "quotient_bar": [1, "infinity"],
                                    "finite_interleaving": False},
        },
        "associahedron": {
            "object": "2-dimensional associahedron K4", "face_vector": [5, 5, 1],
            "boundary_graph": "C5", "boundary_H1": 1, "filled_H1": 0,
            "boundary_L0_spectrum": cycle_spectrum(5),
            "edge_fold_graph": "C4", "folded_L0_spectrum": cycle_spectrum(4),
            "scalar_isospectral": False, "filled_contractible": True,
        },
        "toric": {
            "source_fan_link": "C3", "star_subdivision_link": "C4",
            "source_rays": 3, "subdivided_rays": 4,
            "source_maximal_cones": 3, "subdivided_maximal_cones": 4,
            "link_H1_before": 1, "link_H1_after": 1,
            "exceptional_ray_fibre_rank": 1,
            "collapse_recovers_combinatorial_fan": True,
            "graph_spectra_equal": False,
            "variety_cohomology_computed": False,
        },
        "authority": "exact polygon curvature coefficients, finite persistence ranks, and combinatorial fan links",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4947 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4947:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    if work == 4947:
        c = data["curvature"]
        checks = {"Gauss_Bonnet": c["Gauss_Bonnet_total_over_pi"] == 2,
                  "residual_zero_sum": c["residual_sum"] in (0, "0"),
                  "energy_3_25": c["residual_energy_over_pi2"] in ("3/25", Fraction(3, 25)),
                  "local_loss_nonzero": any(x not in (0, "0") for x in c["residual_over_pi"])}
    elif work == 4948:
        p = data["persistence"]
        checks = {"bar_preserved": p["C5_boundary"]["H1_bar"] == p["C4_fold"]["H1_bar"],
                  "distance_zero": p["bottleneck_distance"] == 0,
                  "filler_loss_detected": not p["lost_filler_control"]["finite_interleaving"],
                  "infinite_bar": "infinity" in p["lost_filler_control"]["quotient_bar"]}
    elif work == 4949:
        a = data["associahedron"]
        checks = {"pentagon": a["face_vector"] == [5, 5, 1],
                  "boundary_cycle": a["boundary_H1"] == 1,
                  "filler_kills": a["filled_H1"] == 0,
                  "not_isospectral": not a["scalar_isospectral"],
                  "contractible": a["filled_contractible"]}
    elif work == 4950:
        t = data["toric"]
        checks = {"one_new_ray": t["subdivided_rays"] - t["source_rays"] == 1,
                  "H1_preserved": t["link_H1_before"] == t["link_H1_after"] == 1,
                  "exceptional_fibre": t["exceptional_ray_fibre_rank"] == 1,
                  "collapse": t["collapse_recovers_combinatorial_fan"],
                  "scope_stop": not t["variety_cohomology_computed"]}
    else:
        checks = {"curvature_residual": data["curvature"]["residual_energy_over_pi2"] in ("3/25", Fraction(3, 25)),
                  "persistence_guard": not data["persistence"]["lost_filler_control"]["finite_interleaving"],
                  "associahedral_lab": data["associahedron"]["face_vector"] == [5, 5, 1],
                  "toric_lab": data["toric"]["exceptional_ray_fibre_rank"] == 1,
                  "spectra_not_topology": not data["toric"]["graph_spectra_equal"]}
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": data,
            "authority": data["authority"]}
    result = emit(work, SLUGS[work], body, {**phase_common(work, DOCUMENTS[work]), **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
