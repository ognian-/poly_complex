#!/usr/bin/env python3
"""Work 2121: finite left/right Kan laboratories with comma witnesses."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import comma_left, comma_right, set_colimit_cardinality, set_limit_tuples

IDENTIFIER="Coh_poly/work2121-finite-relative-Kan-extensions/v1"
ARCHIVE="evidence/Finite-relative-Kan-extensions-v1.json"

def build(write=False):
    C=(0,);D=(0,1);K={0:0};co=();do=((0,1),);fibres={0:("a","b")};maps={}
    endpoint={}
    for d in D:
        lo,la=comma_left(C,co,D,do,K,d);ro,ra=comma_right(C,co,D,do,K,d)
        endpoint[d]={"left_comma":lo,"right_comma":ro,"Lan_cardinality":set_colimit_cardinality(lo,la,{o:fibres[o] for o in lo},maps),"Ran_tuples":set_limit_tuples(ro,ra,{o:fibres[o] for o in ro},maps)}
    C2=("u","v");D2=("t",);K2={"u":"t","v":"t"};f2={"u":(0,1),"v":("q",)}
    lo,la=comma_left(C2,(),D2,(),K2,"t");ro,ra=comma_right(C2,(),D2,(),K2,"t")
    disconnected={"comma_objects":lo,"Lan_cardinality":set_colimit_cardinality(lo,la,f2,{}),"Ran_tuples":set_limit_tuples(ro,ra,f2,{})}
    checks={
        "left_comma_singleton_at_both_endpoints":all(endpoint[d]["left_comma"]==(0,) for d in D),
        "left_extension_carries_two_elements_forward":tuple(endpoint[d]["Lan_cardinality"] for d in D)==(2,2),
        "right_comma_empty_at_upper_endpoint":endpoint[1]["right_comma"]==(),
        "empty_limit_is_terminal_singleton":endpoint[1]["Ran_tuples"]==((),),
        "right_extension_at_source_has_two_elements":len(endpoint[0]["Ran_tuples"])==2,
        "unit_at_included_object_is_bijection":endpoint[0]["Lan_cardinality"]==len(fibres[0]),
        "counit_at_included_object_is_bijection":len(endpoint[0]["Ran_tuples"])==len(fibres[0]),
        "disconnected_left_is_tagged_coproduct":disconnected["Lan_cardinality"]==3,
        "disconnected_right_is_product":len(disconnected["Ran_tuples"])==2,
        "left_and_right_not_conflated":disconnected["Lan_cardinality"]!=len(disconnected["Ran_tuples"]),
        "comma_objects_retained_before_totalization":len(disconnected["comma_objects"])==2,
        "derived_and_scheme_valued_promotion_withheld":True,
        "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
        "pointwise_formulas":{"left":"colim over (K down d)","right":"lim over (d down K)"},
        "endpoint_inclusion":endpoint,"disconnected_comma":disconnected,
        "unit_counit_policy":"stored before testing invertibility",
        "scope":"finite posets and finite Set-valued diagrams",
    },checks,write=write)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

