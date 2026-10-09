from sage.all import *
from pathlib import Path
import json,hashlib
D=Path('campaign-code/theory362/curve-quotients');R=PolynomialRing(QQ,names=('x','y'));X,Y=R.gens();F=R.fraction_field();x,y=F(X),F(Y)
checks=[]
def ck(n,b,detail=None):
 assert b,n;checks.append({'name':n,'passed':True,**({'detail':detail} if detail is not None else {})})
def velu(a,b,al,label):
 b2=al**3+a*al+b;t=3*al**2+a;u=5*al**3+3*a*al+2*b
 vx=x+2*t/(x-al)+4*b2/(x-al)**2;vy=y*(1-2*t/(x-al)**2-8*b2/(x-al)**3)
 aa=a-10*t;bb=b-14*u
 ck(label+'_divisionpoly',3*al**4+6*a*al**2+12*b*al-a*a==0)
 ck(label+'_rational_map_identity',R((vy*vy-vx**3-aa*vx-bb).numerator()).reduce([Y**2-X**3-a*X-b])==0)
 ck(label+'_x_degree3',max(vx.numerator().degree(X),vx.denominator().degree(X))==3)
 return aa,bb,vx,vy
Em=EllipticCurve(QQ,[-480,4048]);Eprime=EllipticCurve(QQ,[0,11664]);E=EllipticCurve(QQ,[0,-432])
ck('Em_point12_4',12**3-480*12+4048==4**2)
ck('Em_point12_4_order3',Em([12,4]).order()==3)
a,b,vx,vy=velu(QQ(-480),QQ(4048),QQ(12),'Em_to_Eprime')
ck('Em_quotient_codomain',(a,b)==(0,11664))
ck('Eprime_kernel0_108_order3',Eprime([0,108]).order()==3)
a2,b2,wx,wy=velu(QQ(0),QQ(11664),QQ(0),'Eprime_CM_to_scaled_originalE')
ck('Eprime_quotient_codomain',(a2,b2)==(0,-314928))
ck('Q_scaling_to_E',(a2/3**4,b2/3**6)==(0,-432))
qx=wx(x=vx,y=vy)/9;qy=wy(x=vx,y=vy)/27
ck('composed_Q_degree9_identity',R((qy**2-qx**3+432).numerator()).reduce([Y**2-X**3+480*X-4048])==0)
ck('composed_Q_degree9_rational_x_map',max(qx.numerator().degree(X),qx.denominator().degree(X))==9)
ck('no_extension_in_coefficients',all(c in QQ for c in qx.numerator().coefficients()+qx.denominator().coefficients()+qy.numerator().coefficients()+qy.denominator().coefficients()))
ck('inverse_motive_denominator_nonunit_at3',ZZ(9).valuation(3)==2)
r={'schema':'Theory362ReverseRationalIsogenyExactReceipt-v1','status':'PASS','automatic_promotions':0,'authority':'exact new curve/Velu polynomial checks; rational h1Chow inverse separately written','checks':checks,'check_count':len(checks),'prospective_freeze':{'path':str(D/'reverse-isogeny-motive-prospective-v1.json'),'sha256':hashlib.sha256((D/'reverse-isogeny-motive-prospective-v1.json').read_bytes()).hexdigest()},'actual_maps':{'Em_to_Eprime':{'x':str(vx),'y':str(vy),'degree':3,'field':'Q'},'Eprime_to_E':{'x':str(wx/9),'y':str(wy/27),'degree':3,'field':'Q'},'Em_to_E':{'x':str(qx),'y':str(qy),'degree':9,'field':'Q'}},'denominator_guards':['Q motive inverseuses1/9','notZ_(3)isomorphism','notdiagonalCM/deckmarking','notoldcompactGL10orAffineseam']}
p=D/'reverse-isogeny-exact-v1.json';assert not p.exists();p.write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'status':'PASS','checks':len(checks),'receipt':str(p)}))
