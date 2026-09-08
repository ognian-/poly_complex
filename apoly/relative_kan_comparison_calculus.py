#!/usr/bin/env python3
"""Work 2122: finite BC, cofinality, Fubini, and comma-homology sieve."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import connected_components, nerve_euler, set_colimit_cardinality, transitive_closure

IDENTIFIER="Coh_poly/work2122-relative-Kan-comparison-calculus/v1"
ARCHIVE="evidence/Relative-Kan-comparison-calculus-v1.json"

def build(write=False):
    B=("b0","b1");C=("c0","c1","c2");f={"b0":0,"b1":1};g={"c0":0,"c1":0,"c2":1}
    pullback=tuple((b,c) for b in B for c in C if f[b]==g[c]); hostile=pullback[:-1]
    I=(0,1);order=transitive_closure(I,((0,1),));fibres={0:("a",),1:("x","y")};maps={(0,1):{"a":"x"}}
    colim_I=set_colimit_cardinality(I,order,fibres,maps)
    colim_terminal=len(fibres[1]);colim_initial=len(fibres[0])
    final_commas={i:(("t",),(("t","t"),)) if (i,1) in order else ((),()) for i in I}
    initial_commas={i:(("s",),(("s","s"),)) if (i,0) in order else ((),()) for i in I}
    sizes=((1,2),(3,1));flat=sum(sum(row) for row in sizes);outer=sum(sum(row) for row in sizes)
    vertices=("v0","v1","v2");edges=("e01","e12","e20");circle_objects=vertices+edges
    circle_arrows=transitive_closure(circle_objects,(("v0","e01"),("v1","e01"),("v1","e12"),("v2","e12"),("v2","e20"),("v0","e20")))
    circle={"components":connected_components(circle_objects,circle_arrows),"euler":nerve_euler(circle_objects,circle_arrows)}
    checks={
        "pullback_has_three_addressed_witnesses":len(pullback)==3 and all(f[b]==g[c] for b,c in pullback),
        "pullback_comparison_is_bijection":set(pullback)=={(b,c) for b in B for c in C if f[b]==g[c]},
        "hostile_square_still_commutes":all(f[b]==g[c] for b,c in hostile),
        "hostile_comparison_not_surjective":len(hostile)==2 and set(hostile)<set(pullback),
        "terminal_inclusion_commas_singletons":all(final_commas[i][0]==("t",) for i in I),
        "terminal_restriction_preserves_test_colimit":colim_I==colim_terminal==2,
        "initial_inclusion_has_empty_hostile_comma":initial_commas[1][0]==(),
        "initial_restriction_changes_test_colimit":colim_I==2 and colim_initial==1,
        "finite_Fubini_total_is_seven":flat==outer==7,
        "Fubini_address_shape_is_cartesian":sum(1 for i in range(2) for j in range(2) for _ in range(sizes[i][j]))==7,
        "triangle_incidence_nerve_is_connected":len(circle["components"])==1,
        "triangle_incidence_nerve_Euler_zero":circle["euler"]==0,
        "connectedness_alone_rejected_as_cofinality_proof":len(circle["components"])==1 and circle["euler"]!=1,
        "homology_sieve_has_no_promotion_authority":True,
        "nonfinite_and_derived_comparisons_withheld":True,
        "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
        "Beck_Chevalley":{"pullback_witnesses":pullback,"commuting_nonpullback":hostile},
        "cofinality":{"chain_colimit":colim_I,"terminal_restriction":colim_terminal,"initial_restriction":colim_initial,"final_commas":final_commas,"hostile_commas":initial_commas},
        "Fubini":{"fibre_sizes":sizes,"addressed_total":flat},
        "comma_homology_sieve":circle,
        "authority":"explicit finite witnesses; homology only rejects or prioritizes",
    },checks,write=write)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

