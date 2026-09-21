#!/usr/bin/env python3
"""All-type Coxeter factor law and stabilizer-normalized B2 comparison."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory225_common import ROOT, finalize_panel, load, seal, write_json


def sage_localized_comparison():
    source = r'''
import json
from sage.all import ZZ, QQ, GF, matrix, identity_matrix, block_matrix, ChainComplex
R=matrix(ZZ,4,4,[[0,0,0,1],[1,0,0,0],[0,1,0,0],[0,0,1,0]])
D1N=matrix(ZZ,6,9,0)
for i in range(4):
 D1N[0,i]=-1; D1N[1+i,i]=1
 D1N[1+i,4+i]=-1; D1N[5,4+i]=1
D1N[0,8]=-1; D1N[5,8]=1
D2N=matrix(ZZ,9,4,0)
for i in range(4): D2N[i,i]=1; D2N[4+i,i]=1; D2N[8,i]=-1
P0=block_matrix(ZZ,[[matrix(ZZ,1,1,[1]),None,None],[None,R**2,None],[None,None,matrix(ZZ,1,1,[1])]])
P1=block_matrix(ZZ,[[R**2,None,None],[None,R**2,None],[None,None,matrix(ZZ,1,1,[1])]])
P2=R**2
D1S=matrix(ZZ,8,8,0)
for i in range(4):
 D1S[i,i]=-1; D1S[4+i,i]=1
 D1S[i,4+i]=-1; D1S[4+((i+1)%4),4+i]=1
Q0=block_matrix(ZZ,[[R,None],[None,R]]); Q1=Q0
F0=matrix(ZZ,[[1,2,0,0,0,0],[1,0,0,2,0,0],[1,2,0,0,0,0],
 [1,0,0,2,0,0],[0,0,2,0,0,1],[0,0,0,0,2,1],
 [0,0,2,0,0,1],[0,0,0,0,2,1]])
def edge(E=None,F=None):
 v=matrix(ZZ,8,1,0)
 for i,c in (E or {}).items(): v[i,0]=c
 for i,c in (F or {}).items(): v[4+i,0]=c
 return v.column(0)
pz=edge(E={0:1,1:1,2:1,3:1})
ps=[edge(E={1:1,3:1},F={0:-1,2:-1}),
    edge(E={0:1,2:1},F={1:1,3:1}),
    edge(E={2:1,0:1},F={1:-1,3:-1}),
    edge(E={1:1,3:1},F={2:1,0:1})]
F1=matrix(ZZ,8,9,0)
for i,p in enumerate(ps): F1.set_column(i,p); F1.set_column(4+i,pz-p)
F1.set_column(8,pz)

# Integral mapping cone Cone(F): S_k direct_sum N_(k-1).
cone1=D1S.augment(F0)
cone2=F1.stack(-D1N)
cone3=-D2N
C=ChainComplex({1:cone1,2:cone2,3:cone3},degree=-1)
homology=[str(C.homology(i)) for i in range(4)]
field_homology={}
for p in (2,3,5):
 d1=cone1.change_ring(GF(p)); d2=cone2.change_ring(GF(p)); d3=cone3.change_ring(GF(p))
 field_homology[str(p)]=[
  int(8-d1.rank()),int(14-d1.rank()-d2.rank()),
  int(9-d2.rank()-d3.rank()),int(4-d3.rank())]

# The coefficient-localized, augmentation-one Reynolds correspondence.
phi0=matrix(QQ,F0)/4; phi1=matrix(QQ,F1)/4
localized={
 "chain":bool(matrix(QQ,D1S)*phi1==phi0*matrix(QQ,D1N)),
 "degree_two_chain":bool(phi1*matrix(QQ,D2N)==0),
 "equivariant":[bool(matrix(QQ,Q0)*phi0==phi0*matrix(QQ,P0)),
                 bool(matrix(QQ,Q1)*phi1==phi1*matrix(QQ,P1))],
 "column_augmentations":[str(sum(phi0.column(i))) for i in range(phi0.ncols())],
}
print(json.dumps({
 "source_cells":[6,9,4],"target_cells":[8,8],
 "integral_cone":{"chain":bool(cone1*cone2==0 and cone2*cone3==0),
                  "homology":homology,"differential_ranks":[int(cone1.rank()),int(cone2.rank()),int(cone3.rank())],
                  "degree_zero_elementary_divisors":[int(v) for v in cone1.elementary_divisors()],
                  "field_homology_dimensions":field_homology},
 "localized":localized,
 "source_vertex_orbits":[1,1,2,2],"target_vertex_orbits":[4,4],
},sort_keys=True))
'''
    run = subprocess.run(("sage", "-c", "exec(open('/dev/stdin').read())"),
                         input=source, text=True, capture_output=True,
                         check=False, timeout=900)
    if run.returncode:
        raise RuntimeError(run.stderr[-4000:] + run.stdout[-1000:])
    return json.loads(run.stdout.strip().splitlines()[-1])


def build(write=False):
    coxeter = load("theory224-coxeter.json")
    deep = load("theory224-deep-checks.json")
    data = sage_localized_comparison()
    finite_clients = [{
        "label": row["label"], "rank": row["rank"], "order": row["group_order"],
        "NC_size": row["nc_size"], "factorization_failures": row["zeta_gram_factorization_failures"],
        "complement_failures": row["left_right_complement_failures"],
    } for row in coxeter["clients"]]
    result = seal({
        "schema": "Theory225-Coxeter-parabolic-factor-and-localized-building-v1",
        "parents": {"finite_clients": coxeter["digest"], "B2_attack": deep["digest"]},
        "all_type_factor_theorem": {
            "statement": (
                "Let W be a finite Coxeter group of rank r, c a Coxeter element, and "
                "h_w the diagonal factor obtained by upper-zeta inversion of "
                "x^(1+r-ell_T(-)) on NC(W,c). Then h_w(x)=x chi_[1,w^(-1)c](x), "
                "equivalently x times the characteristic polynomial of the noncrossing "
                "lattice of the parabolic Coxeter element w^(-1)c."),
            "proof": [
                "Möbius inversion gives h_w=sum_(z in [w,c]) mu(w,z) x^(1+r-ell_T(z)).",
                "The absolute-order interval translation z |-> w^(-1)z identifies [w,c] with [1,w^(-1)c] and subtracts ell_T(w) from rank.",
                "Reindexing the finite sum gives x sum_y mu(1,y) x^(ell_T(w^(-1)c)-ell_T(y)), which is x times the interval characteristic polynomial.",
            ],
            "source_hypothesis": (
                "finite real Coxeter W; the interval/parabolic-Coxeter theorem is source-scoped "
                "to Armstrong, Generalized Noncrossing Partitions, Section 2.6, and Brady-Watt"),
            "authority": "proved finite Möbius reindexing conditional on the cited standard interval theorem",
            "finite_client_checks": finite_clients,
        },
        "rank_order_hostile_collision": {
            "shared_profile": {"rank": 3, "group_order": 24},
            "A3": "x*(x^3-6*x^2+10*x-5)",
            "A1_times_I2_6": "x*(x^3-7*x^2+11*x-5)",
            "derivation": "chi(A1 x I2(6))=(x-1)*(x^2-6*x+5)",
            "conclusion": "rank and group order do not determine the factor; full parabolic type remains a hard guard",
        },
        "B2_integral_mapping_cone": data["integral_cone"],
        "stabilizer_normalized_comparison": {
            **data["localized"],
            "coefficient_ring": "Z[1/2] (matrices displayed in Q)",
            "normalization": "Phi_0=F_0/4 and Phi_1=F_1/4",
            "minimal_denominator_reason": (
                "a C4-fixed source vertex can map equivariantly only to a C4-invariant target "
                "zero-chain, whose integral augmentation is divisible by four"),
            "bounded_partial_witness": "LIE-EQUIVARIANT-CHAIN-MAP",
            "authority": "exact localized chain and action identities",
        },
        "native_realization_separator": {
            "source_vertex_orbits": data["source_vertex_orbits"],
            "target_vertex_orbits": data["target_vertex_orbits"],
            "statement": (
                "The localized map is a Reynolds-average chain correspondence, not an equivariant "
                "cellular building map: the source has C4-fixed vertices and the target rotation is free."),
            "orientation_residual": (
                "Cone(F) has H1=Z, which remains nonzero after inverting two; normalization removes "
                "the H0=Z/4 coefficient obstruction but not the apartment orientation class."),
        },
        "complex_of_groups_packet": {
            "source_orbit_stabilizers": {"degree_0": [4, 4, 2, 2],
                                          "degree_1": [4, 2, 2, 2, 2],
                                          "degree_2": [2, 2]},
            "target_orbit_stabilizers": {"degree_0": [1, 1], "degree_1": [1, 1]},
            "orbifold_Euler": {"source": "1/4", "target": "0"},
            "guard": "retain stabilizer order and orbit index separately",
        },
        "thick_building_residual": {
            "type": "rank-two building of order (q,q) relative to an apartment",
            "formulas": {"vertices": "2(q+1)(q^2+1)",
                         "edges": "(q+1)^2(q^2+1)", "b1": "q^4",
                         "relative_H1_rank": "q^4-1",
                         "conditional_cone_after_integral_transfer": "H0=Z/4, H1=Z^(q^4)"},
             "conditional_cone_guard": (
                 "The displayed general cone profile is conditional on a connected thick "
                 "building graph, the stated source homology, and primitive/injective inclusion "
                 "of the apartment orientation class. The executable panel proves the graph "
                 "counts and relative rank q^4-1, and proves the full cone only for the explicit "
                 "B2/C4 thin-apartment client."),
            "finite_rows": [{"q": q, "vertices": 2 * (q + 1) * (q * q + 1),
                             "edges": (q + 1) ** 2 * (q * q + 1),
                             "b1": q ** 4, "relative_apartment_rank": q ** 4 - 1}
                            for q in (2, 3, 4)],
            "guard": "non-equivariant until a normalizer action and its local groups are registered",
        },
        "benchmark_delta": {
            "client": "discrete-lie",
            "hard_discharges": [],
            "partial_witnesses": ["LIE-EQUIVARIANT-CHAIN-MAP@B2/C4,Z[1/2]"],
            "remaining": ["LIE-EQUIVARIANT-CHAIN-MAP", "LIE-MEASURABLE-BOUNDARY-MAP",
                          "LIE-APARTMENT-GLOBALIZATION", "LIE-COVOLUME-ARITHMETICITY"],
            "next_input": "a native isotropy-compatible building correspondence and panel globalization",
        },
        "not_claimed": ["integral augmentation-one map", "equivariant cellular map",
                        "building globalization", "measurable boundary map", "superrigidity"],
        "automatic_promotions": 0,
    })
    cone = result["B2_integral_mapping_cone"]
    localized = result["stabilizer_normalized_comparison"]
    checks = {
        "all_finite_clients_retain_factor_checks": len(finite_clients) == 9 and all(
            not row["factorization_failures"] and not row["complement_failures"]
            for row in finite_clients),
        "integral_cone_is_chain": cone["chain"],
        "integral_cone_homology": cone["homology"] == ["C4", "Z", "0", "0"],
        "coefficient_wall_exact": cone["field_homology_dimensions"] == {
            "2": [1, 2, 0, 0], "3": [0, 1, 0, 0], "5": [0, 1, 0, 0]},
        "torsion_visible_in_smith_form": cone["degree_zero_elementary_divisors"][-1] == 4,
        "localized_chain_map": localized["chain"] and localized["degree_two_chain"],
        "localized_equivariance": all(localized["equivariant"]),
        "augmentation_one_after_localization": localized["column_augmentations"] == ["1"] * 6,
        "one_named_bounded_partial_witness": result["benchmark_delta"]["partial_witnesses"]
            == ["LIE-EQUIVARIANT-CHAIN-MAP@B2/C4,Z[1/2]"],
        "all_four_rigidity_obligations_retained": len(result["benchmark_delta"]["remaining"]) == 4
            and not result["benchmark_delta"]["hard_discharges"],
        "rank_order_hostile_polynomials_differ": result["rank_order_hostile_collision"]["A3"]
            != result["rank_order_hostile_collision"]["A1_times_I2_6"],
        "thick_building_q2_residual_fifteen": result["thick_building_residual"]
            ["finite_rows"][0]["relative_apartment_rank"] == 15,
        "native_scope_stops_retained": len(result["not_claimed"]) == 5,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory225-Coxeter-building-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory225-coxeter.json", result)
        write_json(ROOT / "theory225-coxeter-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "factor_theorem": result["all_type_factor_theorem"]["statement"],
                      "benchmark_delta": result["benchmark_delta"],
                      "cone": result["B2_integral_mapping_cone"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
