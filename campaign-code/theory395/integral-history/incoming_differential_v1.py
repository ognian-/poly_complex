from pathlib import Path
from itertools import product
from sage.all import matrix,ZZ
import json
D=Path(__file__).parent
s=Path('campaign-code/theory394/integral-history/sl2_actual_module_v1.py').read_text();ns={};exec(s[s.index('G=['):s.index('K=d.right_kernel_matrix()')],dict(ns)) if False else None
ns={'product':product,'matrix':matrix,'ZZ':ZZ};exec(s[s.index('G=['):s.index('K=d.right_kernel_matrix()')],ns)
G,I,S,T,A,mul,inv,cyclic,cosets,E,V4,V6=[ns[k]for k in ['G','I','S','T','A','mul','inv','cyclic','cosets','E','V4','V6']];B=[g for g in G if g[2]==0]
def action(g,c):return tuple(sorted(mul(g,x)for x in c))
def orbits(cs):
 todo=set(cs);out=[]
 while todo:
  c=min(todo);o={action(g,c)for g in B};todo-=o;out.append(dict(representative=c,orbit=sorted(o),stabilizer=[g for g in B if action(g,c)==c]))
 return out
e=orbits(E);v4=orbits(V4);v6=orbits(V6);vs=v4+v6
look4={g:i for i,o in enumerate(v4)for c in o['orbit']for g in c};look6={g:i+len(v4)for i,o in enumerate(v6)for c in o['orbit']for g in c}
orders=[len(o['stabilizer'])for o in vs];ends=[(look4[o['representative'][0]],look6[o['representative'][0]])for o in e]
assert all(len(o['stabilizer'])==2 for o in e)
# H2 of the virtually free extension is kernel of H1(edge C2)->sum H1(vertex cyclic).
kernel=[]
for bits in product(range(2),repeat=len(e)):
 vals=[0]*len(vs)
 for b,(u,v) in zip(bits,ends):vals[u]-=b*orders[u]//2;vals[v]+=b*orders[v]//2
 if all(x%n==0 for x,n in zip(vals,orders)):kernel.append(bits)
assert len(kernel)==2
# Ordinary quotient graph is connected, Betti1 one.
adj={i:set()for i in range(len(vs))}
for u,v in ends:adj[u].add(v);adj[v].add(u)
seen={0};todo=[0]
while todo:
 for v in adj[todo.pop()]-seen:seen.add(v);todo.append(v)
assert len(seen)==len(vs)and len(e)-len(vs)+1==1
# Integral finite presentations of edge-to-vertex maps in odd degree; C2->C4/C2 is multiplication index, degree 1 or 3.
M=matrix.zero(ZZ,len(vs),len(e)+len(vs))
for j,(u,v)in enumerate(ends):M[u,j]=-orders[u]//2;M[v,j]=orders[v]//2
for i,n in enumerate(orders):M[i,len(e)+i]=n
sm=M.smith_form()[0];h3=[abs(int(x))for x in sm.diagonal()if abs(x)>1]
assert h3==[2,4]
out=dict(schema='Theory395IntegralIncomingDifferential-v1',test=4,base='Actual Gamma(5) extensions over B(F5) and SL2(F5)',quotient_graph={'vertex_stabilizer_orders':orders,'edges':ends,'edge_stabilizer_orders':[2]*len(e),'H2_kernel_mod2':kernel,'H2_Gamma0_5':'Z/2','H3_Gamma0_5':h3},finite_group_homology={'B_H2':0,'B_H3':'Z/20','SL2F5_H2':0,'SL2F5_H3':'Z/120'},incoming_images={'B_in_Z10':[0,2,4,6,8],'SL2F5_in_Z10':list(range(10))},E_infinity_11={'B':'Z/2','SL2F5':'0','induced_map':'Z/2 -> 0'},endpoint_E2_map='9 mod10, frozen corrected saturated integral Fox coordinates',proof='Gamma(5) is free, so the homology LHS has only q=0,1. In total degree2, H2(Q,Z)=0 implies H2(E,Z)=coker(d2:H3(Q,Z)->H1(Q,Nab)). Actual graph of finite cyclic groups gives H2Gamma0=Z2 and H2SL2Z=0. Therefore incoming image is unique index2 subgroup of Z10 for B and all Z10 for G. Finite B=C5 semidirect C4 with inversion: coprime LHS gives H2=0,H3=Z5+Z4. SL2F5 is binaryicosahedral, free orientation-preserving S3 action supplies H3=Z120 and perfectness/H2=0 follows its balanced presentation universal central extension. Full coordinate generator for H3 is not produced.',guard='Image subgroups and cokernels are determined exactly. No explicit normalized bar3 cycle or a chosen H3-generator-to-Fox-coordinate matrix is claimed. A=Z has finite units and fails source infinite-unit hypotheses; this is a local stress test of the LHS mechanism, not source theorem specialization.',hostile='Incorrectly equating E2 endpoint isomorphism with E-infinity would predict equal cokernels and contradict actual Z2 vs0. Rationalizing first erases precisely this difference.',next='Construct explicit normalized integral 3cycles and evaluate transgression at chain level; compare source-eligible Z[1/S] with infinite units.',automatic_promotions=0)
(D/'incoming-differential-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(out['quotient_graph'],out['incoming_images'])
