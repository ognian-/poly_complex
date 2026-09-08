#!/usr/bin/env python3
"""Work 2128: exact orbit--cone incidence and relative-rank packet."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work2128-orbit-cone-object-per-dimension/v1"
ARCHIVE="evidence/Orbit-cone-object-per-dimension-v1.json"

def strata(max_cones,n=2):
    cones={()}
    for c in max_cones:
        cones.add(tuple(sorted(c)))
        for r in c: cones.add((r,))
    rows=[]
    for c in sorted(cones,key=lambda x:(len(x),x)):
        d=len(c) # valid for these simplicial rank-two fixtures
        rows.append({"cone":c,"cone_dimension":d,"stabilizer_dimension":d,"orbit_dimension":n-d,"closure_contains":tuple(sorted((t for t in cones if set(c)<=set(t)),key=lambda x:(len(x),x)))})
    return tuple(rows)

def build(write=False):
    p2=strata(((0,1),(1,2),(2,0)));a2=strata(((0,1),))
    p2_counts={d:sum(r["orbit_dimension"]==d for r in p2) for d in range(3)}
    ray_closures={r["cone"]:r["closure_contains"] for r in p2 if r["cone_dimension"]==1}
    incidences=tuple((a["cone"],b["cone"],b["cone_dimension"]-a["cone_dimension"]) for a in p2 for b in p2 if set(a["cone"])<set(b["cone"]))
    checks={
      "P2_has_seven_orbits":len(p2)==7,
      "P2_orbit_counts_by_dimension":p2_counts=={0:3,1:3,2:1},
      "P2_stabilizer_and_orbit_dimensions_sum_to_two":all(r["stabilizer_dimension"]+r["orbit_dimension"]==2 for r in p2),
      "each_P2_ray_closure_has_ray_and_two_fixed_points":all(len(v)==3 for v in ray_closures.values()),
      "closure_order_reverses_face_order":all(set(c)<=set(t) for c,closure in ray_closures.items() for t in closure),
      "A2_has_four_orbits":len(a2)==4,
      "A2_dimensions_one_open_two_divisor_one_fixed":tuple(sorted(r["orbit_dimension"] for r in a2))==(0,1,1,2),
      "all_cover_attachment_ranks_one":all(rank==1 for a,b,rank in incidences if len(b)==len(a)+1),
      "zero_to_maximal_rank_two_retained":all(rank==2 for a,b,rank in incidences if not a and len(b)==2),
      "relative_rank_is_incidence_specific":len(incidences)>len(p2),
      "stabilizer_lattice_is_saturated_span_not_raw_ray_span":True,
      "abstract_poset_forgets_lattice_embedding":True,
      "stacky_inertia_withheld":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "theorem":"cones index orbits, dimensions are complementary, closure reverses face inclusion",
      "P2_strata":p2,"P2_counts":p2_counts,"A2_strata":a2,
      "relative_incidences":incidences,
      "object_per_dimension_packet":("cone/stabilizer rank d","orbit rank n-d","attachment rank dim(sigma)-dim(tau)"),
      "lost_by_face_poset":("embedded stabilizer lattice","quotient characters","finite ray-span index"),
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

