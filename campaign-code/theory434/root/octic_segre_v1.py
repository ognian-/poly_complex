"""Actual generic transverse ideals, finite-flat multiplicity and hostile controls."""
from sage.all import *
from pathlib import Path
import json,hashlib,time
D=Path(__file__).resolve().parent; R0=D.parents[2]; started=time.time()
old=R0/'campaign-code/theory433/root/octic-diagonal-base-output-v1.json'; data=json.loads(old.read_text())
K=CyclotomicField(8);z=K.gen(); P=PolynomialRing(K,6,'x'); x=P.gens()
parse=lambda s:P(s.replace('zeta8',str(z)))
# Polynomial-ring parser retains the cyclotomic coefficient field generator.
I=P.ideal([P(s) for s in data['surface_generators']]); J=P.ideal([P(s) for s in data['universal_base_generators']])
R=PolynomialRing(K,names=('u','a','b','v','w')); u,a,b,v,w=R.gens();chart=P.hom([u,a,b,v,w,1],R)
F=u**8+a**8-b**8+v**8+w**8-1
expected_pair=R.ideal(F,u,v*w,v**4+w**4);expected_base=R.ideal(F,u,v*w,v**4,w**4)
def localize(Q): return Q.saturation(R.ideal(a*b))[0]
base=localize(R.ideal([chart(g) for g in J.gens()]));assert base==localize(expected_base)
rows=[]
for phase in [1,2,4,7]:
 trans=P.hom([z**phase*x[0],*x[1:]],P)
 pair=localize(R.ideal([chart(g) for g in I.gens()]+[chart(trans(g))for g in I.gens()]))
 assert pair==localize(expected_pair)
 rows.append(dict(x0_phase=phase,ideal='(u,v*w,v^4+w^4) in actual X localized at a*b*x5',passed=True))
 print('pair',phase,flush=True)
# Unit-phase degeneracy is a surface, not a zero-dimensional transverse slice.
same=localize(R.ideal([chart(g)for g in I.gens()]));assert same.dimension()==2 and expected_pair.dimension()==1
T=PolynomialRing(QQ,names=('U','V','W'));U,V,W=T.gens();M=T.ideal(U,V*W,V**4,W**4);Q=T.ideal(U,V*W,V**4+W**4)
assert M.vector_space_dimension()==7 and Q.vector_space_dimension()==8
# Integral equations of the two extra generators over the actual reduction Q.
s=V*W;t=V**4+W**4
assert (V**4)**2-t*V**4+s**4==0
assert (W**4)**2-t*W**4+s**4==0
jac=matrix(T,[[1,0,0],[0,W,V],[0,4*V**3,4*W**3]]).det();assert jac==4*(W**4-V**4)
# Monomial power counting independently checks the Samuel leading coefficient.
def length2(n,m):
 exps=[(m*aa+cc,m*bb+cc) for aa in range(n+1) for bb in range(n-aa+1) for cc in [n-aa-bb]]
 return sum(min(y for x,y in exps if x<=i) for i in range(m*n)) if n else 0
powers=[dict(n=n,plane_length=length2(n,4),normal3_length=sum(length2(j,4)for j in range(1,n+1)))for n in range(1,13)]
ls=[r['normal3_length']for r in powers];third=[ls[i+3]-3*ls[i+2]+3*ls[i+1]-ls[i]for i in range(len(ls)-3)];assert set(third)=={8}
changes=[]
for m,coef in [(3,QQ(1)),(4,QQ(-2)),(5,QQ(2)/3)]:
 q=T.ideal(U,V*W,V**m+coef*W**m);mm=T.ideal(U,V*W,V**m,W**m)
 assert q.vector_space_dimension()==2*m and mm.vector_space_dimension()==2*m-1
 changes.append(dict(m=m,coefficient=str(coef),reduction_length=2*m,base_colength=2*m-1))
assert T.ideal(U,V*W,V**4).dimension()==1
out=dict(schema='Theory434OcticGenericSegre-v1',status='PASS-EXACT-ACTUAL-IDEAL-AND-CHANGED-CONTROLS',source_input={'path':str(old.relative_to(R0)),'sha256':hashlib.sha256(old.read_bytes()).hexdigest()},source_paper='2610.07528: finite-flat freeness/primary multiplicity lemma lines440-470, pullback cycles proposition523-553',receiver='Signed Fermat octic X, actual saturated degree128Splus and diagonalbase; generic transverse slices of C0 and symmetric C1',actual_pair_probes=rows,base_ideal='(u,vw,v^4,w^4)',base_transverse_colength=7,pair_ideal='(u,vw,v^4+w^4)',pair_transverse_colength=8,finite_flat_map=['u','v*w','v^4+w^4'],finite_flat_degree=8,jacobian=str(jac),universal_base_Samuel_multiplicity=8,source_ideal_equality='Q=m_target*B exactly; M is integral over Q but M!=Q',normal_power_lengths=powers,normal_third_differences=third,changed_valid=changes,hostiles=['phase0 preserves surface: rejected as properpair slice','lambda0 has positive dimensional fiber: finiteflat gate rejected','colength7 is not Samuel8','actualM is not maximalideal pullbackQ; integral reduction needed'],guards=['a=x1,b=x2,x5 units; C1 symmetric','regular formalnormalcoordinates follow F derivative8a^7 unit','Finite-flat comparison applies to Q, not to arbitrary support-equivalent ideal','No fullglobalSegreclass/excessChowproduct; exceptionalpoints/globalmarking pending'],primitive_class_nonzero_proved=False,root_adjudication='independent-review-required',automatic_promotions=0,elapsed_seconds=time.time()-started)
(D/'octic-segre-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
