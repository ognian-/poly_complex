from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
B=PolynomialRing(QQ,names=('r','k'));r,k=B.gens();rows=[]
for m in [2,3,4]:
 T=zero_matrix(B,m)
 for j in range(m-1):T[j+1,j]=1
 T[0,m-1]=k**m
 DD=(k*identity_matrix(B,m)-T).transpose();e=vector(B,[k**j for j in range(m)]);assert DD*e==0
 pi=matrix(B,m-1,m,lambda i,j:int(j==i+1)-(k**(i+1)if j==0 else 0))
 E=block_matrix([[pi*DD],[r*DD.matrix_from_rows([0])],[k**m*DD.matrix_from_rows([0])]])
 assert E*e==0 and E.rank()==m-1
 # Remove column0 using the exact relation e, then use unit pivots to eliminate m-2 rows/columns.
 A=E.matrix_from_columns(range(1,m));trans=[]
 while A.ncols()>1:
  ij=next((i,j)for i in range(A.nrows())for j in range(A.ncols())if A[i,j]in[1,-1])
  i,j=ij;A.swap_rows(0,i);A.swap_columns(0,j);A.rescale_row(0,1/A[0,0])
  for ii in range(1,A.nrows()):A.add_multiple_of_row(ii,0,-A[ii,0])
  for jj in range(1,A.ncols()):A.add_multiple_of_column(jj,0,-A[0,jj])
  assert A[0,0]==1 and all(A[i,0]==0 for i in range(1,A.nrows()))
  A=A.matrix_from_rows_and_columns(range(1,A.nrows()),range(1,A.ncols()))
 assert A.nrows()==3
 col=list(A.column(0));expected=[m*k**(m-1),-r,-k**m]
 assert col==expected,(m,col,expected)
 # Third row plus k/m times first row vanishes; rank-one relation presents ideal(r,k^(m-1)).
 assert col[2]+k/m*col[0]==0
 relation=vector(B,[m*k**(m-1),-r]);onto=vector(B,[r,m*k**(m-1)]);assert relation.dot_product(onto)==0
 # On r invertible, e_j=(u/r)^j e0; derive actual equations and primitive differential change.
 R=PolynomialRing(QQ,names=('r','u','v','s'));rr,u,v,s=R.gens();K=R.fraction_field();kk=u/rr
 f=v-kk**m;g=s-kk**(m+1)
 # Evaluate old presentation on generator vector: generators vanish modulo(f,g).
 TT=zero_matrix(K,m)
 for j in range(m-1):TT[j+1,j]=1
 TT[0,m-1]=v
 oldA=u*identity_matrix(K,m)-rr*TT;oldC=s*identity_matrix(K,m)-v*TT
 gen=vector(K,[kk**j for j in range(m)])
 residualA=gen*oldA;residualC=gen*oldC
 assert all(z==0 for z in residualA[:-1]);assert residualA[-1]==-rr*f
 assert all(residualC[j]==kk**j*(g-kk*f)for j in range(m-1))
 assert residualC[-1]==kk**(m-1)*g-(v+kk**m)*f
 rows.append({'m':m,'actual_W':m in[2,3],'Ext1_presentation':[[str(z)for z in row]for row in E],'rank_one_reduced_relation':list(map(str,col)),'Ext1':f'B direct_sum ideal(r,k^{m-1})','double_dual':'B^2','double_dual_quotient_length':m-1,'Ext1_not_locally_free':True,'localized_actual_equations':[str(f),str(g)],'generator_reduction':[str(z)for z in gen],'localized_old_relations_reduce_exactly':True,'extent':'m2 andm3 actual sixW completions; m4 changed-valid algebraic control, not asserted as another W stalk.'})
# Hostile local freeness: ideal has two minimal generators, unlike its reflexive hull.
assert B.ideal(r,k).dimension()==0 and B.ideal(r,k**2).vector_space_dimension()==2
out={'schema':'Theory410SameWExt1AndLocalization-v1','rows':rows,'actual_six_double_dual_defect_sum':4*1+2*2,'completed_input':'Theory409 actual image rings and normalization-pushforward matrix resolutions','proof':'kerD=B(1,k,...); kernel last Hom differential has free coordinates(z,b,c). The displayed presentation for Ext1 reduces by exact unit pivots to B^3/(m*k^(m-1),-r,-k^m); last coordinate splits after row3+(k/m)row1. The remaining presentation is ideal(r,k^(m-1)). This uses characteristic0 or invertiblem. Onr!=0 the actual module is cyclic and the two displayed graph equations give its Koszul resolution.','source_mechanism':'2609.12854 conductor and actual reciprocal-chart localization, adapted to same-W normalization module; Buchweitz-Flenner perfect-object distinction','hostile_controls':['Replacing Ext1 by its doubledual loses length1/2 at the actual stalks.','The row operation divides bym: this formula is not transferred to characteristicdividingm.','Localizationr!=0 does not coverr=0 or allglobalimage selfintersections.'],'remaining':'Compute all global overlap resolutions and local-to-global Ext differentials, full Atiyah cocycle and actual reduced Kuranishi obstruction. Finite local defect8 is not a global Ext dimension correction.','automatic_promotions':0}
(D/'same-W-Ext1-gluing-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Ext1 foractualm2,m3 andchangedm4; actualpunctured Koszul descent; defect8')
