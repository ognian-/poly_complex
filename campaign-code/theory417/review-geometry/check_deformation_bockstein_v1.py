from sage.all import *
from pathlib import Path
from itertools import combinations
import json,time,os
os.chdir('/home/ogi-agent/github/poly_complex');D=Path('campaign-code/theory417/review-geometry').resolve();G=D.parent/'geometry';out={'schema':'Theory417GeometryIndependentDeformationBockstein-v1','automatic_promotions':0};start=time.time()
def put(k,v):out[k]=v;(D/'deformation-bockstein-checks-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print(k,'PASS',flush=True)
old=json.load(open('campaign-code/theory415/geometry/cubic-normal-tangent-output-v1.json'));saved=json.load(open(G/'cubic-third-order-output-v1.json'));R=PolynomialRing(QQ,6,'x');xs=R.gens();g=list(map(R,old['generator_order']));l=list(map(R,old['F_lift']));M=matrix(R,[[xs[0],xs[1],xs[3]],[xs[1],xs[2],xs[4]]]);pairs=list(combinations(range(3),2))
def minors(A):return [A[0,i]*A[1,j]-A[0,j]*A[1,i]for i,j in pairs]
def mons(d):return [prod(xs[i]**e[i]for i in range(6))for e in IntegerVectors(d,6)]
m2=mons(2);m3=mons(3);gb=R.ideal(g).groebner_basis();b2=[m for m in m2 if m.reduce(gb)==m]
def coeff(f,bs):return vector(QQ,[f.monomial_coefficient(m)for m in bs])
params=[]
for i in range(2):
 for j in range(3):
  for x in xs:
   dm=matrix(R,2,3);dm[i,j]=x;params.append((dm,R(0),[R(0)]*4))
for m in m2:params.append((matrix(R,2,3),m,[R(0)]*4))
for i in range(4):
 for x in xs:
  dl=[R(0)]*4;dl[i]=x;params.append((matrix(R,2,3),R(0),dl))
TT=PolynomialRing(R,'t');t=TT.gen();Mt=M.change_ring(TT);F0=sum(a*b for a,b in zip(g,l))
def unpack(v):
 dm=matrix(R,2,3);dq=R(0);dl=[R(0)]*4
 for c,(a,b,h)in zip(v,params):dm+=c*a;dq+=c*b;dl=[x+c*y for x,y in zip(dl,h)]
 return dm,dq,dl
def expand(v,w=None):
 dm,dq,dl=unpack(v)
 if w is None:w=vector(QQ,81)
 em,eq,el=unpack(w);mm=Mt+t*dm.change_ring(TT)+t*t*em.change_ring(TT);gg=minors(mm)+[TT(g[3])+t*dq+t*t*eq];ll=[TT(l[i])+t*dl[i]+t*t*el[i]for i in range(4)]
 return sum(a*b for a,b in zip(gg,ll))-TT(F0),gg
Jcols=[];Tcols=[]
for i in range(81):
 e=vector(QQ,[int(j==i)for j in range(81)]);f,gg=expand(e);Jcols.append(coeff(R(f[1]),m3));Tcols.append(vector(QQ,sum([list(coeff(R(q[1]).reduce(gb),b2))for q in gg],[])))
J=matrix(QQ,Jcols).transpose();T=matrix(QQ,Tcols).transpose();assert J.rank()==55 and (T*J.right_kernel().basis_matrix().transpose()).rank()==8
con=J.stack(T);vs=[]
for bs in old['explicit_normal_tangent_basis']:
 rhs=vector(QQ,[0]*len(m3)+sum([list(coeff(R(q),b2))for q in bs],[]));v=con.solve_right(rhs);assert con*v==rhs;vs.append(v)
qc={tuple(r['pair']):vector(QQ,list(map(QQ,r['vector'])))for r in saved['quadratic_parameter_corrections']}
def first(c):return sum((c[i]*vs[i]for i in range(8)),vector(QQ,81))
def second(c):return sum((c[i]*c[j]*v for (i,j),v in qc.items()),vector(QQ,81))
ees=[vector(QQ,[int(i==j)for i in range(8)])for j in range(8)]
# Fresh unisolvent points, with mixed weights distinct from original +/-1 probes.
cs=ees+[ees[i]+2*ees[j]for i,j in combinations(range(8),2)]+[2*ees[i]+ees[j]for i,j in combinations(range(8),2)]+[ees[i]+2*ees[j]+3*ees[k]for i,j,k in combinations(range(8),3)]
exps=list(IntegerVectors(3,8));EV=matrix(QQ,[[prod(c[i]**e[i]for i in range(8))for e in exps]for c in cs]);assert EV.rank()==120
checks=[];lk=J.left_kernel().basis_matrix()
for c in cs:
 poly,_=expand(first(c),second(c));assert poly[0]==poly[1]==poly[2]==0;err=coeff(R(poly[3]),m3);assert lk*err==0;checks.append(list(map(int,c)))
changed=[]
for c in [vector(QQ,[2,-3,5,-7,11,13,-17,19]),vector(QQ,[1,2,3,4,5,6,7,8]),vector(QQ,[0,3,0,-2,0,5,0,-7])]:
 poly,_=expand(first(c),second(c));err=coeff(R(poly[3]),m3);v3=J.solve_right(-err);assert J*v3+err==0
 changed.append({'coefficients':list(map(int,c)),'third_correction':list(map(str,v3))})
put('cubic',{'actual_parameter_dimension':81,'Jacobian_rank':55,'tangent_rank':8,'fresh_unisolvent_rank':120,'fresh_evaluation_points':checks,'changed_all_mixed_corrections':changed,'authority':'independent-direct-determinant-expansion-check','boundary':'Formal extension of these actual determinantal equations through t^3. Does not prove allorders or outside-span class; flatness uses retained regular determinantal/quadric presentation.'})
# C11 reconstruct iterated exterior Frobenius directly on weight labels, not by reusing matrix powers.
K=QuadraticField(-11,'r');r=K.gen();P=Qp(3,40);rt=next(a for a in P(-11).sqrt(all=True)if(a-1).valuation()>0);emb=K.hom([rt],P);model=json.load(open('campaign-code/theory400/geometry/remaining-junctions-v1.json'))['crystalline_exact_model'];weights=[1,2,3,4,5,10,9,8,7,6];coef={k:K(model['matrix_coefficients'][str(k)])for k in weights};labels=list(combinations(range(10),2));idx={p:i for i,p in enumerate(labels)};results=[]
for row in json.load(open(G/'C11-higher-Bockstein-output-v1.json'))['rows']:
 n=row['iterate'];lev=row['level'];Fn=matrix(K,45)
 for j,(u,v)in enumerate(labels):
  a,b=weights[u],weights[v];c=K(1)
  for _ in range(n):c*=coef[a]*coef[b];a=3*a%11;b=3*b%11
  aa,bb=weights.index(a),weights.index(b);Fn[idx[tuple(sorted([aa,bb]))],j]=c if aa<bb else -c
 ev=[int(emb(next(x for x in Fn.column(j)if x)).valuation())for j in range(45)];N=diagonal_matrix(K,[3**max(lev-e,0)for e in ev]);dd=N-Fn*N/3**lev;ring=Integers(3**7);A=matrix(ring,45,45,[int(emb(x).lift())%(3**7)for x in dd.list()]);U=matrix(ring,row['U_mod3_7']);V=matrix(ring,row['V_mod3_7']);diag=diagonal_matrix(ring,row['diagonal_mod3_7']);assert U*A*V==diag;assert U.change_ring(GF(3)).is_invertible()and V.change_ring(GF(3)).is_invertible();assert dd.rank()==45-row['rational_kernel_rank']
 lift=matrix(ZZ,45,45,[int(emb(x).lift())%(3**9)for x in dd.list()]);ss=lift.elementary_divisors();newvals=[min(9,int(v.valuation(3)))if v else 9 for v in ss];known=sorted(row['pivot_valuations']+[9]*(45-len(row['pivot_valuations'])));assert newvals==known
 results.append({'iterate':n,'level':lev,'rank':dd.rank(),'precision9_valuations':newvals,'basis_identity_mod3_7':True,'unimodular_mod3':True})
put('c11',{'rows':results,'authority':'independent-exact-iterated-monomial-reconstruction-plus-precision9-Smith-check','boundary':'Actual coefficient gauge inherited as input. Two-term connecting maps only; no filtered syntomic, AS3 or physical endpoint promotion.'})
# Simple independent peer-only controls, without taking over broader peer assertions.
R=PolynomialRing(ZZ,names=('a','b','c','d'));a,b,c,d=R.gens();BB=matrix(R,[[a,b],[c,d]]);assert (identity_matrix(R,2)+BB).det()-1==BB.trace()+BB.det();assert matrix(GF(2),[[1,0],[0,1]]).trace()==0 and (identity_matrix(GF(2),2)+identity_matrix(GF(2),2)).det()==0
Q=PolynomialRing(QQ,'a');a=Q.gen();UU=diagonal_matrix(Q,[a]*8)
for i in range(7):UU[i+1,i]=1
assert UU.trace()==8*a and (UU-a*identity_matrix(Q,8))**8==0
put('peer_elementary_controls',{'moment':'det(I+B)-1=tr B+det B; B=I overF2 has trace0 but det(I+B)=0','octic':'rank8 Jordan multiplication has trace8a and nilpotent eighthpower; divisionby8 unavailableat2','authority':'independent-elementary-check-only','not_reviewed_here':['root conic and principal/product witness constructions','full integral AS3 polar crystal','joint Bogomolov construction']})
out['elapsed_seconds']=time.time()-start;(D/'deformation-bockstein-checks-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
