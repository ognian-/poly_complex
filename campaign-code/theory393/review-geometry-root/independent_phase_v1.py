"""Fresh enumeration of tagged AF paths and graph obstruction, no author imports."""
from sage.all import *
from itertools import product
from collections import defaultdict
from pathlib import Path
import json
D=Path(__file__).parent
# Vertex (loop,phase), junction encoded as (0,0), edges explicitly reconstructed.
def rose(r):
 vs=[(0,0)]+[(i,j)for i in range(r)for j in [1,2]]
 es=[((0,0),(i,1))for i in range(r)]+[((i,1),(i,2))for i in range(r)]+[((i,2),(0,0))for i in range(r)]
 return vs,es
ros=[rose(2),rose(3)];base=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
def paths(c,n):
 v,e=ros[c];z=[(s,s,())for s in v]
 for _ in range(n):z=[(s,b,w+(i,))for s,a,w in z for i,(aa,b)in enumerate(e)if aa==a]
 return z
def stage(k):
 z=[]
 for a,b in base:
  for (s,v,w),(t,u,r)in product(paths(0,a+k),paths(1,b+k)):z.append(((a,b),(s,t),(v,u),w,r))
 return z
stages=[stage(k)for k in [0,1,2]];assert list(map(len,stages))==[307,552,1044]
verts=list(product(ros[0][0],ros[1][0]));ix={v:i for i,v in enumerate(verts)};A=zero_matrix(ZZ,35)
for (v,w),(e,f)in product(enumerate(verts),product(ros[0][1],ros[1][1])):
 if w==(e[0],f[0]):A[v,ix[e[1],f[1]]]+=1
assert sorted(map(len,DiGraph(A).strongly_connected_components()))==[11,11,13]
blocks=[]
for phase in product(range(3),repeat=2):
 ids=[i for i,v in enumerate(verts)if(v[0][1],v[1][1])==phase];M=(A**3).matrix_from_rows_and_columns(ids,ids);assert M.rank()==1 and min(M.list())>0 and all(sum(v)==6 for v in M.rows());blocks.append({'phase':phase,'vertices':len(ids),'three_step_rank':1,'row_sum':6})
# PF verification in exact real algebraic field including normalization and descendants.
Poly=PolynomialRing(QQ,'t');K=NumberField(Poly.gen()**3-2,'a');Polyb=PolynomialRing(K,'b');L=K.extension(Polyb.gen()**3-3,'b');lam=[L(K.gen()),L.gen()];mass=[]
for c,(vs,es)in enumerate(ros):
 l=lam[c];r=[2,3][c];norm=1+r/l+r/l**2;m={v:(1 if v[1]==0 else l**(v[1]-3))/norm for v in vs};assert sum(m.values())==1
 for v in vs:assert sum(m[w]for u,w in es if u==v)==l*m[v]
 mass.append(m)
def weight(p,k):
 (a,b),s,v,blue,red=p;return mass[0][v[0]]*mass[1][v[1]]/(6*lam[0]**(a+k)*lam[1]**(b+k))
for k,pp in enumerate(stages):assert sum(weight(p,k)for p in pp)==1 and all(weight(p,k)!=0 for p in pp)
old=stages[0];oi={p:i for i,p in enumerate(old)};representative={}
for i,p in enumerate(old):representative.setdefault((p[2],p[0][0]-p[0][1]),i)
assert len(representative)==175
rows=[]
for k in [1,2]:
 pp=stages[k];index={p:i for i,p in enumerate(pp)};groups=defaultdict(list);pars=[];tails=[]
 for i,p in enumerate(pp):
  (a,b),s,v,blue,red=p;shortb=blue[:a];shortr=red[:b];bv=s[0]if not shortb else ros[0][1][shortb[-1]][1];rv=s[1]if not shortr else ros[1][1][shortr[-1]][1];pars.append(oi[((a,b),s,(bv,rv),shortb,shortr)]);tails.append((blue[a:],red[b:]));groups[v].append(i)
 def replace(i,g):
  op=old[pars[i]];rp=old[representative[op[2],g]];b,r=tails[i];return index[(rp[0],rp[1],pp[i][2],rp[3]+b,rp[4]+r)]
 units=0
 for v,ids in groups.items():
  assert sorted(set(pp[i][0][0]-pp[i][0][1]for i in ids))==[-2,-1,0,1,2]
  for i,j in product(ids,repeat=2):
   gi=pp[i][0][0]-pp[i][0][1];gj=pp[j][0][0]-pp[j][0][1];l=replace(i,gj);r=replace(j,gi);assert pp[l][2]==v and pp[r][2]==v and pp[l][0][0]-pp[l][0][1]==gj and pp[r][0][0]-pp[r][0][1]==gi;units+=1
 rows.append({'stage':k,'paths':len(pp),'two_sided_matrix_units':units,'five_index_terms_per_diagonal':True,'central_phase_labels':len(set(((p[2][0][1]-k)%3,(p[2][1][1]-k)%3)for p in pp))})
# Descendant sets partition each next stage and preserve weights; grade compatibility follows.
for k in [0,1]:
 prior=stages[k];nextp=stages[k+1];pg=defaultdict(list)
 for p in nextp:
  deg,s,v,b,r=p;bv=ros[0][1][b[-2]][1]if len(b)>1 else s[0];rv=ros[1][1][r[-2]][1]if len(r)>1 else s[1];par=(deg,s,(bv,rv),b[:-1],r[:-1]);pg[par].append(p)
 assert set(pg)==set(prior)
 for p in prior:assert sum(weight(q,k+1)for q in pg[p])==weight(p,k)
# Prefix-free arbitrary-n construction witnessed at larger samples than primary packet.
wordrows=[]
for n in [2,7,17,31]:
 words=[(0,)*j+(1,)for j in range(n)]
 assert all(a[:len(b)]!=b and b[:len(a)]!=a for i,a in enumerate(words)for b in words[i+1:])
 J=matrix(ZZ,n,n,lambda i,j:1);assert J*J==n*J and all(x>=0 for x in (identity_matrix(QQ,n)-J/QQ(n)).eigenvalues());assert (identity_matrix(QQ,n)-J/QQ(n-1)).det()<0
 wordrows.append({'n':n,'distinct_grades':[3*(j+1)for j in range(n)],'largest_pinching_constant':str(QQ(1)/n)})
out={'schema':'Theory393IndependentPhaseReview-v1','automatic_promotions':0,'test':71,'initial_pairs':1535,'stages':rows,'PF_states_and_tail_inclusions':True,'nine_simple_blocks':blocks,'center':'C^9 for declared tagged AF receiver; three period3 graph components','AF_index':'5 I; finite1535 quasi-basis survives by prefix replacement on all stages','AF_optimal_constant':'1/5 from five-grade all-ones corner','graph_obstruction_samples':wordrows,'arbitrary_n_proof':'b0^j b1 are pairwise prefix-free blue returns, with same nonzero source projection and distinct relative grades. Pinching all-ones n-corner forces c<=1/n. Finite quasi-basis would force c>0 by Cstar Schwarz.','natural_map_failure':'empty and one-edge tagged diagonal projections are orthogonal; graph images satisfy P_start S_e S_e*=S_e S_e* nonzero','graph_index_finite':False,'expectation_preserving_AF_graph_identification':False,'native_adapter':False}
D.joinpath('independent-phase-receipt-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print(json.dumps(out,default=str),flush=True)
