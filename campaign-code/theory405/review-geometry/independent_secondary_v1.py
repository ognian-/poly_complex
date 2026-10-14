from sage.all import *
from pathlib import Path
import json, subprocess, sys, hashlib
P=Path(__file__).parent;out={'schema':'Theory405GeometrySecondaryReview-v1','automatic_promotions':0,'checks':{}}
# Exact character traces from the frozen raw counts, including the norm character alignment.
src=json.load(open('campaign-code/theory405/geometry/cm19-donors-output-v1.json'));E=CyclotomicField(19);z=E.gen();p=src['prime'];g1=GF(p).multiplicative_generator();F2=GF(p*p,'b');g2=F2.multiplicative_generator();r=int(discrete_log(GF(p)(g2**(p+1)),g1))%19
assert r==src['character_relabel'];rows=[]
for row in src['rows']:
 assert row['lambda']%p not in [0,1]
 assert sum(row['counts'][0])==p-3 and sum(row['counts'][1])==p*p-3
 tr=-sum(E(c)*z**j for j,c in enumerate(row['counts'][0]));tr2=-sum(E(c)*z**(r*j)for j,c in enumerate(row['counts'][1]));det=(tr**2-tr2)/2
 disc=tr**2-4*det;ratio=tr**2/det
 assert not disc.is_square() and not ratio.is_integral()
 rows.append({'lambda':row['lambda'],'nonsquare_discriminant':True,'nonintegral_ratio':True,'denominator':int(ratio.denominator())})
out['checks']['CM19']={'status':'PASS','character_alignment':r,'rows':rows,'raw_point_counts_independently_recounted':False,'proof':'If an eigenvalue enters E after a positive power, quadratic conjugation forces eigenvalue ratio to be a root of unity; then trace^2/determinant is integral. The exact nonintegrality and nonsquare discriminate exclude this specified E-linear rank-one factor at the three good-reduction fibres.'}
# Chern polynomial computed by log Chern formula rather than the producer's closed exponential substitution.
R=PowerSeriesRing(QQ,'t',default_prec=8);t=R.gen();src=json.load(open('campaign-code/theory405/geometry/CM15-picard-output-v1.json'));vals=[]
for row in src['rows']:
 rank=row['rank'];m=row['theta_twist'];logc=R(0)
 for k in range(1,8):
  ch=rank*QQ(m)**k/factorial(k)-QQ(m)**(k-1)/factorial(k-1)
  logc+=(-1)**(k-1)*factorial(k-1)*ch*t**k
 c=logc.exp();assert str(c[5])==row['c5_theta_power_coefficient'];vals.append(str(c[5]))
assert all(not any(15-a in s['support']for a in s['support']) for s in src['exceptional_support_checks'])
out['checks']['CM15']={'status':'PASS','c5_coefficients':vals,'all_12_exceptional_supports_lack_inverse_pair':True,'cohomology_only':True}
# Laurent constant coefficient reconstruction of the angular derivative Gram.
L=LaurentPolynomialRing(QQ,'w');w=L.gen();r=QQ(1)/4;density=4*(1+r*r+r*(w+w**-1))/(1-r*r)
H=matrix(QQ,5,lambda i,j:i*j*(density*w**(j-i))[0]);assert H.rank()==4
src=json.load(open('campaign-code/theory405/geometry/moment-output-v1.json'));assert H==matrix(QQ,src['theta_derivative_Gram_normalized_uniform_measure'])
assert all(H[1:k,1:k].det()>0 for k in range(2,6))
out['checks']['moment']={'status':'PASS','method':'Change to Blaschke image angle and exact Laurent constant terms; two-cover factor retained.','Gram':[[str(x)for x in row]for row in H.rows()],'kernel_dimension':1,'physical_response_identification':False}
# Strict separately callable Hermitian service controls. No producer module imported.
service='campaign-code/theory405/geometry/hermitian_half_service_v1.py';base={'schema':'Theory405HermitianHalfInput-v1','receiver':'F729-H28-G56-H98-M12M23-M12M23M12-v1','denominator':2,'numerator_coefficients':[1,0]};tests=[]
for nm,patch,ok in [('zero',{'numerator_coefficients':[0,0]},True),('negative changed',{'numerator_coefficients':[-3,4]},True),('odd b',{'numerator_coefficients':[2,3]},False),('boolean a',{'numerator_coefficients':[True,0]},False),('too large',{'numerator_coefficients':[1000001,0]},False),('bad denominator',{'denominator':4},False),('wrong receiver',{'receiver':'other'},False),('extra key',{'extra':1},False)]:
 d=dict(base);d.update(patch);res=subprocess.run(['python3',service],input=json.dumps(d),text=True,capture_output=True);v=json.loads(res.stdout);assert (v['status']=='checked')==ok and res.returncode==(0 if ok else 2)
 if ok:
  a,b=d['numerator_coefficients'];assert v['Rosati_composition_scalar']==9*a*a-3*a*b+15*b*b
 tests.append({'case':nm,'expected_success':ok,'status':v['status'],'exit':res.returncode})
raw=json.dumps(base)[:-1]+',"denominator": 2}';res=subprocess.run(['python3',service],input=raw,text=True,capture_output=True);assert res.returncode==2 and 'duplicate' in json.loads(res.stdout)['reason'];tests.append({'case':'duplicate key','status':'rejected','exit':2})
out['checks']['service']={'status':'PASS','cases':tests}
P.joinpath('independent-secondary-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':'PASS','checks':list(out['checks'])}))
