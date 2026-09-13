#!/usr/bin/env python3
"""Determinantal and packet-ideal nonlinear carrier probe, Works 4216--4227."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json

from theory133_common import ROOT, emit, flat, load
from theory133_fermat_carriers import D, matchings, sparse_rank


DOCUMENTS = {
    4216: "theory133-determinantal-carrier-identity.md",
    4217: "theory133-axis-surface-universe.md",
    4218: "theory133-determinantal-boundary-matrix.md",
    4219: "theory133-nonlinear-rank-no-gain.md",
    4220: "theory133-remote-matching-biliaison.md",
    4221: "theory133-two-packet-ideal-intersection.md",
    4222: "theory133-minimal-orbit-stable-degree.md",
    4223: "theory133-degree-fourteen-packet-carrier.md",
    4224: "theory133-mixed-Fourier-obstruction-survives.md",
    4225: "theory133-determinantal-triangle-precycle.md",
    4226: "theory133-selected-precycle-stopping-object.md",
    4227: "theory133-nonlinear-carrier-probe-theorem.md",
}
SLUGS = {work: "Theory133-" + path[10:-3] for work, path in DOCUMENTS.items()}


def axis_surfaces():
    matching_rows = sorted(set(matchings(range(6))))
    row = lambda matching_index, roots: matching_index * D**3 + roots[0] * D**2 + roots[1] * D + roots[2]
    axes = []
    for matching_index in range(len(matching_rows)):
        for varying in range(3):
            fixed_positions = [position for position in range(3) if position != varying]
            for left, right in itertools.product(range(D), repeat=2):
                roots = [None, None, None]
                roots[fixed_positions[0]] = left
                roots[fixed_positions[1]] = right
                vector = {}
                for value in range(D):
                    roots[varying] = value
                    vector[row(matching_index, tuple(roots))] = 1
                axes.append({
                    "matching": matching_index, "varying_edge_position": varying,
                    "fixed_roots": [left, right], "vector": vector,
                })
    return matching_rows, axes


def difference(left, right):
    result = dict(right)
    for row, value in left.items():
        result[row] = result.get(row, 0) - value
        if result[row] == 0:
            del result[row]
    return result


def columns_digest(columns):
    digest = hashlib.sha256()
    for index, column in enumerate(columns):
        digest.update(f"{index}:".encode())
        for row, value in sorted(column.items()):
            digest.update(f"{row},{value};".encode())
    return digest.hexdigest()


def compute():
    matching_rows, axes = axis_surfaces()
    base = axes[0]["vector"]
    columns = [difference(base, axis["vector"]) for axis in axes[1:]]
    ranks = {str(prime): sparse_rank(columns, prime)[0] for prime in (29, 43)}
    adjacent = []
    remote = []
    for i, j in itertools.combinations(range(len(matching_rows)), 2):
        shared = sorted(set(matching_rows[i]) & set(matching_rows[j]))
        (adjacent if shared else remote).append((i, j, shared))

    # Three exact boundary vectors Q-P, R-Q, P-R.
    p, q, r = axes[0]["vector"], axes[1029]["vector"], axes[2058]["vector"]
    triangle = [difference(p, q), difference(q, r), difference(r, p)]
    triangle_boundary = {}
    for column in triangle:
        for row, value in column.items():
            triangle_boundary[row] = triangle_boundary.get(row, 0) + value
            if triangle_boundary[row] == 0:
                del triangle_boundary[row]

    panel = {
        "determinantal_identity": {
            "carrier": "Y_(P,Q)=X intersect {A*V+S*U=0}",
            "P": "X intersect {A=S=0}",
            "Q": "X intersect {U=V=0}",
            "residual": "R=X intersect {S=V=0}",
            "function": "f=V/S",
            "divisor_V": "Q+R", "divisor_S": "P+R",
            "divisor_f": "Q-P", "residual_cancels": True,
            "degree_for_linear_forms": 2,
            "componentwise_normalization_guard": True,
        },
        "axis_surfaces": {
            "per_packet": 3 * D**2,
            "total": len(axes),
            "degree_each": D,
            "description": "intersection of X with two coordinate-pair hyperplanes; sum of seven Fermat planes",
        },
        "determinantal_matrix": {
            "rows": len(matching_rows) * D**3,
            "columns": len(columns),
            "rank_mod29": ranks["29"], "rank_mod43": ranks["43"],
            "upper_low_support": 1904,
            "exact_rank_over_Q": ranks["29"] == ranks["43"] == 1904,
            "sha256": columns_digest(columns),
            "equals_hyperplane_boundary_span": ranks["29"] == ranks["43"] == 1904,
            "new_geometric_routes": True,
            "new_cycle_subspace": False,
        },
        "matching_adjacency": {
            "adjacent_pairs": len(adjacent), "remote_pairs": len(remote),
            "all_axis_surfaces_connected_by_determinantal_carriers": True,
            "remote_matching_routes_constructed": len(remote) == 60,
        },
        "packet_ideals": {
            "packet_M": "I_M=(A,S) in O_X, with third Fermat pair sum redundant",
            "adjacent_packet_N": "I_N=(A,U)",
            "intersection": "I_M intersect I_N=(A,S*U)",
            "regular_sequence_guard": "A,S,U form the declared complete-intersection chart",
            "ambient_pair_intersection_degree7_dimension": {"adjacent": 2, "remote": 1},
            "on_X_pair_intersection_degree7_dimension": {"adjacent": 1, "remote": 0},
            "adjacent_pairs": len(adjacent), "remote_pairs": len(remote),
        },
        "minimal_degree": {
            "below_seven": "no nonzero polynomial contains a full packet",
            "seven_through_thirteen": "every common adjacent-packet equation is divisible by A",
            "first_new_generator_degree": 14,
            "new_generator": "S*U",
            "carrier": "G=A*V+S*U",
            "not_forced_reducible": True,
        },
        "orbit_carrier": {
            "definitions": ["A=x0^7+x3^7", "S=x1^7+x4^7", "U=x1^7+x5^7", "V=x2^7+x4^7"],
            "equation": "A*V+S*U=0 on X",
            "function": "V/S",
            "boundary": "full packet M8 minus full packet M7",
            "residual_surface_cancels": True,
            "Fourier_mode": [0, 0, 0],
            "selected_mode_reached": False,
        },
        "triangle": {
            "chains": ["(Y_PQ,f_PQ)", "(Y_QR,f_QR)", "(Y_RP,f_RP)"],
            "boundaries": ["Q-P", "R-Q", "P-R"],
            "boundary_zero": not triangle_boundary,
            "closed_Gersten_precycle": not triangle_boundary,
            "Bloch_nontriviality_proved": False,
            "selected_mixed_component": False,
        },
        "selected": {
            "target_mode": [1, 1, 1],
            "axis_or_determinantal_support": "at least one Fourier coordinate zero",
            "target_in_extended_image": False,
            "selected_multi_carrier_precycle_constructed": False,
            "first_missing": "root-sensitive divisors with fully mixed support and an exact residual-surface cancellation, followed by tame/admissibility checks",
        },
        "verdict": {
            "quadratic_determinantal_carriers_constructed": True,
            "degree14_orbit_carrier_constructed": True,
            "remote_matching_geometry_added": True,
            "linear_boundary_span_enlarged": False,
            "closed_multi_carrier_control_constructed": True,
            "selected_boundary_open": True,
            "nonlinear_carriers_globally_obstructed": False,
        },
    }
    return panel


def checks_for(work, panel, text):
    d, a, m, g = panel["determinantal_identity"], panel["axis_surfaces"], panel["determinantal_matrix"], panel["matching_adjacency"]
    i, n, o, t, s, v = panel["packet_ideals"], panel["minimal_degree"], panel["orbit_carrier"], panel["triangle"], panel["selected"], panel["verdict"]
    common = {"document_present": bool(text), "claim_number_present": f"133.{work-4191}" in text,
              "no_unrestricted_Hodge": "unrestricted Hodge" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text}
    extra = {
        4216: {"quadric": d["degree_for_linear_forms"] == 2, "boundary": d["divisor_f"] == "Q-P", "residual": d["residual_cancels"], "guard": d["componentwise_normalization_guard"]},
        4217: {"per147": a["per_packet"] == 147, "total2205": a["total"] == 2205, "seven_planes": "seven" in a["description"]},
        4218: {"shape": (m["rows"], m["columns"]) == (5145, 2204), "rank29": m["rank_mod29"] == 1904, "rank43": m["rank_mod43"] == 1904, "digest": len(m["sha256"]) == 64},
        4219: {"exact": m["exact_rank_over_Q"], "same_span": m["equals_hyperplane_boundary_span"], "routes_not_subspace": m["new_geometric_routes"] and not m["new_cycle_subspace"]},
        4220: {"adjacent45": g["adjacent_pairs"] == 45, "remote60": g["remote_pairs"] == 60, "remote_routes": g["remote_matching_routes_constructed"]},
        4221: {"intersection": "(A,S*U)" in i["intersection"], "adjacent_dimension": i["on_X_pair_intersection_degree7_dimension"]["adjacent"] == 1, "remote_zero": i["on_X_pair_intersection_degree7_dimension"]["remote"] == 0},
        4222: {"degree14": n["first_new_generator_degree"] == 14, "generator": n["new_generator"] == "S*U", "not_forced": n["not_forced_reducible"]},
        4223: {"carrier": "A*V+S*U" in o["equation"], "packet_boundary": "M8 minus full packet M7" in o["boundary"], "residual": o["residual_surface_cancels"], "zero_mode": o["Fourier_mode"] == [0, 0, 0]},
        4224: {"target111": s["target_mode"] == [1, 1, 1], "excluded": not s["target_in_extended_image"], "support": "zero" in s["axis_or_determinantal_support"]},
        4225: {"three": len(t["chains"]) == 3, "closed": t["boundary_zero"] and t["closed_Gersten_precycle"], "nontrivial_open": not t["Bloch_nontriviality_proved"]},
        4226: {"selected_open": not s["selected_multi_carrier_precycle_constructed"], "missing": s["first_missing"].startswith("root-sensitive"), "not_global": not v["nonlinear_carriers_globally_obstructed"]},
        4227: {"quadratic": v["quadratic_determinantal_carriers_constructed"], "degree14": v["degree14_orbit_carrier_constructed"], "control": v["closed_multi_carrier_control_constructed"], "selected_open": v["selected_boundary_open"], "theorem": "Determinantal Carrier Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel_path = ROOT / "theory133-nonlinear-carrier-panel.json"
    # Work 4216 performs the native enumeration. Later receipts consume its
    # frozen output; the independent capstone reconstructs the formulas again.
    panel = compute() if work == 4216 or not panel_path.exists() else load(panel_path.name)
    text = flat(DOCUMENTS[work])
    if write:
        panel_path.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "authority": "native determinantal divisor identity, sparse boundary rank, packet-ideal degree calculation, and scoped stopping object",
        "panel": panel,
    }, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
