import sympy as S,json
from pathlib import Path
P=Path(__file__).parent
ns={'__file__':str(P/'physical_full_quadratic_v1.py')};src=(P/'physical_quadratic_v1.py').read_text();exec(src[:src.index('out=dict')],ns)
r,y,t,D,a0,a2,a3,b0,b2,b3,B,C,bs,co=[ns[k]for k in ['r','y','t','D','a0','a2','a3','b0','b2','b3','B','C','bs','co']]
Bs=bs+a2*a2*r**4/(3*D)+2*a2*a3*r**5/(5*D)+a3*a3*r**6/(6*D)
assert S.simplify(co[3].subs(B,Bs).doit())==0
q2=S.expand(co[2].subs(B,Bs).doit());forcing=S.expand(q2.subs(C,0).doit()*r**3/(3*D));z=S.symbols('z');f=forcing.subs(S.log(r),z);terms={}
for term in S.Add.make_args(S.expand(f)):
 power=term.as_powers_dict().get(r,S.Integer(0));assert power.is_Integer;terms[int(power)]=terms.get(int(power),0)+term/r**power
Cs=0;detail=[]
for power,poly in sorted(terms.items()):
 m=power+1;deg=S.degree(poly,z);extra=1 if m in[0,2,3]else 0;cs=S.symbols('q0:'+str(deg+extra+1));Q=sum(cs[i]*z**i for i in range(len(cs)))
 def op(Q):return m*Q+S.diff(Q,z)
 L=op(op(op(Q)))-5*op(op(Q))+6*op(Q);eqs=S.Poly(S.expand(L-poly),z).all_coeffs();sol=S.solve(eqs,cs,dict=True)[0];Q=S.expand(Q.subs(sol));Q=Q.subs({c:0 for c in cs if c in Q.free_symbols});assert S.simplify((op(op(op(Q)))-5*op(op(Q))+6*op(Q))-poly)==0
 Cs+=r**m*Q.subs(z,S.log(r));detail.append(dict(radial_power=m,log_degree=int(S.degree(Q,z))))
Cs+=S.Function('c0')(t)+S.Function('c2')(t)*r*r+S.Function('c3')(t)*r**3
assert S.simplify(q2.subs(C,Cs).doit())==0
q1=S.expand(co[1].subs({B:Bs,C:Cs}).doit());log2=S.simplify(q1.coeff(S.log(r),2));assert log2==144*D**2
assert all(a['log_degree']<=1 for a in detail)
out=dict(schema='Theory420PhysicalAllQuadraticModes-v1',status='PASS-CONSTANT-CUBIC-LEADING-OBSTRUCTION-WITH-ALL-QUADRATIC-MODES',automatic_promotions=0,actual_receiver='Originalrho=r>0,force(0,r-1),psi=D(t)y³+A(r,t)y²+B(r,t)y+C(r,t),Dnonzero.',A='a0(t)+a2(t)r²+a3(t)r³ (forcedbyq4 onconstantD branch)',B=str(Bs),C=str(Cs),C_term_log_degrees=detail,q3_zero=True,q2_zero=True,q1_log2_coefficient=str(log2),proof='q4 forces A. q3 givesdisplayedB (homogeneous1,r²,r³). q2 isEuler equationL(C)=forcingwithL=r²d³−2rd²+2d. Onr^mQ(logr), L=r^(m−1)p(m+dlog)Q,p(m)=m(m−2)(m−3). All forcingtermsadmitQoflogdegreeatmost1, includingresonantterms; allhomogeneousconstantsoft are retained. ThusA*C derivativescancontributeonlylogdegree<=1. q1hasuncancelled144D²log²r fromBselfinteraction, forcingD=0. Finitepowers/logsarelinearlyindependent onr>0.',remaining='RadiallynonconstantcubicD(r,t), includingr^(3/2)leadingbranch withnonzeroquadraticmodes; higherdegree_y/nonpolynomial_y, original12endpoints andphysicalclock. No unrestrictedflow nonexistence.')
(P/'physical-full-quadratic-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS fullnonzeroquadraticmodes, log²144D²',detail)
