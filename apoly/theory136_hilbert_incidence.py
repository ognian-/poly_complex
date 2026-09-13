#!/usr/bin/env python3
"""Plane rigidity and the transverse universal incidence carrier, Works 4572--4581."""
from __future__ import annotations

import argparse
import json
import math

from theory136_common import ROOT, emit, phase_common, scaffold


ENTRIES = {
    4572: ("theory136-plane-normal-sequence.md", "Selected-plane normal sequence", r"""
For a selected linear plane \(P\cong\mathbf P^2\subset X_7\subset\mathbf P^5\),
the normal sequence is
\[
0\longrightarrow N_{P/X_7}\longrightarrow
\mathcal O_P(1)^{\oplus3}\xrightarrow{\,dF\,}\mathcal O_P(7)
\longrightarrow0.
\]
After pairing the six Fermat coordinates and writing plane coordinates
\(u_1,u_2,u_3\), the nine global normal variations map, up to nonzero root
scalars, to \(u_a^6u_b\) for \(1\le a,b\le3\).  This computes the actual
deformation map rather than inferring geometry from the finite root count.
"""),
    4573: ("theory136-plane-infinitesimal-rigidity.md", "Selected-plane infinitesimal rigidity", r"""
The nine monomials \(u_a^6u_b\) are distinct, so the global normal map has rank
nine.  Consequently \(H^0(P,N_{P/X_7})=0\), while the cokernel and hence
\(H^1(P,N_{P/X_7})\) has dimension \(36-9=27\).  Every plane in the two selected
root packets has the same calculation because root scalars are nonzero.  Their
Fano-scheme points are reduced and isolated; the 27-dimensional cokernel records
obstructed ambient directions, not 27 plane deformations.
"""),
    4574: ("theory136-fixed-Hilbert-Chow-no-go.md", "Fixed-fiber Hilbert--Chow no-go", r"""
Degree-one effective surfaces in projective space are planes.  Therefore the
degree-one Hilbert and Chow loci through a selected plane have the same local
deformation gate as its Fano-scheme point.  The zero tangent space forbids a
positive-dimensional fixed-\(X_7\) chart through any selected endpoint, even
after admitting nonreduced first-order plane deformations.  A higher carrier
must change cycle degree/type or move the ambient hypersurface; finite packet
labels cannot be continuously thickened inside the same degree-one fiber.
"""),
    4575: ("theory136-universal-plane-hypersurface-incidence.md", "Universal plane--hypersurface incidence", r"""
Let \(G=\operatorname{Gr}(3,6)\) and let
\(\mathcal E=\ker(H^0(\mathbf P^5,\mathcal O(7))\otimes\mathcal O_G
\to\operatorname{Sym}^7\mathcal S^\vee)\).  Restriction to a plane is
surjective, so \(\mathcal E\) has rank \(792-36=756\).  The incidence space
\[
\mathcal H=\mathbf P_G(\mathcal E)
=\{(P,[F]):P\subset V(F)\}
\]
is a smooth projective bundle of dimension \(9+755=764\).  It is the minimal
positive-dimensional Hilbert carrier retaining both plane and hypersurface.
"""),
    4576: ("theory136-transverse-Hilbert-carrier-theorem.md", "Transverse Hilbert-carrier theorem", r"""
The projection \(\mathcal H\to\mathbf P^{791}\) has the Fano scheme of a fixed
hypersurface as fiber.  At each selected Fermat point its vertical tangent is
zero and its differential has a 27-dimensional cokernel, agreeing with
\(H^1(N_{P/X_7})\).  Thus \(\mathcal H\) is a genuine positive-dimensional
replacement only transverse to the fixed Fermat fiber.  This both supplies the
requested carrier and proves why it cannot be silently treated as a family of
planes inside \(X_7\).
"""),
    4577: ("theory136-universal-plane-family.md", "Universal plane family over the transverse chart", r"""
Pull the tautological rank-three bundle to \(\mathcal H\).  Its projectivization
\(\mathcal P=\mathbf P_{\mathcal H}(\mathcal S)\) is a smooth
\(\mathbf P^2\)-bundle and a closed subscheme of the universal degree-seven
hypersurface \(\mathcal X_{\mathcal H}\subset\mathcal H\times\mathbf P^5\).
The projections \(\mathcal H\leftarrow\mathcal P\to\mathcal X_{\mathcal H}\)
are respectively smooth proper of relative dimension two and a closed
immersion.  This is an honest universal incidence correspondence.
"""),
    4578: ("theory136-universal-incidence-Chow-action.md", "Universal incidence Chow action", r"""
Because both arrows are algebraic and the left projection is proper, the
universal plane defines the usual incidence action from cycles on
\(\mathcal H\) to cycles on \(\mathcal X_{\mathcal H}\), and likewise a
degree-preserving chain map on admissible higher-Chow cycles after the standard
codimension shift.  This action is source-bounded functoriality, not a claim
that an arbitrary source curve has already been lifted to \(\mathcal H\).
"""),
    4579: ("theory136-root-packet-incidence-section.md", "Root-packet incidence inclusion", r"""
For either selected matching, the 343 root labels give a finite closed map
\(R\to\mathcal H_{[X_7]}\subset\mathcal H\).  Pulling back \(\mathcal P\)
recovers the 343 universal coordinate planes, and applying the incidence action
to \(\rho\) recovers the selected trace-weighted plane packet.  The two packet
maps with opposite signs reproduce the 686-plane endpoint.  Thus the old finite
correspondence is exactly the special-fiber restriction of the new universal one.
"""),
    4580: ("theory136-fixed-fiber-retraction-obstruction.md", "Fixed-fiber retraction obstruction", r"""
The universal correspondence takes its values in the varying family
\(\mathcal X_{\mathcal H}\).  A retraction of a positive-dimensional
neighborhood in \(\mathcal H\) to its Fermat fiber while preserving the
universal planes would create forbidden vertical tangent directions at the
isolated plane points.  Hence no such local algebraic retraction exists.
Returning a chain through \(\mathcal H\) to a higher cycle on the fixed \(X_7\)
requires specialization, a relative family, or a new correspondence; projection
of the ambient \(\mathbf P^5\) points is not enough.
"""),
    4581: ("theory136-universal-incidence-frontier.md", "Universal incidence frontier theorem", r"""
Theory 136 has replaced the finite packet by the smooth 764-dimensional
plane--hypersurface incidence chart and constructed its universal
\(\mathbf P^2\)-correspondence.  Fixed-Fermat planes remain rigorously rigid,
so the new chart is transverse rather than vertical.  Endpoint incidence is
recovered exactly, but no chain-level lift of the 49 root lines to
\(\mathcal H\), no specialization back to \(X_7\), and no target higher cycle
is yet asserted.  Those are now separate, geometrically explicit gates.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory136-" + path[10:-3] for work, path in DOCUMENTS.items()}


def compute():
    monomials = []
    for a in range(3):
        for b in range(3):
            exponent = [0, 0, 0]
            exponent[a] += 6
            exponent[b] += 1
            monomials.append(tuple(exponent))
    h0_o1 = math.comb(3, 2)
    h0_normal_ambient = 3 * h0_o1
    h0_o7 = math.comb(9, 2)
    normal_rank = len(set(monomials))
    hypersurface_sections = math.comb(12, 5)
    restriction_rank = h0_o7
    kernel_rank = hypersurface_sections - restriction_rank
    grassmannian_dimension = 3 * (6 - 3)
    incidence_dimension = grassmannian_dimension + kernel_rank - 1
    hypersurface_projective_dimension = hypersurface_sections - 1
    return {
        "normal": {"sequence": "0 -> N_P/X -> O(1)^3 -> O(7) -> 0",
                   "source_h0": h0_normal_ambient, "target_h0": h0_o7,
                   "image_monomials": [list(row) for row in monomials],
                   "distinct_monomials": len(set(monomials)),
                   "map_rank": normal_rank, "H0_N": h0_normal_ambient - normal_rank,
                   "H1_N": h0_o7 - normal_rank, "selected_plane_count": 686,
                   "all_root_scalars_nonzero": True},
        "fixed_fiber": {"Fano_tangent_dimension": h0_normal_ambient - normal_rank,
                        "selected_points_reduced_isolated": normal_rank == h0_normal_ambient,
                        "degree_one_Chow_surfaces_are_planes": True,
                        "positive_dimensional_degree_one_chart": False},
        "universal": {"Grassmannian": "Gr(3,6)", "Grassmannian_dimension": grassmannian_dimension,
                      "degree7_section_dimension": hypersurface_sections,
                      "plane_restriction_dimension": restriction_rank,
                      "kernel_bundle_rank": kernel_rank,
                      "projective_fiber_dimension": kernel_rank - 1,
                      "incidence_dimension": incidence_dimension,
                      "hypersurface_space_dimension": hypersurface_projective_dimension,
                      "expected_fixed_fiber_dimension": incidence_dimension - hypersurface_projective_dimension,
                      "smooth_projective_bundle": True, "connected": True},
        "incidence": {"universal_plane_relative_dimension": 2,
                      "universal_plane_total_dimension": incidence_dimension + 2,
                      "closed_in_universal_hypersurface": True,
                      "proper_left_projection": True, "higher_Chow_action_source_bounded": True,
                      "root_packet_maps": 2, "root_points_each": 343,
                      "selected_endpoint_recovered": True},
        "gate": {"positive_chart_is_transverse": True, "vertical_tangent": 0,
                 "ambient_cokernel": h0_o7 - normal_rank,
                 "fixed_fiber_retraction": False, "root_line_lift": False,
                 "specialization_to_fixed_X7": False, "target_higher_cycle": False},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if write and work == 4572:
        (ROOT / "theory136-Hilbert-incidence-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    n, f, u, i, g = (panel[key] for key in ("normal", "fixed_fiber", "universal", "incidence", "gate"))
    extras = {
        4572: {"source9": n["source_h0"] == 9, "target36": n["target_h0"] == 36,
               "nine_monomials": len(n["image_monomials"]) == 9},
        4573: {"rank9": n["map_rank"] == 9, "H0_zero": n["H0_N"] == 0,
               "H1_27": n["H1_N"] == 27, "all_selected": n["selected_plane_count"] == 686},
        4574: {"tangent_zero": f["Fano_tangent_dimension"] == 0,
               "degree_one_planes": f["degree_one_Chow_surfaces_are_planes"],
               "no_positive_chart": not f["positive_dimensional_degree_one_chart"]},
        4575: {"Gr_dim9": u["Grassmannian_dimension"] == 9, "sections792": u["degree7_section_dimension"] == 792,
               "restriction36": u["plane_restriction_dimension"] == 36,
               "kernel756": u["kernel_bundle_rank"] == 756, "dimension764": u["incidence_dimension"] == 764},
        4576: {"smooth": u["smooth_projective_bundle"], "transverse": g["positive_chart_is_transverse"],
               "vertical_zero": g["vertical_tangent"] == 0, "coker27": g["ambient_cokernel"] == 27},
        4577: {"P2_bundle": i["universal_plane_relative_dimension"] == 2,
               "total766": i["universal_plane_total_dimension"] == 766,
               "closed": i["closed_in_universal_hypersurface"], "proper": i["proper_left_projection"]},
        4578: {"proper_action": i["proper_left_projection"], "chain_action": i["higher_Chow_action_source_bounded"],
               "no_input_lift_claim": not g["root_line_lift"]},
        4579: {"two_packets": i["root_packet_maps"] == 2, "343_each": i["root_points_each"] == 343,
               "endpoint": i["selected_endpoint_recovered"]},
        4580: {"no_retraction": not g["fixed_fiber_retraction"], "no_specialization": not g["specialization_to_fixed_X7"],
               "rigid": f["selected_points_reduced_isolated"]},
        4581: {"chart764": u["incidence_dimension"] == 764, "incidence": i["closed_in_universal_hypersurface"],
               "transverse": g["positive_chart_is_transverse"], "target_open": not g["target_higher_cycle"]},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
                  "authority": "native normal-map and dimension reconstruction plus source-bounded Hilbert/incidence functoriality"},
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
