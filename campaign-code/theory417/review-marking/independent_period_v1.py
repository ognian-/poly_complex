from sage.all import *
from pathlib import Path
import json,time,hashlib
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;t0=time.time()
cp='campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json';rp='campaign-code/theory417/root/marking/residual-period-inverse-v2.json'
cat=json.loads((ROOT/cp).read_text())['generators'];res=json.loads((ROOT/rp).read_text());cf=res['field'];X=PolynomialRing(QQ,'x');K=NumberField(X(cf['absolute_polynomial']),'k');k=K.gen();z12=K(sage_eval(cf['z12_in_k'],locals={'k':k}));g=K(sage_eval(cf['g_in_k'],locals={'k':k}));c=-sage_eval(cat[0]['coefficient_field']['c_equation'],locals={'g':g,'c':K(0)})
# Different ambient monomial order and direct library polynomial division; no producer helper import.
R=PolynomialRing(K,['u','z','t'],order='lex');u,z,t=R.gens();P=t*z*(t*t-z*z)*(t*t-4*z*z)
S=PolynomialRing(K,['u','z','t','V'],order='lex');uu,zz,tt,V=S.gens()
env=dict(k=k,g=g,c=c,ii=z12**3,i=z12**3,zeta3=z12**4,zz3=z12**4,rt2=z12+1/z12,u=uu,z=zz,t=tt,V=V)
back=S.hom([u,z,t,R(0)],R)
def readcurve(i):
 q=S(sage_eval(cat[i]['ideal_generators'][0],locals=env));vb=S(sage_eval(cat[i]['ideal_generators'][1],locals=env));a=vb.monomial_coefficient(V);return back(q),back(-vb/a)
def exact_quotient(f,q):
 quo,rem=f.quo_rem(q);assert rem==0;return quo
def period(q,B):
 h=exact_quotient(u**6-P+B**2,q)
 return -6*matrix(R,[[f.derivative(v)for v in [t,u,z]]for f in [q,h,B]]).det()
curves={i:readcurve(i)for i in [0,3,116]};source=sum(n*period(*curves[i])for i,n in [(0,1),(3,1),(116,-1)])
newq=R(sage_eval(res['quad'],locals={'k':k,'t':t,'u':u,'z':z}));newB=R(sage_eval(res['sheet_polynomial'],locals={'k':k,'t':t,'u':u,'z':z}));newp=period(newq,newB)
print('Independent polynomial containment and direct period polynomials formed',time.time()-t0,flush=True)
# All coefficient equalities in the full Jacobian quotient, using Groebner normal forms,
# rather than producer's hand-selected u^4 and binary Hessian residue extraction.
J=R.ideal(u**5,P.derivative(t),P.derivative(z));difference=J.reduce(newp-source);assert difference==0
mons6=[t**a*u**b*z**(6-a-b)for a in range(7)for b in range(7-a)]
functional_differences=[J.reduce((newp-source)*mon)==0 for mon in mons6];assert all(functional_differences)
socle=J.reduce(u**4*P.derivative(t,t)*P.derivative(z,z)-u**4*P.derivative(t,z)**2);mon=socle.monomials()[0];scale=socle.monomial_coefficient(mon)
def value(f):return J.reduce(f).monomial_coefficient(mon)/scale
def mons(d):return [t**a*u**b*z**(d-a-b)for a in range(d+1)for b in range(d-a+1)]
q2=mons(2);q4=mons(4);q3=mons(3)
a2=matrix(K,[[value(source*f*h)for f in q2]for h in q4]);a3=matrix(K,[[value(source*f*h)for f in q3]for h in q3]);assert a2.rank()==5 and a3.rank()==6
assert a2*vector(K,[newq.monomial_coefficient(m)for m in q2])==0
assert a3*vector(K,[newB.monomial_coefficient(m)for m in q3])==0
assert matrix(R,[[newq.derivative(v,w)for v in [u,z,t]]for w in [u,z,t]]).det()!=0
# Actual scheme intersections; eliminated affine ideals and Jacobian units, new variable order.
T=PolynomialRing(K,['u','t'],order='lex');u0,t0x=T.gens();aff=R.hom([u0,T(1),t0x],T);fib=[]
for i,pair in [(0,(curves[0],curves[3])),(116,(curves[116],(newq,newB)))]:
 (q1,b1),(q2x,b2)=pair;qs=[aff(q1),aff(q2x)];I=T.ideal(qs+[aff(b1-b2)]);length=I.vector_space_dimension();jac=qs[0].derivative(u0)*qs[1].derivative(t0x)-qs[0].derivative(t0x)*qs[1].derivative(u0)
 assert length==2 and (I+T.ideal(jac)).is_one() and (I+T.ideal(aff(b1))).is_one()
 # projective infinity covered by (u,t)=(1,s) or (s,1).
 U=PolynomialRing(K,'s');s=U.gen();charts=[]
 for vals in [[U(1),U(0),s],[s,U(0),U(1)]]:
  at=R.hom(vals,U);unit=U.ideal([at(q1),at(q2x),at(b1-b2)]).is_one();assert unit;charts.append(unit)
 fib.append(dict(first_component=i,length=2,transverse=True,branch_disjoint=True,infinity_empty=charts))
 print('Independent scheme intersection',i,'PASS',time.time()-t0,flush=True)
# Wrong sheet keeps containment and annihilator, but fails normalized period equality.
assert exact_quotient(u**6-P+(-newB)**2,newq)
wrong=period(newq,-newB);wrong_diff=J.reduce(wrong-source);assert wrong_diff!=0
# Nonunit scale cannot satisfy square identity.
assert (u**6-P+(2*newB)**2).reduce([newq])!=0
out=dict(schema='Theory417IndependentMarkedConicReview-v1',automatic_promotions=0,field_degree=64,
 method='Independent direct polynomial division and full Jacobian Groebner reduction in changed variable order; no producer helper imported.',containment=True,full_primitive_polynomial_class_equal=True,residue_test_count=28,quadratic_kernel_dimension=1,cubic_kernel_dimension=4,smooth=True,wrong_sheet_rejected=True,scale2_rejected=True,fibers=fib,elapsed_seconds=time.time()-t0,
 inputs=[dict(path=p,sha256=hashlib.sha256((ROOT/p).read_bytes()).hexdigest(),bytes=(ROOT/p).stat().st_size)for p in [cp,rp]])
(D/'independent-period-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent period and fibers',time.time()-t0)
