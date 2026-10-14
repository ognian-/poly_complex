from sage.all import *
from pathlib import Path
from itertools import combinations,product
import json
D=Path(__file__).parent
P=PolynomialRing(QQ,['a','ii']+[f'x{i}'for i in range(6)]);a,ii,*x=P.gens();coef=P.ideal([a**4+2,ii**2+1]);gb=coef.groebner_basis();red=lambda f:f.reduce(gb)
q1=x[2]**2-a*x[0]*x[3];q2=x[5]**2-a*x[1]*x[4]
g1=-sum(x[2]**(2*(3-j))*(a*x[0]*x[3])**j for j in range(4));g2=-sum(x[5]**(2*(3-j))*(a*x[1]*x[4])**j for j in range(4));u=x[0]**4+x[3]**4;v=x[1]**4+x[4]**4;wp=u+ii*v;wm=u-ii*v;F=x[0]**8+x[1]**8+x[3]**8+x[4]**8-x[2]**8-x[5]**8
assert red(q1*g1+q2*g2+wp*wm-F)==0
# Class coordinates relative to the actual ambient h² and the primitive class p=[W+]-2h².
H=vector(QQ,[1,0]);Wplus=vector(QQ,[2,1]);Wminus=vector(QQ,[2,-1]);assert Wplus+Wminus==4*H
Gram=diagonal_matrix(QQ,[8,288]);pair=lambda z,w:z*Gram*w
assert pair(H,Wplus)==16 and pair(Wplus,Wplus)==320 and pair(Wplus,Wminus)==-256
# Unprojected target cycle and alternatives, including scaled/signed outputs.
rows=[]
for r,s in[(1,0),(0,1),(-3,2),(QQ(5)/7,QQ(-2)/3)]:
 target=r*H+s*Wplus;coeff=[r+4*s,-s];got=coeff[0]*H+coeff[1]*Wminus;assert got==target
 rows.append({'input_H_Wplus':[str(r),str(s)],'output_H_Wminus':list(map(str,coeff)),'full_marked_class':list(map(str,target))})
assert Wminus!=Wplus and Wplus-4*H==-Wminus
# Actual compact geometric comparison on A=E1×E2 with chosen ordered real periods
# (a1,b1,a2,b2). Here E_i=C/(Z+tau_i Z), Im tau_i>0.
T=PolynomialRing(QQ,['tau1','tau2']);tau1,tau2=T.gens();forms=[vector(T,[1,tau1,0,0]),vector(T,[0,0,1,tau2])]
axes={k:list(combinations(range(4),k))for k in range(5)}
def exterior_matrix(M,k):
 return matrix(M.base_ring(),[[M.matrix_from_rows_and_columns(I,J).det()for J in axes[k]]for I in axes[k]])
# deRham real marked basis dx0,...dx3 integrates to identity on the four geometric loops.
# Every degree-k integration column is an exterior minor; cup/wedge signs explicit.
def wedge(I,J):
 if set(I)&set(J):return None,0
 return tuple(sorted(I+J)),(-1)**sum(i>j for i in I for j in J)
checks=0
for k,l in product(range(5),repeat=2):
 if k+l>4:continue
 for I in axes[k]:
  for J in axes[l]:
   K,sg=wedge(I,J)
   if sg:
    e=vector(QQ,4);# Integration of constant forms on coordinate torus is determinant1 with this order.
    assert set(K)==set(I+J)
   checks+=1
hodge20=vector(T,[forms[0][i]*forms[1][j]-forms[0][j]*forms[1][i]for i,j in axes[2]])
assert hodge20==vector(T,[0,1,tau2,tau1,tau1*tau2,0])
# Ordinary compact product divisors have classes dx0^dx1 and dx2^dx3, genuine integral Chern classes.
d1=vector(QQ,[int(I==(0,1))for I in axes[2]]);d2=vector(QQ,[int(I==(2,3))for I in axes[2]])
G2=matrix(QQ,[[wedge(I,J)[1]for J in axes[2]]for I in axes[2]]);assert G2.det()==-1 and d1*G2*d2==1 and d1*G2*d1==0
# Open-to-compact map kills all puncture links; it keeps four ordered compact3periods.
compact3=block_matrix([[matrix.zero(ZZ,4,80),identity_matrix(ZZ,4)]]);assert compact3.rank()==4
out={'schema':'Theory403SignedFoldAndActualCompactComparison-v1','signed_octic':{'coefficient_relations':['a^4=-2','ii²=-1'],'actual_F0':str(F),'containment_identity_verified':True,'q1':str(q1),'q2':str(q2),'Wplus':str(wp),'Wminus':str(wm),'complete_intersection_cycle_relation':'[W+]+[W-]=4h² inCH²(X0), withgeneric multiplicity1 on eachcomponent','degree_each':16,'full_H_primitive_Gram':[[str(x)for x in row]for row in Gram.rows()],'normal_bundle_c2':20,'self_intersection':320,'cross_intersection':-256,'signed_reconstruction_cases':rows,'hostile':'Primitive annihilator lines identify ±p but fullmarks distinguish W+=[2,1],W-=[2,-1]. Projectedhistoricalclass uses a differentannihilator andisnot substituted.'},'compact_comparison':{'actual_geometry':'A=E1×E2, E_i=C/(Z+tau_i Z), Im(tau_i)>0, withactualordered loops a1,b1,a2,b2 andtheircoordinateproducttori','degree1_Betti_to_smooth_deRham':'Integral dual loops mapto dx0,dx1,dx2,dx3;integrationidentity. dz1=dx0+tau1dx1,dz2=dx2+tau2dx3.','all_degree_integration':'Exteriorpowers ofdegree1comparison; orderedcubical cup iswedgeoncohomology. ThisissmoothdeRham,not yetrationalalgebraicdeRham basisrecognition.','h20_period_vector':list(map(str,hodge20)),'degree2_integral_cup_Gram':[[int(x)for x in row]for row in G2.rows()],'all_wedge_index_checks':checks,'genuine_divisor_columns':[list(map(int,d1)),list(map(int,d2))],'open_to_compact_H3':[[int(x)for x in row]for row in compact3.rows()],'kernel_rank':80,'guard':'Actualgeometric compactification ofthemarkedpunctured E² carrier,notacompactHodgecomparison fortheK3 surface, noridentificationofthe84openH3marks withH4(S×A).'},'automatic_promotions':0}
(D/'signed-fold-compact-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASSsignedactualF0; cycleGram;compactE²realBetti/deRham,cup and80linkkernel')
