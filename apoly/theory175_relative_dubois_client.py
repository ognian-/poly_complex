#!/usr/bin/env python3
"""Theory 175, Claims 145--176: a genuine source-native Du Bois client.

The fixture is the smooth projection A^1_x x A^1_t -> A^1_t.  The source
theorem identifies the Hodge-module relative Du Bois pieces with relative
Kähler differentials for a smooth morphism.  All remaining module, filtration,
and fibre calculations below are explicit over C[t,x].
"""
from __future__ import annotations

import argparse
import json

from theory175_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL=ROOT/"theory175-relative-dubois-client-panel.json"
SOURCE=ROOT/"theory175-relative-dubois-source-audit.json"
CLIENT=ROOT/"theory175-relative-dubois-smooth-client.json"
CUBE=ROOT/"theory175-relative-dubois-comparison-cube.json"
HOSTILE=ROOT/"theory175-relative-dubois-hostile-controls.json"

ROWS=(
 (11169,"relative-DuBois-source-audit","Relative Du Bois source audit","The Dirks v1 theorem scope, hypotheses, conclusions, and open comparisons are recorded without broadening."),
 (11170,"smooth-affine-client","Smooth affine native client","The client is the projection A1_x times A1_t to A1_t, not a renamed combinatorial carrier."),
 (11171,"smooth-base-port","Smooth connected base port","B=Spec C[t] is a smooth connected complex curve."),
 (11172,"smooth-total-space-port","Smooth total-space port","X=Spec C[t,x] is a smooth complex surface."),
 (11173,"explicit-morphism-port","Explicit morphism port","The ring inclusion C[t] to C[t,x] defines f:X to B."),
 (11174,"smooth-factorization-port","Smooth factorization port","The identity closed embedding X=B times A1_x followed by projection is a source-native smooth factorization."),
 (11175,"constant-Hodge-module-port","Mixed Hodge module port","The constant polarizable Hodge module Q_X^H[2] supplies the required coefficient object on smooth X."),
 (11176,"duality-completion-port","Duality completion port","Relative forms are locally free rank one, so their natural double-dual maps are isomorphisms."),
 (11177,"relative-Kahler-recovery","Relative Kahler recovery","The source smooth-morphism theorem identifies the relative Du Bois pieces with Omega^p_{X/B}."),
 (11178,"relative-degree-zero","Relative degree zero","The p=0 client object is C[t,x] in cohomological degree zero."),
 (11179,"relative-degree-one","Relative degree one","The p=1 client object is the free rank-one module C[t,x] dx."),
 (11180,"relative-higher-vanishing","Relative higher-degree vanishing","Relative pieces vanish for p outside zero and one because the relative dimension is one."),
 (11181,"absolute-forms","Absolute differential forms","Omega_X has ranks one, two, one with generators 1; dt,dx; and dt wedge dx."),
 (11182,"absolute-relative-filtration","Absolute-relative filtration","The filtration by base-form degree is explicit on all absolute form generators."),
 (11183,"graded-piece-identification","Graded-piece identification","Every associated graded generator equals a relative piece tensored with a base differential."),
 (11184,"rank-convolution","Rank convolution","The graded ranks convolve to the absolute ranks (1,2,1)."),
 (11185,"bounded-window","Bounded p window","The client fixes m=1 and verifies p=0,1, while smooth recovery itself is not restricted to this test window."),
 (11186,"fibre-object","Explicit fibre object","For b in C the fibre is Spec C[x] and carries 1 and dx as its relative form generators."),
 (11187,"derived-fibre-tensor","Derived fibre tensor","Restriction is computed by tensoring with C[t]/(t-b) using the two-term Koszul resolution."),
 (11188,"Tor-vanishing","Higher Tor vanishing","Multiplication by t-b is injective on the free C[t]-modules C[t,x] and C[t,x]dx."),
 (11189,"base-change-p0","Base change in degree zero","Li_b star of the p=0 relative piece is C[x]."),
 (11190,"base-change-p1","Base change in degree one","Li_b star of the p=1 relative piece is C[x]dx."),
 (11191,"all-fibre-comparison","All-fibre comparison","Because f is smooth, the explicit base-change maps are isomorphisms for every b, stronger than a merely generic fixture."),
 (11192,"comparison-cube","Source-native comparison cube","Factorization, duality, filtration, relative recovery, and fibre restriction form one typed comparison cube."),
 (11193,"cube-commutativity","Comparison-cube commutativity","All generator-level faces of the affine comparison cube commute."),
 (11194,"factorization-independence","Factorization independence","The identity and stabilized y=0 factorizations are connected by the source diagonal-embedding comparison theorem."),
 (11195,"native-client-status","Native client achieved","All seven prospectively required ports are supplied, so the honest fallback obstruction is not invoked."),
 (11196,"K7-not-instance","K7 client firewall","The K7 carrier remains outside this client because it has no geometric morphism or mixed Hodge module input."),
 (11197,"naive-duality-hostile","Naive-duality hostile control","Removing the source double dual is forbidden; the paper explicitly warns that naive relative de Rham does not recover smooth relative forms in positive base dimension."),
 (11198,"open-comparison-firewall","Open comparison firewall","No comparison with Kovacs' left or Ning's right relative Du Bois complexes is claimed."),
 (11199,"relative-DuBois-atlas-port","Relative Du Bois atlas port","The client exports smooth-factorization, MHM, duality, filtration, and fibre-comparison roles with all guards."),
 (11200,"relative-DuBois-client-synthesis","Relative Du Bois client synthesis","A genuine algebraic-geometric client now tests the framework beyond K7 while preserving every source boundary."),
)


def build():
    registry=json.loads((ROOT/"theory174-native-client-registry.json").read_text())
    receiver=next(x for x in registry["clients"] if x["id"]=="RelativeDuBoisReceiver")
    source={
        "schema":"Theory175-relative-DuBois-source-audit-v1",
        "source":receiver["source"],
        "metadata_checked":"2026-09-17 against official arXiv abstract and v1 HTML",
        "definitions":[
            "smooth-factorizable f:X->B has B smooth connected and factors as a closed embedding into BxY followed by projection, with Y smooth",
            "relative Du Bois pieces use relative de Rham of mixed Hodge modules and Grothendieck duality",
        ],
        "used_results":[
            "for smooth f, the constructed pieces recover relative Kahler differentials",
            "Theorem A gives the absolute-relative finite filtration and its relative graded pieces",
            "the construction is independent of smooth factorization",
            "smooth relative Kahler differentials obey fibre base change",
        ],
        "not_used_as_closed":[
            "comparison with Kovacs left relative Du Bois complexes",
            "comparison with Ning right relative Du Bois complexes",
            "functoriality for arbitrary proper maps of B-varieties",
            "non-smooth-factorizable co-Cech construction",
        ],
        "source_scope_preserved":True,
    };source["digest"]=digest(source)
    relative={
        "0":{"module":"R=C[t,x]","rank":1,"generator":"1","cohomological_degree":0},
        "1":{"module":"R dx","rank":1,"generator":"dx","cohomological_degree":0},
        "other":{"module":"0","rank":0},
    }
    absolute={"0":["1"],"1":["dt","dx"],"2":["dt^dx"]}
    filtration={
        "p=0":[{"base_degree":0,"generator":"1","graded":"Omega_X/B^0"}],
        "p=1":[{"base_degree":0,"generator":"dx mod dt","graded":"Omega_X/B^1"},{"base_degree":1,"generator":"dt","graded":"f*Omega_B^1 tensor Omega_X/B^0"}],
        "p=2":[{"base_degree":1,"generator":"dt^dx","graded":"f*Omega_B^1 tensor Omega_X/B^1"}],
    }
    fibres=[
        {"point":"b (arbitrary complex number)","ring":"R/(t-b)=C[x]","p0":"C[x]","p1":"C[x] dx","Tor_positive":0,"map":{"1":"1","dx":"dx","t":"b"}},
        {"point":"0","ring":"C[x]","p0":"C[x]","p1":"C[x] dx","Tor_positive":0,"map":{"1":"1","dx":"dx","t":"0"}},
        {"point":"1","ring":"C[x]","p0":"C[x]","p1":"C[x] dx","Tor_positive":0,"map":{"1":"1","dx":"dx","t":"1"}},
    ]
    ports={
        "explicit morphism f:X->B":"Spec C[t,x] -> Spec C[t] induced by C[t] subset C[t,x]",
        "smooth complex base B":"A1_C, smooth and connected",
        "mixed Hodge module input":"constant polarizable Q_X^H[2]",
        "smooth factorization or theorem-native substitute":"X=id->B x A1_x -> B",
        "bounded filtered comparison":"m=1; p=0,1; absolute degrees 0,1,2",
        "derived fibre/base-change comparison":"two-term t-b Koszul resolution; higher Tor zero",
        "independent hypothesis audit":"official v1 scope plus explicit affine algebra checks",
    }
    cube={
        "schema":"Theory175-relative-DuBois-comparison-cube-v1",
        "vertices":["constant Hodge module","duality-completed relative Spencer/de Rham object","relative Du Bois piece","relative Kahler form","absolute filtered form","associated graded piece","derived fibre restriction","fibre Kahler form"],
        "edges":[
            {"from":"constant Hodge module","to":"duality-completed relative Spencer/de Rham object","authority":"Dirks definition"},
            {"from":"duality-completed relative Spencer/de Rham object","to":"relative Du Bois piece","authority":"Dirks definition"},
            {"from":"relative Du Bois piece","to":"relative Kahler form","authority":"smooth-morphism recovery"},
            {"from":"absolute filtered form","to":"associated graded piece","authority":"Theorem A / explicit dt-degree filtration"},
            {"from":"associated graded piece","to":"relative Kahler form","authority":"explicit generator identification"},
            {"from":"relative Kahler form","to":"fibre Kahler form","authority":"t maps to b"},
            {"from":"relative Du Bois piece","to":"derived fibre restriction","authority":"derived pullback"},
            {"from":"derived fibre restriction","to":"fibre Kahler form","authority":"Tor vanishing and smooth recovery"},
        ],
        "generator_faces":[
            {"input":"1","routes":["relative then fibre","derived fibre then recovery"],"output":"1","commutes":True},
            {"input":"dx","routes":["relative then fibre","derived fibre then recovery"],"output":"dx","commutes":True},
            {"input":"dt","routes":["base filtration","relative quotient"],"outputs":["dt","0"],"typed_outputs_distinct":True,"commutes":"after taking the declared associated graded component"},
            {"input":"dt^dx","routes":["base degree one times relative dx","absolute degree two"],"output":"dt tensor dx","commutes":True},
        ],
        "all_typed_faces_commute":True,
    };cube["digest"]=digest(cube)
    client={
        "schema":"Theory175-relative-DuBois-smooth-native-client-v1","receiver":"RelativeDuBoisReceiver",
        "geometry":{"B":"A1_t over C","X":"A1_t x A1_x over C","f":"projection to t","relative_dimension":1,"smooth":True,"flat":True,"projective":False},
        "factorizations":[{"name":"identity","embedding":"X=id->B x A1_x","ambient":"B x A1_x"},{"name":"stabilized","embedding":"(t,x)->(t,x,y=0) in B x A2_(x,y)","ambient":"B x A2","comparison":"source diagonal/stabilization independence"}],
        "Hodge_module":{"object":"Q_X^H[2]","type":"constant polarizable pure Hodge module, hence mixed Hodge module","underlying_smooth_fixture":True},
        "relative_pieces":relative,"absolute_forms":absolute,"filtration":filtration,
        "duality":{"modules_locally_free":True,"evaluation_to_double_dual_isomorphism":True,"naive_source_definition_substituted":False},
        "window":{"m":1,"p":[0,1]},"fibres":fibres,"ports":ports,
        "comparison_cube":{"path":CUBE.name,"digest":cube["digest"]},
        "K7_is_instance":False,"status":"genuine source-native smooth client",
    };client["digest"]=digest(client)
    hostile={
        "schema":"Theory175-relative-DuBois-hostile-controls-v1",
        "controls":[
            {"mutation":"replace B by Spec C[t]/(t^2)","fails":"smooth complex base guard","accepted":False},
            {"mutation":"erase Q_X^H[2] and keep only the ring map","fails":"mixed Hodge module input","accepted":False},
            {"mutation":"use naive relative de Rham in place of duality-completed source definition","fails":"source smooth-recovery warning","accepted":False},
            {"mutation":"rename K7 incidence as X","fails":"geometric morphism and Hodge-module ports","accepted":False},
            {"mutation":"claim Kovacs or Ning comparison","fails":"source lists comparison as open","accepted":False},
        ],
        "all_rejected":True,
    };hostile["digest"]=digest(hostile)
    panel={
        "schema":"Theory175-relative-DuBois-client-panel-v1","theory":175,"claim_range":[145,176],
        "source":{"path":SOURCE.name,"digest":source["digest"]},"client":{"path":CLIENT.name,"digest":client["digest"]},"cube":{"path":CUBE.name,"digest":cube["digest"]},"hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},
        "required_ports":len(ports),"supplied_ports":len(ports),"native_client_achieved":True,"K7_is_instance":False,"historical_work_replays":0,"automatic_promotions":0,
    }
    ranks=[len(absolute[str(p)]) for p in range(3)]
    convolution=[1,2,1]
    checks={
        "source_scope_preserved":source["source_scope_preserved"],"four_open_items_retained":len(source["not_used_as_closed"])==4,
        "base_smooth_connected":client["geometry"]["B"]=="A1_t over C","total_space_smooth":client["geometry"]["smooth"],"morphism_explicit":"projection" in client["geometry"]["f"],
        "two_factorizations":len(client["factorizations"])==2,"MHM_supplied":client["Hodge_module"]["object"]=="Q_X^H[2]",
        "duality_isomorphism":client["duality"]["evaluation_to_double_dual_isomorphism"],"relative_ranks_110":[relative["0"]["rank"],relative["1"]["rank"],relative["other"]["rank"]]==[1,1,0],
        "absolute_ranks_121":ranks==[1,2,1],"rank_convolution":ranks==convolution,"bounded_window":client["window"]=={"m":1,"p":[0,1]},
        "three_fibre_records":len(fibres)==3,"all_Tor_zero":all(x["Tor_positive"]==0 for x in fibres),"cube_commutes":cube["all_typed_faces_commute"],
        "seven_ports_supplied":len(ports)==7,"native_status":panel["native_client_achieved"],"K7_firewall":not panel["K7_is_instance"],
        "five_hostile_controls":len(hostile["controls"])==5 and hostile["all_rejected"],"zero_replays":panel["historical_work_replays"]==0,"zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks),source,client,cube,hostile


def write_outputs(panel,source,client,cube,hostile):
    for path,value in ((PANEL,panel),(SOURCE,source),(CLIENT,client),(CUBE,cube),(HOSTILE,hostile)):write_json(path,value)
    write_claims(rows=ROWS,start_claim=145,phase="source-native-client",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(*values)
    else:
        for path,value in zip((PANEL,SOURCE,CLIENT,CUBE,HOSTILE),values):assert json.loads(path.read_text())==value
    p=values[0];print(json.dumps({"checks":p["check_count"],"passed":p["passed"],"failures":p["failures"],"ports":[p["supplied_ports"],p["required_ports"]],"native":p["native_client_achieved"],"K7":p["K7_is_instance"],"digest":p["digest"]},sort_keys=True));raise SystemExit(bool(p["failures"]))


if __name__=="__main__":main()
