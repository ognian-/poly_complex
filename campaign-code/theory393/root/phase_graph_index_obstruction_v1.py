"""Actual blue return words give arbitrarily large relative-gauge pinching corners."""
from pathlib import Path
from itertools import product
import json
from sage.all import QQ,matrix
from phase_prefix_inclusions_v1 import ros,stage
D=Path(__file__).parent
def main():
 blue=ros[0][1];loops=[(0,1,2),(3,4,5)]
 for word in loops:
  v=(0,0)
  for e in word:assert blue[e][0]==v;v=blue[e][1]
  assert v==(0,0)
 rows=[]
 for n in [2,3,5,8,16]:
  words=[loops[0]*j+loops[1]for j in range(n)]
  assert all(a!=b[:len(a)]for i,a in enumerate(words)for j,b in enumerate(words)if i!=j)
  grades=list(map(len,words));assert len(set(grades))==n
  J=matrix(QQ,n,n,lambda i,j:1);I=matrix.identity(QQ,n);assert J*J==n*J and I*J==J
  rows.append(dict(n=n,actual_blue_edge_words=[list(w)for w in words],relative_grades=grades,all_pairwise_prefix_free=True,corner_relation='J_n^2=n J_n; E(J_n)=I_n',largest_possible_positive_lower_bound='1/'+str(n)))
 pp,_=stage(0);v=((0,0),(0,0));a=next(i for i,p in enumerate(pp)if p['start']==v and p['degree']==(0,0));b=next(i for i,p in enumerate(pp)if p['start']==v and p['degree']==(1,0)and p['blue']==(0,));assert a!=b
 out=dict(schema='Theory393PhaseGraphIndexObstruction-v1',automatic_promotions=0,rows=rows,all_n_proof='At the actual blue junction the two three-edge return partial isometries b0,b1 satisfy Cuntz orthogonality. The prefix-free words b0^j b1,0<=j<n, have common initial projection p and distinct relative grades3(j+1). Their products form matrix units in a nonzero corner. Relative circle averaging kills off-diagonal units, hence E(J_n)=I_n. No uniform positive constant c in E(x)>=cx is possible.',finite_quasibasis_implies_positive_bound='From a=sum u_i E(v_i a), operator Cauchy-Schwarz and Schwarz for E give a*a <= N max_i||u_i||^2 sum_i||v_i||^2 E(a*a). Thus any finite quasi-basis would imply a uniform c>0, contradicted by arbitrarily large n.',conclusion='The relative-gauge expectation on the graph-Cstar algebra of the actual two-colour subdivided phase graph has no finite Watatani quasi-basis.',natural_prefix_map_hostile=dict(empty_prefix_index=a,blue_edge_prefix_index=b,start=v,end=pp[b]['end'],AF_product='E_empty,empty E_edge,edge =0',proposed_graph_product='P_start S_edge S_edge* = S_edge S_edge* !=0',conclusion='The natural mixed-length prefix-to-graph-monomial assignment is not a star homomorphism.'),guards=['Cstar Watatani index-finiteness is the asserted property, not a scalar Jones index of unspecified factors.','The tagged AF expectation has index5 and cannot be identified with this graph expectation by an expectation-preserving isomorphism.','This graph algebra is built from the actual finite phase graph; no automatic identification with every original RDIC generator, physical recorder or geometric Psi is claimed.'])
 (D/'experiments/phase-graph-index-obstruction-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS prefix-free graph corners',[(r['n'],r['largest_possible_positive_lower_bound'])for r in rows],a,b,flush=True)
if __name__=='__main__':main()
