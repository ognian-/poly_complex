"""Exact seam transports, finite AF blocks and literal native-bar probes."""
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
from itertools import combinations,product
import json,gzip,hashlib,importlib.util
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;I=R/'campaign-code/theory397/integral-history';P=R/'campaign-code/theory397/root'
def load(p):return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def mul(g,h):return (g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
def inv(g):return (-g[0],-g[1],-g[2]+g[0]*g[1])
def cm(g,h):return g[0]*h[1]
def main():
 pp=R/'campaign-code/theory392/integral-history/heisenberg-D4-common-refinement-v1.json.gz';fp=R/'campaign-code/theory392/integral-history/heisenberg-full-face-verification-v1.json.gz';jp=I/'quotient-boundary-decks-v1.json.gz'
 pieces=load(pp)['pieces'];faces=load(fp)['full_boundary_vertex_maps'];j=load(jp)
 stars=defaultdict(set)
 for p in pieces:
  for v in p['vertices']:stars[tuple(map(Q,v))].add(tuple(p['translate']))
 assert len(pieces)==10572 and len(stars)==3793 and len(faces)==len(j['rows'])==964
 cc=0;counts=[0,0,0]
 for f,r in zip(faces,j['rows']):
  b=f['original_pair'];q=(-4,0,16*b['k']) if 'k' in b else ((0,-4,0) if int(b['affine_map'][-1])==1 else (0,0,-16))
  assert tuple(r['left_deck_translation'])==q
  source=set(tuple(map(Q,v)) for v in f['source_vertices']);target=set(tuple(map(Q,v)) for v in f['target_vertices'])
  assert {mul(q,v) for v in source}==target
  for row in r['vertices']:
   v=tuple(map(Q,row['source']));w=tuple(map(Q,row['target']));assert v in source and w==mul(q,v)
   trans={mul(q,a) for a in stars[v]};labels=sorted(trans|stars[w])
   assert labels==list(map(tuple,row['joined_chart_labels']))
   for a in stars[v]:assert mul(inv(mul(q,a)),w)==mul(inv(a),v);cc+=1
   for a,b in combinations(labels,2):assert mul(a,mul(inv(a),b))==b;counts[0]+=1
   for a,b,c in combinations(labels,3):assert mul(mul(inv(a),b),mul(inv(b),c))==mul(inv(a),c);counts[1]+=1
   for a,b,c,d in combinations(labels,4):
    x,y,z=mul(inv(a),b),mul(inv(b),c),mul(inv(c),d)
    assert cm(y,z)-cm(mul(x,y),z)+cm(x,mul(y,z))-cm(x,y)==0;counts[2]+=1
 assert cc==6970 and counts==[28678,49072,58296]
 print('PASS all 964 actual quotient seams',cc,counts,flush=True)
 # AF action finite blocks: all permutations and the explicit interior
 # expectation witness are recomputed directly from regular left action.
 aj=load(P/'faithful-af-action-v1.json')
 for row in aj['finite_receipts']:
  p=row['prime'];gg=[x for x in product(range(p),repeat=4) if (x[0]*x[3]-x[1]*x[2])%p==1];idx={g:i for i,g in enumerate(gg)};n=row['matrix_dimension']
  def mm(a,b):return tuple(t%p for t in (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]))
  perms=[]
  for gen,key in [((1,2,0,1),'leftA_permutation'),((1,0,2,1),'leftB_permutation')]:
   v=[idx[mm(gen,g)] for g in gg]+list(range(len(gg),n));assert v==row[key] and sorted(v)==list(range(n));perms.append(v)
  witness=row['actual_internal_expectation_commutator'];a,b=witness['row'],witness['column'];perm=perms[0];inverse=[perm.index(k) for k in range(n)]
  val=Q(int(a//6==perm[b]//6)-int(inverse[a]//6==b//6),6)
  assert val==Q(witness['value']) and val!=0
 print('PASS three actual AF blocks and ordered-filtration hostile witnesses',flush=True)
 # Read-only evaluation of the actual new service on its positive, changed
 # and two forbidden inputs; the old finite-arity proof remains an input.
 sp=P/'native_itinerary_bar_v1.py';spec=importlib.util.spec_from_file_location('review_nativebar397',sp);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 fixture=load(P/'native-itinerary-bar-probe-v1.json');outputs=[mod.evaluate(x) for x in fixture['inputs']]
 assert outputs==fixture['outputs']
 hostiles=[{**fixture['inputs'][0],'state':'physical-stationary-occupation'},mod.request([[1,788,0,0],[0,0,1,0]])]
 for x in hostiles:
  try:mod.evaluate(x)
  except ValueError:pass
  else:raise AssertionError('Service accepted a hostile receiver')
 for o in outputs:
  probabilities=[Q(x['probability']) for x in o['pushed_initial_law']];assert sum(probabilities)==1 and sorted(set(probabilities))==[Q(4,27),Q(5,27)]
 out=dict(schema='Theory397IndependentDeckNativeAFReview-v1',status='PASS',inputs=[pin(p) for p in [pp,fp,jp,P/'faithful-af-action-v1.json',sp,P/'native-itinerary-bar-probe-v1.json']],
  declared_pieces=10572,declared_vertex_stars=3793,paired_faces=964,coordinate_checks=cc,bar_checks=counts,finite_AF_blocks=3,native_bar_positive_changed=2,native_bar_hostile_rejections=2,
  written_proofs_reviewed=['D4 is a 256-sheeted normalized-Haar isometry with anisotropic closed-form rescaling, not an unchanged-energy isometry.', 'Ping-pong proves the infinite word representation is free; infinitely many odd-prime blocks detect every nonidentity word.', 'Finite block-end compatibility extends the AF automorphisms to the inductive completion; interior six-copy expectations fail.', 'An invariant state rules out amenability of this nonamenable F2 action; the source is explicitly not applied as an amenable-action construction.', 'Saturation of the literal two paths is an orientation-preserving cubical collapse, hence a unital Serre DGA section. The initialized law is not physical stationary occupation.'],
  automatic_promotions=0)
 (D/'deck-native-af-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent deck/native/AF review',flush=True)
if __name__=='__main__':main()
