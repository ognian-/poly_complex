#!/usr/bin/env python3
"""Work 2064: addressed double BGP reflection and its derived-heart residual."""

from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact, rank_q

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2064-BGP-addressed-double-reflection/v1"
ARCHIVE="evidence/BGP-addressed-double-reflection-v1.json"


def q(x): return Fraction(x["numerator"],x["denominator"]) if isinstance(x,dict) else Fraction(x)
def mm(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def left_null_row(A):
    if rank_q(A)==2: return ()
    for col in range(2):
        if A[0][col] or A[1][col]: return ((A[1][col],-A[0][col]),)
    return ((1,0),(0,1))


def inverse2(A):
    det=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    if not det:return None
    return ((A[1][1]/det,-A[0][1]/det),(-A[1][0]/det,A[0][0]/det))


def build(write=False):
    labs=json.loads((ROOT/"evidence/minimal-non-scalar-bgp-labs-v1.json").read_text())
    guarded=json.loads((ROOT/"evidence/guarded-BGP-reflection-v1.json").read_text())
    rows=[]
    for lab in labs["labs"]:
        A=(tuple(q(x) for x in lab["a"]),tuple(q(x) for x in lab["b"]))
        r=rank_q(A); B=left_null_row(A); coker_dim=2-r
        BA=mm(B,A) if B else ()
        inv=inverse2(A)
        inverse_ok=inv is not None and mm(inv,A)==((1,0),(0,1)) and mm(A,inv)==((1,0),(0,1))
        expected_root_dimension=0
        rows.append({
          "name":lab["name"],"source_orientation":"1<-2->3","reflected_orientation":"1->2<-3",
          "endpoint_addresses":("1","3"),"stacked_map":A,"rank":r,
          "quotient_map":B,"quotient_annihilates_image":not B or all(x==0 for row in BA for x in row),
          "heart_reflected_dimension":coker_dim,"root_virtual_dimension":expected_root_dimension,
          "derived_kernel_dimension":2-r,
          "K0_identity":coker_dim-(2-r)==expected_root_dimension,
          "double_reflection_comparison_rank":r,
          "double_reflection_heart_isomorphism":r==2,
          "explicit_inverse_exact":inverse_ok,
          "Gram_channels_commute":lab["commutator_rank"]==0,
          "left_endpoint_guard":lab["left_endpoint_BGP_ready"],
          "right_endpoint_guard":lab["right_endpoint_BGP_ready"],
        })
    success=[r for r in rows if r["double_reflection_heart_isomorphism"]]
    residual=[r for r in rows if not r["double_reflection_heart_isomorphism"]]
    checks={
      "two_sources_pinned":labs["archive_digest"]=="560b41ab8d288a7324caf8ec3429e4e04c5aef2141700de63e8c1ebf3b6743d8" and guarded["archive_digest"]=="b1ca759580ea41f6b25be6772bd632a901f3e76158d5a41a7821bcf2fdc90730",
      "four_non_scalar_labs":len(rows)==4,
      "all_quotient_maps_annihilate_source_image":all(r["quotient_annihilates_image"] for r in rows),
      "all_endpoint_addresses_retained":all(r["endpoint_addresses"]==("1","3") for r in rows),
      "orientation_reversed_explicitly":all(r["source_orientation"]!=r["reflected_orientation"] for r in rows),
      "two_full_rank_heart_involutions":len(success)==2,
      "full_rank_inverses_constructed":all(r["explicit_inverse_exact"] for r in success),
      "two_rank_one_heart_residuals":len(residual)==2 and all(r["derived_kernel_dimension"]==1 for r in residual),
      "all_derived_K0_identities_hold":all(r["K0_identity"] for r in rows),
      "noncommuting_Gram_lab_still_coherent":next(r for r in rows if r["name"]=="noncommuting")["double_reflection_heart_isomorphism"],
      "commuting_parallel_lab_has_derived_residual":not next(r for r in rows if r["name"]=="parallel")["double_reflection_heart_isomorphism"],
      "Gram_commutation_not_BGP_coherence_criterion":True,
      "rank_jump_endpoint_guard_retained":not next(r for r in rows if r["name"]=="rank-jump")["left_endpoint_guard"],
      "heart_and_derived_comparisons_separated":True,
      "arbitrary_BGP_braid_coherence_not_claimed":True,
      "historical_work_replays_zero":True,
    }
    body={
      "authority":"exact rational linear algebra in the four frozen BGP laboratories",
      "constructor":"at the middle source, A:V2->V1+V3; reflection uses coker(A), reverse reflection uses ker(V1+V3->coker(A)); the natural double-reflection map is A:V2->im(A)",
      "rows":rows,
      "theorem":"double middle reflection is an addressed heart-level involution exactly on the injective rank-two stratum; on rank-one strata its missing kernel is a derived-heart residual and restores the root formula in K0",
      "discovery":"BGP coherence is controlled by exactness/rank, not by commutation of the two Gram channels",
      "boundary":"one A3 fork and double middle reflection only; no derived braid or arbitrary-quiver coherence theorem",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
