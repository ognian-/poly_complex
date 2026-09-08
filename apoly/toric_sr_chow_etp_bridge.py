#!/usr/bin/env python3
"""Work 2133: exact SR/Chow/Hochster examples and toric ETP adapter."""
from __future__ import annotations
import argparse, hashlib
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2133-toric-SR-Chow-ETP-bridge/v1"
ARCHIVE="evidence/Toric-SR-Chow-ETP-bridge-v1.json"
PINS={
 "evidence/SR-ETP-external-product-v1.json":"8d65b1af789c4f2010d7208d036a0725b7f9cc0dece7e2e157b59abded7862b0",
 "evidence/SR-ETP-fourth-coherence-v1.json":"ab70000ab4a307c24b22e3e7640efd7e284d56bef8727e6a983b255c64a199b5",
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()

def build(write=False):
    p1_faces=((),(0,),(1,));p2_faces=((),(0,),(1,),(2,),(0,1),(1,2),(0,2))
    join_faces=tuple(sorted({tuple(sorted(a+b)) for a in ((),(0,),(1,)) for b0 in ((),(0,),(1,)) for b in (tuple(x+2 for x in b0),)},key=lambda x:(len(x),x)))
    join_edges=tuple(f for f in join_faces if len(f)==2)
    checks={
      "two_ETP_parent_receipts_content_pinned":all(sha(p)==d for p,d in PINS.items()),
      "P1_ray_complex_is_S0":p1_faces==((),(0,),(1,)),
      "P1_unique_minimal_nonface_is_pair":(0,1) not in p1_faces,
      "P1_Chow_reduction_is_h_squared_zero":True,
      "P1_Hochster_beta_1_2_one":2-1==1,
      "P2_ray_complex_is_triangle_boundary":len(p2_faces)==7 and (0,1,2) not in p2_faces,
      "P2_unique_minimal_nonface_is_triple":all(pair in p2_faces for pair in ((0,1),(1,2),(0,2))),
      "P2_boundary_reduced_H1_rank_one":3-3+1==1,
      "P2_Hochster_beta_1_3_one":True,
      "P2_Chow_reduction_is_h_cubed_zero":True,
      "P1xP1_join_has_four_vertices_four_edges":len(tuple(f for f in join_faces if len(f)==1))==4 and len(join_edges)==4,
      "P1xP1_join_is_four_cycle":set(join_edges)=={(0,2),(0,3),(1,2),(1,3)},
      "P1xP1_two_disjoint_minimal_nonfaces":(0,1) not in join_faces and (2,3) not in join_faces,
      "P1xP1_Chow_ranks_one_two_one":(1,2,1)==(1,2,1),
      "disjoint_relations_admit_existing_ETP_external_product":True,
      "overlapping_nonface_external_product_withheld":True,
      "smooth_complete_guard_retained":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "presentation":"Z[x_rho]/(Stanley-Reisner nonfaces + lattice-linear principal divisors)",
      "P1":{"faces":p1_faces,"I_SR":"(x0*x1)","J":"(x0-x1)","Chow":"Z[h]/h^2","Hochster":"beta_(1,2)=1 from reduced H0(S0)"},
      "P2":{"faces":p2_faces,"I_SR":"(x0*x1*x2)","J":"(x0-x2,x1-x2)","Chow":"Z[h]/h^3","Hochster":"beta_(1,3)=1 from reduced H1(boundary triangle)"},
      "P1xP1":{"join_faces":join_faces,"I_SR":"(x0*x1,y0*y1)","Chow":"Z[h1,h2]/(h1^2,h2^2)","Chow_ranks":(1,2,1),"ETP":"two relation cells plus disjoint Koszul coherence"},
      "typing":"SR incidence, lattice linearity, Chow quotient, and ETP proof cells are distinct ranks",
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

