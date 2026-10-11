"""Actual zero-period coboundary perturbations with retained exact stabilizers."""
from pathlib import Path
from itertools import product,combinations
import json,gzip,hashlib
R=Path(__file__).resolve().parents[3];P=R/'campaign-code/theory377/root'
PAIRS=list(combinations(range(4),2));TRIPLES=list(combinations(range(4),3))
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def add(x,y,n):return tuple((a+b)%n for a,b in zip(x,y))
def group(n,gens):
 h={(0,0,0,0)}
 for g in gens:h={add(a,tuple(j*x for x in g),n) for a in h for j in range(n)}
 return h

def construct(n,h,nonzero_profile=False):
 V=list(product(range(n),repeat=4));rep={}
 for v in V:
  if v not in rep:
   orb={add(v,g,n) for g in h};r=min(orb)
   for w in orb:rep[w]=r
 W=sorted(set(rep.values()));m=4*len(W);ci={(i,r):j+1 for j,(i,r) in enumerate((i,r) for i in range(4) for r in W)}
 shifts=[tuple(int(k==i) for k in range(4)) for i in range(4)]
 a0={(I,v):int(nonzero_profile and ((I==(0,1) and v[1]==0) or I==(2,3))) for I in PAIRS for v in V}
 assert all(a0[I,add(v,g,n)]==a for (I,v),a in a0.items() for g in h)
 tested=[]
 for t in range(m*(len(W)-1)+1):
  c={(i,v):t**ci[i,rep[v]] for i in range(4) for v in V}
  atom={(I,v):a0[I,v]+c[I[1],add(v,shifts[I[0]],n)]-c[I[1],v]-c[I[0],add(v,shifts[I[1]],n)]+c[I[0],v] for I in PAIRS for v in V}
  stab={g for g in V if all(atom[I,add(v,g,n)]==a for (I,v),a in atom.items())}
  tested.append(dict(t=t,stabilizer_order=len(stab)))
  if stab==h:break
 else:raise AssertionError('Finite realization bound failed')
 for J in TRIPLES:
  for v in V:
   assert sum((-1)**j*(atom[tuple(k for k in J if k!=i),add(v,shifts[i],n)]-atom[tuple(k for k in J if k!=i),v]) for j,i in enumerate(J))==0
 periods=[sum(atom[I,v] for v in V if all(v[k]==0 for k in range(4) if k not in I)) for I in PAIRS]
 assert periods==([3,0,0,0,0,9] if nonzero_profile else [0]*6)
 return dict(N=n,subgroup=[list(x) for x in sorted(h)],periods=periods,exact_stabilizer_order=len(h),orbit_size=n**4//len(h),selected_t=t,bounded_t_max=m*(len(W)-1),tests=tested,maximum_coefficient_bits=max(abs(x).bit_length() for x in atom.values()),all_native_cells_checked=6*n**4,all_three_cell_coboundaries_checked=4*n**4,nonzero_cells=[dict(pair=list(I),vertex=list(v),value=a) for (I,v),a in atom.items() if a])
# These controls change the representative while keeping literal periods fixed.
specs=[(2,[],False),(2,[(1,1,0,0)],False),(2,[(1,0,1,0),(0,1,0,1)],False),(3,[],False),(3,[(1,0,0,0)],False),(3,[(1,0,0,0),(0,0,1,0)],True),(3,[(1,0,0,0),(0,0,1,0),(0,0,0,1)],True)]
rows=[construct(n,group(n,gs),flag) for n,gs,flag in specs]
result=dict(schema='Theory377ExactStabilizerActualControls-v1',status='PASS',proof=pin('campaign-code/theory377/root/exact-stabilizer-realization-proof-v1.md'),code=pin(str(Path(__file__).relative_to(R))),cases=rows,automatic_promotions=0,formal_proof=False)
b=(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n').encode();(P/'exact-stabilizer-controls-v1.json.gz').open('xb').write(gzip.compress(b,mtime=0))
print(json.dumps([dict(N=r['N'],periods=r['periods'],stabilizer=r['exact_stabilizer_order'],orbit=r['orbit_size'],t=r['selected_t'],coefficient_bits=r['maximum_coefficient_bits']) for r in rows]))
