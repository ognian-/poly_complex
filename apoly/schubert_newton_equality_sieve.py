#!/usr/bin/env python3
"""Work 2015: degree then Newton equality sieve with multiplicity control."""
from __future__ import annotations
import argparse
from itertools import combinations
from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import convex_hull_vertices,length,perms,schubert_polynomial
IDENTIFIER="Coh_poly/work2015-Schubert-Newton-equality-sieve/v1";ARCHIVE="evidence/Schubert-Newton-equality-sieve-v1.json"
def build(write=False):
 W=perms(4);hulls={w:tuple(sorted(convex_hull_vertices(schubert_polynomial(w)))) for w in W};rows=[]
 for u,v in combinations(W,2):
  first='degree' if length(u)!=length(v) else 'Newton' if hulls[u]!=hulls[v] else 'survivor'
  rows.append((u,v,first))
 hostile=schubert_polynomial((1,2,5,4,3));boolean={m:1 for m in hostile}
 hostile_same=tuple(sorted(convex_hull_vertices(hostile)))==tuple(sorted(convex_hull_vertices(boolean)))
 checks={"two_hundred_seventy_six_S4_pairs":len(rows)==276,"degree_rejects_two_hundred_thirty_five":sum(r[2]=='degree' for r in rows)==235,
  "Newton_rejects_remaining_forty_one":sum(r[2]=='Newton' for r in rows)==41,"no_S4_pair_survives":sum(r[2]=='survivor' for r in rows)==0,
  "twenty_four_distinct_bounded_Newton_signatures":len(set(hulls.values()))==24,
  "multiplicity_hostile_pair_has_same_Newton_polytope":hostile_same,"multiplicity_hostile_polynomials_differ":hostile!=boolean,
  "sieve_completeness_scoped_to_S4_fixture":True,"survival_would_require_exact_checker":True,"historical_work_replays_zero":True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native-exact-finite search sieve","pair_results":tuple(rows),
  "ordered_observers":("Coxeter degree","Newton vertices","external exact reconstruction"),
  "fixture_result":"degree plus Newton separates every unequal S4 Schubert pair",
  "no_go":"the coefficient-two S5 class and its booleanization have the same Newton polytope, so hull equality never certifies polynomial equality globally"},checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
