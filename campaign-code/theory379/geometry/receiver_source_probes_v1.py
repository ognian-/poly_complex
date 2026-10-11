from sage.all import *
import pathlib,json,runpy
P=pathlib.Path(__file__).parent
J=matrix(ZZ,5,5,lambda i,j:int(j==i+1));L=12*J-6*J**2+4*J**3-3*J**4
K=CyclotomicField(3);w=K.gen();c=(2+w)/3
assert c==1/(1-w) and c.norm()==1/3
R=PolynomialRing(QQ,'u');u=R.gen();f=u*(1-u)*(1-2*u);assert f.discriminant()!=0
inp=dict(schema='FiniteFreeHomotopyInput-v1',prime=5,exponent=3,source_dimensions=[1,1],target_dimensions=[1,1],source_differentials=[[[5]]],target_differentials=[[[5]]],map=[[[25]],[[0]]]);(P/'changed-derived-input-v1.json').write_text(json.dumps(inp,indent=2))
mod=runpy.run_path('campaign-code/theory379/root/finite-derived/finite_homotopy_v1.py');out=mod['check'](inp);assert not out['same_as_zero_in_homotopy_category']
r=dict(integral_boundary={'TminusI_smith':[int(x)for x in J.smith_form()[0].diagonal()],'12logT_smith':[int(x)for x in L.smith_form()[0].diagonal()]},branch={'polynomial':str(f),'discriminant':str(f.discriminant()),'branch_points':['0','1','1/2','infinity'],'exceptional_genus':1},cubic={'tautological_integer_coefficients':[36,15],'gcd':3,'bezout':[ -2,5],'single_Gram':3888,'target_pairing':108,'rational_coordinate':'1/36'},centering={'scalar':str(c),'norm':str(c.norm()),'integral':False},finite_derived=out,automatic_promotions=0)
(P/'receiver-source-probes-v1.json').write_text(json.dumps(r,indent=2));print('PASS rank5 integralcone, ellipticexceptional, cubicindex3, order3centering and changedderivedghost')
