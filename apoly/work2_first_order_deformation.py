#!/usr/bin/env python3
"""Work 2191: first-order Work2 deformation and observer maps."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from nonlinear_descent_common import rank_mod

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2191-work2-first-order-deformation/v1"
ARCHIVE="evidence/Work2-first-order-deformation-v1.json"
PINS={
 'evidence/Maurer-Cartan-obstruction-tower-v1.json':'cd0cc9b9363a9f16fd43b5c17cb62d092d4a6743215856d52a419eca9a139c0a',
 'evidence/Work2-native-obstruction-complex-v1.json':'e96d0b3a882468ef4911e7863fb58f81ef9acdf789de14d17c19225698724c0b',
 'evidence/Work2-obstruction-census-v1.json':'350062c3319f98af0ba805cbe53d4c00c910f86d2cc8e68a490a794622e7aacf',
 'evidence/Work2-unit-exchange-generator-census-v1.json':'d45331808cbe15da25b49be5a5f7689b1d7f48897d43c8b6dffe3bcf24e817ce',
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def projection(groups,n=14):
 return tuple(tuple(int(j in group) for j in range(n)) for group in groups)
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS}; source=R['evidence/Work2-native-obstruction-complex-v1.json']
 census=R['evidence/Work2-obstruction-census-v1.json']; raw=R['evidence/Work2-unit-exchange-generator-census-v1.json']
 basis=tuple(source['basis']); index={int(x.split('-')[1]):i for i,x in enumerate(basis)}
 intersection=[]
 for value,count in raw['intersection_profile']:
  intersection.append(tuple(index[x['transport_index']] for x in raw['boundaries'] if x['intersection']==value))
 path=(tuple(index[x] for x in (49,519,561)),)+tuple((j,) for j in range(14) if j not in {index[x] for x in (49,519,561)})
 observers={'schema':projection((tuple(range(14)),)),'intersection':projection(tuple(intersection)),
            'path_shape':projection(path),'addressed':projection(tuple((i,) for i in range(14)))}
 ranks={k:rank_mod(A,5) for k,A in observers.items()}; kernels={k:14-v for k,v in ranks.items()}
 identity=observers['addressed']
 text=(ROOT/'work2-first-order-deformation.md').read_text()
 checks={
  'all_inputs_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'fourteen_addressed_tangent_coordinates':len(basis)==14,
  'source_has_no_degree_three_generators':source['source']['C3_rank']==0,
  'source_tangent_obstruction_rank_14':source['source']['homology']['2']==14,
  'free_repair_identity_rank_14':rank_mod(identity,5)==14,
  'free_repair_acyclic':source['free']['homology']=={'2':0,'3':0},
  'observer_ranks_1_3_12_14':ranks=={'schema':1,'intersection':3,'path_shape':12,'addressed':14},
  'observer_kernel_ranks_13_11_2_0':kernels==census['forgotten_kernel_ranks'],
  'intersection_sizes_6_4_4':tuple(map(len,intersection))==(6,4,4),
  'path_shape_one_triple_eleven_singletons':tuple(sorted(map(len,path)))==(1,)*11+(3,),
  'native_gauge_and_bracket_withheld':'None supplies a gauge' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'field':'F5','basis':basis,
  'source_tangent_complex':{'C3':0,'C2':14,'d3':'zero','H2':14},
  'free_repair_tangent_complex':{'C3':14,'C2':14,'d3':'identity','homology':{2:0,3:0}},
  'observer_matrices':observers,'observer_ranks':ranks,'forgotten_tangent_ranks':kernels,
  'authority':'exact first-order addressed Work2 deformation packet; nonlinear operations absent',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
