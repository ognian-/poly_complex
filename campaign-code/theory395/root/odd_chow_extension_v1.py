"""A rational geometric H1-positive extension preserving the current NS map.

Formal ring checks do not establish the geometric input. That input is the
actual symmetric-divisor Chow idempotent and actual inversion graph.
"""
from pathlib import Path
from collections import defaultdict
from math import comb
import json,hashlib
from sage.all import QQ,matrix
D=Path(__file__).parent;R=D.parents[2]
def reduce_word(w):
 while True:
  if 'fe' in w:return None
  u=w.replace('ee','e').replace('ff','f')
  if u==w:return w
  w=u
def add(*aa):
 z=defaultdict(int)
 for a in aa:
  for w,c in a.items():z[w]+=c
 return {w:c for w,c in z.items()if c}
def neg(a):return {w:-c for w,c in a.items()}
def mul(a,b):
 z=defaultdict(int)
 for v,c in a.items():
  for w,d in b.items():
   u=reduce_word(v+w)
   if u is not None:z[u]+=c*d
 return {w:c for w,c in z.items()if c}
def main():
 one={'':1};e={'e':1};f={'f':1};g=mul(add(one,neg(e)),f);E=add(e,g)
 assert mul(g,g)==g and mul(e,g)==mul(g,e)=={} and mul(E,E)==E
 src=R/'campaign-code/theory394/root/experiments/rank14-chow-v1.json';raw=src.read_bytes();x=json.loads(raw);M=matrix(QQ,x['projector']);assert M*M==M and M.rank()==14 and M.denominator()==10
 degrees=[dict(degree=k,ambient_dimension=2*comb(10,k),extended_projector_rank=(2*comb(10,k)if k%2 else 14 if k==2 else 0))for k in range(11)]
 assert degrees[1]['extended_projector_rank']==20 and degrees[2]['ambient_dimension']==90
 # A genuinely noncommuting hostile input: e²=e,f²=f,fe!=0. It rejects
 # the same polynomial rather than silently using the geometric side law.
 eh=matrix(QQ,[[1,0],[0,0]]);fh=matrix(QQ,[[0,0],[1,1]]);I=matrix.identity(QQ,2);bad=eh+(I-eh)*fh
 assert eh*eh==eh and fh*fh==fh and fh*eh!=0 and bad*bad!=bad
 paper=R.parent/'poly-assist/sources/arxiv/2610.01948/source/2026-10-01_Invertible_sums_arXiv.tex';pb=paper.read_bytes()
 out=dict(schema='Theory395OddChowExtension-v1',automatic_promotions=0,receiver=x['receiver'],existing_idempotent=dict(path=str(src.relative_to(R)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),
  actual_geometric_constructor='c is the transpose graph of inversion[-1] on eachJ11 component; f=(Delta_X-c)/2. With e the existing rationalChow idempotent whose image consists of symmetric divisors, put E=e+(Delta_X-e)f.',
  exact_side_identity='f e=0 in rationalChow correspondences: postcomposition with inversion fixes every symmetric output divisor of each product cycle in e. This is a cycle-level argument, not only a cohomology identity.',
  formal_ring_relation='e²=e,f²=f,fe=0; ef is not assumed zero.',extension_polynomial=E,complement_polynomial=g,cohomology=degrees,
  NS_action='The specified50x50 M is unchanged, rank14 and necessary denominator10.',H1_action='Identity on actualH1(X), dimension20 over each Q_l, l!=3. Thus the new correspondence does not factor through divisors.',
  rational_descent='Inversion commutes with the existing Galois/swap descent. If e is the already descended representative, the same constructor descends over its field. No stronger field is asserted.',
  cup_obstruction='No multiplicative graded cohomology projector can have thisH1 identity and this rank14H2 action. Each abelian component H2 is wedge²H1 and the two components have totaldimension90. FixingallH1 forces identity on all90 H2classes, contradicting rank14. This obstruction is to the simultaneous chosen action, not to all possible H1 maps.',
  changed_source_execution='The retained-complement perspective of2610.01948 is instantiated in the noncommutative correspondence ring; the new guarded polynomial identity is independently derived and checked. The source does not itself construct this cycle.',
  source=dict(path=str(paper),bytes=len(pb),sha256=hashlib.sha256(pb).hexdigest(),anchor='lem:existenceGXY; actual input direct-sum guards retained'),
  hostile_without_fe_zero=dict(e=[[str(a)for a in row]for row in eh],f=[[str(a)for a in row]for row in fh],fails_idempotence=True),
  guards=['Same special-characteristic actualX; no originalCM15 or characteristic-zero surface H1 map supplied.','Rational correspondences, not integral cycles preserving11/13/67 or2 torsion.','Retained NS projection and H1 positivity now coexist as linear motivic actions; their full cup compatibility is explicitly obstructed for this chosen identity action.','A partial H1 image whose wedges fit the retainedH2 target, an altered NS projector, or an actual different receiver is the successor problem.'])
 (D/'experiments').mkdir(exist_ok=True);(D/'experiments/odd-chow-extension-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('actual odd-sector extension: NSrank14, H1rank20; full multiplicative compatibility obstructed',flush=True)
if __name__=='__main__':main()
