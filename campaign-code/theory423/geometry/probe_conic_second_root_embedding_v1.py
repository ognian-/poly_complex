from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];d=json.load(open('campaign-code/theory421/root/pencil-relative-extension-output-v3.json'));R=PolynomialRing(QQ,'w');w=R.gen();K=NumberField(R(cat[49]['coefficient_field']['g_polynomial']),'g',check=False);g=K.gen();S=PolynomialRing(K,'u');u=S.gen();coeff=[sage_eval(s,locals={'g':g})for s in d['polynomial_coefficients']];C=coeff[0]+coeff[2]*u+coeff[4]*u*u+u**3;print('K',time.time()-start,flush=True);base_square=bool((-coeff[0]).is_square());print('C0base_square',base_square,time.time()-start,flush=True);U=K.extension(C,'u');uu=U.gen();n=-U(coeff[0])/uu;print('Ucreated',time.time()-start,flush=True);square=bool(n.is_square());print('NormsquareLcriterion',square,time.time()-start,flush=True)
saved=json.load(open(D/'conic-second-extension-output-v3.json'));sr=next(r for r in saved['square_tests']if r['square']);RR=U(sr['square_root']);delta=U(C.discriminant());cp=U(C.derivative()(uu));P=PolynomialRing(U,'d');dd=P.gen();M=P.quotient(dd*dd-delta,'d');dd=M.gen();candidate=M(RR)-dd/(4*RR*cp)
assert candidate**2==(-U(coeff[4])-uu)/(-2)-dd/(2*cp)
f=R(cat[49]['coefficient_field']['g_polynomial']);assert f(candidate)==0
CB=ComplexBallField(256);roots=sorted(f.roots(QQbar,multiplicities=False),key=lambda a:(a.real(),a.imag()));gball=CB(roots[0]);hball=CB(roots[1]);target=CB(roots[2]);uball=hball*hball
coev=lambda a:sum((CB(v)*gball**i for i,v in enumerate(K(a).list())),CB(0))
uev=lambda a:sum((coev(v)*uball**i for i,v in enumerate(U(a).list())),CB(0))
rball=uev(RR);dball=uev(delta).sqrt();cpball=uev(cp);cands=[]
for es in [1,-1]:
 for ds in [1,-1]:
  vv=es*(rball-ds*dball/(4*rball*cpball));matches=[i for i,r in enumerate(roots)if vv.overlaps(CB(r))];cands.append(dict(root_sign=es,discriminant_sign=ds,ball=str(vv),matching_original_root_indices=matches))
chosen=[r for r in cands if r['matching_original_root_indices']==[2]];assert len(chosen)==1,cands
out=dict(schema='Theory423ConicRetainedSecondRootEmbedding-v1',status='PASS',absolute_joint_degree=192,exact_formula='h2=epsilon*(R−eta*d/(4*R*Cprime(u))),u=h1²,d²=disc(C)',R=str(RR),discriminant=str(delta),Cprime=str(cp),exact_full_original_polynomial_zero=True,original_g_place=0,original_h1_place=1,original_h2_place=2,chosen=chosen[0],all_sign_candidates=cands,precision_bits=256,embedding_certificate='Exactoriginalpolynomialannihilation plusuniqueintersectionwithdisjoint256bitQQbarrootisolatingballs; no numericalequalitypromotion.',remaining='Adjoinactualprincipal c cuberootsandcyclotomicconstants, compute originalconicintersection/subresultantsand14coefficientpencilideal.',automatic_promotions=0,seconds=time.time()-start)
(D/'conic-second-root-embedding-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS retainedroot2field192',time.time()-start)
