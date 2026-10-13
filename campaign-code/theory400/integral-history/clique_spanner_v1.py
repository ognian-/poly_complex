from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations
import json,gzip
D=Path(__file__).parent
V=list(range(6));E={tuple(sorted((i,(i+1)%5)))for i in range(5)}|{(i,5)for i in range(5)};T={(i,5)for i in range(5)};paths=[]
for i,j in sorted(E):
 p=[i,j]if 5 in[i,j]else[i,5,j];assert all(tuple(sorted(q))in E for q in combinations(p,2));paths.append({'edge':[i,j],'tree_path':p,'containing_clique':p})
dual=[list(q)for q in combinations(range(5),2)if tuple(sorted(q))in E];assert len(dual)==5
G=[tuple(map(Q,a))for a in json.load(gzip.open(D/'outer-fox-and-relation-disks-v1.json.gz','rt'))['actual_original_generators']];I=(1,0,0,1)
def mul(a,b):return(a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
def inv(a):return(a[3],-a[1],-a[2],a[0])
def comm(a,b):return mul(mul(mul(a,b),inv(a)),inv(b))
x=G[0];y=next(g for g in G if comm(x,g)!=I);assign=[x,I,y,I,I]
assert all(comm(assign[i],assign[j])==I for i,j in dual)and comm(assign[0],assign[2])!=I
out={'schema':'Theory400ActualCliqueSpannerArithmeticMap-v1','Gamma_vertices':V,'Gamma_edges':[list(a)for a in sorted(E)],'spanning_tree':[list(a)for a in sorted(T)],'all_tree_path_clique_checks':paths,'dual_graph':dual,'actual_Bestvina_Brady_group':'Gamma is cone over C5. A_Gamma=A_C5 times Z(c). Kernel of total height is isomorphic to A_C5 by b_i=a_i*c^-1; inverse sends (g,c^(-height(g))) to g. Thus BB_Gamma is the genuine 5-generator 5-commutator RAAG of C5.','actual_Kpi1':'Salvetti has1 vertex,5 edges,5 commutator2tori and no higher cubes because C5 has no triangles. Its universal cover is CAT0 cubical and contractible. Integral augmented boundary is zero; homology ranks [1,5,5].','C5_action_and_augmentation':'Rotate5 peripheral generators and commutator faces, fix Salvetti vertex. Invariant augmentation image is Z, not the5Z of the old no-fixed-vertex simplex.','arithmetic_map_generators':[list(map(str,g))for g in assign],'arithmetic_all5relations':True,'nonadjacent_commutator':list(map(str,comm(assign[0],assign[2]))),'guards':['Changed source-eligible clique-spanner group with an actual word map into N; no identification with historical recorder group.','Every arithmetic image face has an identity edge, and the2dimensional Salvetti has noH3. It cannot carry original84degree3marks without higher receiver data.','Chosen arithmetic map does not intertwine C5 rotation with a declared N action.'],'automatic_promotions':0}
(D/'clique-spanner-arithmetic-map-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('genuine BB coneC5 RAAGC5;5relations to N;nonadjacent noncommutator')
