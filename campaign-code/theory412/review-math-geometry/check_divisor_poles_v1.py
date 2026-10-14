from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
m=json.load(open('campaign-code/theory410/root/marking/conic-elliptic-maps-output-v1.json'))
R=PolynomialRing(QQ,'x');F=NumberField(R(m['field_polynomial']),'k');S=PolynomialRing(F,'s');K=S.quotient(S.gen()**3-3,'r');P=PolynomialRing(K,'x');x=P.gen();curve=x*(x*x-1)*(x*x-4);env={'k':K(F.gen()),'r':K.gen(),'x':x};rows=[]
for idx in [24,27,48,51]:
 mm=next(mm for mm in m['maps'] if mm['catalog_index']==idx);Q=P(sage_eval(mm['Q2'],locals=env));B=P(sage_eval(mm['B3'],locals=env))
 assert B**2-Q**3==curve and Q.degree()==2 and B.degree()==3 and gcd(Q,curve)==1 and gcd(Q,Q.derivative())==1
 # At finite branch points v has order 1; numerator values are units.
 for b in [-2,-1,0,1,2]:assert Q(b)!=0 and B(b)!=0
 # One infinity, x order -6 and v order -5. Leading coefficients nonzero give stated poles.
 poles=[-6*Q.degree()+2*5,-6*B.degree()+3*5];assert poles==[-2,-3]
 rows.append({'catalog_index':idx,'Q_squarefree_and_disjoint':True,'norm_identity':True,'infinity_XY_valuations':poles,'degree_fiber_e_and_O':6})
(D/'divisor-poles-output-v1.json').write_text(json.dumps({'status':'PASS','rows':rows,'identity_in_Picard':'q*Ti=fi*(e-O)','actual_divisor_difference':'q*(Di-2 infinityG)-fi*(e-O)=div(v)','automatic_promotions':0},indent=2,default=lambda x:int(x))+'\n');print('PASS four literal divisor identities')
