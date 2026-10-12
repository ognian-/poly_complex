"""Actual PF path inclusions: naive corners versus retained-tag AF stages."""
from pathlib import Path
from itertools import product
from collections import defaultdict,Counter
import json,hashlib
from sage.all import QQ,PolynomialRing,NumberField,matrix
D=Path(__file__).parent;ROOT=D.parents[2]
ns={};src=(ROOT/'campaign-code/theory392/integral-history/phase_prefix_gauge_v1.py').read_text();exec(src[:src.index('paths=[]')].replace('D=Path(__file__).parent','D=Path(".")'),ns)
ros,lam,mass=ns['ros'],ns['lam'],ns['mass'];L=ns['L'];base=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
def paths(n,m):
 out=[]
 for start in product(ros[0][0],ros[1][0]):
  choices=[]
  for c,l in enumerate([n,m]):
   cur=[(start[c],())]
   for _ in range(l):cur=[(e[1],p+(i,))for v,p in cur for i,e in enumerate(ros[c][1])if e[0]==v]
   choices.append(cur)
  for (v,p),(w,q)in product(*choices):out.append((start,(v,w),p,q))
 return out
def stage(k,triangle=False):
 degs=[(a,b)for a in range(k+1)for b in range(k+1-a)]if triangle else[(a+k,b+k)for a,b in base]
 pp=[dict(start=s,end=v,blue=p,red=q,degree=(a,b),grade=a-b,weight=mass[0][v[0]]*mass[1][v[1]]/(len(degs)*lam[0]**a*lam[1]**b))for a,b in degs for s,v,p,q in paths(a,b)]
 assert sum(p['weight']for p in pp)==1
 groups=defaultdict(list)
 for i,p in enumerate(pp):groups[p['end']].append(i)
 return pp,groups
def main():
 verts=list(product(ros[0][0],ros[1][0]));vi={v:i for i,v in enumerate(verts)};adj=matrix(QQ,35)
 tails={v:[(i,j,(e[1],f[1]))for i,e in enumerate(ros[0][1])for j,f in enumerate(ros[1][1])if e[0]==v[0]and f[0]==v[1]]for v in verts}
 for v,ts in tails.items():
  for i,j,w in ts:adj[vi[v],vi[w]]+=1
 assert all(sum(mass[0][w[0]]*mass[1][w[1]]for i,j,w in ts)==lam[0]*lam[1]*mass[0][v[0]]*mass[1][v[1]]for v,ts in tails.items())
 from sage.all import DiGraph
 comps=DiGraph(adj).strongly_connected_components();components=sorted(map(len,comps));assert components==[11,11,13]
 assert all(adj[i,j]==0 for c in comps for i in c for j in range(35)if j not in c)
 stages=[stage(k)for k in range(3)];rows=[]
 for k in range(2):
  pp,groups=stages[k];qq,h=stages[k+1];index={(p['degree'],p['start'],p['blue'],p['red']):i for i,p in enumerate(qq)};images=[];checks=0
  for p in pp:
   ids=[index[((p['degree'][0]+1,p['degree'][1]+1),p['start'],p['blue']+(i,),p['red']+(j,))]for i,j,w in tails[p['end']]]
   assert sum(qq[i]['weight']for i in ids)==p['weight'];assert all(qq[i]['grade']==p['grade']for i in ids);images.append(ids)
  allids=[i for row in images for i in row];assert sorted(allids)==list(range(len(qq)))
  for v,ids in groups.items():
   for a,b in product(ids,repeat=2):
    assert len(images[a])==len(images[b]) and all(qq[i]['end']==qq[j]['end']for i,j in zip(images[a],images[b]));checks+=1
  grades={v:sorted(set(pp[i]['grade']for i in ids))for v,ids in groups.items()};assert all(gs==[-2,-1,0,1,2]for gs in grades.values())
  rows.append(dict(stage=k,prefix_count=len(pp),next_prefix_count=len(qq),matrixunit_checks=checks,unital_injective_star_homomorphism=True,PF_state_preserving=True,relative_gauge_expectations_intertwine=True,central_finite_index='5 I',endpoint_sizes=[len(groups[v])for v in verts],next_endpoint_sizes=[len(h[v])for v in verts],prefix_image_indices=images))
 p2,g2=stage(2,True);p3,g3=stage(3,True);bad=[dict(endpoint=v,old=len(g2[v]),new=len(g3[v]))for v in verts if len(g3[v])%len(g2[v])]
 assert bad
 out=dict(schema='Theory393PhasePrefixInclusions-v1',automatic_promotions=0,base_multidegrees=base,balanced_tail_adjacency=[[int(x)for x in r]for r in adj.rows()],phase_component_sizes=components,rows=rows,naive_triangular_corner=dict(old=len(p2),new=len(p3),nonunital=True,endpoint_preserving_unital_embedding_divisibility_failures=bad,state_normalizations=[6,10]),formula='E_mu,nu maps to sum over one-blue/one-red tails e at the common endpoint of E_(mu e),(nu e). Tags retain the six base degrees. Unique factorization verifies both multiplication and the partition of the identity; PF adjacency verifies the state.',guard='A proved inductive system of declared endpoint matrix algebras with retained base-degree tags. These are not asserted to embed as the mixed-length monomials of the original graph Cstar algebra; prefix-overlap/Cuntz relations and original recorder cup realization are separate.',new_source_test='2610.01460 AF construction requires an actual free H-minimal Cantor action and F2-amenability. The balanced actual path AF system has three nonzero central phase projections, hence is not simple. No such group action or amenability follows from this finite AF construction.',next_probe='Compute the GNS limit inclusion and quasi-basis compatibility retaining the three central phase summands; construct or obstruct a prefix-safe graph/recorder realization and its cup/metric transport before an infinite index claim.')
 (D/'experiments/phase-prefix-inclusions-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print([(r['prefix_count'],r['next_prefix_count'],r['matrixunit_checks'])for r in rows],components,len(bad),flush=True)
if __name__=='__main__':main()
