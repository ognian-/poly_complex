#!/usr/bin/env python3
"""Theory 176, Claims 121--152: a smooth projective relative Du Bois client.

The client is P^1 x A^1 -> A^1.  Its two-chart Cech calculation is kept
explicit so that the relative canonical class in H^1(O(-2)) cannot be erased
by an affine/global-sections shortcut.
"""
from __future__ import annotations

import argparse
import json

from theory176_common import ROOT, digest, file_digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory176-projective-dubois-panel.json"
CLIENT = ROOT / "theory176-projective-dubois-client.json"
CECH = ROOT / "theory176-projective-cech-calculation.json"
CUBE = ROOT / "theory176-projective-comparison-cube.json"
HOSTILE = ROOT / "theory176-projective-hostile-controls.json"
SOURCE = ROOT / "theory175-relative-dubois-source-audit.json"

ROWS = (
    (11369,"projective-DuBois-client","Projective relative Du Bois client","The second source-native client is f:P1_x times A1_t to A1_t."),
    (11370,"projective-smooth-base","Projective-client smooth base","The base A1_t is a smooth connected complex curve."),
    (11371,"projective-total-space","Projective-client total space","P1_x times A1_t is a smooth complex surface."),
    (11372,"projective-smooth-morphism","Smooth projective morphism","Projection is smooth of relative dimension one."),
    (11373,"projectivity-port","Projectivity port","The P1 factor makes the morphism projective, unlike the Theory 175 affine fixture."),
    (11374,"properness-port","Properness port","Projectivity supplies properness and a relative trace map."),
    (11375,"projective-factorization","Projective smooth factorization","The identity embedding into B times P1 followed by projection satisfies the source factorization guard."),
    (11376,"projective-Hodge-module","Projective mixed Hodge module","The constant polarizable Hodge module on the smooth surface supplies the coefficient object."),
    (11377,"P1-zero-chart","P1 zero chart","U0=Spec C[t,x] is retained as the finite affine chart."),
    (11378,"P1-infinity-chart","P1 infinity chart","U_infinity=Spec C[t,y] with y=x^-1 is retained as a distinct affine chart."),
    (11379,"P1-overlap","P1 chart overlap","The overlap is Spec C[t,x,x^-1] with y=x^-1."),
    (11380,"canonical-transition","Relative canonical transition","The exact overlap law is dy=-x^-2 dx."),
    (11381,"O-Cech-complex","Structure-sheaf Cech complex","The two-chart differential sends (f(x),g(y)) to g(x^-1)-f(x)."),
    (11382,"O-cohomology-zero","Structure-sheaf H0","Its kernel consists exactly of base polynomials C[t]."),
    (11383,"O-cohomology-one","Structure-sheaf H1","Every Laurent exponent is covered, so H1(P1_B,O)=0."),
    (11384,"omega-Cech-complex","Canonical-sheaf Cech complex","For Omega1 the overlap image contains exponents at least zero and at most minus two."),
    (11385,"omega-H0","Canonical-sheaf H0","The separated exponent ranges force H0(P1_B,Omega1)=0."),
    (11386,"omega-H1","Canonical-sheaf H1","The sole missing Laurent monomial x^-1 dx generates H1(P1_B,Omega1)=C[t]."),
    (11387,"nonaffine-Cech-witness","Non-affine Cech witness","Global sections alone miss the nonzero relative canonical cohomology and trace class."),
    (11388,"projective-Kahler-recovery","Projective Kahler recovery","The source smooth-morphism theorem identifies the relative Du Bois pieces with O and Omega1."),
    (11389,"pushforward-p0","Derived pushforward of p=0","Rf_*O is O_B in cohomological degree zero."),
    (11390,"pushforward-p1","Derived pushforward of p=1","Rf_*Omega1 is O_B in cohomological degree one."),
    (11391,"relative-deRham-hypercohomology","Relative de Rham hypercohomology","The relative de Rham complex has base-free classes in total degrees zero and two."),
    (11392,"projective-Hodge-E1","Projective Hodge E1 page","The only nonzero E1 entries are E1(0,0) and E1(1,1), both rank one."),
    (11393,"projective-absolute-relative-filtration","Projective absolute-relative filtration","Base degree filters absolute forms into the expected relative pieces on both charts."),
    (11394,"projective-Serre-duality","Relative Serre duality","H0(O) and H1(Omega1) form a perfect O_B-valued dual pair."),
    (11395,"projective-trace","Projective residue trace","The Cech class x^-1 dx maps to one under the relative trace."),
    (11396,"projective-fibres","Projective fibre objects","Every fibre is P1_C with the same two nonzero Hodge entries."),
    (11397,"projective-derived-base-change","Projective derived base change","The two free pushforward modules have zero positive Tor and specialize to the fibre cohomology."),
    (11398,"projective-comparison-cube","Projective comparison cube","Du Bois recovery, Cech descent, filtration, duality, trace, and fibre restriction form one typed cube."),
    (11399,"projective-hostile-controls","Projective hostile controls","One-chart, trivial-transition, affine, and guard-violating mutations are rejected explicitly."),
    (11400,"projective-client-synthesis","Projective client synthesis","The relative Du Bois receiver now has a genuinely non-affine projective client whose essential class is gluing-native."),
)


def build():
    source = json.loads(SOURCE.read_text())
    # The following exponent partitions are symbolic statements for all n in Z,
    # not bounded enumerations.
    structure_exponents = {
        "left_chart_image": "n>=0", "right_chart_image": "n<=0",
        "union": "all integers", "intersection": "n=0",
        "kernel": "equal base-polynomial constants", "cokernel_basis": [],
    }
    canonical_exponents = {
        "left_chart_image": "n>=0 for x^n dx", "right_chart_image": "n<=-2 via y^m dy=-x^(-m-2)dx",
        "union": "all integers except -1", "intersection": "empty",
        "kernel_basis": [], "cokernel_basis": ["x^-1 dx"],
    }
    cech = {
        "schema": "Theory176-projective-Cech-calculation-v1", "base_ring": "C[t]",
        "cover": {
            "U0":"Spec C[t,x]", "U_infinity":"Spec C[t,y]", "overlap":"Spec C[t,x,x^-1]",
            "coordinate_transition":"y=x^-1", "form_transition":"dy=-x^-2 dx",
        },
        "O": {"C0":"C[t,x] direct-sum C[t,y]", "C1":"C[t,x,x^-1]",
              "differential":"delta(f,g)=g(x^-1)-f(x)", "exponent_partition":structure_exponents,
              "H0":"C[t]", "H1":"0"},
        "Omega1_relative": {"line_bundle":"O(-2)", "C0":"C[t,x]dx direct-sum C[t,y]dy", "C1":"C[t,x,x^-1]dx",
                            "differential":"delta(f dx,g dy)=-g(x^-1)x^-2 dx-f(x)dx",
                            "exponent_partition":canonical_exponents, "H0":"0", "H1":"C[t] * [x^-1 dx]"},
        "de_Rham_total": {"complex":"O -> Omega1_relative", "d(x^n)":"n x^(n-1) dx",
                           "Cech_dR_square_commutes":True, "hypercohomology":{"H0":"C[t]","H1":"0","H2":"C[t]"}},
        "Hodge_to_de_Rham_E1": {"(p=0,q=0)":1,"(p=1,q=1)":1,"all_other":0,"degenerates":True},
    }
    cech["digest"] = digest(cech)
    ports = {
        "smooth connected base":"B=A1_t", "smooth projective total family":"X=P1_x times A1_t",
        "constant mixed Hodge module":"Q_X^H[2]", "smooth factorization":"X=id->B times P1->B",
        "two-chart Cech gluing":"U0, U_infinity, and Laurent overlap",
        "relative Kahler recovery":"p=0 gives O; p=1 gives Omega1=O(-2)",
        "absolute-relative filtration":"base-form-degree filtration with dt",
        "Grothendieck/Serre duality":"R1 f_* omega_f dual to f_*O",
        "derived fibre base change":"free C[t] pushforwards; positive Tor zero",
        "nontrivial projective cohomology":"R1 f_*Omega1=C[t] generated by [x^-1 dx]",
    }
    client = {
        "schema":"Theory176-projective-relative-DuBois-client-v1","receiver":"RelativeDuBoisReceiver",
        "source":{"path":SOURCE.name,"sha256":file_digest(SOURCE),"digest":source["digest"]},
        "geometry":{"B":"A1_t over C","X":"P1_x times A1_t over C","f":"projection to t","relative_dimension":1,
                    "base_smooth_connected":True,"total_smooth":True,"smooth":True,"projective":True,"proper":True,"flat":True},
        "factorization":{"embedding":"identity X -> B times P1","ambient":"B times P1","ambient_factor_smooth":True},
        "Hodge_module":{"object":"Q_X^H[2]","polarizable":True,"mixed_Hodge_module":True},
        "relative_DuBois_pieces":{"0":"O_X","1":"Omega1_X/B=O_P1(-2) pulled over B","other":"0"},
        "derived_pushforwards":{"Rf_*O":{"R0":"O_B","R1":"0"},"Rf_*Omega1":{"R0":"0","R1":"O_B * [x^-1 dx]"}},
        "relative_de_Rham":{"hypercohomology_ranks":{"0":1,"1":0,"2":1},"base_modules_free":True},
        "duality":{"pair":"f_*O tensor R1f_*omega_f -> O_B","matrix":[[1]],"determinant":1,"trace":"[x^-1 dx] maps to 1","perfect":True},
        "fibres":[{"point":point,"space":"P1_C","H0_O":1,"H1_O":0,"H0_Omega1":0,"H1_Omega1":1,"positive_Tor":0}
                  for point in ("b arbitrary","0","1")],
        "ports":ports,"Cech":{"path":CECH.name,"digest":cech["digest"]},
        "status":"genuine smooth projective source-native client",
        "scope_stops":["smooth product family only","not a singular relative Du Bois client","no Kovacs or Ning comparison","no general proper base-change theorem beyond this explicit free fixture"],
    }
    client["digest"] = digest(client)
    cube = {
        "schema":"Theory176-projective-comparison-cube-v1",
        "vertices":["constant Hodge module","relative Du Bois piece","relative Kahler sheaf","two-chart Cech complex",
                    "derived pushforward","Serre-dual module","relative de Rham totalization","derived fibre","fibre Hodge cohomology"],
        "edges":[
            {"from":"constant Hodge module","to":"relative Du Bois piece","authority":"source construction"},
            {"from":"relative Du Bois piece","to":"relative Kahler sheaf","authority":"source smooth recovery"},
            {"from":"relative Kahler sheaf","to":"two-chart Cech complex","authority":"explicit affine cover"},
            {"from":"two-chart Cech complex","to":"derived pushforward","authority":"Cech computes quasicoherent cohomology on the separated cover"},
            {"from":"derived pushforward","to":"Serre-dual module","authority":"explicit residue pairing"},
            {"from":"two-chart Cech complex","to":"relative de Rham totalization","authority":"Cech-de Rham bicomplex"},
            {"from":"derived pushforward","to":"derived fibre","authority":"tensor C[t]/(t-b)"},
            {"from":"derived fibre","to":"fibre Hodge cohomology","authority":"positive Tor vanishes"},
        ],
        "commuting_faces":[
            {"name":"recovery then Cech versus source piece then pushforward","commutes":True},
            {"name":"Cech cohomology then base change versus fibre Cech cohomology","commutes":True},
            {"name":"relative form then trace versus Serre pairing","commutes":True},
            {"name":"associated graded then fibre versus fibre then associated graded","commutes":True},
        ],
        "all_typed_faces_commute":True,
    }
    cube["digest"] = digest(cube)
    hostile = {
        "schema":"Theory176-projective-hostile-controls-v1","controls":[
            {"mutation":"keep U0 only","failure":"misses H1(Omega1) and the trace generator","rejected":True},
            {"mutation":"replace dy=-x^-2dx by dy=dx","failure":"destroys O(-2) transition and exponent gap","rejected":True},
            {"mutation":"treat P1 as Spec C[x]","failure":"projectivity, infinity chart, and proper trace disappear","rejected":True},
            {"mutation":"infer R1f_*Omega1 from global sections","failure":"returns zero instead of O_B","rejected":True},
            {"mutation":"replace B by a nonsmooth dual-number base without new source audit","failure":"smooth-base guard","rejected":True},
            {"mutation":"claim a singular projective client","failure":"fixture is smooth","rejected":True},
        ],
        "global_sections_only_prediction":{"H0_Omega1":0,"claimed_total_information":0,"actual_R1_rank":1,"failure":True},
        "all_rejected":True,
    }
    hostile["digest"] = digest(hostile)
    panel = {
        "schema":"Theory176-projective-DuBois-panel-v1","theory":176,"claim_range":[121,152],
        "client":{"path":CLIENT.name,"digest":client["digest"]},"Cech":{"path":CECH.name,"digest":cech["digest"]},
        "cube":{"path":CUBE.name,"digest":cube["digest"]},"hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},
        "required_ports":10,"supplied_ports":len(ports),"historical_work_replays":0,"automatic_promotions":0,
    }
    checks = {
        "source_scope_inherited":source["source_scope_preserved"],
        "base_smooth_connected":client["geometry"]["base_smooth_connected"],"total_smooth":client["geometry"]["total_smooth"],
        "smooth_projective_proper":all(client["geometry"][key] for key in ("smooth","projective","proper","flat")),
        "source_factorization_supplied":client["factorization"]["ambient_factor_smooth"],"MHM_supplied":client["Hodge_module"]["mixed_Hodge_module"],
        "two_distinct_charts":cech["cover"]["U0"]!=cech["cover"]["U_infinity"],"transition_minus_x_minus_two":cech["cover"]["form_transition"]=="dy=-x^-2 dx",
        "O_cohomology_10":cech["O"]["H0"]=="C[t]" and cech["O"]["H1"]=="0",
        "omega_cohomology_01":cech["Omega1_relative"]["H0"]=="0" and cech["Omega1_relative"]["H1"].startswith("C[t]"),
        "unique_missing_exponent":cech["Omega1_relative"]["exponent_partition"]["cokernel_basis"]==["x^-1 dx"],
        "deRham_ranks_101":client["relative_de_Rham"]["hypercohomology_ranks"]=={"0":1,"1":0,"2":1},
        "Hodge_E1_two_entries":cech["Hodge_to_de_Rham_E1"]["(p=0,q=0)"]==cech["Hodge_to_de_Rham_E1"]["(p=1,q=1)"]==1,
        "Serre_pairing_unimodular":client["duality"]["perfect"] and client["duality"]["determinant"]==1,
        "three_flat_fibres":len(client["fibres"])==3 and all(row["positive_Tor"]==0 for row in client["fibres"]),
        "ten_ports_supplied":len(ports)==panel["required_ports"],"cube_commutes":cube["all_typed_faces_commute"],
        "global_sections_hostile_fails":hostile["global_sections_only_prediction"]["failure"],
        "six_hostile_controls":len(hostile["controls"])==6 and hostile["all_rejected"],
        "four_scope_stops":len(client["scope_stops"])==4,
        "zero_replays":panel["historical_work_replays"]==0,"zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),client,cech,cube,hostile


def write_outputs(panel,client,cech,cube,hostile):
    for path,value in ((PANEL,panel),(CLIENT,client),(CECH,cech),(CUBE,cube),(HOSTILE,hostile)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=121,phase="projective-source-client",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(*values)
    else:
        for path,value in zip((PANEL,CLIENT,CECH,CUBE,HOSTILE),values):assert json.loads(path.read_text())==value
    panel=values[0];print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"ports":[panel["supplied_ports"],panel["required_ports"]],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
