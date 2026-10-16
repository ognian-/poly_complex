from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();old=json.load(open('campaign-code/theory420/geometry/cubic-symbolic-output-v1.json'));sl=json.load(open('campaign-code/theory420/geometry/cubic-closure-output-v1.json'));base=json.load(open('campaign-code/theory415/geometry/cubic-normal-tangent-output-v1.json'))
A=PolynomialRing(QQ,18,'t');tt=A.gens();eq=list(map(A,old['ten_equations']));K=A.fraction_field();sol=list(map(K,tt));sol[0]=1/(1+3*tt[5])-1-tt[1]
for n in range(1,10):
 e=eq[n];v=tt[n+8];assert e.derivative(v)==1;sol[n+8]=-K(e-v)(sol)
assert all(e(sol)==0 for e in eq)
assert eq[0]==(1+tt[0]+tt[1])*(1+3*tt[5])-1
J=matrix(A,[[f.derivative(tt[i])for i in [0]+list(range(9,18))]for f in eq]);assert J.det()==1+3*tt[5]
B=PolynomialRing(QQ,8,'a');aa=B.gens();L=B.fraction_field();ss=[L(s([0]+list(aa)+[0]*9))for s in sol]
R=PolynomialRing(L,6,'x');x=R.gens();VB=matrix(QQ,sl['slice_basis']).transpose();p=VB*vector(L,ss);M=matrix(R,[[x[0],x[1],x[3]],[x[1],x[2],x[4]]]);n=0
for i in range(2):
 for j in range(3):
  for k in range(6):M[i,j]+=p[n]*x[k];n+=1
Q=R(base['generator_order'][3]);m2=[prod(x[i]**e[i]for i in range(6))for e in IntegerVectors(2,6)]
for mon in m2:Q+=p[n]*mon;n+=1
ls=list(map(R,base['F_lift']))
for i in range(4):
 for k in range(6):ls[i]+=p[n]*x[k];n+=1
pairs=[(0,1),(0,2),(1,2)];gg=[M[0,a]*M[1,b]-M[0,b]*M[1,a]for a,b in pairs]+[Q]
F=sum(R(v)*R(g)for v,g in zip(base['F_lift'],base['generator_order']));assert sum(ls[i]*gg[i]for i in range(4))==F
print('M',M,'Q',Q,flush=True)
rows=[]
for av in [[0]*8,[1,0,0,0,0,0,0,0],[0,1,-1,1,1,1,-1,2],[1,2,3,4,2,1,3,2]]:
 ev=lambda f: QQ(L(f).numerator()(av))/QQ(L(f).denominator()(av));S=PolynomialRing(QQ,6,'x');X=S.gens();sp=lambda f:S({e:ev(c)for e,c in f.dict().items()});mm=M.apply_map(sp);qq=sp(Q);mi=[mm[0,a]*mm[1,b]-mm[0,b]*mm[1,a]for a,b in pairs];I=S.ideal(mi);IQ=S.ideal(mi+[qq]);colon=I.quotient(S.ideal(qq));rows.append(dict(free_parameters=av,minors_height=6-I.dimension(),quadric_colon_equal=bool(colon==I),hilbert_polynomial=str(IQ.hilbert_polynomial()),actual_fixed_cubic=bool(sum(sp(ls[i])*sp(gg[i])for i in range(4))==sp(F))))
assert all(r['minors_height']==2 and r['quadric_colon_equal'] and r['actual_fixed_cubic']for r in rows)
out=dict(schema='Theory421CubicRationalCoordinates-v1',status='PASS',free_variables=['t'+str(i)for i in range(1,9)],coordinate_domain='Spec Q[a0,...,a7,1/(1+3*a4)] for the equation slice; Hilbert flat locus separately guarded',dependent_coordinates=list(map(str,ss)),exact_jacobian_minor=str(J.det()),full_slice_isomorphism=True,actual_matrix=[list(map(str,r))for r in M],actual_quadric=str(Q),actual_lift=list(map(str,ls)),equations=list(map(str,gg)),all56_fixed_cubic_coefficients_vanish=True,changed_valid_inputs=rows,hostile='a4=-1/3 yields equation0=-1 for every finite t0,t1, so no point of the equation slice; matrix height2 and Q nonzerodivisor remain required for a Hilbert point.',remaining='Explicit maximal Hilbert-flat boundary and global injectivity of the Hilbert map; all flat supports retain3h²-scroll and outside-span marked carriers remain open.',automatic_promotions=0,seconds=time.time()-start)
(D/'cubic-coordinates-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS',time.time()-start)
