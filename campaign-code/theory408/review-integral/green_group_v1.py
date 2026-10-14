from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent;old=json.load(open('campaign-code/theory407/integral-history/transfer-action-v1.json'));L=matrix(QQ,old['M972_finite_action']['actual_vertex_generator']);pts=[tuple(ZZ(i).digits(3,padto=4))for i in range(81)];assert all((L[i,j]!=0)==(sum(a!=b for a,b in zip(pts[i],pts[j]))==1)for i in range(81)for j in range(81)if i!=j);graph=Graph([list(range(81)),[(i,j)for i in range(81)for j in range(i+1,81)if L[i,j]!=0]],format='vertices_and_edges');order=graph.automorphism_group().order();assert order==31104 and order%5!=0
r=json.load(open('campaign-code/theory408/integral-history/green-separator-v1.json'));c=QQ(r['c']);G=c*(L+1).inverse();A=r['separator'];inv=G.matrix_from_rows_and_columns(A,A).inverse();assert inv==matrix(QQ,r['compressed_inverse']);left=vector(QQ,[G[0,a]for a in A]);targets=[y for y in range(1,81)if y not in A];assert all(left*inv*vector(QQ,[G[a,y]for a in A])==G[0,y]for y in targets);y=r['endpoints'][1];bad=[a for a in A if a!=r['removed_separator_vertex']];gap=G[0,y]-vector(QQ,[G[0,a]for a in bad])*G.matrix_from_rows_and_columns(bad,bad).inverse()*vector(QQ,[G[a,y]for a in bad]);assert gap==QQ(r['hostile_nonzero_residual'])!=0
p=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));M=p['quotient_multiplication'];e=next(i for i in range(120)if all(M[i][j]==j for j in range(120)));inverse={i:next(j for j in range(120)if M[i][j]==e)for i in range(120)}
def powr(a,n):
 b=e
 for _ in range(n):b=M[b][a]
 return b
a=next(i for i in range(120)if i!=e and powr(i,5)==e);gens={M[M[g][a]][inverse[g]]for g in range(120)};seen={e};todo=[e]
while todo:
 x=todo.pop()
 for g in gens:
  y=M[x][g]
  if y not in seen:seen.add(y);todo.append(y)
assert len(seen)==120
(D/'green-group-v1.json').write_text(json.dumps({'schema':'Theory408IndependentActualGreenAndGroup-v1','Hamming_all_pairs_verified':True,'graph_automorphism_order':int(order),'SL2F5_order5_normal_closure_size':len(seen),'separator_target_count':len(targets),'all_exact_factorizations_pass':True,'missing_neighbor_hostile_nonzero':True,'automatic_promotions':0},indent=2)+'\n');print('PASS actual Hamming graph group, full120 normal closure and72 Green targets')
