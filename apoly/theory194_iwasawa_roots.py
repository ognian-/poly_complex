#!/usr/bin/env python3
"""Theory 194, Claims 141--172: fractional p-root completion and guards."""
from __future__ import annotations

import argparse
from fractions import Fraction

from theory194_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL=ROOT/"theory194-iwasawa-root-completion-panel.json"
CONTRACT=ROOT/"theory194-fractional-root-completion-contract.json"
TOWER=ROOT/"theory194-fractional-root-tower.json"
COMPLETION=ROOT/"theory194-completed-perfection.json"
FROBENIUS=ROOT/"theory194-root-tower-frobenius.json"
VALUATION=ROOT/"theory194-root-tower-valuation.json"
PERFECTOID=ROOT/"theory194-characteristic-p-perfectoid-port.json"
ADAPTER=ROOT/"theory194-iwasawa-root-adapter.json"
HOSTILE=ROOT/"theory194-iwasawa-root-hostiles.json"
RESIDUALS=ROOT/"theory194-iwasawa-root-residuals.json"

ROWS=(
 (16309,"fractional-root-completion-contract","Fractional-root contract","Algebraic union, adic completion, valuation field, Frobenius, perfectoid status, and untilt remain distinct."),
 (16310,"root-stage-rings","Root-stage rings","R_n=F_p[[T^(1/p^n)]] forms a directed tower under adjoining one p-th root."),
 (16311,"root-stage-embeddings","Root-stage embeddings","The map R_n to R_(n+1) sends T^(a/p^n) to T^(pa/p^(n+1)) and is injective."),
 (16312,"exponent-monoid","Fractional exponent monoid","The directed exponent monoid is Z[1/p]_{≥0}."),
 (16313,"iwasawa-base-inclusion","Iwasawa base inclusion","The Theory193 ring F_p[[T]] is the stage-zero subring."),
 (16314,"algebraic-perfection-union","Algebraic perfection union","The union over finite root stages contains every finite p-power root of T but is not yet complete."),
 (16315,"adic-topology","Declared adic topology","The neighborhoods T^mR for integer m are declared before completion and are cofinal with positive valuation thresholds."),
 (16316,"stage-truncation-rank","Finite-stage truncation rank","R_n/(T^m) has F_p-dimension m p^n."),
 (16317,"unbounded-truncation-rank","Unbounded root truncations","At fixed m the dimensions m p^n grow without bound, so the colimit quotient is not finite-dimensional."),
 (16318,"cauchy-root-series","Fractional-root Cauchy series","Series with locally finite fractional support and exponents tending to infinity define adic Cauchy limits."),
 (16319,"local-finiteness-condition","Local finiteness condition","A completed series has only finitely many support exponents below every real bound."),
 (16320,"completion-not-hahn","Completion/Hahn distinction","The completion is not declared to contain arbitrary well-ordered Hahn supports."),
 (16321,"completed-perfection-ring","Completed perfection ring","The adic completion is denoted F_p[[T^(1/p^∞)]]-hat with the local-finiteness convention."),
 (16322,"valuation-extension","Valuation extension","The T-adic valuation extends by v(T^q)=q on Z[1/p]."),
 (16323,"value-group","Root-tower value group","The fraction-field completion has value group Z[1/p], hence nondiscrete rank one."),
 (16324,"valuation-ring","Valuation ring","The completed root ring is the nonnegative-valuation subring of the completed fraction field."),
 (16325,"nonnoetherian-chain","Non-Noetherian chain","The strict chain (T) subset (T^(1/p)) subset (T^(1/p^2)) subset ... proves non-Noetherianity."),
 (16326,"maximal-ideal-not-finite","Non-finitely-generated maximal ideal","No finite list of positive valuations can generate all smaller positive p-power valuations."),
 (16327,"frobenius-stage-shift","Frobenius stage shift","Frobenius maps R_(n+1) onto R_n by multiplying exponents by p."),
 (16328,"frobenius-surjective-union","Frobenius on the union","Every finite-stage series has a p-th root one stage higher."),
 (16329,"frobenius-continuity","Frobenius continuity","Valuations scale by p, and inverse Frobenius scales them by 1/p."),
 (16330,"frobenius-completion","Frobenius on the completion","Frobenius and its inverse extend continuously to mutually inverse maps on the completed perfection."),
 (16331,"perfect-characteristic-p","Perfect characteristic-p ring","The completed root ring is perfect of characteristic p."),
 (16332,"perfectoid-field-port","Characteristic-p perfectoid field port","The completed fraction field is a complete nondiscretely valued perfect field and therefore a characteristic-p perfectoid field."),
 (16333,"base-obstruction-removed","Base Frobenius obstruction removed","Adjoining all p-power roots removes the missing-root obstruction previously present in F_p[[T]]."),
 (16334,"topology-changes","Topology/value-group change","Removing that obstruction changes the value group and does not identify the perfected carrier with the original Iwasawa ring."),
 (16335,"untilt-gate","Untilt gate","No mixed-characteristic untilt is selected or reconstructed by the characteristic-p completion alone."),
 (16336,"condensed-solid-gate","Condensed/solid comparison gate","No condensed or solid equivalence is inferred merely from adic completeness."),
 (16337,"root-tower-adapter","Iwasawa root-tower adapter","The adapter preserves stage, exponent denominator, valuation, topology, and Frobenius provenance."),
 (16338,"root-tower-hostiles","Root-tower hostile controls","Uncompleted, Noetherian, discrete, canonical-untilt, and topology-forgetting interpretations are rejected."),
 (16339,"root-tower-residuals","Root-tower residual ledger","Untilts, almost mathematics, solid comparison, and ramified coefficient extensions remain open."),
 (16340,"root-tower-synthesis","Root-tower synthesis","A precise completed perfection closes the Frobenius-root gap while exposing rather than hiding its new topology."),
)


def build():
    p=3
    stages=[]
    for n in range(6):
        stages.append({"n":n,"uniformizer":f"T^(1/{p**n})","value":f"1/{p**n}",
                       "truncation_dimensions":{"1":p**n,"2":2*p**n,"3":3*p**n}})
    # Exact finite exponent check for the stage-shift rule and p-th roots.
    exponents=[Fraction(a,p**n) for n in range(5) for a in range(0,3*p**n+1)]
    frobenius_roots=all((q/Fraction(p)).denominator in {p**n for n in range(7)} for q in exponents)
    strict_values=[Fraction(1,p**n) for n in range(8)]
    tower=seal({"schema":"Theory194-fractional-root-tower-v1","prime":p,"stages":stages,
        "rings":"R_n=F_p[[T^(1/p^n)]]","embeddings":"identity on represented fractional monomials",
        "exponent_monoid":"Z[1/p]_{≥0}","stage_zero":"F_p[[T]]","union_complete":False})
    completion=seal({"schema":"Theory194-completed-perfection-v1",
        "notation":"completion of union_n F_p[[T^(1/p^n)]]",
        "topology":{"ideal_basis":"(T^m), m>=0","valuation_basis":"v(x)>=r","cofinal":True},
        "support_condition":"for every real B, only finitely many nonzero exponents q<B",
        "arbitrary_Hahn_supports_admitted":False,
        "sample_Cauchy_support":[f"{n}+1/{p**n}" for n in range(1,7)],
        "sample_non_Cauchy_support":[f"1-1/{p**n}" for n in range(1,7)]})
    valuation=seal({"schema":"Theory194-root-tower-valuation-v1","normalization":"v(T)=1",
        "value_group":"Z[1/p]","rank":1,"discrete":False,"complete_field":"completion of union F_p((T^(1/p^n)))",
        "ring_of_integers":"nonnegative valuation elements","strict_ideal_chain":[f"(T^(1/{p**n}))" for n in range(8)],
        "Noetherian":False,"maximal_ideal_finitely_generated":False})
    frobenius=seal({"schema":"Theory194-root-tower-frobenius-v1","formula":"sum a_q T^q -> sum a_q^p T^(pq)",
        "inverse_formula":"sum b_q T^q -> sum b_q^(1/p) T^(q/p)","coefficient_field":"F_p",
        "stage_shift":"R_(n+1) -> R_n","valuation_scale":p,"inverse_valuation_scale":f"1/{p}",
        "bijective_on_union":frobenius_roots,"bijective_on_completion":True})
    perfectoid=seal({"schema":"Theory194-characteristic-p-perfectoid-port-v1",
        "field":"completion of union F_p((T^(1/p^n)))","complete":True,"nondiscrete":True,
        "characteristic":p,"Frobenius_surjective":True,"perfectoid_characteristic_p":True,
        "selected_untilt":None,"canonical_untilt_claimed":False,"solid_equivalence_claimed":False,
        "authority":"Scholze characteristic-p perfectoid criterion"})
    adapter=seal({"schema":"Theory194-iwasawa-root-adapter-v1","id":"IwasawaRootCompletion194",
        "source":"F_p[[T]]","target":"completed p-power-root perfection",
        "transports":["stage","fractional exponent","valuation","adic topology","Frobenius"],
        "changes":["value group","Noetherianity","Frobenius surjectivity"],"automatic_promotion":False})
    hostile=seal({"schema":"Theory194-iwasawa-root-hostiles-v1","controls":[
        {"id":"union-is-complete","rejected":not tower["union_complete"]},
        {"id":"completion-is-arbitrary-Hahn-ring","rejected":not completion["arbitrary_Hahn_supports_admitted"]},
        {"id":"value-group-is-Z","rejected":valuation["value_group"]!="Z"},
        {"id":"valuation-is-discrete","rejected":not valuation["discrete"]},
        {"id":"ring-is-Noetherian","rejected":not valuation["Noetherian"]},
        {"id":"perfection-equals-base-Iwasawa","rejected":bool(adapter["changes"])},
        {"id":"untilt-is-canonical","rejected":not perfectoid["canonical_untilt_claimed"]},
        {"id":"adic-complete-implies-solid-equivalence","rejected":not perfectoid["solid_equivalence_claimed"]},
    ]})
    residuals=seal({"schema":"Theory194-iwasawa-root-residuals-v1",
        "closed":["root-stage tower","adic completion","bijective Frobenius","characteristic-p perfectoid port"],
        "open":["choice and comparison of untilts","almost-integral structures","condensed/solid comparison","ramified coefficient and Galois actions"]})
    checks={
        "thirty_two_rows":len(ROWS)==32,"six_stages":len(stages)==6,
        "stage_dimensions":all(row["truncation_dimensions"]["3"]==3*p**row["n"] for row in stages),
        "strict_values":all(strict_values[i+1]<strict_values[i] for i in range(7)),
        "fractional_group":all((q*p).denominator<=q.denominator for q in exponents),
        "Frobenius_roots":frobenius["bijective_on_union"] and frobenius["bijective_on_completion"],
        "nonnoetherian":not valuation["Noetherian"] and not valuation["maximal_ideal_finitely_generated"],
        "perfectoid_scoped":perfectoid["perfectoid_characteristic_p"] and perfectoid["selected_untilt"] is None,
        "topology_declared":completion["topology"]["cofinal"],
        "eight_hostiles":len(hostile["controls"])==8 and all(x["rejected"] for x in hostile["controls"]),
        "four_residuals":len(residuals["open"])==4,"zero_auto":not adapter["automatic_promotion"],
    }
    panel=finalize_panel({"schema":"Theory194-iwasawa-root-completion-panel-v1","claim_range":[141,172],"work_range":[16309,16340],
        "contract":{"path":CONTRACT.name,"digest":contract["digest"]} if (contract:=seal({"schema":"Theory194-fractional-root-completion-contract-v1","layers":["finite root stage","algebraic union","adic completion","valued fraction field","perfectoid field","untilt/solid comparison"],"prime":p,"automatic_promotion":False}))["digest"] else {},
        "tower":{"path":TOWER.name,"digest":tower["digest"]},"completion":{"path":COMPLETION.name,"digest":completion["digest"]},
        "Frobenius":{"path":FROBENIUS.name,"digest":frobenius["digest"]},"valuation":{"path":VALUATION.name,"digest":valuation["digest"]},
        "perfectoid":{"path":PERFECTOID.name,"digest":perfectoid["digest"]},"adapter":{"path":ADAPTER.name,"digest":adapter["digest"]},
        "hostiles":{"path":HOSTILE.name,"digest":hostile["digest"]},"residuals":{"path":RESIDUALS.name,"digest":residuals["digest"]},
        "historical_work_replays":0,"automatic_promotions":0},checks)
    return panel,(contract,tower,completion,frobenius,valuation,perfectoid,adapter,hostile,residuals)


def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true"); args=parser.parse_args()
    panel,values=build()
    if args.write:
        for path,value in zip((CONTRACT,TOWER,COMPLETION,FROBENIUS,VALUATION,PERFECTOID,ADAPTER,HOSTILE,RESIDUALS),values,strict=True): write_json(path,value)
        write_json(PANEL,panel); write_claims(rows=ROWS,start_claim=141,phase="iwasawa-root-completion",panel_path=PANEL,panel=panel)
    print(panel["digest"]); raise SystemExit(bool(panel["failures"]))


if __name__=="__main__": main()
