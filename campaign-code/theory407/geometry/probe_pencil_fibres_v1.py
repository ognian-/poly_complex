from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;src=json.load(open('campaign-code/theory406/geometry/conic-jacobian-output-v1.json'));F=GF(4177);R=PolynomialRing(F,'lam');lam=R.gen();rows=[]
for r in src['rows']:
 I=R(r['I']);J=R(r['J']);assert I.valuation(lam)==8 and J.valuation(lam)==12
 ii=I//lam**8;jj=J//lam**12;dd=4*ii**3-jj**2;assert ii.gcd(dd)==1 and ii.degree()==8 and jj.degree()==12 and dd.degree()==22
 ff=[{'factor':str(f),'degree':int(f.degree()),'multiplicity':int(n),'Kodaira':'I'+str(n),'c4_valuation':0}for f,n in dd.factor()]
 inf=24-dd.degree();assert inf==2
 rows.append({'pair':r['pair'],'minimal_I':str(ii),'minimal_J':str(jj),'minimal_discriminant_up_to_unit':str(dd),'removed_artifact':'Original determinant quartic has I divisiblelambda8,J divisiblelambda12; x=lambda4 X,y=lambda6 Y removeslambda24 discriminant.','lambda0_smooth':bool(dd(0)),'finite_fibres':ff,'infinity_type':'I2','geometric_fibre_counts':{'I1':sum(x['degree']for x in ff if x['multiplicity']==1),'I2':sum(x['degree']for x in ff if x['multiplicity']==2)+1},'Euler_sum':sum(x['degree']*x['multiplicity']for x in ff)+2,'root_lattice_rank':sum(x['degree']*(x['multiplicity']-1)for x in ff)+1})
 assert rows[-1]['geometric_fibre_counts']=={'I1':10,'I2':7} and rows[-1]['Euler_sum']==24
 # independent rational j valuation check incl infinity.
 assert (6912*ii**3/dd).denominator().degree()==22
out={'schema':'Theory407ConicJacobianSingularFibres-v1','field':'F4177, literal compatible ordered section reductions','rows':rows,'authority':'Exact minimal integral Weierstrass invariants and tame multiplicative Tate criterion at p4177. Characteristiczero section/index not inferred.','hostile':'Unscaled determinant would falsely call lambda0 a discriminant24 fibre; minimal model proveslambda0 smooth.','jacobian_not_torsor':'Jacobian fibre types alone do not supply rational point/index of the original genusone torsor.','characteristic_zero_transfer_guard':'Exact characteristiczero coefficient embedding and valuation comparison required before promoting the full fibre configuration there.','automatic_promotions':0}
(D/'pencil-fibres-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS three changed pencils: 7I2+10I1, lambda0 smooth, Euler24')
