from pathlib import Path
import json
from sage.all import PolynomialRing,ZZ,GF
D=Path(__file__).parent;U=PolynomialRing(ZZ,'x0,x1,x2,y0,y1,y2');x0,x1,x2,y0,y1,y2=U.gens();xx=[x0,x1,x2];yy=[y0,y1,y2]
def ghost(z,n):return sum(2**j*z[j]**(2**(n-j))for j in range(n+1))
def universal(op):
 z=[]
 for n in range(3):
  q=(ghost(xx,n)+ghost(yy,n)if op=='add'else ghost(xx,n)*ghost(yy,n))-sum(2**j*z[j]**(2**(n-j))for j in range(n));assert all(a%(2**n)==0 for a in q.coefficients());z.append(U(q/(2**n)))
 return z
addpol=universal('add');mulpol=universal('mul');F=GF(4,'a');P=PolynomialRing(F,'e');R=P.quotient(P.gen()**10,'e');e=R.gen();a=F.gen();zero=(R.zero(),)*3;one=(R.one(),R.zero(),R.zero())
def add(x,y):return tuple(p(*(x+y))for p in addpol)
def mul(x,y):return tuple(p(*(x+y))for p in mulpol)
def scalar(x,n):
 z=zero
 for _ in range(n):z=add(z,x)
 return z
def V(x):return(0,x[0],x[1])
def Fr(x):return tuple(v**2 for v in x[:2])
basis=[]
for j in range(3):
 for k in range(10):
  for c in[1,a]:z=list(zero);z[j]=R(c)*e**k;basis.append(tuple(z))
checks=0
for x in basis:
 assert add(x,zero)==x and mul(x,one)==x
 assert Fr(V(x))==scalar(x,2)[:2]
 for y in basis:
  assert add(x,y)==add(y,x) and mul(x,y)==mul(y,x)
  assert Fr(add(x,y))==add(tuple(Fr(x))+(0,),tuple(Fr(y))+(0,))[:2]
  # V(a) b=V(a F(b)); only the firsttwo coordinates feed V.
  rhs=mul(tuple(x[:2])+(0,),tuple(Fr(y))+(0,));assert mul(V(x),y)==V(rhs);checks+=1
u=1+e+a*e**2+e**4;tu=(u,R.zero(),R.zero());tin=(u**-1,R.zero(),R.zero());assert mul(tu,tin)==one
omega=R(u.lift().derivative())/u;odd=[(i,str(c))for i,c in enumerate(omega.list())if i%2 and c];assert odd
out=dict(schema='Theory394WittLength3CoefficientAndCritical-v1',tests=[48],base='ActualW3(F4[e]/e10); ringoperations derivefromintegralghostpolynomials beforecharacteristic2reduction.',addition_polynomials=list(map(str,addpol)),multiplication_polynomials=list(map(str,mulpol)),coefficient_checks=checks,F='componentwise square, W3->W2',V='(x0,x1)->(0,x0,x1)',restriction='drop finalcoordinate',critical_unit=list(map(str,tu)),critical_inverse=list(map(str,tin)),dlog_restriction=str(omega),odd_nonexact_observer=odd,all_length_theorem='For every n>=1, actualTeichunit[u] has dlog[u] in relativeW_nOmega1. Restriction tolength1 is du/u withnonzeroodd e-coefficient. Imageof d:R->Omega1 hasonly evene-powers incharacteristic2. Therefore dlog[u] cannotbeexact atanylengthn, bynaturalityofrestriction. This doesnotidentifyentireW_nOmega1.',length3_form_attempt='The coefficientproducer andcriticalclass nowextendto3 withR/F/V. Extending thefull393length2 formpresentation requiresnewV² anddV² generators andtheirp2relations; simplytensoringthelength2presentation failsbecause4 is nonzero inW3.',named_Nygaard_comparison='Source13finiteNygaarddiagramof2610.05892 uses smoothproperformalX overO_C andrelativeprismaticK, divisorxi andFrobeniustruncations. Currentnonreducedcharacteristic2R is notthatdeclaredreceiver, andtheI_i dI_jfiltrationhasnosuppliedmaptoitsNygaard/Reesobject. AderivedprismaticcomparisonforRwithspecifiedcompletionwouldbeachangedproducer.',hostile='Reduction ofghostpolynomials beforedivisionby2or4 losescarryterms; treating4=0 atlength3 wronglyidentifiesW2coefficients. Exactness at3 contradicts theoddrestrictionobserver.',automatic_promotions=0)
(D/'witt3-coefficient-critical-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('witt3',checks,'critical',omega)
