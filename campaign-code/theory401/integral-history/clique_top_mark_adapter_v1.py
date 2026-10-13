from sage.all import *
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent
# Lambda is a disjoint C5 and84 disjoint K3's. Gamma=cone(Lambda) is a genuine clique-spanner graph.
E={tuple(sorted((i,(i+1)%5)))for i in range(5)};triples=[]
for k in range(84):
 t=tuple(range(5+3*k,8+3*k));triples.append(t);E.update(combinations(t,2))
E=sorted(E);n=257;assert len(E)==257
C1=matrix.zero(ZZ,4,n);C2=matrix.zero(ZZ,6,len(E));pairs=list(combinations(range(4),2));axes=list(combinations(range(4),3))
for k,t in enumerate(triples[80:]):
 for v,a in zip(t,axes[k]):C1[a,v]=1
 for u,v in combinations(t,2):C2[pairs.index((axes[k][t.index(u)],axes[k][t.index(v)])),E.index((u,v))]=1
C3=identity_matrix(ZZ,84);assert C1.rank()==4 and C2.rank()==6 and C3.rank()==84
# Pullback of each of the6 coordinate cups is the literal source RAAG cup matrix.
for k,(a,b)in enumerate(pairs):
 for j,(u,v)in enumerate(E):assert C2[k,j]==C1[a,u]*C1[b,v]-C1[a,v]*C1[b,u]
# Triple cups account for precisely the last4 top marks; first80 pullbacks are nondecomposable degree3 classes.
for k,abc in enumerate(axes):
 for j,t in enumerate(triples):assert C1.matrix_from_rows_and_columns(abc,t).det()==int(j==80+k)
# Adding all four coordinate triangle cliques on the same4 vertices forces a4clique by flagness.
shared_edges=set(e for t in axes for e in combinations(t,2));assert len(shared_edges)==6
out={'schema':'Theory401GenuineCliqueSpannerAll84TopMarks-v1','source_graph':'Gamma=cone(Lambda), Lambda=C5 disjoint union84K3. The cone-star spanning tree gives clique-contained paths for every edge.','actual_group':'BB_Gamma=A_Lambda=A_C5 * (free_product_{84} Z^3). The actual Salvetti Kpi1 is the wedge of C5Salvetti and84T3, of dimension3.','Salvetti_cell_counts':[1,257,257,84],'target':'Declared Y=(wedge80 S3) wedge (T4)^(3), wedged with the original arithmetic presentation K(N,1). This changed topological target is not identified with the original completed receiver solely from its cellular SDR.','continuous_map':'On80 T3 factors collapse the2skeleton to S3, degree+1. On the last4 T3 factors use the four coordinate inclusions into(T4)^(3). On C5Salvetti use the predecessor actual arithmetic word map (two nonadjacent noncommuting N generators, other images identity).','H1_matrix':[[int(v)for v in r]for r in C1.rows()],'H2_matrix':[[int(v)for v in r]for r in C2.rows()],'H3_matrix':[[int(v)for v in r]for r in C3.rows()],'ordered_cup_checks':{'all6pairs_over257source_faces':True,'all4triples_over84source_topcells':True,'target_coordinate_ranks':[4,6,4],'all84_top_mark_map_rank':84},'new_flag_completion_obstruction':'If the four coordinate triples are merged into the same four source vertices in a flag RAAG receiver, all six edges force a4clique and hence aT4. A map T4 -> (T4)^(3) inducing an invertible H1 map is impossible: its four pulled-back degree1 classes have nonzero determinant cup in H4(T4), whereas their target4cup is zero. Separate triples avoid this obstruction and retain the duplicated axes.','guards':['Actual changed source-eligible BB group and an actual continuous map to the declared wedge target; arithmetic cup and all original state/core maps are not identified.','The84 top classes are genuine H3(Salvetti), not the homology of the contractible cone flag complex.','Cellular SDR comparison to the completed original receiver remains a chain-level operand; a topological/singular comparison is still required to compose this continuous map into it.','The arithmetic C5 component retains its actual original word-map guard and does not supply all integral H2(N) or coefficient-one Q8transgression.'],'automatic_promotions':0}
(D/'clique-all84-topmarks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('DONE sourceSalvetti1/257/257/84; exactcup and all84marks',flush=True)
