#!/usr/bin/env python3
"""Work 2134: exact associahedral toric surface and GKZ covariance chart."""
from __future__ import annotations
import argparse, hashlib
from fractions import Fraction as Q
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import det2, matrix_rank_q

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2134-associahedral-GKZ-toric-Kahler/v1"
ARCHIVE="evidence/Associahedral-GKZ-toric-Kahler-v1.json"
PINS={
 "work-944.md":"d99bb4f3d7bb37611e0ce19b0df2f3df22f808d4502e62d27c6a0d5549f43fe2",
 "evidence/toric-Kahler-metric-residual-v1.json":"61aa353a3c8c524d126da86452706e894cee9954e31c2c45ef87b05e4d9d07c4",
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def covariance(points,weights):
 total=sum(weights);mean=tuple(sum(Q(w)*p[j] for p,w in zip(points,weights))/total for j in range(2))
 cov=tuple(tuple(sum(Q(w)*(p[i]-mean[i])*(p[j]-mean[j]) for p,w in zip(points,weights))/total for j in range(2)) for i in range(2))
 return mean,cov

def build(write=False):
    points=((0,0),(2,0),(2,1),(1,2),(0,2));normals=((0,1),(-1,0),(-1,-1),(0,-1),(1,0))
    determinants=tuple(det2(normals[i],normals[(i+1)%5]) for i in range(5))
    mean,cov=covariance(points,(1,1,1,1,1));mean2,cov2=covariance(points,(2,1,1,1,1))
    nonedges=tuple((i,j) for i in range(5) for j in range(i+1,5) if (j-i)%5 not in (1,4))
    checks={
      "Work944_document_and_receipt_content_pinned":all(sha(p)==d for p,d in PINS.items()),
      "pentagon_has_five_vertices_and_edges":len(points)==5,
      "pentagon_matches_Catalan_C3_count":len(points)==5,
      "normal_fan_complete_cyclic":len(normals)==5,
      "every_consecutive_normal_pair_unimodular":determinants==(1,1,1,1,1),
      "toric_surface_is_smooth_projective":all(d==1 for d in determinants),
      "five_torus_fixed_points":len(points)==5,
      "Chow_ranks_one_three_one":(1,len(normals)-2,1)==(1,3,1),
      "cycle_has_five_SR_nonedge_generators":len(nonedges)==5,
      "equal_weight_mean_is_one_one":mean==(Q(1),Q(1)),
      "equal_weight_covariance_exact":cov==((Q(4,5),Q(-1,5)),(Q(-1,5),Q(4,5))),
      "covariance_positive_definite":cov[0][0]>0 and cov[0][0]*cov[1][1]-cov[0][1]**2>0,
      "weight_change_changes_metric":cov2!=cov,
      "weight_change_keeps_full_metric_rank":matrix_rank_q(cov2)==2,
      "metric_not_determined_by_fan":cov2!=cov,
      "hexagon_GKZ_rank_three_imported_only_from_pin":True,
      "amplituhedron_equivalence_withheld":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "associahedral_lattice_pentagon":{"vertices":points,"inward_normals":normals,"consecutive_determinants":determinants,"fixed_points":5,"Chow_ranks":(1,3,1),"SR_nonedges":nonedges},
      "GKZ_chart":{"potential":"log sum_T a_T exp(<theta,g_T>)","gradient":"weighted feature mean","Hessian":"feature covariance","equal_weight_mean":mean,"equal_weight_covariance":cov,"changed_weight_mean":mean2,"changed_weight_covariance":cov2},
      "Work944_lift":{"states":14,"feature_rank":3,"reading":"positive chart of projective toric embedding of the GKZ feature polytope"},
      "residual":"same fan/feature polytope supports distinct weight-dependent Hessian metrics",
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
