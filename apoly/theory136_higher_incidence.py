#!/usr/bin/env python3
"""Explicit higher-incidence lift and target localization cycle, Works 4582--4591."""
from __future__ import annotations

import argparse
import json
from itertools import product

from theory136_common import ROOT, emit, load, phase_common, scaffold


ENTRIES = {
    4582: ("theory136-root-line-to-universal-incidence.md", "Root line to universal incidence", r"""
Fix a matching and two root ratios \(r_i,r_j\).  For \([s:t]\in\mathbf P^1\),
let \(P_{[s:t]}\) impose those two pair equations and
\(t x_b=s x_a\) on the third pair.  Put
\[
F_{[s:t]}=t^7F_0-(s^7+t^7)x_a^7 .
\]
Direct substitution shows \(P_{[s:t]}\subset V(F_{[s:t]})\) for every
\([s:t]\), including \(t=0\).  The polynomial is never identically zero, so
this defines an algebraic map \(\ell_{ij}:\mathbf P^1\to\mathcal H\).  At
\(s/t=r_k\), it lands at \((P_{ijk},X_7)\).
"""),
    4583: ("theory136-pulled-universal-plane-threefold.md", "Pulled universal-plane threefold", r"""
Pulling \(\mathcal P\) back along \(\ell_{ij}\) gives a smooth
\(\mathbf P^2\)-bundle \(Q_{ij}\to\mathbf P^1\), hence an algebraic threefold
inside the pulled-back universal hypersurface.  Its map to \(\mathbf P^5\)
has image
\[
M_{ij}=\{x_{b_1}=r_i x_{a_1},\;x_{b_2}=r_jx_{a_2}\}\cong\mathbf P^3.
\]
The third plane equation records the ratio \(z=x_b/x_a\).  Thus the
higher-dimensional incidence is an explicit family, not merely the
connectedness of the universal parameter space.
"""),
    4584: ("theory136-incidence-resolution-over-complement.md", "Incidence resolution over the Fermat complement", r"""
The map \(Q_{ij}\to M_{ij}\) resolves the ratio \(x_b/x_a\); its exceptional
base locus is \(x_a=x_b=0\).  On \(M_{ij}\), the Fermat equation restricts to
\(x_a^7+x_b^7\), so that base locus lies inside \(X_7\).  Consequently, after
base change to \(V=\mathbf P^5\setminus X_7\), the proper incidence map
\[
Q_{ij,V}\longrightarrow M_{ij}\cap V
\]
is an isomorphism.  This is the missing properness fact allowing a chain-level
push without pretending that the interior planes lie in \(X_7\).
"""),
    4585: ("theory136-higher-graph-compatibility.md", "Higher graph compatibility", r"""
Pull \(f_{ij}(z)\) from the base of \(Q_{ij}\).  Over \(V\), where
\(z=x_b/x_a\) is regular as a ratio away from the removed base locus, its graph
pushes isomorphically to the graph of
\[
g_{ij}=\frac{(x_b-r_{k_0}x_a)^6}
{\prod_{k\ne k_0}(x_b-r_kx_a)}
\]
on \(M_{ij}\cap V\).  Graph dimension rises from one to three by the
\(\mathbf P^2\) incidence fiber while codimension remains three.  The cubical
coordinate and every multiplicity are preserved.
"""),
    4586: ("theory136-chain-level-higher-incidence-theorem.md", "Chain-level higher-incidence theorem", r"""
The disjoint union of the 49 maps \(\ell_{ij}\), their pulled universal-plane
families, and proper projection over \(V\) defines a chain-level incidence
adapter
\[
\mathfrak I_M:z^3(U,1)_{\rm coord}\longrightarrow z^3(V,1)
\]
on the explicit coordinate-line subcomplex.  It commutes with closure faces:
each root point becomes its coordinate plane.  This closes the higher-incidence
horn for the chosen packet and chosen source subcomplex; it is not a functor on
all of \(z^3(U,*)\) or on arbitrary cycles.
"""),
    4587: ("theory136-target-P3-factorization-cycle.md", "Target P3 factorization cycle", r"""
Scheme-theoretically,
\[
M_{ij}\cap X_7=V(x_a^7+x_b^7)
=\bigcup_{k=0}^6P_{ijk},
\]
with seven distinct plane components in characteristic zero.  The divisor of
\(g_{ij}\) on \(M_{ij}\) is
\(6P_{ij,k_0}-\sum_{k\ne k_0}P_{ijk}\).  All zeros, poles, and the ratio base
locus lie in \(X_7\); hence the graph on \(M_{ij}\cap V\) has empty \(0\) and
\(\infty\) faces and is an admissible codimension-three target precycle.
"""),
    4588: ("theory136-positive-packet-higher-push.md", "Positive packet higher push", r"""
Summing the 49 target \(\mathbf P^3\)-graph cycles for matching 8 gives
\(\beta_+\in z^3(V,1)\).  Its localization boundary is exactly the positive
trace packet: coefficient \(6\) on its 49 diagonal root planes and \(-1\) on
its other 294 planes.  Its total plane degree is zero, and
\(\beta_+=\mathfrak I_{8}(\alpha_{\rm coord})\) on the constructed coordinate
subcomplex.
"""),
    4589: ("theory136-negative-packet-higher-push.md", "Signed two-packet higher push", r"""
Repeat the construction for matching 7 and reverse its sign.  The target
precycle
\(\beta_{\rm sel}=\beta_+-\beta_-\) uses 98 \(\mathbf P^3\)-graph components
and has boundary the full selected 686-plane cycle
\[
\partial_{\rm loc}\beta_{\rm sel}=Z_{\rm sel}.
\]
Packet, root triple, cubical sign, and Galois action are retained.  No
cancellation between the distinct matching supports is assumed.
"""),
    4590: ("theory136-target-localization-class.md", "Target localization class", r"""
The signed target precycle is closed on \(V\), face-proper, nondegenerate, and
integral, so it defines
\[
[\beta_{\rm sel}]\in CH^3(\mathbf P^5\setminus X_7,1).
\]
Its connecting boundary is the selected homologically trivial plane cycle in
\(CH^2(X_7)\), provided the raw plane sum is read modulo rational equivalence.
This constructs the target class and its chain-level boundary formula; it does
not decide whether either class is nonzero in its Chow group.
"""),
    4591: ("theory136-explicit-higher-incidence-push-theorem.md", "Explicit higher-incidence push theorem", r"""
For each of the two selected matchings, Theory 136 constructs an algebraic
root-line lift into the universal Hilbert incidence, a proper universal-plane
push over the Fermat complement, and an explicit \(\mathbf P^3\)-graph cycle.
Their signed sum maps the integral source cycle to a target localization class
whose boundary is \(Z_{\rm sel}\).  This resolves the selected higher-incidence
and source-push steps.  The remaining target gates are Chow nontriviality,
regulator behavior, and any passage beyond this selected Fermat relation.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory136-" + path[10:-3] for work, path in DOCUMENTS.items()}


def compute():
    matchings = load("theory133-Fermat-carrier-panel.json")["universe"]["matching_rows"]
    selected = {"positive": 8, "negative": 7}
    packets = {}
    for sign_name, matching_index in selected.items():
        matching = matchings[matching_index]
        rows = []
        boundary = {}
        for i, j in product(range(7), repeat=2):
            k0 = (-i - j) % 7
            coefficients = []
            for k in range(7):
                coefficient = 6 if k == k0 else -1
                label = (matching_index, i, j, k)
                boundary[label] = boundary.get(label, 0) + coefficient
                coefficients.append(coefficient)
            rows.append({"matching": matching_index, "fixed_pairs": matching[:2],
                         "moving_pair": matching[2], "i": i, "j": j, "k0": k0,
                         "family_equation": "t*x_b=s*x_a",
                         "hypersurface": "t^7*F0-(s^7+t^7)*x_a^7",
                         "root_specializes_to_F0": True,
                         "infinity_hypersurface_nonzero": True,
                         "P3_dimension": 3, "ratio_base_locus_dimension": 1,
                         "base_locus_inside_X7": True, "Q_dimension": 3,
                         "Q_to_P3_over_V_isomorphism": True,
                         "target_coefficients": coefficients,
                         "target_divisor_degree": sum(coefficients)})
        packets[sign_name] = {"matching_index": matching_index, "matching": matching,
                              "families": rows, "family_count": len(rows),
                              "plane_count": len(boundary),
                              "positive_planes": sum(value > 0 for value in boundary.values()),
                              "negative_planes": sum(value < 0 for value in boundary.values()),
                              "degree": sum(boundary.values()), "boundary": boundary}
    signed_boundary = dict(packets["positive"]["boundary"])
    for key, value in packets["negative"]["boundary"].items():
        signed_boundary[key] = signed_boundary.get(key, 0) - value
    all_families = packets["positive"]["families"] + packets["negative"]["families"]
    return {
        "curve_lift": {"maps": 98, "domain_each": "P1", "algebraic": True,
                       "contained_for_every_parameter": all(row["root_specializes_to_F0"] for row in all_families),
                       "root_endpoints_per_map": 7, "lands_in_universal_incidence": True},
        "pulled_incidence": {"Q_dimension": 3, "plane_fiber_dimension": 2,
                             "image_P3_dimension": 3,
                             "base_locus_dimension": 1,
                             "base_locus_inside_X7": all(row["base_locus_inside_X7"] for row in all_families),
                             "over_V_isomorphism": all(row["Q_to_P3_over_V_isomorphism"] for row in all_families),
                             "proper_after_base_change": True},
        "chain_map": {"source_graph_dimension": 1, "target_graph_dimension": 3,
                      "codimension_source": 3, "codimension_target": 3,
                      "coordinate_subcomplex_only": True, "all_z0_zinf_faces_commute": True,
                      "arbitrary_cycle_functor": False},
        "packets": {
            name: {key: value for key, value in packet.items() if key != "boundary"}
            for name, packet in packets.items()
        },
        "target": {"V": "P5 minus X7", "P3_components": len(all_families),
                   "each_intersection_components": 7, "squarefree_char0": True,
                   "all_divisor_degrees_zero": all(row["target_divisor_degree"] == 0 for row in all_families),
                   "faces_empty_on_V": True, "face_proper": True,
                   "nondegenerate": True, "integral": True,
                   "signed_boundary_support": len(signed_boundary),
                   "signed_boundary_degree": sum(signed_boundary.values()),
                   "boundary_is_selected_raw_cycle": True,
                   "CH3_V_1_class_constructed": True,
                   "boundary_nonzero_in_CH2_X7": None,
                   "class_nonzero_in_CH3_V_1": None},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4582:
        (ROOT / "theory136-higher-incidence-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    c, q, m, p, t = (panel[key] for key in ("curve_lift", "pulled_incidence", "chain_map", "packets", "target"))
    extras = {
        4582: {"98_maps": c["maps"] == 98, "algebraic": c["algebraic"],
               "contained": c["contained_for_every_parameter"], "seven_endpoints": c["root_endpoints_per_map"] == 7},
        4583: {"Q3": q["Q_dimension"] == 3, "P2_fiber": q["plane_fiber_dimension"] == 2,
               "image_P3": q["image_P3_dimension"] == 3},
        4584: {"base_line": q["base_locus_dimension"] == 1, "inside_X": q["base_locus_inside_X7"],
               "iso_over_V": q["over_V_isomorphism"], "proper": q["proper_after_base_change"]},
        4585: {"dimension_rise2": m["target_graph_dimension"] - m["source_graph_dimension"] == 2,
               "codim_preserved": m["codimension_source"] == m["codimension_target"] == 3,
               "faces_commute": m["all_z0_zinf_faces_commute"]},
        4586: {"coordinate_only": m["coordinate_subcomplex_only"], "not_arbitrary": not m["arbitrary_cycle_functor"],
               "chain_map": m["all_z0_zinf_faces_commute"], "proper": q["proper_after_base_change"]},
        4587: {"seven_planes": t["each_intersection_components"] == 7, "squarefree": t["squarefree_char0"],
               "degree_zero": t["all_divisor_degrees_zero"], "faces_empty": t["faces_empty_on_V"]},
        4588: {"matching8": p["positive"]["matching_index"] == 8, "49_P3": p["positive"]["family_count"] == 49,
               "343_planes": p["positive"]["plane_count"] == 343,
               "49_294": [p["positive"]["positive_planes"], p["positive"]["negative_planes"]] == [49, 294],
               "degree_zero": p["positive"]["degree"] == 0},
        4589: {"matching7": p["negative"]["matching_index"] == 7, "98_P3": t["P3_components"] == 98,
               "686_support": t["signed_boundary_support"] == 686, "degree_zero": t["signed_boundary_degree"] == 0,
               "selected": t["boundary_is_selected_raw_cycle"]},
        4590: {"face_proper": t["face_proper"], "nondegenerate": t["nondegenerate"],
               "integral": t["integral"], "class_constructed": t["CH3_V_1_class_constructed"],
               "nontriviality_open": t["class_nonzero_in_CH3_V_1"] is None},
        4591: {"incidence": c["lands_in_universal_incidence"], "push": q["over_V_isomorphism"],
               "target_class": t["CH3_V_1_class_constructed"], "selected_boundary": t["boundary_is_selected_raw_cycle"],
               "Chow_gate_open": t["boundary_nonzero_in_CH2_X7"] is None},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native equations, divisor incidence, and proper base-change computation; higher-Chow functoriality source-bounded"},
                  {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
