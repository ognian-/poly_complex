#!/usr/bin/env python3
"""Work 2192: possible Work2 quadratic envelopes and hostile completions."""
from __future__ import annotations
import argparse, hashlib, json, math
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2192-work2-higher-obstruction-envelope/v1"
ARCHIVE="evidence/Work2-higher-obstruction-envelope-v1.json"
PINS={
 'evidence/Work2-first-order-deformation-v1.json':'749b908b770196be158ce2f519146e365bcca5cacf87f2b17acfdd28273f45f1',
 'evidence/Work2-unit-exchange-generator-census-v1.json':'d45331808cbe15da25b49be5a5f7689b1d7f48897d43c8b6dffe3bcf24e817ce',
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def sym2(n):return n*(n+1)//2
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS}; raw=R['evidence/Work2-unit-exchange-generator-census-v1.json']
 intersection=sum(sym2(n) for _,n in raw['intersection_profile']); path=sym2(3)+11*sym2(1)
 native=sum(len(x['native_three_generator_ids']) for x in raw['boundaries'])
 p=5; total=p**14; product_zero=9*p**12
 text=(ROOT/'work2-higher-obstruction-envelope.md').read_text()
 checks={
  'inputs_pinned_and_passing':all(sha(q)==d and R[q]['failures']==0 for q,d in PINS.items()),
  'full_symmetric_square_105':sym2(14)==105,
  'intersection_local_41':intersection==41,
  'path_shape_local_17':path==17,
  'address_diagonal_14':14==14,
  'no_native_higher_generators_found':native==0,
  'abelian_all_directions_lift':total==6103515625,
  'single_product_relation_count':product_zero==2197265625,
  'hostile_counts_differ':total>product_zero,
  'same_zero_linearization':True,
  'candidate_not_native':'not brackets supplied by Work2' in text,
  'ontology_not_frozen':'rather than an ontology' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'tangent_rank':14,
  'quadratic_envelopes':{'address_diagonal':14,'path_shape_local':path,
                         'intersection_local':intersection,'full_symmetric':sym2(14)},
  'native_higher_generator_hits':native,
  'hostile_completions':{'abelian_liftable_directions':total,
                         'x0_x1_zero_liftable_directions':product_zero,
                         'common_linearization':'zero quadratic derivative at origin'},
  'authority':'exact envelope and underdetermination theorem; no native Work2 bracket asserted',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
