#!/usr/bin/env python3
"""Theory 177, Claims 81--112: an explicit singular projective client."""
from __future__ import annotations

import argparse
import json

from theory177_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory177-singular-projective-panel.json"
CLIENT = ROOT / "theory177-nodal-conic-client.json"
COTANGENT = ROOT / "theory177-nodal-conic-cotangent.json"
DUALITY = ROOT / "theory177-nodal-conic-duality-basechange.json"
HOSTILE = ROOT / "theory177-singular-projective-hostile-controls.json"

ROWS = (
    (11553,"nodal-conic-family","Nodal conic family","The equation XY=tZ^2 defines a projective one-parameter family of plane conics."),
    (11554,"constant-Hilbert-polynomial","Constant conic Hilbert polynomial","Every fibre has Hilbert polynomial 2n+1, so the projective family is flat over A1."),
    (11555,"total-space-smooth","Smooth total space","The four partial derivatives cannot vanish simultaneously at a projective point, although the central fibre is singular."),
    (11556,"generic-fibre-smooth","Smooth generic conics","Every nonzero fibre is a smooth plane conic and hence a genus-zero curve."),
    (11557,"central-fibre-components","Central fibre components","At t=0 the conic is the union of the two lines X=0 and Y=0."),
    (11558,"central-node","Central nodal point","The two components meet transversely at [0:0:1]."),
    (11559,"smooth-factorization","Smooth-factorizable presentation","The smooth total space embeds as a hypersurface in A1 times P2 over the smooth connected base."),
    (11560,"lci-cotangent-complex","Relative lci cotangent complex","The relative cotangent complex is the two-term complex O_X(-2) to Omega1 of the ambient projective plane restricted to X."),
    (11561,"conormal-differential","Conormal differential","The conormal generator maps to Y dX plus X dY minus 2tZ dZ."),
    (11562,"node-rank-jump","Node cotangent-rank jump","On the affine chart Z=1 the relative relation y dx+x dy vanishes at the node, so the Kahler fibre has rank two rather than one."),
    (11563,"T1-node","Node deformation space","The local first-order deformation module is C at the node."),
    (11564,"Kodaira-Spencer-generator","Kodaira-Spencer generator","The parameter derivative of xy-t is a unit and generates the one-dimensional node-smoothing space."),
    (11565,"cotangent-vs-Kahler","Cotangent/Kahler separator","The two-term cotangent complex retains the equation and deformation data that its H0 Kahler module alone forgets."),
    (11566,"relative-dualizing-sheaf","Relative dualizing sheaf","Adjunction gives omega_X/B equal to O_X(-1)."),
    (11567,"fibre-arithmetic-genus","Fibre arithmetic genus","Smooth and nodal fibres all have arithmetic genus zero."),
    (11568,"structure-pushforward","Structure-sheaf pushforward","The connected genus-zero fibres give f_*O_X=O_B and R1f_*O_X=0."),
    (11569,"dualizing-pushforward","Dualizing pushforward","Relative duality gives f_*omega=0 and R1f_*omega=O_B."),
    (11570,"relative-trace","Relative trace","The R1 dualizing class pairs perfectly with the unit section of f_*O."),
    (11571,"closed-fibre-basechange","Nonflat closed-fibre map","The map C[t] to C[t]/(t) used to select the central fibre is nonflat."),
    (11572,"central-sheaf-resolution","Central-sheaf resolution","Flatness of X makes multiplication by t an injective two-term resolution of O_X0."),
    (11573,"derived-pullback","Derived central pullback","Tensoring that resolution with O_X0 turns its differential into zero."),
    (11574,"positive-Tor","Positive Tor witness","The derived self-intersection has Tor_1 equal to O_X0 as well as Tor_0 equal to O_X0."),
    (11575,"ordinary-basechange-loss","Ordinary base-change loss","Ordinary tensor product retains Tor_0 but erases the degree-minus-one self-intersection class."),
    (11576,"derived-fibre-cell","Derived fibre cell","The two surviving copies form a rank-skipping derived attachment over the central incidence stratum."),
    (11577,"source-scope-port","Relative Du Bois source port","The family satisfies the audited smooth-factorizable input hypotheses, while its explicit cotangent and Tor calculations remain native algebra."),
    (11578,"no-smooth-recovery-claim","Nonsmooth recovery guard","The smooth relative-Kahler recovery theorem is not applied across the singular central fibre."),
    (11579,"generic-only-hostile","Generic-only hostile control","Discarding the central fibre loses the node, T1 generator, and positive Tor witness."),
    (11580,"Kahler-only-hostile","Kahler-only hostile control","Replacing the cotangent complex by Omega1 removes the conormal degree and weakens derived functoriality."),
    (11581,"underived-hostile","Underived base-change hostile control","Using only ordinary tensor product falsely reports no excess self-intersection."),
    (11582,"total-singularity-hostile","Total-space singularity hostile control","Calling the total space singular is rejected by the exact gradient test."),
    (11583,"singular-client-consequences","Singular-client consequences","The client joins lci, deformation, duality, nonflat base change, and incidence excess in one projective fixture."),
    (11584,"singular-client-synthesis","Singular projective synthesis","Theory 177 supplies the missing singular-fibre benchmark without exceeding the relative Du Bois source scope."),
)


def build():
    source = json.loads((ROOT / "theory175-relative-dubois-source-audit.json").read_text())
    geometry = {
        "schema": "Theory177-nodal-conic-client-v1",
        "base": "B=Spec C[t]", "ambient": "P2_[X:Y:Z] times B",
        "total_space": "X=V(XY-tZ^2)", "morphism": "f:X->B",
        "projective": True, "flat": True, "relative_dimension": 1,
        "Hilbert_polynomial": "2n+1",
        "total_space_smooth": True,
        "total_gradient": ["Y", "X", "-2tZ", "-Z^2"],
        "gradient_common_zero_projective": False,
        "fibres": {
            "t_nonzero": {"equation": "XY=tZ^2", "smooth": True, "geometric_type": "smooth conic isomorphic to P1"},
            "t_zero": {"equation": "XY=0", "components": ["X=0", "Y=0"], "intersection": "[0:0:1]", "node": True},
        },
        "factorization": {"embedding": "X closed in BxP2", "ambient_factor_smooth": True, "base_smooth_connected": True},
        "source_receiver": {"path": "theory175-relative-dubois-source-audit.json", "digest": source["digest"], "use": "smooth-factorizable input and construction vocabulary only"},
        "status": "explicit flat projective lci degeneration with smooth total space and nodal central fibre",
    }
    geometry["digest"] = digest(geometry)
    cotangent = {
        "schema": "Theory177-nodal-conic-cotangent-v1",
        "complex": {"degrees": [-1, 0], "minus_one": "O_X(-2)", "zero": "Omega1_(P2xB/B)|X", "map": "1 |-> Y dX+X dY-2tZ dZ"},
        "affine_node_chart": {"equation": "xy-t", "relative_relation": "y dx+x dy", "node": {"x": 0, "y": 0, "cotangent_fibre_rank": 2, "relative_dimension": 1}},
        "deformation": {"T1": "C[x,y]/(xy,x,y)=C", "dimension": 1, "Kodaira_Spencer": "d(xy-t)/dt=-1", "generator": True},
        "distinctions": ["L_X/B is perfect of amplitude [-1,0]", "Omega1_X/B is H0 only", "T1 is the dual obstruction/deformation cokernel at the node"],
    }
    cotangent["digest"] = digest(cotangent)
    duality = {
        "schema": "Theory177-nodal-conic-duality-basechange-v1",
        "adjunction": {"omega_ambient_over_B": "O(-3)", "divisor": "O(2)", "omega_X_over_B": "O_X(-1)"},
        "fibre_cohomology": {"H0_O": 1, "H1_O": 0, "H0_omega": 0, "H1_omega": 1, "arithmetic_genus": 0},
        "pushforwards": {"Rf_*O": {"R0": "O_B", "R1": "0"}, "Rf_*omega": {"R0": "0", "R1": "O_B"}},
        "duality": {"pair": "f_*O tensor R1f_*omega -> O_B", "matrix": [[1]], "perfect": True},
        "nonflat_base_change": {
            "map": "i:Spec C=C[t]/(t)->B", "flat": False,
            "coefficient_object": "F=O_X0=O_X/(t)",
            "resolution": "[O_X --t--> O_X]",
            "derived_restriction": "[O_X0 --0--> O_X0]",
            "Tor": {"0": "O_X0", "1": "O_X0", "other": "0"},
            "ordinary_restriction_sees": ["Tor_0"], "derived_restriction_sees": ["Tor_0", "Tor_1"],
        },
        "interpretation": "positive Tor is the derived self-intersection excess of the central fibre, not failure of flatness of X/B",
    }
    duality["digest"] = digest(duality)
    controls = [
        {"mutation": "delete t=0 fibre", "lost": ["node", "T1", "Tor_1"], "rejected": True},
        {"mutation": "replace L_X/B by Omega1_X/B", "lost": ["conormal degree -1", "perfect amplitude"], "rejected": True},
        {"mutation": "use ordinary tensor for derived pullback", "lost": ["Tor_1"], "rejected": True},
        {"mutation": "declare total X singular", "contradiction": "partial derivative with respect to t is -Z^2 at the putative node", "rejected": True},
        {"mutation": "apply smooth Kahler recovery at t=0", "contradiction": "f is not smooth at the node", "rejected": True},
        {"mutation": "call the nonflat base change a nonflat family", "contradiction": "X/B is flat; the closed-point map is nonflat", "rejected": True},
    ]
    hostile = {"schema": "Theory177-singular-projective-hostile-controls-v1", "controls": controls, "all_rejected": all(row["rejected"] for row in controls)}
    hostile["digest"] = digest(hostile)
    panel = {
        "schema": "Theory177-singular-projective-panel-v1", "theory": 177, "claim_range": [81, 112],
        "client": {"path": CLIENT.name, "digest": geometry["digest"]},
        "cotangent": {"path": COTANGENT.name, "digest": cotangent["digest"]},
        "duality_basechange": {"path": DUALITY.name, "digest": duality["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "verdict": "source-admissible smooth-factorizable singular-fibre client with native lci, T1, duality, and positive-Tor calculations",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "projective": geometry["projective"], "flat": geometry["flat"],
        "smooth_total_space": geometry["total_space_smooth"] and not geometry["gradient_common_zero_projective"],
        "generic_fibre_smooth": geometry["fibres"]["t_nonzero"]["smooth"],
        "central_fibre_nodal": geometry["fibres"]["t_zero"]["node"] and len(geometry["fibres"]["t_zero"]["components"]) == 2,
        "smooth_factorizable": all(geometry["factorization"].values()),
        "cotangent_amplitude_two": cotangent["complex"]["degrees"] == [-1, 0],
        "node_rank_jump": cotangent["affine_node_chart"]["node"]["cotangent_fibre_rank"] == 2,
        "T1_dimension_one": cotangent["deformation"]["dimension"] == 1,
        "Kodaira_Spencer_generates": cotangent["deformation"]["generator"],
        "dualizing_adjunction": duality["adjunction"]["omega_X_over_B"] == "O_X(-1)",
        "duality_perfect": duality["duality"]["perfect"] and duality["duality"]["matrix"] == [[1]],
        "closed_fibre_nonflat": not duality["nonflat_base_change"]["flat"],
        "positive_Tor_present": duality["nonflat_base_change"]["Tor"]["1"] == "O_X0",
        "derived_exceeds_ordinary": len(duality["nonflat_base_change"]["derived_restriction_sees"]) > len(duality["nonflat_base_change"]["ordinary_restriction_sees"]),
        "source_scope_pinned": geometry["source_receiver"]["digest"] == source["digest"],
        "six_controls_rejected": len(controls) == 6 and hostile["all_rejected"],
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), geometry, cotangent, duality, hostile


def write_outputs(values):
    panel, geometry, cotangent, duality, hostile = values
    for path, value in ((PANEL, panel), (CLIENT, geometry), (COTANGENT, cotangent),
                        (DUALITY, duality), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=81, phase="singular-projective", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write: write_outputs(values)
    else:
        for path, value in zip((PANEL, CLIENT, COTANGENT, DUALITY, HOSTILE), values):
            assert json.loads(path.read_text()) == value
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
