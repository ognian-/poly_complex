"""Literal native cubical cells -> affine singular simplices of the fixed open.

Coordinates are lifts in R4 modulo3Z4; a single common deck translation is
canonicalized. Character signs are retained across periodic boundaries.
"""
from pathlib import Path
from hashlib import sha256
from itertools import permutations,combinations,product
from collections import defaultdict
from fractions import Fraction as Q
import json,gzip,sys
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
def add(d,k,v):
 if v:d[k]+=v
 if d[k]==0:del d[k]
def sign(p):return (-1)**sum(p[i]>p[j]for i in range(len(p))for j in range(i+1,len(p)))
def canonical(vs,chi):
 shift=tuple(x//3 for x in vs[0]);fac=1
 for c,k in zip(chi,shift):fac*=c**k
 return tuple(tuple(v[j]-3*shift[j]for j in range(4))for v in vs),fac
def triang(origin,axes,chi):
 out=defaultdict(int)
 for perm in permutations(axes):
  v=list(origin);vs=[tuple(v)]
  for j in perm:v[j]+=1;vs.append(tuple(v))
  s,f=canonical(tuple(vs),chi);add(out,s,sign(perm)*f)
 return dict(out)
def sbd(chain,chi):
 out=defaultdict(int)
 for s,v in chain.items():
  if len(s)==1:continue
  for i in range(len(s)):
   t,f=canonical(s[:i]+s[i+1:],chi);add(out,t,v*(-1)**i*f)
 return dict(out)
def tbd(chain,alpha,beta):
 out=defaultdict(int)
 for (s,t),v in chain.items():
  for x,a in sbd({s:1},alpha).items():add(out,(x,t),v*a)
  for y,b in sbd({t:1},beta).items():add(out,(s,y),v*b*(-1)**(len(s)-1))
 return dict(out)
def aw(chain,alpha,beta):
 out=defaultdict(int)
 for s,v in chain.items():
  for k in range(len(s)):
   a,sa=canonical(s[:k+1],alpha);b,sb=canonical(s[k:],beta);add(out,(a,b),v*sa*sb)
 return dict(out)
def cubbd(origin,axes,chi):
 out=defaultdict(int)
 for k,j in enumerate(axes):
  rest=axes[:k]+axes[k+1:];up=list(origin);up[j]+=1
  for s,v in triang(tuple(up),rest,chi).items():add(out,s,(-1)**k*v)
  for s,v in triang(origin,rest,chi).items():add(out,s,-(-1)**k*v)
 return dict(out)
def serre(origin,axes,alpha,beta):
 out=defaultdict(int)
 for n in range(len(axes)+1):
  for left in combinations(axes,n):
   right=tuple(j for j in axes if j not in left);base=list(origin)
   for j in left:base[j]+=1
   sgn=sign(left+right)
   for s,a in triang(origin,left,alpha).items():
    for t,b in triang(tuple(base),right,beta).items():add(out,(s,t),sgn*a*b)
 return dict(out)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def encode(chain):return [dict(vertices=[list(v)for v in s],coefficient=c)for s,c in sorted(chain.items())]
def main():
 chars=list(product((-1,1),repeat=4));chain_checks=coalgebra_checks=native_boundary_checks=0
 cells=[(k,a,C.decode_cell(k,a))for k in range(4)for a in range(C.CELL_COUNTS[k])]
 for chi in chars:
  for k,address,(o,axes)in cells:
   assert sbd(triang(o,axes,chi),chi)==cubbd(o,axes,chi);chain_checks+=1
   if chi==(1,1,1,1):
    rhs=defaultdict(int)
    if k:
     for a,c in C.boundary(k,{address:1}).items():
      x,I=C.decode_cell(k-1,a)
      for s,v in triang(x,I,chi).items():add(rhs,s,c*v)
    assert sbd(triang(o,axes,chi),chi)==dict(rhs);native_boundary_checks+=1
 # The actual shuffle formula depends on beta's deck signs, not on alpha.
 # Check all16 beta values and then enumerate all256 valid source products.
 trivial=(1,1,1,1)
 for beta in chars:
  for k,address,(o,axes)in cells:
   for alpha in [trivial]:
    chi=tuple(a*b for a,b in zip(alpha,beta))
    assert aw(triang(o,axes,chi),alpha,beta)==serre(o,axes,alpha,beta)
    coalgebra_checks+=1
 # Canonical source cells start in0..2, so no alpha deck multiplier occurs.
 # Full256 check on all nontrivial wrapped top-cell configurations.
 wrapped=[c for c in cells if c[0]==3 and any(c[2][0][j]==2 for j in c[2][1])]
 pair_checks=0
 for alpha,beta in product(chars,repeat=2):
  chi=tuple(a*b for a,b in zip(alpha,beta))
  for k,address,(o,axes)in wrapped:
   assert aw(triang(o,axes,chi),alpha,beta)==serre(o,axes,alpha,beta);pair_checks+=1
 marks='campaign-code/theory393/root/experiments/double-periodic-cup-v1.json';M=json.loads((R/marks).read_bytes())['full_marked_comparison']['columns'];images=[]
 for j in range(85):
  chain=defaultdict(int)
  for a,row in enumerate(M):
   v=int(row[j])
   if v:
    o,I=C.decode_cell(3,a)
    for s,c in triang(o,I,trivial).items():add(chain,s,v*c)
  assert not sbd(chain,trivial);images.append(encode(chain))
 summed=defaultdict(int)
 for row in images[:81]:
  for term in row:add(summed,tuple(tuple(v)for v in term['vertices']),term['coefficient'])
 assert not summed
 geom=dict(schema='Theory402ActualOpenMarkedSingularCycles-v1',coordinates='F(x)=T+sum_i((x_i-1/2)/3)e_i in E(C)^2; e_i an ordered integral real period basis.',
  images=images,original_mark_count=85,all_boundaries_zero=True,sole_boundary_sum_preserved=True)
 mp=D/'original-open-singular-marks-v1.json.gz';mp.write_bytes(gzip.compress((json.dumps(geom,separators=(',',':'),sort_keys=True)+'\n').encode(),mtime=0))
 # Rational exact checks of the genuinely punctured radial homotopy.
 radial=[]
 for u in [(Q(1,10),Q(-1,4),Q(1,8),Q(0)),(Q(1,2),Q(1,7),Q(0),Q(-1,3))]:
  norm=max(map(abs,u))
  for s in [Q(0),Q(1,3),Q(1)]:
   f=1-s+s/(2*norm);v=tuple(f*x for x in u)
   assert 0<max(map(abs,v))<=Q(1,2)
   if s==1:assert max(map(abs,v))==Q(1,2)
   if norm==Q(1,2):assert v==u
   radial.append(dict(input=list(map(str,u)),time=str(s),output=list(map(str,v))))
 out=dict(schema='Theory402ActualOpenCubicalSingularComparison-v1',automatic_promotions=0,
  inputs=[pin('apoly/theory348_integral.py'),pin(marks)],native_cells=len(cells),chain_checks_all16_characters=chain_checks,
  literal_native_boundary_checks=native_boundary_checks,coalgebra_checks_all_beta=coalgebra_checks,all256_character_pairs_wrapped_top_checks=pair_checks,
  coefficient_rule='source chi=alpha*beta, target alpha tensor beta. Parallel transport is the exact canonical deck sign.',
  comparison='Signed staircase triangulation of every actual native0..3cell into affine singular simplices of E² minus(T+E[3]²).',
  strict_coalgebra_identity='AW tau_chi=(tau_alpha tensor tau_beta)Serre_(alpha,beta) on these actual cubical cells.',
  actual_open_retraction='H_s(u)=(1-s+s/(2norm_inf(u)))u in each punctured4cube; boundary fixed, maps glue globally.',
  marked_cycles=pin(str(mp.relative_to(R))),radial_checks=radial,
  guards=['Chosen complex period basis and translationT are retained; this is a topological comparison, not a holomorphic retraction or polarization isometry.',
   'There is no fourth cell in the retained source. Radial domain excludes every cube centre.',
   'The distinct completed Heisenberg/torus receiver and its168/166attachments still need their actual comparison.',
   'The175local linking-sphere K/L are not automatically glued through this81puncture comparison.',
   'No original state/domain/physical-clock or native executable Source map is inferred.'],native_composable=False,whole_parent_closed=False)
 p=D/'original-open-triangulation-output-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print('PASS',chain_checks,'twisted chain cases',coalgebra_checks,'coalgebra cases',pair_checks,'wrapped character-pair cases;85actual marked singular cycles',flush=True)
if __name__=='__main__':main()
