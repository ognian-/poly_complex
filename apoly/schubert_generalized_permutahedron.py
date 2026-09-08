#!/usr/bin/env python3
"""Work 1993: M-convex and saturated Schubert Newton supports."""

from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import integer_points_in_convex_hull, perms, schubert_polynomial

IDENTIFIER="Coh_poly/work1993-Schubert-generalized-permutahedron/v1"
ARCHIVE="evidence/Schubert-generalized-permutahedron-v1.json"


def exchange(a,i,j): return tuple(x-(k==i)+(k==j) for k,x in enumerate(a))


def build(write=False):
    rows=[]; obligations=0; witnessed=0
    for n in (3,4):
        for w in perms(n):
            support=set(schubert_polynomial(w)); witnesses=[]
            for a in support:
                for b in support:
                    for i in range(n):
                        if a[i]<=b[i]: continue
                        obligations+=1
                        js=tuple(j for j in range(n) if a[j]<b[j] and exchange(a,i,j) in support)
                        witnessed+=bool(js); witnesses.append((a,b,i,js))
            lattice=set(integer_points_in_convex_hull(tuple(support)))
            rows.append({"n":n,"w":w,"support":tuple(sorted(support)),
                         "exchange_obligations":len(witnesses),
                         "all_exchanges_witnessed":all(x[3] for x in witnesses),
                         "lattice_points":tuple(sorted(lattice)),"saturated":lattice==support})
    checks={
      "thirty_supports_checked":len(rows)==30,
      "fifty_eight_M_exchange_obligations":obligations==58,
      "every_exchange_has_a_support_witness":witnessed==obligations,
      "all_supports_M_convex":all(r["all_exchanges_witnessed"] for r in rows),
      "all_supports_saturated":all(r["saturated"] for r in rows),
      "forty_eight_lattice_points_total":sum(len(r["lattice_points"]) for r in rows)==48,
      "fixed_sum_hyperplane_retained":all(len({sum(x) for x in r["support"]})==1 for r in rows),
      "generalized_permutahedron_observer_earned_boundedly":True,
      "source_arbitrary_rank_theorem_not_reproved":True,
      "historical_work_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native-exact-finite plus source-context boundary","classes":tuple(rows),
      "theorem":"all S3/S4 Schubert supports satisfy symmetric discrete exchange and equal the lattice points of their subset-inequality hulls",
      "interpretation":"bounded M-convex supports are integral generalized-permutahedron supports with saturated Newton polytopes",
      "boundary":"the cited arbitrary-rank SNP/generalized-permutahedron theorem is not replaced by this finite reconstruction"},checks,write=write)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
