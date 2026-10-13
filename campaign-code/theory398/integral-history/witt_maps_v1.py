from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
P=PolynomialRing(QQ,'a0,a1,a2,b0,b1,b2');a=P.gens()[:3];b=P.gens()[3:]
def ghost(x,n):return sum(2**i*x[i]**(2**(n-i))for i in range(n+1))
def wop(op):
 c=[]
 for n in range(3):c.append((op(ghost(a,n),ghost(b,n))-sum(2**i*c[i]**(2**(n-i))for i in range(n)))/2**n)
 return c
add=wop(lambda x,y:x+y);times=wop(lambda x,y:x*y);assert all(all(c in ZZ for c in p.coefficients())for p in add+times)
F4=GF(4,'z');R0=PolynomialRing(F4,'e');R=R0.quotient(R0.gen()**10,'e');e=R.gen();z=R(F4.gen())
def ev(p,x,y):return p.change_ring(ZZ)(*(list(x)+list(y)))
def plus(x,y):return tuple(ev(p,x,y)for p in add)
def prodw(x,y):return tuple(ev(p,x,y)for p in times)
zero=(R(0),)*3;one=(R(1),R(0),R(0));two=plus(one,one)
def F(x):return(x[0]**2,x[1]**2,R(0))
def V(x):return(R(0),x[0],x[1])
rows=[];xs=[]
for k in range(60):xs.append(tuple(sum((R(list(F4)[(k+3*i+7*j+j*j)%4])*e**j for j in range(10)),R(0))for i in range(3)))
for i,x in enumerate(xs):
 y=xs[(13*i+7)%60];xy=prodw(x,y);lhs=V(prodw(x,F(y)));rhs=prodw(V(x),y);assert lhs==rhs
 assert F(plus(x,y))[:2]==plus(F(x),F(y))[:2];assert F(xy)[:2]==prodw(F(x),F(y))[:2]
 assert V(plus(x,y))==plus(V(x),V(y));assert V(F(x))==prodw(two,x)
 assert F(V(x))[:2]==prodw(two,x)[:2];rows.append({'index':i,'x':list(map(str,x)),'y':list(map(str,y)),'projection_formula':True,'F_ring':True,'V_additive':True,'VF_equals2':True,'FV_equals2_at_length2':True})
(D/'witt-full-coefficient-fvr-v1.json').write_text(json.dumps(dict(schema='Theory398WittUniversalCoefficientMaps-v1',ring='W3(F4[e]/e10)',universal_integer_addition=list(map(str,add)),universal_integer_multiplication=list(map(str,times)),all_polynomials_integral=True,F='(a0,a1,a2)maps(a0²,a1²) inW2(R)',V='(a0,a1)maps(0,a0,a1) inW3(R)',restriction='drop last coordinate',two=list(map(str,two)),changed_full_coefficient_probes=rows,proof='Theuniversalintegerpolynomialsarederivedfromthetriangulargghostidentitiesbeforechar2specialization. ConsequentlytheydefinetheactualWittcoefficientring,notanordinarycoordinatewiseadditionmodel. Frobeniusreducescoordinatewisepower2overachar2base; V andR aretheshiftandtruncation. AlllistedidentitiesfollowuniversallyfromghostpolynomialsandarecheckedontheactualnonreducedF4[e]/e10receiver.',split_constant_retract='F4includedasconstantsandR->F4,e->0areactualringmapswhosecompositeisid. FunctorialitythereforegivessplitWn(andderiveddeRhamWitt)mapscompatiblewithF,V,R. Perfectfieldpositiveformsarezero; thisdoesnotdiscardtheaugmentationidealorH^-1(R/F4).',full_complex_guard='Thiscompletesthedegree0coefficientF/V/Rproducers. TheearliernecessaryOmegaquotientstillrequiresinitialWittcomplex/higherformsandactualderivedcompatibility. V isnotaringmapandcannotinduceacotangentmapthroughordinaryringfunctoriality.',automatic_promotions=0),indent=2)+'\n');print('actualW3R universalintegerpolys;60fullFVRchecks',flush=True)
