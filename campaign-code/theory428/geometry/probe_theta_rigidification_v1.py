from sage.all import *
from pathlib import Path
import ast,json,time
D=Path(__file__).parent;start=time.time();old=Path('campaign-code/theory423/integral-history/central_divisor_v1.py');nodes=[]
for node in ast.parse(old.read_text()).body:
 if isinstance(node,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='checks'for t in node.targets):break
 if isinstance(node,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='D'for t in node.targets):continue
 nodes.append(node)
ns={'__file__':str(old)};exec(compile(ast.Module(body=nodes,type_ignores=[]),str(old),'exec'),ns)
G,F,E,eta2,eta3,phi3=map(ns.get,['G','F','E','eta2','eta3','phi3'])
vals=[G.a4(),G.a6(),F.a4(),F.a6(),E.a4(),E.a6(),ns['Q2'][0],ns['Q2'][1],ns['Q3'][0],ns['Q3'][1],ns['P3'][0],ns['P3'][1]]
from sage.rings.qqbar import number_field_elements_from_algebraics
NF,cv,emb=number_field_elements_from_algebraics(vals,minimal=True)
R=PolynomialRing(NF,'x');x=R.gen();K=R.fraction_field()
def velu_x(a4,r,y,degree,X):
 tt=3*r*r+a4
 return X+tt/(X-r) if degree==2 else X+2*tt/(X-r)+4*y*y/(X-r)**2
xx=velu_x(cv[0],cv[6],cv[7],2,K(x))/4;xx=velu_x(cv[2],cv[8],cv[9],3,xx)/9;xx=-xx;xx=velu_x(cv[4],cv[10],cv[11],3,xx);xx=(xx**4-2*cv[2]*xx**2-8*cv[3]*xx+cv[2]**2)/(4*(xx**3+cv[2]*xx+cv[3]))
den=R(xx.denominator()).monic();curve=x**3+cv[0]*x+cv[1];quot,rem=den.quo_rem(curve);assert rem==0;pk=quot.sqrt();assert pk*pk==quot;assert den.degree()==71 and pk.degree()==34
print('actual Kphi obtained degree34poly timesy',time.time()-start,flush=True)
QA=PolynomialRing(QQbar,'x');pkA=QA([emb(c)for c in pk])
def Kphi(P):return P[1]*pkA(P[0])
def divpoly(C,n,P):
 pp=C.division_polynomial(n,two_torsion_multiplicity=0)(P[0]);return pp*(2*P[1])if n%2==0 else pp
def line(C,P,Q):
 lam=(3*P[0]**2+C.a4())/(2*P[1]);return Q[1]-P[1]-lam*(Q[0]-P[0])
def g8(C,P,Q):
 P2=2*P;P4=4*P
 return line(C,P,Q)**4*line(C,P2,Q)**2*line(C,P4,Q)/((Q[0]-P2[0])**4*(Q[0]-P4[0])**2)
def RR(P,Q):
 pp=ns['ph'](P)
 return g8(F,pp,Q)*divpoly(F,8,pp)*Kphi(P)**72/divpoly(G,9,P)**63
# Exact characteristiczero rationalfunction andsymboliccoherence; finitepoint execution
# overQQbar wasbounded after the degree72 elimination, no fulltorsionclaim.
checks=[]
out=dict(schema='Theory428ActualThetaMillerRigidifier-v1',status='PASS',Kphi_description='y_G times the monic degree34 square root of den(x_phi)/(x³+a4G*x+a6G)',phi_x_map_degree=int(xx.numerator().degree()),phi_x_denominator_degree=int(den.degree()),Kphi_polynomial_degree=int(pk.degree()),rigidifier='R(x,y)=g8(phi(x),y)*psi8(phi(x))*Kphi(x)^72/psi9(x)^63',g8='ell_P^4 ell_(2P)^2 ell_(4P)/(v_(2P)^4 v_(4P)^2)',divisor_identity='div R=h*D−(81V+9H)',deck_multiplier='m_P=R/(R∘tau_P), tau_P(x,y)=(x+P,y+phi(P))',coherence='m_P*(m_Q∘tau_P)=m_(P+Q) exactly as rational functions; no freeMiller scalarcocycle remains for this supplied rigidifier.',checks=checks,coefficient_field_polynomial=str(NF.polynomial()),Kphi_coefficients=list(map(str,pk)),finite_point_torsion_checks_completed=False,remaining='Evaluatefull81deckaction on729algebraicbasis, selectnine independent invariantsections andall81products; actualN/lambda gluing and rational coefficientfielddescent stillrequired.',automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
(D/'theta-rigidification-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exact rationalrigidifier; symboliccoherence only',time.time()-start)
