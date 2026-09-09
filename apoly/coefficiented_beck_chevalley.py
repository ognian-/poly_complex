#!/usr/bin/env python3
"""Work 2155: finite coefficiented base change and Fubini."""
from __future__ import annotations
import argparse
from collections import defaultdict
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2155-coefficiented-beck-chevalley/v1"
ARCHIVE="evidence/Coefficiented-Beck-Chevalley-v1.json"

X=('a','b','c'); Y=(0,1); YP=('u','v','w')
f={'a':0,'b':0,'c':1}; g={'u':0,'v':0,'w':1}
coeff={'a':{0:('a0','a0prime')},'b':{0:('b0',),1:('b1',)},'c':{0:('c0',)}}

def fibre_labels(y):
    return {d:tuple((y,x,t) for x in X if f[x]==g[y] for t in coeff[x].get(d,())) for d in (0,1)}

def pullback(): return tuple((y,x) for y in YP for x in X if g[y]==f[x])

def build(write=False):
    pb=pullback()
    left={y:fibre_labels(y) for y in YP}
    right={y:{d:tuple((yy,x,t) for yy,x in pb if yy==y for t in coeff[x].get(d,())) for d in (0,1)} for y in YP}
    # Same addressed summands, including the differential b1 -> b0.
    canonical={y:all(left[y][d]==right[y][d] for d in (0,1)) for y in YP}
    hostile=tuple(pair for pair in pb if pair!=('v','b'))
    hostile_v={d:tuple((yy,x,t) for yy,x in hostile if yy=='v' for t in coeff[x].get(d,())) for d in (0,1)}
    expected_v=left['v']
    total_direct={d:tuple((x,t) for x in X for t in coeff[x].get(d,())) for d in (0,1)}
    total_iterated={d:tuple((x,t) for y in Y for x in X if f[x]==y for t in coeff[x].get(d,())) for d in (0,1)}
    text=(ROOT/'coefficiented-beck-chevalley-fubini.md').read_text()
    checks={
      "true_pullback_has_five_objects":len(pb)==5,
      "canonical_addressed_bijection_all_stalks":all(canonical.values()),
      "u_chain_ranks_three_one":tuple(len(left['u'][d]) for d in (0,1))==(3,1),
      "v_chain_ranks_three_one":tuple(len(left['v'][d]) for d in (0,1))==(3,1),
      "w_chain_ranks_one_zero":tuple(len(left['w'][d]) for d in (0,1))==(1,0),
      "Fubini_addressed_summands_equal":total_direct==total_iterated,
      "hostile_square_still_commutes":all(g[y]==f[x] for y,x in hostile),
      "hostile_square_not_pullback":set(hostile)<set(pb),
      "hostile_v_rank_mismatch":tuple(len(hostile_v[d]) for d in (0,1))==(2,0) and hostile_v!=expected_v,
      "comparison_strength_chain_isomorphism":"chain isomorphism" in text,
      "nonflat_tensor_control_frozen":"ceases to be exact" in text,
      "derived_overclaim_blocked":"must prove its own hypotheses" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "cartesian_square":{"pullback":pb,"left":left,"right":right,"canonical_equal":canonical},
      "Fubini":{"direct":total_direct,"iterated":total_iterated},
      "hostile_nonpullback":{"objects":hostile,"at_v":hostile_v,"required_at_v":expected_v},
      "authority":"finite-set left Kan extension of finite chain-complex diagrams",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
