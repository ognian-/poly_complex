#!/usr/bin/env python3
"""Guarded higher-Chow, apartment, and condensed coefficient bridges."""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as Q
from itertools import permutations
from math import factorial

from adaptive_operator_chart import ChartCell,OperatorChart,SignedBoundary
from theory163_mobius import alternating_cycle,act_mask_chain,boundary,permutation_parity,prefix_flag


def nodal_higher_chow_census():
    # div(z) on P1 for a coordinate with zero a and pole b.
    divisor={"a":1,"b":-1}
    normalization=OperatorChart("normalization-branch-interval",(
        ChartCell("a",0,address="normalization-branch:a"),
        ChartCell("b",0,address="normalization-branch:b"),
        ChartCell("gamma",1,structural_incidence=("a","b"),
                  boundary=SignedBoundary.make(divisor,verified=True,
                    authority="oriented-branch-interval-and-Gersten-divisor"),
                  address="branch-connector"),),
        "finite normalization branch chain")
    collapsed=OperatorChart("nodal-branch-quotient",(
        ChartCell("node",0,address="node"),
        ChartCell("vanishing-loop-candidate",1,boundary=SignedBoundary.make({},verified=True,
                  authority="endpoint-identification-chain-quotient"),address="collapsed-branch-loop"),),
        "finite endpoint-identification quotient")
    nearby=OperatorChart("nearby-circle-model",(
        ChartCell("nearby-basepoint",0,address="xy=t"),
        ChartCell("nearby-loop",1,boundary=SignedBoundary.make({},verified=True,
                  authority="finite-CW-model-of-circle"),address="nearby-cycle-candidate"),),
        "finite CW circle; geometric nearby comparison remains guarded")
    pushforward={"node":sum(divisor.values())}
    return {
      "Gersten_Bloch_boundary":{"function":"z in k(P1)^x","divisor":divisor,
        "degree_zero":sum(divisor.values())==0,
        "authority":"codimension-one Gersten/higher-Chow boundary precycle; not a closed CH^1(P1,1) class"},
      "normalization_pushforward":{"a":"node","b":"node","chain":pushforward,
        "zero":pushforward["node"]==0,"kernel_branch_difference":True},
      "interval_boundary_matches_divisor":dict(normalization.cells[-1].boundary.coefficients)==divisor,
      "normalization_chart":{"failures":list(normalization.boundary_square_failures()),"H1":0},
      "collapsed_chart":{"failures":list(collapsed.boundary_square_failures()),"H1":1},
      "nearby_chart":{"failures":list(nearby.boundary_square_failures()),"H1":1},
      "finite_chain_identification":{"collapsed_loop_to_circle_loop":True,"chain_isomorphism":True},
      "geometric_comparison":{"local_model":"xy=t","candidate":"branch connector becomes vanishing loop",
        "constructed_nearby_cycle_functor":False,"constructed_specialization_map":False,
        "monodromy_orientation_fixed":False,"mixed_Hodge_compatibility":False},
    }


def _proper_masks(rank):return tuple(range(1,(1<<rank)-1))


def _covers(rank):
    masks=_proper_masks(rank)
    return tuple((a,b) for a in masks for b in masks if a & b==a and b.bit_count()==a.bit_count()+1)


def a2_apartment_census():
    cyclic_masks=(1,3,2,6,4,5)
    directions=((1,0),(1,1),(0,1),(-1,0),(-1,-1),(0,-1))
    edges=tuple((cyclic_masks[i],cyclic_masks[(i+1)%6]) for i in range(6))
    cover_edges={frozenset(edge) for edge in _covers(3)}
    cycle_exact=all(frozenset(edge) in cover_edges for edge in edges) and len(cover_edges)==6
    orientation=alternating_cycle(3)
    sign_checks=[]
    for perm in permutations(range(3)):
        moved=act_mask_chain(orientation,perm)
        expected=Counter({flag:permutation_parity(perm)*coefficient for flag,coefficient in orientation.items()})
        sign_checks.append(moved==expected)
    return {
      "proper_subsets":_proper_masks(3),"cover_edges":tuple(sorted(tuple(sorted(x)) for x in cover_edges)),
      "cyclic_order":cyclic_masks,"directions":directions,"six_cycle":cycle_exact,
      "vertices":6,"chambers":6,"reduced_Euler":-1+6-6,
      "orientation_boundary_zero":not boundary(orientation),"orientation_primitive":set(map(abs,orientation.values()))=={1},
      "S3_orientation_is_sign":all(sign_checks),
      "affine_link":{"origin":(0,0),"neighbors":directions,"link_cycle":cycle_exact,
        "identification":"spherical A2 Coxeter complex = link of a vertex in the thin affine A2 apartment"},
    }


def type_a_census(max_rank=6):
    rows=[]
    for omega in range(2,max_rank+1):
        flags=alternating_cycle(omega)
        rows.append({"Omega":omega,"type":f"A{omega-1}","vertices":2**omega-2,
                     "maximal_chambers":len(flags),"expected_chambers":factorial(omega),
                     "orientation_cycle":not boundary(flags),"orientation_primitive":set(map(abs,flags.values()))=={1}})
    return rows


def young_subgroup_census(exponents):
    omega=sum(exponents);order=1
    for e in exponents:order*=factorial(e)
    return {"exponents":tuple(exponents),"Omega":omega,"ambient_Weyl_group":f"S_{omega}",
            "ambient_order":factorial(omega),"colour_Young_subgroup_order":order,
            "index":factorial(omega)//order,
            "orientation_restriction":"product of sign characters",
            "orbit_target":"proper exponent grid"}


def cyclic_tensor_tower(p,e,max_n=None):
    max_n=max_n or e+3
    rows=[]
    for n in range(1,max_n+1):
        m=min(e,n);modulus=p**n;multiplier=p**e
        kernel=sum(1 for x in range(modulus) if multiplier*x%modulus==0)
        image={multiplier*x%modulus for x in range(modulus)}
        cokernel=modulus//len(image)
        rows.append({"n":n,"min":m,"H0_order":cokernel,"Tor1_order":kernel,
                     "expected":p**m,"exact":kernel==cokernel==p**m})
    first_stable=next(n for n in range(1,max_n) if rows[n-1]["H0_order"]==rows[n]["H0_order"])
    return {"p":p,"e":e,"rows":rows,"first_stabilization":first_stable,
            "recovers_exponent":first_stable==e,"Mittag_Leffler":True,
            "inverse_limit":f"Z/{p**e}Z","lim1_zero":True,
            "mod_p_alone":p,"rationalization":0}


def coefficient_comparison_census():
    towers=tuple(cyclic_tensor_tower(p,e) for p,e in ((2,1),(2,2),(2,3),(3,2),(5,3)))
    return {
      "presentation":"Z --p^e--> Z -> Z/p^e -> 0",
      "towers":towers,
      "ordinary_tensor":"H0 = Z/p^min(e,n)","derived_Tor":"H1 = Z/p^min(e,n)",
      "condensed":{
        "finite_free_presentation_exact":True,
        "dependency":"Theory 143 Claim 91: condensation preserves finite kernels/cokernels of finite-free complexes",
        "multiplicity_stabilization_preserved":all(row["recovers_exponent"] for row in towers)},
      "solid":{
        "finite_coefficient_solidity":"source-bounded prior finite-coefficient theorem",
        "two_term_comparison":"same finite-free resolution under the guarded solid tensor comparison",
        "H0_and_H1_match":all(all(x["exact"] for x in row["rows"]) for row in towers),
        "unrestricted_solidification_computed":False,
        "solidification_equals_derived_completion_claimed":False},
      "losses":{"mod_p_forgets_e_above_one":True,"rationalization_kills_packet":True,
                "forget_transition_maps_loses_stabilization_index":True},
      "perfectoid_base_change_constructed":False,
    }


def compute_bridges():
    return {"higher_Chow_nearby":nodal_higher_chow_census(),"A2":a2_apartment_census(),
            "type_A":type_a_census(),
            "Young_subgroups":tuple(young_subgroup_census(e) for e in ((3,),(2,1),(2,2),(3,2))),
            "coefficients":coefficient_comparison_census()}


__all__=["nodal_higher_chow_census","a2_apartment_census","type_a_census","young_subgroup_census","cyclic_tensor_tower","coefficient_comparison_census","compute_bridges"]
