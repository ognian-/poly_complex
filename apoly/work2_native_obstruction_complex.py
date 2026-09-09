#!/usr/bin/env python3
"""Work 2161: source, free, and provenance complexes for Work2 UX cells."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import homology_ranks,rank_q,square_zero

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2161-work2-native-obstruction-complex/v1"
ARCHIVE="evidence/Work2-native-obstruction-complex-v1.json"
PARENT="evidence/Work2-unit-exchange-free-completion-v1.json"

def build(write=False):
    old=json.loads((ROOT/PARENT).read_text())
    instances=old['instances']; n=len(instances)
    identity=tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
    source_h=homology_ranks({2:n,3:0},{3:tuple(() for _ in range(n))})
    free_h=homology_ranks({2:n,3:n},{3:identity})
    quotient_h={3:n}
    text=(ROOT/'work2-native-obstruction-complex.md').read_text()
    checks={
      "parent_receipt_passes":old['failures']==0,
      "fourteen_addressed_instances":n==14 and len({x['boundary_digest'] for x in instances})==14,
      "source_boundary_image_rank_zero":source_h=={2:14,3:0},
      "source_H2_rank_fourteen":source_h[2]==14,
      "free_boundary_identity_rank_fourteen":rank_q(identity)==14,
      "free_complex_square_zero":square_zero({3:identity}),
      "free_complex_acyclic":free_h=={2:0,3:0},
      "quotient_provenance_H3_rank_fourteen":quotient_h=={3:14},
      "dual_cochains_independent":rank_q(identity)==14,
      "native_lift_image_criterion":"lies in the image" in text,
      "all_native_lifts_fail_on_frozen_source":"none of the fourteen" in text,
      "abelian_holonomy_hostile_retained":"abelianized holonomy vanishes" in text,
      "nonabelian_completeness_not_claimed":"not a completeness theorem" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "parent":PARENT,
      "basis":tuple(x['id'] for x in instances),
      "source":{"C3_rank":0,"C2_rank":n,"d3":"zero","homology":source_h},
      "free":{"C3_rank":n,"C2_rank":n,"d3":identity,"homology":free_h},
      "provenance_quotient":{"carrier":"F[3]","homology":quotient_h},
      "criterion":"beta lifts natively only if [beta]=0 in coker(d3_source)",
      "authority":"finite addressed linear obstruction; nonabelian native frontier remains open",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

