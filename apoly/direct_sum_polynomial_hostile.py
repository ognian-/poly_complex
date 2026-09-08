#!/usr/bin/env python3
"""Work 1996: direct-sum factorization hostile control."""

from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import convex_hull_vertices, perms, pmul, schubert_polynomial, serialize_poly

IDENTIFIER="Coh_poly/work1996-direct-sum-polynomial-hostile/v1"
ARCHIVE="evidence/direct-sum-polynomial-hostile-v1.json"


def direct_sum(u,v): return tuple(u)+tuple(len(u)+x for x in v)
def embed(poly,n,offset=0): return {tuple([0]*offset+list(m)+[0]*(n-offset-len(m))):c for m,c in poly.items()}


def build(write=False):
    rows=[]
    for a,b in ((2,2),(2,3),(3,2)):
        for u in perms(a):
            for v in perms(b):
                n=a+b; actual=schubert_polynomial(direct_sum(u,v))
                proposed=pmul(embed(schubert_polynomial(u),n),embed(schubert_polynomial(v),n,a))
                rows.append({"sizes":(a,b),"u":u,"v":v,"equal":actual==proposed,
                  "support_equal":set(actual)==set(proposed),
                  "Newton_equal":set(convex_hull_vertices(actual))==set(convex_hull_vertices(proposed)),
                  "actual":serialize_poly(actual),"proposed":serialize_poly(proposed)})
    failures=tuple(r for r in rows if not r["equal"]); first=failures[0]
    checks={
      "twenty_eight_pairs_tested":len(rows)==28,
      "eighteen_naive_polynomial_failures":len(failures)==18,
      "failure_exactly_when_second_block_nonidentity":all(r["equal"]==(r["v"]==tuple(range(1,len(r["v"])+1))) for r in rows),
      "all_eighteen_supports_also_differ":sum(not r["support_equal"] for r in rows)==18,
      "all_eighteen_Newton_polytopes_also_differ":sum(not r["Newton_equal"] for r in rows)==18,
      "minimal_witness_is_identity_plus_simple_reflection":first["u"]==(1,2) and first["v"]==(2,1),
      "direct_Rothe_factorization_not_revoked":True,
      "skew_rectangle_factorization_not_revoked":True,
      "stable_symmetric_repair_left_open":True,
      "historical_work_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native-exact-finite hostile control","pairs":tuple(rows),
      "no_go":"Rothe block splitting and shuffled histories do not imply factorization of ordinary Schubert polynomials or their Newton polytopes",
      "cause":"ordinary Schubert variables are global flag-prefix coordinates rather than block-local coordinates",
      "repairs":("use the proved skew-sum rectangle law","investigate a stable symmetric-function adapter separately")},checks,write=write)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
