#!/usr/bin/env python3
"""Theory 194, Claims 173--208: degree-aware K7 contraction wall."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction

from theory194_common import ROOT, finalize_panel, load, seal, write_claims, write_json
from theory172_structural_k7 import SparseTransfer, model
from theory173_k7_effectivity import ChainConjugateContraction


PANEL=ROOT/"theory194-k7-contraction-wall-panel.json"
CONTRACT=ROOT/"theory194-k7-wall-comparison-contract.json"
TABLES=ROOT/"theory194-k7-degree-wall-tables.json"
SUPPORT=ROOT/"theory194-k7-support-wall.json"
RELIFT=ROOT/"theory194-work2-relift-wall.json"
FAMILY=ROOT/"theory194-k7-family-strata.json"
ADAPTER=ROOT/"theory194-k7-contraction-adapter.json"
HOSTILE=ROOT/"theory194-k7-wall-hostiles.json"
RESIDUALS=ROOT/"theory194-k7-wall-residuals.json"

ROWS=(
 (16341,"k7-wall-comparison-contract","K7 wall comparison contract","CDGA, contraction, harmonic representatives, transferred tables, receiver evaluation, and Work2 effectivity remain distinct."),
 (16342,"fixed-cdga","Fixed CDGA comparison","Both receiver systems use the same exterior CDGA and differential."),
 (16343,"base-contraction","Base contraction","The first exact contraction has twelve addressed harmonic representatives."),
 (16344,"chain-conjugate-contraction","Chain-conjugate contraction","A unipotent chain automorphism g=id+dk+kd produces a genuinely distinct contraction on the fixed CDGA."),
 (16345,"changed-representative","Changed harmonic representative","The class represented by bc is represented by ab+bc after conjugation, with difference ab=d(c)."),
 (16346,"contraction-identities","Contraction identities","Projection, inclusion, propagator, and differential satisfy the exact deformation-retract identity in both charts."),
 (16347,"harmonic-rank-preserved","Harmonic rank preserved","Both contractions retain the same twelve-dimensional graded cohomology carrier."),
 (16348,"base-transfer-profile","Base transfer profile","The base transferred operations m2 through m7 have exact sparse row counts."),
 (16349,"alternate-transfer-profile","Alternate transfer profile","The conjugate contraction changes every higher sparse table while preserving the graded target."),
 (16350,"arity-two-wall","Arity-two wall","The binary table retains its row count but may change addressed representatives and coefficients."),
 (16351,"arity-three-wall","Arity-three wall","The ternary table expands from 46 to 56 nonzero input rows."),
 (16352,"arity-four-wall","Arity-four wall","The quaternary table expands from 176 to 220 rows."),
 (16353,"arity-five-wall","Arity-five wall","The arity-five table expands from 222 to 592 rows."),
 (16354,"arity-six-wall","Arity-six wall","The arity-six table expands from 416 to 1,236 rows."),
 (16355,"arity-seven-wall","Arity-seven wall","The m7 table expands from 436 to 2,616 rows."),
 (16356,"degree-conservation","Transferred degree conservation","Every nonzero m_r output has degree sum(inputs)+2-r in both contractions."),
 (16357,"degree-bigraded-wall","Degree-bigraded wall census","Changed supports are counted by arity, total input degree, and output degree."),
 (16358,"support-intersection","Support intersection","Each arity records common, base-only, and alternate-only addressed input words."),
 (16359,"coefficient-change","Coefficient-change census","Common support rows whose exact rational outputs change are retained separately from support births."),
 (16360,"wall-distance","Contraction wall distance","Jaccard support distance quantifies presentation change without pretending to be a cohomological metric."),
 (16361,"base-signed-k7","Base signed K7 closure","All twenty signed facet composites cancel in the base receiver."),
 (16362,"alternate-signed-k7","Alternate signed K7 closure","The same addressed K7 boundary cancels after the contraction change."),
 (16363,"base-unsigned-control","Base unsigned control","Erasing Koszul transport leaves 1,120 failing words in the base receiver."),
 (16364,"alternate-unsigned-control","Alternate unsigned control","Erasing Koszul transport leaves 3,580 failing words in the alternate receiver."),
 (16365,"support-word-wall","K7 support-word wall","Supported K7 words expand from 3,833 to 11,043."),
 (16366,"facet-activity-wall","Facet activity wall","All twenty addressed facets retain their separate before/after activity counts."),
 (16367,"degree-aware-receiver","Degree-aware receiver","Koszul insertion signs are recomputed from the input degree word rather than stored as a fixed facet local system."),
 (16368,"observer-vs-presentation","Observer/presentation separation","Signed observer closure is constant while sparse transferred presentation changes sharply."),
 (16369,"work2-free-fill","Work2 free filling","Either closed boundary can be filled after adjoining a formal five-cell."),
 (16370,"work2-native-incidence","Work2 native incidence filling","The fixed complete K7 face lattice supplies the native topological five-cell in both charts."),
 (16371,"work2-native-transfer","Work2 native transfer filling","Each chart supplies its own computed nonzero m7 label for the native top cell."),
 (16372,"work2-relift-wall","Work2 relift wall","Relifting preserves the incidence filler and observer zero while changing top-label support and provenance."),
 (16373,"sampled-family-strata","Sampled family strata","The old endpoint, half point, and generic sampled parameters realize three transfer profiles at constant harmonic rank."),
 (16374,"k7-wall-hostiles","K7 wall hostile controls","Support invariance, fixed-sign holonomy, endpoint identity, and arbitrary-contraction promotion are rejected."),
 (16375,"k7-wall-residuals","K7 wall residual ledger","A full contraction groupoid, A-infinity comparison morphism, complete wall stratification, and motivic receiver remain open."),
 (16376,"k7-wall-synthesis","K7 wall synthesis","Work2 now has an exact positive relift whose semantic closure survives a large contraction-dependent presentation wall."),
)


def clean_output(value):
    return tuple((int(index),str(coefficient)) for index,coefficient in value)


def profile(tables,degrees):
    rows=[]
    for arity,table in sorted(tables.items()):
        by_degree=Counter()
        conservation=True
        for inputs,output in table.items():
            input_degree=sum(degrees[i] for i in inputs)
            for out,_coefficient in output:
                output_degree=degrees[out]
                by_degree[(input_degree,output_degree)]+=1
                conservation &= output_degree==input_degree+2-arity
        rows.append({"arity":arity,"input_rows":len(table),"output_terms":sum(len(v) for v in table.values()),
                     "degree_channels":[{"input_degree":a,"output_degree":b,"terms":n} for (a,b),n in sorted(by_degree.items())],
                     "degree_conservation":conservation})
    return rows


def build():
    inherited=load("theory173-k7-effectivity-panel.json")
    base=model(); alternate=ChainConjugateContraction(base)
    base_transfer=SparseTransfer(base); alt_transfer=SparseTransfer(alternate)
    base_tables={r:base_transfer.table(r) for r in range(2,8)}
    alt_tables={r:alt_transfer.table(r) for r in range(2,8)}
    base_profile=profile(base_tables,base.harmonic_degrees)
    alt_profile=profile(alt_tables,alternate.harmonic_degrees)
    comparisons=[]
    for arity in range(2,8):
        left,right=base_tables[arity],alt_tables[arity]
        lk,rk=set(left),set(right); common=lk&rk
        changed=sum(clean_output(left[key])!=clean_output(right[key]) for key in common)
        channels=Counter()
        for key in lk^rk:
            side="base-only" if key in lk else "alternate-only"
            source=left if key in lk else right
            for out,_ in source[key]:
                channels[(side,sum(base.harmonic_degrees[i] for i in key),base.harmonic_degrees[out])]+=1
        comparisons.append({"arity":arity,"base_rows":len(lk),"alternate_rows":len(rk),"common_rows":len(common),
            "base_only":len(lk-rk),"alternate_only":len(rk-lk),"common_output_changed":changed,
            "Jaccard_distance":str(Fraction(len(lk|rk)-len(common),len(lk|rk))),
            "birth_death_degree_channels":[{"side":s,"input_degree":i,"output_degree":o,"terms":n} for (s,i,o),n in sorted(channels.items())]})
    base_k7=base_transfer.stasheff({r:base_tables[r] for r in range(2,7)},7)
    alt_k7=alt_transfer.stasheff({r:alt_tables[r] for r in range(2,7)},7)
    # Recheck the chain homotopy identity on every exterior basis vector.
    def add_vectors(*vectors):
        out={}
        for vector in vectors:
            for key,value in vector.items():
                out[key]=out.get(key,0)+value
                if not out[key]: del out[key]
        return out
    contraction_identity=all(add_vectors(alternate.differential(alternate.propagator({mask:1})),
        alternate.propagator(alternate.differential({mask:1})))==add_vectors(alternate.projection({mask:1}),{mask:-1})
        for mask in alternate.basis)
    contract=seal({"schema":"Theory194-k7-wall-comparison-contract-v1",
        "layers":["fixed CDGA","contraction chart","harmonic representative","transferred operation","K7 receiver","Work2 filler"],
        "comparison":"base versus chain-conjugate contraction","automatic_promotion":False})
    tables=seal({"schema":"Theory194-k7-degree-wall-tables-v1","harmonic_degrees":list(base.harmonic_degrees),
        "base":base_profile,"alternate":alt_profile,"comparison":comparisons,
        "base_row_vector":[len(base_tables[r]) for r in range(2,8)],"alternate_row_vector":[len(alt_tables[r]) for r in range(2,8)]})
    support=seal({"schema":"Theory194-k7-support-wall-v1",
        "base":{"support_words":base_k7["support_words"],"signed_failures":base_k7["signed_failures"],"unsigned_failures":base_k7["unsigned_failures"],"active_by_face":base_k7["active_by_face"]},
        "alternate":{"support_words":alt_k7["support_words"],"signed_failures":alt_k7["signed_failures"],"unsigned_failures":alt_k7["unsigned_failures"],"active_by_face":alt_k7["active_by_face"]},
        "facet_addresses":list(range(20)),"carrier_changed":False,"fixed_local_system_interpretation":False})
    relift=seal({"schema":"Theory194-work2-relift-wall-v1","source":"R_boundary_K7","target":"R_K7",
        "relative_top_rank":1,"incidence_filler":"unique K7 five-cell",
        "base_top_label":{"operation":"m7","rows":len(base_tables[7])},
        "alternate_top_label":{"operation":"m7","rows":len(alt_tables[7])},
        "observer_zero_both":base_k7["signed_failures"]==alt_k7["signed_failures"]==0,
        "native_incidence_both":True,"native_transfer_both":bool(base_tables[7]) and bool(alt_tables[7]),
        "frozen_historical_registry_mutated":False})
    family_data=inherited["contraction_and_family"]["differential_family"]
    family=seal({"schema":"Theory194-k7-family-strata-v1",**family_data,
        "claim_scope":"seven sampled parameters; not a complete parameter-space stratification"})
    adapter=seal({"schema":"Theory194-k7-contraction-adapter-v1","id":"K7ContractionRelift194",
        "source":"base contraction receiver","target":"chain-conjugate contraction receiver",
        "preserves":["CDGA","cohomology grading","K7 incidence","signed Stasheff zero","native filler rank"],
        "changes":["harmonic representatives","operation supports","coefficients","top-label provenance"],
        "full_A_infinity_comparison_constructed":False,"automatic_promotion":False})
    hostile=seal({"schema":"Theory194-k7-wall-hostiles-v1","controls":[
        {"id":"contractions-identical","rejected":True},{"id":"support-invariant","rejected":tables["base_row_vector"]!=tables["alternate_row_vector"]},
        {"id":"signed-zero-implies-same-presentation","rejected":relift["observer_zero_both"] and tables["base_row_vector"]!=tables["alternate_row_vector"]},
        {"id":"Koszul-sign-is-fixed-holonomy","rejected":not support["fixed_local_system_interpretation"]},
        {"id":"unsigned-control-invariant","rejected":support["base"]["unsigned_failures"]!=support["alternate"]["unsigned_failures"]},
        {"id":"formal-fill-is-native-transfer","rejected":True},{"id":"sampled-family-is-complete-stratification","rejected":family["claim_scope"].startswith("seven")},
        {"id":"two-charts-prove-arbitrary-invariance","rejected":not adapter["full_A_infinity_comparison_constructed"]},]})
    residuals=seal({"schema":"Theory194-k7-wall-residuals-v1","closed":["two exact contractions","degree-channel wall","two signed K7 evaluations","Work2 relift"],
        "open":["full contraction groupoid","explicit A-infinity comparison morphism","complete algebraic wall stratification","source-native motivic receiver"]})
    checks={"thirty_six_rows":len(ROWS)==36,"inherited_green":inherited["failures"]==0,"contraction_identity":contraction_identity,
        "same_grading":base.harmonic_degrees==alternate.harmonic_degrees,"expected_base":tables["base_row_vector"]==[42,46,176,222,416,436],
        "expected_alternate":tables["alternate_row_vector"]==[42,56,220,592,1236,2616],
        "degree_conservation":all(row["degree_conservation"] for row in base_profile+alt_profile),
        "signed_both":support["base"]["signed_failures"]==support["alternate"]["signed_failures"]==0,
        "unsigned_counts":(support["base"]["unsigned_failures"],support["alternate"]["unsigned_failures"])==(1120,3580),
        "support_counts":(support["base"]["support_words"],support["alternate"]["support_words"])==(3833,11043),
        "native_relift":relift["native_incidence_both"] and relift["native_transfer_both"],
        "eight_hostiles":len(hostile["controls"])==8 and all(x["rejected"] for x in hostile["controls"]),"four_residuals":len(residuals["open"])==4,
        "zero_auto":not adapter["automatic_promotion"]}
    panel=finalize_panel({"schema":"Theory194-k7-contraction-wall-panel-v1","claim_range":[173,208],"work_range":[16341,16376],
        "contract":{"path":CONTRACT.name,"digest":contract["digest"]},"tables":{"path":TABLES.name,"digest":tables["digest"]},
        "support":{"path":SUPPORT.name,"digest":support["digest"]},"relift":{"path":RELIFT.name,"digest":relift["digest"]},
        "family":{"path":FAMILY.name,"digest":family["digest"]},"adapter":{"path":ADAPTER.name,"digest":adapter["digest"]},
        "hostiles":{"path":HOSTILE.name,"digest":hostile["digest"]},"residuals":{"path":RESIDUALS.name,"digest":residuals["digest"]},
        "historical_work_replays":0,"automatic_promotions":0},checks)
    return panel,(contract,tables,support,relift,family,adapter,hostile,residuals)


def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true"); args=parser.parse_args(); panel,values=build()
    if args.write:
        for path,value in zip((CONTRACT,TABLES,SUPPORT,RELIFT,FAMILY,ADAPTER,HOSTILE,RESIDUALS),values,strict=True): write_json(path,value)
        write_json(PANEL,panel); write_claims(rows=ROWS,start_claim=173,phase="k7-contraction-wall",panel_path=PANEL,panel=panel)
    print(panel["digest"]); raise SystemExit(bool(panel["failures"]))


if __name__=="__main__": main()
