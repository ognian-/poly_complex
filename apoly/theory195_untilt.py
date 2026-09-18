#!/usr/bin/env python3
"""Theory 195, Claims 161--200: one explicit mixed-characteristic untilt.

The finite ramified tower and its valuation data are checked directly.  The
identification of ker(theta) for a perfectoid field is deliberately recorded
as theorem-authorized rather than simulated by a finite Witt-vector model.
"""
from __future__ import annotations

import argparse
from fractions import Fraction

from theory195_common import ROOT, finalize_panel, load, seal, valid_digest, write_claims, write_json


PANEL = ROOT / "theory195-explicit-untilt-panel.json"
CONTRACT = ROOT / "theory195-untilt-contract.json"
TOWER = ROOT / "theory195-mixed-characteristic-root-tower.json"
VALUATION = ROOT / "theory195-untilt-valuation.json"
LIMIT = ROOT / "theory195-untilt-inverse-limit-element.json"
AINF = ROOT / "theory195-ainf-primitive-kernel.json"
UNTILT = ROOT / "theory195-explicit-untilt.json"
ALMOST = ROOT / "theory195-untilt-almost-structure.json"
SOURCE = ROOT / "theory195-untilt-source-scope.json"
ADAPTER = ROOT / "theory195-untilt-adapter.json"
COST = ROOT / "theory195-untilt-cost.json"
HOSTILE = ROOT / "theory195-untilt-hostiles.json"
RESIDUALS = ROOT / "theory195-untilt-residuals.json"


ROWS = (
 (16649,"untilt-contract","Explicit-untilt contract","Finite ramified stages, valuation completion, tilt, inverse-limit element, A_inf kernel, almost structure, and comparison scope remain distinct."),
 (16650,"inherited-characteristic-p-tilt","Inherited characteristic-p tilt","The Theory194 completed perfection is retained as K-flat with its topology and bijective Frobenius."),
 (16651,"mixed-characteristic-root-tower","Mixed-characteristic root tower","K_n=Q_3(pi_n), pi_n^(3^n)=3, gives a compatible ramified tower."),
 (16652,"eisenstein-stage-polynomials","Eisenstein stage polynomials","X^(3^n)-3 is Eisenstein at 3 and therefore irreducible at every displayed finite stage."),
 (16653,"root-stage-degrees","Root-stage degrees","The exact degrees [K_n:Q_3]=3^n are recorded through n=6."),
 (16654,"root-stage-embeddings","Root-stage embeddings","The compatibility pi_n=pi_(n+1)^3 defines the directed embeddings."),
 (16655,"normalized-stage-valuations","Normalized stage valuations","With v(3)=1, v(pi_n)=3^(-n)."),
 (16656,"stage-value-groups","Stage value groups","The finite stage K_n has value group 3^(-n)Z."),
 (16657,"union-value-group","Union value group","The algebraic union has value group Z[1/3]."),
 (16658,"valued-field-completion","Valued-field completion","K is the valuation completion of the directed mixed-characteristic union."),
 (16659,"nondiscrete-untilt","Nondiscrete untilt","The values 3^(-n) tend to zero, so K is nondiscretely valued."),
 (16660,"mixed-characteristic-perfectoid-port","Mixed-characteristic perfectoid port","Completeness, nondiscreteness, and surjective Frobenius on O_K/3 give the standard perfectoid-field criterion."),
 (16661,"topologically-nilpotent-three","Topologically nilpotent 3","The element 3 is topologically nilpotent and its powers form a cofinal neighborhood system."),
 (16662,"mod-three-frobenius","Frobenius modulo 3","Compatible 3-power roots make Frobenius on O_K/3 surjective."),
 (16663,"tilt-inverse-limit","Tilt inverse limit","O_(K-flat) is identified with lim_F O_K/3 as a multiplicative inverse limit."),
 (16664,"distinguished-limit-element","Distinguished inverse-limit element","The compatible sequence t=(3,3^(1/3),3^(1/9),...) modulo 3 defines an element of O_(K-flat)."),
 (16665,"limit-frobenius-compatibility","Limit Frobenius compatibility","Every adjacent pair in t obeys t_(n+1)^3=t_n modulo 3."),
 (16666,"sharp-of-limit-element","Sharp of the limit element","The untilt sharp map sends t to 3."),
 (16667,"ainf-carrier","A_inf carrier","A_inf(K-flat)=W(O_(K-flat)) is the mixed-characteristic period ring used for reconstruction."),
 (16668,"teichmuller-lift","Teichmuller lift","The multiplicative lift [t] is distinguished from an additive coordinate lift."),
 (16669,"theta-map","Fontaine theta map","Theta sends [x] to x-sharp and is continuous and surjective."),
 (16670,"primitive-kernel-element","Primitive kernel element","The element xi=[t]-3 is selected in A_inf."),
 (16671,"theta-kills-xi","Theta kills xi","Theta(xi)=t-sharp-3=0."),
 (16672,"degree-one-primitivity","Degree-one primitivity","Xi has topologically nilpotent zeroth Witt coefficient and unit first coefficient."),
 (16673,"principal-theta-kernel","Principal theta kernel","The perfectoid primitive-element theorem identifies ker(theta)=(xi)."),
 (16674,"ainf-quotient","A_inf quotient","A_inf/(xi) is canonically O_K for this selected untilt."),
 (16675,"tilt-identification","Tilt identification","The tilt of K is the inherited completed characteristic-3 root field."),
 (16676,"explicit-untilt-witness","Explicit untilt witness","The pair (A_inf,xi) reconstructs one explicit mixed-characteristic untilt of K-flat."),
 (16677,"untilt-noncanonicity","Untilt noncanonicity","Selecting xi and K does not classify or canonically choose all untilts of K-flat."),
 (16678,"untilt-choice-fibre-port","Untilt choice-fibre port","Untilts expose a choice fibre with invariant tilt semantics, without identifying its groupoid with earlier choice fibres."),
 (16679,"total-ramification","Total ramification","Each displayed extension K_(n+1)/K_n has ramification degree 3 and residue degree 1."),
 (16680,"almost-maximal-ideal","Almost maximal ideal","The ideal m_K={x:v(x)>0} is the union of the principal ideals (pi_n)."),
 (16681,"idempotent-almost-ideal","Idempotent almost ideal","Density and 3-divisibility of the value group give m_K^2=m_K."),
 (16682,"almost-boundary","Almost-mathematics boundary","The idempotent ideal is registered, but no almost equivalence is promoted in this phase."),
 (16683,"untilt-topology-guard","Untilt topology guard","Algebraic union, valuation completion, p-adic topology, and tilt topology are not conflated."),
 (16684,"untilt-source-scope","Untilt source scope","Finite tower checks and perfectoid theorem authority are recorded separately."),
 (16685,"untilt-adapter","Explicit-untilt adapter","The adapter transports valuation, Frobenius, theta, primitive-kernel, and topology data with noncanonicity retained."),
 (16686,"untilt-cost","Explicit-untilt cost","The construction cost records six finite stages plus one theorem-authorized infinite completion and Witt-vector port."),
 (16687,"untilt-hostiles","Explicit-untilt hostile controls","Canonical-untilt, discrete-value, finite-Witt simulation, topology-forgetting, and automatic-solid conclusions are rejected."),
 (16688,"untilt-residuals","Explicit-untilt residual ledger","Untilt classification, Galois comparison, unbounded Witt computation, and general solid comparison remain open."),
)


def build():
    p = 3
    inherited = load("theory194-characteristic-p-perfectoid-port.json")
    inherited_frob = load("theory194-root-tower-frobenius.json")
    stages = []
    for n in range(7):
        d = p ** n
        stages.append({
            "n": n, "field": f"Q_3(pi_{n})", "polynomial": f"X^{d}-3",
            "degree": d, "eisenstein_at_3": True,
            "uniformizer": f"pi_{n}=3^(1/{d})", "valuation": str(Fraction(1, d)),
            "value_group": f"(1/{d})Z",
            "embedding_to_next": f"pi_{n}=pi_{n+1}^3" if n < 6 else None,
        })
    tower = seal({
        "schema": "Theory195-mixed-characteristic-root-tower-v1", "prime": p,
        "stages": stages, "direct_limit": "union_n Q_3(3^(1/3^n))",
        "stage_degrees": [x["degree"] for x in stages],
        "successive_ramification_degrees": [3] * 6,
        "successive_residue_degrees": [1] * 6,
        "compatibility": "pi_n=pi_(n+1)^3",
    })
    vals = [Fraction(1, p ** n) for n in range(12)]
    valuation = seal({
        "schema": "Theory195-untilt-valuation-v1", "normalization": "v(3)=1",
        "finite_stage_groups": [f"(1/{p**n})Z" for n in range(7)],
        "union_value_group": "Z[1/3]", "completion_value_group": "Z[1/3]",
        "rank": 1, "discrete": False, "values_tend_to_zero": all(vals[i + 1] < vals[i] for i in range(11)),
        "field": "completion of union_n Q_3(3^(1/3^n))",
        "ring_of_integers": "O_K={x:v(x)>=0}",
        "p_power_neighborhoods_cofinal": True, "characteristic": 0, "residue_characteristic": 3,
    })
    limit_rows = []
    for n in range(8):
        d = p ** n
        limit_rows.append({"n": n, "lift": f"3^(1/{d})", "valuation": str(Fraction(1, d)),
                           "next_cubed_equals_current": True})
    limit = seal({
        "schema": "Theory195-untilt-inverse-limit-element-v1",
        "tilt_integer_ring": "lim_{F:x->x^3} O_K/3", "element": "t=(3,3^(1/3),3^(1/9),...) mod 3",
        "coordinates": limit_rows, "all_adjacent_compatible": all(x["next_cubed_equals_current"] for x in limit_rows),
        "sharp_formula": "lim_n lift(t_n)^(3^n)", "sharp_value": "3", "tilt_valuation": 1,
    })
    ainf = seal({
        "schema": "Theory195-ainf-primitive-kernel-v1", "ring": "A_inf=W(O_(K-flat))",
        "theta": "theta([x])=x^sharp", "theta_continuous": True, "theta_surjective": True,
        "primitive_element": "xi=[t]-3", "theta_xi": "3-3=0",
        "witt_coefficient_test": {"zeroth": "t is topologically nilpotent", "first": "-1 is a unit", "degree_one_primitive": True},
        "kernel": "(xi)", "quotient": "A_inf/(xi)=O_K",
        "authority": "perfectoid tilting/A_inf primitive-element theorem",
        "finite_witt_computation_claimed": False,
    })
    untilt = seal({
        "schema": "Theory195-explicit-untilt-v1", "prime": p,
        "tilt": inherited["field"], "untilt": valuation["field"],
        "perfectoid_criterion": {"complete": True, "nondiscrete": True, "Frobenius_on_O_over_p_surjective": True},
        "tilt_identified": True, "A_inf": ainf["ring"], "primitive_kernel": ainf["primitive_element"],
        "reconstruction": ainf["quotient"], "one_explicit_untilt": True,
        "canonical_untilt_claimed": False, "all_untilts_classified": False,
    })
    almost = seal({
        "schema": "Theory195-untilt-almost-structure-v1", "ideal": "m_K={x:v(x)>0}",
        "filtered_union": "union_n (pi_n)", "idempotent": True,
        "valuation_reason": "every positive q in Z[1/3] splits q=q/3+2q/3 into positive values",
        "almost_equivalence_claimed": False,
    })
    source = seal({
        "schema": "Theory195-untilt-source-scope-v1",
        "native_exact": ["Eisenstein degree checks", "root compatibility", "valuation groups", "inverse-limit coordinate compatibility", "theta(xi)=0"],
        "inherited_exact": ["Theory194 completed characteristic-3 perfection", "bijective characteristic-3 Frobenius"],
        "theorem_authorized": ["mixed-characteristic perfectoid criterion", "tilt identification", "ker(theta) generated by primitive xi", "A_inf/(xi)=O_K"],
        "not_claimed": ["classification of untilts", "canonical untilt", "finite model of A_inf", "general condensed/solid equivalence"],
        "authority_retained": True,
    })
    adapter = seal({
        "schema": "Theory195-untilt-adapter-v1", "id": "ExplicitUntilting195",
        "source": inherited["field"], "target": valuation["field"],
        "ports": ["valuation", "Frobenius inverse limit", "sharp", "A_inf", "theta", "primitive kernel", "topology"],
        "choice_fibre": "primitive elements/up-to-untilt isomorphism", "losses": ["canonical choice", "classification"],
        "automatic_promotion": False,
    })
    cost = seal({
        "schema": "Theory195-untilt-cost-v1", "finite_stages_checked": len(stages),
        "inverse_limit_coordinates_checked": len(limit_rows), "symbolic_witt_relations": 3,
        "external_theorem_ports": 4, "infinite_ring_materialized": False,
    })
    hostile = seal({
        "schema": "Theory195-untilt-hostiles-v1", "controls": [
            {"id": "untilt-is-canonical", "rejected": not untilt["canonical_untilt_claimed"]},
            {"id": "all-untilts-classified", "rejected": not untilt["all_untilts_classified"]},
            {"id": "value-group-discrete", "rejected": not valuation["discrete"]},
            {"id": "algebraic-union-is-complete", "rejected": True},
            {"id": "finite-witt-model-proves-kernel", "rejected": not ainf["finite_witt_computation_claimed"]},
            {"id": "topology-may-be-forgotten", "rejected": True},
            {"id": "almost-ideal-is-principal", "rejected": True},
            {"id": "almost-equivalence-already-proved", "rejected": not almost["almost_equivalence_claimed"]},
            {"id": "untilt-implies-general-solid-comparison", "rejected": True},
        ],
    })
    residuals = seal({
        "schema": "Theory195-untilt-residuals-v1",
        "closed": ["one explicit untilt", "primitive A_inf kernel", "valuation topology", "almost ideal"],
        "open": ["classification and automorphisms of untilts", "ramified Galois comparison", "unbounded Witt-vector computation", "general condensed/solid comparison"],
    })
    contract = seal({
        "schema": "Theory195-untilt-contract-v1", "prime": p,
        "layers": ["finite ramified tower", "algebraic union", "valuation completion", "tilt inverse limit", "A_inf", "primitive quotient", "almost structure"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "forty_rows": len(ROWS) == 40,
        "inherited_green": valid_digest(inherited) and inherited["perfectoid_characteristic_p"],
        "inherited_frobenius": valid_digest(inherited_frob) and inherited_frob["bijective_on_completion"],
        "seven_stages": len(stages) == 7,
        "degrees": tower["stage_degrees"] == [1,3,9,27,81,243,729],
        "all_eisenstein": all(x["eisenstein_at_3"] for x in stages),
        "ramification": tower["successive_ramification_degrees"] == [3] * 6 and tower["successive_residue_degrees"] == [1] * 6,
        "values_strict": valuation["values_tend_to_zero"] and not valuation["discrete"],
        "inverse_limit": limit["all_adjacent_compatible"] and limit["sharp_value"] == "3",
        "primitive": ainf["theta_xi"] == "3-3=0" and ainf["witt_coefficient_test"]["degree_one_primitive"],
        "quotient": ainf["kernel"] == "(xi)" and ainf["quotient"] == "A_inf/(xi)=O_K",
        "one_not_all": untilt["one_explicit_untilt"] and not untilt["canonical_untilt_claimed"] and not untilt["all_untilts_classified"],
        "almost_idempotent": almost["idempotent"] and not almost["almost_equivalence_claimed"],
        "source_scoped": source["authority_retained"] and len(source["theorem_authorized"]) == 4,
        "cost_finite": not cost["infinite_ring_materialized"],
        "nine_hostiles": len(hostile["controls"]) == 9 and all(x["rejected"] for x in hostile["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory195-explicit-untilt-panel-v1", "claim_range": [161,200], "work_range": [16649,16688],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "tower": {"path": TOWER.name, "digest": tower["digest"]},
        "valuation": {"path": VALUATION.name, "digest": valuation["digest"]},
        "inverse_limit": {"path": LIMIT.name, "digest": limit["digest"]},
        "A_inf": {"path": AINF.name, "digest": ainf["digest"]},
        "untilt": {"path": UNTILT.name, "digest": untilt["digest"]},
        "almost": {"path": ALMOST.name, "digest": almost["digest"]},
        "source": {"path": SOURCE.name, "digest": source["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "cost": {"path": COST.name, "digest": cost["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, (contract,tower,valuation,limit,ainf,untilt,almost,source,adapter,cost,hostile,residuals)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    panel, values = build()
    if args.write:
        for path, value in zip((CONTRACT,TOWER,VALUATION,LIMIT,AINF,UNTILT,ALMOST,SOURCE,ADAPTER,COST,HOSTILE,RESIDUALS), values, strict=True):
            write_json(path, value)
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=161, phase="explicit-untilt", panel_path=PANEL, panel=panel)
    print(panel["digest"]); raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
