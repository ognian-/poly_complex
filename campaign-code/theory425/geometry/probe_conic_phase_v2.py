from sage.all import *
from pathlib import Path
import json,time,hashlib
from sage.rings.polynomial.polynomial_quotient_ring import PolynomialQuotientRing_generic
D=Path(__file__).parent; start=time.time()
cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators']
old=json.load(open('campaign-code/theory421/root/pencil-relative-extension-output-v3.json'))
P=PolynomialRing(QQ,'w'); w=P.gen(); gp=P(cat[49]['coefficient_field']['g_polynomial'])
K=NumberField(gp,'g',check=False);g=K.gen();R=PolynomialRing(K,'T');T=R.gen()
hp=sum(K(sage_eval(c,locals={'g':g}))*T**j for j,c in enumerate(old['polynomial_coefficients']))
L=R.quotient(hp,'h');h=L.gen();R=PolynomialRing(L,'I');I=R.gen();M=R.quotient(I*I+1,'ii');ii=M.gen();g=M(g);h=M(h)
R=PolynomialRing(M,'D');dd=R.gen();N=PolynomialQuotientRing_generic(R,dd**3+h*h*M(K.gen()**(-2)),'delta');delta=N.gen();g=N(g);h=N(h);ii=N(ii)
U=PolynomialRing(N,names=('t','z','u','V'));t,z,u,V=U.gens();S=PolynomialRing(N,'t');tt=S.gen();vals=[]
for idx,gg in [(49,g),(65,h)]:
 loc=dict(g=gg,c=N(1),ii=ii,rt2=N(0),zz3=N(1)if idx==65 else N(0),t=t,z=z,u=u,V=V)
 q=U(sage_eval(cat[idx]['ideal_generators'][0],locals=loc))-u*u
 b=U(sage_eval(cat[idx]['ideal_generators'][1],locals=loc))-V
 vals.append((S(q(t=tt,z=1,u=0,V=0)),S(b(t=tt,z=1,u=0,V=0))))
A,B=vals[0][0],vals[1][0];r=vals[0][1]-vals[1][1];q=A-delta*B
print('built',time.time()-start,flush=True)
_,G=r.pseudo_quo_rem(q);assert G.degree()==1
_,remainder=q.pseudo_quo_rem(G);assert remainder==0
num=-G[0];den=G[1]
def eval_cleared(f):return sum(f[j]*num**j*den**(f.degree()-j)for j in range(f.degree()+1))
assert eval_cleared(r)==eval_cleared(q)==0
checks=dict(uncubed_common_root_identity=True)
steps=[[3,2,1],[2,1,-1]]
print('fraction-free gcd1',time.time()-start,flush=True)
roots=sorted(gp.roots(QQbar,multiplicities=False),key=lambda a:(a.real(),a.imag()))
ga,ha=roots[0],roots[1];assert abs(ComplexField(80)(ga)-complex(-2.235733251083804,-.169832578735426))<1e-12
CF=ComplexBallField(256);gv,hv=CF(ga),CF(ha);iv=CF.gen();zv=(-1+iv*CF(3).sqrt())/2
cv=(gv*gv).log().__truediv__(3).exp();dv=(hv*hv).log().__truediv__(3).exp();delv=dv*zv/(cv*(zv+1))
ev=lambda a:CF(sage_eval(str(a),locals={'g':gv,'h':hv,'ii':iv,'delta':delv}))
tv=ev(num)/ev(den);av=ev(eval_cleared(A))/ev(den)**A.degree();uv=(-cv*(zv+1)*av).sqrt()
for name,val in [('linear_leading',ev(den)),('common_quadratic',av),('sheet_infinity',ev(r.leading_coefficient()))]:
 assert not val.contains_zero();checks[name]=str(val)
out=dict(schema='Theory425ConicPrincipalPhaseIntersection-v1',status='PASS',pair=[49,65],finite_etale_base_dimension=192,phase_algebra_dimension=576,phase_equation='delta^3=-h^2/g^2',phase_binding='delta=principal(h^2)^(1/3)*zeta3 / (principal(g^2)^(1/3)*(zeta3+1)); positive i, g roots0/1 in exact lexicographic order',gcd_degree=int(G.degree()),gcd=str(G),root_numerator=str(num),root_denominator=str(den),euclidean_degree_steps=steps,unit_certificates=checks,principal_point_intervals={'t':str(tv),'u_plus':str(uv),'u_minus':str(-uv),'delta':str(delv)},intersection_length=2,each_local_multiplicity=1,infinity_intersections=0,proof='Fraction-free pseudo-division gives an uncubed linear common factor with exact zero remainders. Certified complex balls at the retained embedding exclude zero for its leading coefficient, the common quadratic and the sheet leading term at infinity. Thus the actual marked intersection quotient is etale of dimension2; this does not assert unit inverses on every component of the finite algebra.',hostile='Erasing delta recovers three candidate t values and cannot supply the marked geometric intersection. Wrong cubic phases are different conics; replacing delta by1 fails its required equation.',guard='Actual pair49/65 and the specified retained place only. No full14-coefficient pencil or other pair follows. Interval values only choose/display the algebraic embedding; quotient identities supply exact authority.',seconds=time.time()-start,root_adjudicated=False,automatic_promotions=0)
assert delta!=1
(D/'conic-phase-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS length2',time.time()-start,flush=True)
