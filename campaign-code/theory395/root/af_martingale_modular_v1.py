"""Actual tagged AF multiplicities and modular bands for a new scale operator.

Finite exact evidence supports, but does not replace, the domain/normality
proof in root-derivations-v1.md. The physical generator is a separate receiver.
"""
from pathlib import Path
from collections import defaultdict
from itertools import product
import json,sys,hashlib
from sage.all import ZZ,QQ,matrix,vector
D=Path(__file__).parent; R=D.parents[2]
sys.path.insert(0,str(R/'campaign-code/theory393/root'))
from phase_prefix_inclusions_v1 import stage,ros,base,lam

def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())

def main():
 vertices=list(product(ros[0][0],ros[1][0]));ix={v:i for i,v in enumerate(vertices)}
 A=matrix(ZZ,len(vertices));old,groups=stage(0)
 for v in vertices:
  for e in ros[0][1]:
   for f in ros[1][1]:
    if e[0]==v[0] and f[0]==v[1]:A[ix[v],ix[e[1],f[1]]]+=1
 N=matrix(ZZ,len(base),len(vertices))
 for p in old:N[base.index(p['degree']),ix[p['end']]]+=1
 C=A**3;assert C*C==6*C
 rows=[];bands=[]
 for k in range(10):
  T=N*A**k;block=list(sum(T.rows(),vector(ZZ,len(vertices))))
  counts=defaultdict(int)
  for i,j in product(range(6),repeat=2):
   # density_i/density_j = a^(base_j_blue-base_i_blue)b^(...)
   q=tuple(base[j][a]-base[i][a] for a in range(2))
   counts[q]+=int(T.row(i)*T.row(j))
  assert sum(counts.values())==sum(x*x for x in block)
  if k in [0,1,2]:
   pp,gg=stage(k);assert block==[len(gg[v])for v in vertices]
  bands.append(counts)
  rows.append(dict(stage=k,paths=int(sum(block)),algebra_dimension=int(sum(x*x for x in block)),modular_zero_dimension=counts[0,0],frequency_count=len(counts),frequency_multiplicities={str(q):v for q,v in sorted(counts.items())}))
 for k in range(3,7):
  assert N*A**(k+3)==6*N*A**k
  assert all(bands[k+3][q]==36*v for q,v in bands[k].items())
 # Exact orthogonality of the current PF downward map against the actual
 # embedded matrix units, including nontracial off-diagonal weights.
 pp,gg=stage(0);qq,hh=stage(1)
 key=lambda p:(p['degree'],p['start'],p['blue'],p['red'])
 lookup={key(p):i for i,p in enumerate(pp)};parents=[];tails=[];probs=[]
 for p in qq:
  a,b=p['degree'];i=lookup[((a-1,b-1),p['start'],p['blue'][:-1],p['red'][:-1])]
  parents.append(i);tails.append((p['blue'][-1],p['red'][-1]));probs.append(p['weight']/pp[i]['weight'])
 checks=0;offdiagonal=0
 for ids in hh.values():
  for a,b in product(ids,repeat=2):
   i,j=parents[a],parents[b]
   if tails[a]==tails[b] and pp[i]['end']==pp[j]['end']:
    assert probs[a]==probs[b]
    assert probs[a]*pp[j]['weight']==qq[b]['weight']
    assert qq[a]['weight']/qq[b]['weight']==pp[i]['weight']/pp[j]['weight']
    if i!=j:offdiagonal+=1
   checks+=1
 d0=rows[3]['algebra_dimension'];z0=rows[3]['modular_zero_dimension']
 assert z0>9 and d0>z0
 src=R.parent/'openai/math/preprints/Bounded-recovery-for-modular-spectral-averages-September-23-2026/build/sections/03-modular-averaging.tex'
 b=src.read_bytes()
 out=dict(schema='Theory395AFMartingaleModular-v1',automatic_promotions=0,rows=rows,base_stage=3,coarse_stages='3+3n, n>=0',base_dimension=d0,detail_multiplicity_formula=f'{35*d0} * 36^(n-1), n>=1',matrixunit_GNS_adjoint_checks=checks,offdiagonal_survivors=offdiagonal,
  operator='L=sum_(n>=1)16^n(E_n-E_(n-1)), where E_n is the actual PF expectation onto A_(3+3n).',
  domain='sum_(n>=1)16^(2n)|| (E_n-E_(n-1))x ||_phi^2 < infinity; algebraic AF is an operator core.',
  heat_mellin=f'Gamma(s) * {35*d0} * 16^(-s)/(1-36*16^(-s)), Re(s)>log(36)/log(16); subtract dim(A3) from the Hilbert heat trace.',
  modular_frequency='omega=(u log2+v log3)/3 for displayed integer(u,v); distinct by multiplicative independence of2 and3.',
  joint_operator='L+kappa[logD,[logD,.]], kappa>=0, commuting normal phi-preserving completely positive semigroups; finite AF core.',
  joint_heat='g_kappa(t)[1+35 sum_(n>=1)36^(n-1)exp(-16^n t)], with g_kappa(t)=sum_omega M3(omega)exp(-kappa omega^2 t).',
  modular_kernel_dimension_at_base=z0,
  source=dict(path=str(src),bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),anchors=['mod:localization','eq:right-multiplier','For the rest of this Section assume']),
  source_execution='Exact19-band localization and right multiplier on actual matrix units: P_omega(x)=sum_(d_i/d_j=exp omega)p_i x p_j; x^flat=D^(-1/2)xD^(1/2). General Fourier lemma applies. Scalar-centralizer ergodic/recovery hypotheses fail.',
  hostiles=['The actual modular centralizer contains A3 zero bands of dimension greater than9; modular means cannot converge to phi(x)1 on a nonscalar tag projection.','Copying the binary Cantor multiplicity2^n gives the wrong heat abscissa: these actual matrix algebras grow36 per three-step coarse stage.','Unchanged finite eigenvalues of the modular generator alone have infinite-dimensional eigenspaces; it is not a compact-resolvent scale generator.'],
  guards=['Declared tagged AF receiver and actual nontracial PF state; not the original graph Cstar inclusion or physical itinerary generator.','L has finite-dimensional kernel A3, not just nine central scalars; the joint positive-kappa kernel is its modular centralizer.','Hilbert-space heat trace differs from the normalized algebra trace or PF state.','No scalar-centralizer recovery theorem, H1 geometric map, cup adapter or original95 marking follows.'],
  inputs=[pin(R/'campaign-code/theory394/root/experiments/phase-gns-toeplitz-v2.json'),pin(R/'campaign-code/theory393/root/phase_prefix_inclusions_v1.py')])
 (D/'experiments').mkdir(exist_ok=True)
 (D/'experiments/af-martingale-modular-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print('A3 dimension',d0,'centralizer',z0,'coarse dimension growth36; checks',checks,flush=True)
if __name__=='__main__':main()
