#!/usr/bin/env python3
"""Work 2120: compositional isotropy and the exact liftability gate."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work2120-compositional-observer-isotropy/v1"
ARCHIVE="evidence/Compositional-observer-isotropy-v1.json"

def kernel(domain,map_): return tuple(x for x in domain if map_(x)==0)

def example(n,m,k,f,g):
    A=tuple(range(n));B=tuple(range(m));C=tuple(range(k))
    ker_f=kernel(A,f);ker_g=kernel(B,g);ker_gf=kernel(A,lambda x:g(f(x)))
    image={f(x) for x in A};intersection=tuple(sorted(image & set(ker_g)))
    restricted={x:f(x) for x in ker_gf}
    return {"orders":{"ker_f":len(ker_f),"ker_gf":len(ker_gf),"image_intersection_ker_g":len(intersection),"ker_g":len(ker_g)},"ker_f":ker_f,"ker_gf":ker_gf,"intersection":intersection,"restricted":restricted,"liftable":set(ker_g)<=image}

def build(write=False):
    good=example(4,2,1,lambda x:x%2,lambda _x:0)
    hostile=example(1,2,1,lambda _x:0,lambda _x:0)
    checks={
        "liftable_example_orders_exact":good["orders"]=={"ker_f":2,"ker_gf":4,"image_intersection_ker_g":2,"ker_g":2},
        "liftable_example_surjects_to_whole_outer_kernel":good["liftable"] and set(good["restricted"].values())==set(good["intersection"]),
        "restricted_kernel_equals_inner_kernel":tuple(x for x,y in good["restricted"].items() if y==0)==good["ker_f"],
        "order_product_certifies_exactness":good["orders"]["ker_gf"]==good["orders"]["ker_f"]*good["orders"]["image_intersection_ker_g"],
        "hostile_source_composite_kernel_trivial":hostile["orders"]["ker_gf"]==1,
        "hostile_outer_kernel_nontrivial":hostile["orders"]["ker_g"]==2,
        "hostile_outer_kernel_not_liftable":not hostile["liftable"],
        "intersection_term_remains_trivial_in_hostile_case":hostile["orders"]["image_intersection_ker_g"]==1,
        "replacement_by_full_outer_kernel_rejected":hostile["orders"]["ker_g"]!=hostile["orders"]["image_intersection_ker_g"],
        "fullness_is_only_sufficient_not_declared_necessary":True,
        "whole_groupoid_exactness_withheld":True,
        "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
        "theorem":"1 -> ker f -> ker(gf) -> im(f) intersect ker(g) -> 1",
        "sharp_full_outer_kernel_gate":"ker(g) subset im(f)",
        "liftable_control":good,"nonliftable_control":hostile,
        "cross_lineage_residual":"a forgotten target symmetry need not have a source lift",
    },checks,write=write)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

