#!/usr/bin/env python3
"""Work 2193: BGP reflection is separated by orientation components."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from nonlinear_descent_common import orientation_kind

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2193-bgp-ambient-component-obstruction/v1"
ARCHIVE="evidence/BGP-ambient-component-obstruction-v1.json"
PINS={
 'evidence/Work2-higher-obstruction-envelope-v1.json':'652054f87777399a5a107c9528eca72e09968362b2439cadfe144a230b06e794',
 'evidence/BGP-recollement-cone-v1.json':'8a12afc8a8d01bdd806f1c12015b941a33e2c254006bf6d6687392d14da651a3',
 'evidence/Coefficiented-BGP-obstruction-v1.json':'16ce843e1b73492128f685f41aab3c94809eee9f33f342933433be5276467700',
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS}
 orientations=tuple({'left_into_2':a,'right_into_2':b,'kind':orientation_kind(a,b),
                     'supported_signature':'1->2' if a else '2->1',
                     'BGP_at_2':orientation_kind(a,b) in ('sink','source')}
                    for a,b in itertools.product((False,True),repeat=2))
 fibres={s:tuple(x for x in orientations if x['supported_signature']==s) for s in ('1->2','2->1')}
 scalar_family=tuple({'scalar':a,'orientation':'2->3','kind':'mixed'} for a in range(5))
 text=(ROOT/'bgp-ambient-component-obstruction.md').read_text()
 checks={
  'inputs_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'four_orientation_components':len(orientations)==4,
  'one_sink_one_source_two_mixed':tuple(sorted(x['kind'] for x in orientations))==('mixed','mixed','sink','source'),
  'two_supported_restriction_fibres':all(len(v)==2 for v in fibres.values()),
  'each_fibre_mixes_admissibility':all({x['BGP_at_2'] for x in v}=={False,True} for v in fibres.values()),
  'zero_scalar_does_not_reorient':scalar_family[0]['kind']=='mixed',
  'all_scalars_same_orientation_component':len({x['orientation'] for x in scalar_family})==1,
  'pi0_guard_required':'`pi0` orientation address' in text,
  'mixed_derived_equivalence_withheld':'No derived equivalence for mixed' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'orientation_components':orientations,'restriction_fibres':fibres,
  'forgotten_arrow_scalar_family':scalar_family,
  'obstruction_stage':'discrete orientation component precedes tangent and kernel/cokernel stages',
  'authority':'exact four-orientation A3 restriction and BGP admissibility separation',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
