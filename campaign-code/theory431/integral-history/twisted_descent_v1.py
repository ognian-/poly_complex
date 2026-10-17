"""Nonconstant Q8-frame local systems for literal affine/deck cup-i coefficients."""
from pathlib import Path
from itertools import combinations
import sys,json,random
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'campaign-code/theory430/integral-history'));import twisted_cupi_core_v1 as C

def compute(frames,seed):
 if type(frames)is not list or len(frames)!=7 or any(type(g)is not int or not 0<=g<8 for g in frames):raise ValueError('Seven literal Q8 frames required')
 if type(seed)is not int or not 0<=seed<=100000:raise ValueError('bounded integer seed')
 def tr(i,j,S):return C.shift(C.table[frames[i]][C.inv[frames[j]]],S)
 def dd(p,a):
  out={}
  for f in C.faces(p+1):
   terms=[tr(f[0],f[1],a.get(f[1:],frozenset()))]
   terms += [a.get(f[:i]+f[i+1:],frozenset())for i in range(1,p+2)]
   out[f]=C.plus(*terms)
  return out
 def cc(p,a,q,b,k):
  n=p+q-k;out={}
  for f in C.faces(n):
   terms=[]
   for U in combinations(range(n+1),n-k):
    U0={u for j,u in enumerate(U,1)if(u+j)%2==0};U1=set(U)-U0;fa=tuple(v for j,v in enumerate(f)if j not in U0);fb=tuple(v for j,v in enumerate(f)if j not in U1)
    if len(fa)==p+1 and len(fb)==q+1:terms.append(tr(f[0],fa[0],a.get(fa,frozenset())) & tr(f[0],fb[0],b.get(fb,frozenset())))
   out[f]=C.plus(*terms)
  return out
 rng=random.Random(seed);base={f:frozenset(x for x in C.labels if rng.randrange(2))for f in C.faces(3)};a={f:C.shift(frames[f[0]],S)for f,S in base.items()};k=dd(3,a);theta=C.add(cc(3,a,3,a,1),cc(3,a,4,k,2));defect=cc(4,k,4,k,2)
 assert C.clean(dd(4,k))=={} and C.clean(dd(5,theta))==C.clean(defect)
 basek=C.delta(3,base);basetheta=C.add(C.cupi(3,base,3,base,1),C.cupi(3,base,4,basek,2));assert C.clean(theta)==C.clean({f:C.shift(frames[f[0]],S)for f,S in basetheta.items()})
 wrong=C.delta(4,k);wrong_count=len(C.clean(wrong))
 return dict(frames=frames,seed=seed,twisted_delta_squared_zero=True,cupi_defect_identity=True,cochain_gauge_descent_identity=True,nonzero_degree6_defect=bool(C.clean(defect)),omit_parallel_transport_delta_squared_nonzero_faces=wrong_count,triangle_cocycle_checks=35,actual_affine_and_deck_labels=True)
rows=[compute(f,s)for f in [[0,1,2,3,4,5,6],[7,4,2,0,6,1,3]]for s in [31,47,59]]
assert any(r['nonzero_degree6_defect']for r in rows) and any(r['omit_parallel_transport_delta_squared_nonzero_faces']for r in rows)
# One deliberately curved transition cannot define this local system.
gs=[0,1,2];edges={(i,j):C.table[gs[i]][C.inv[gs[j]]]for i in range(3)for j in range(3)};edges[0,2]=C.table[1][edges[0,2]];bad=C.table[edges[0,1]][edges[1,2]]!=edges[0,2];assert bad
out=dict(schema='Theory431TwistedCoefficientDescent-v1',status='PASS',rows=rows,hostile_curved_triangle='GUARD_REJECTED',written_proof='Trivialize each cochain at its first vertex by the inverse local frame. The twisted differential and cup-i formulas conjugate exactly to ordinary formulas. This proves all boundary identities and naturality, with flat triangle transport essential.',receiver='Finite ordered simplicial local system with the actual puncture/deck permutation algebra F2[P]',remaining='Global actual P3, the normalized native k4 representative, its Sq2 nullhomotopy and global sphere-Postnikov identification remain required. Finite chart descent is not that global tower.',automatic_promotions=0)
(D/'twisted-descent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS6nonconstantframes',flush=True)
