from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];d=json.load(open('campaign-code/theory421/root/pencil-relative-extension-output-v3.json'));R=PolynomialRing(QQ,'w');w=R.gen();K=NumberField(R(cat[49]['coefficient_field']['g_polynomial']),'g',check=False);g=K.gen();S=PolynomialRing(K,'u');u=S.gen();coeff=[sage_eval(s,locals={'g':g})for s in d['polynomial_coefficients']];C=coeff[0]+coeff[2]*u+coeff[4]*u*u+u**3;print('K',time.time()-start,flush=True);base_square=bool((-coeff[0]).is_square());print('C0base_square',base_square,time.time()-start,flush=True);U=K.extension(C,'u');uu=U.gen();n=-U(coeff[0])/uu;print('Ucreated',time.time()-start,flush=True);square=bool(n.is_square());print('NormsquareLcriterion',square,time.time()-start,flush=True)
assert square and not base_square
ss=n.sqrt();aa=(-U(coeff[4])-uu)/2
rows=[]
for sg in [1,-1]:
 rr=(-aa+sg*ss)/2
 for divu in [False,True]:
  value=rr/uu if divu else rr;ok=bool(value.is_square());rows.append(dict(norm_root_sign=sg,divide_by_u=divu,square=ok,value=str(value),square_root=str(value.sqrt())if ok else None));print('squarecriterion',sg,divu,ok,time.time()-start,flush=True)
degree=192 if any(r['square']for r in rows)else 384
out=dict(schema='Theory423ConicRetainedSecondRootDegree-v3',status='PASS',K_degree=16,cubic=str(C),norm_square_root_inK_u=str(ss),square_tests=rows,absolute_two_root_degree=degree,relative_second_root_degree=degree//96,argument='Letu=h1², L=K(u)(h1),M=L(sqrtDelta). Theothercubic_rootsv,w satisfy v+w=-C2-u=2a andvw=n. An element -v ofM isasquareiff oneof(-a±sqrt(n))/2isasquareinL. SinceL=K(u)(sqrtu), thisholdsiff thatvalueorvalue/uisasquareinK(u). Exactfourtestsdecidebothsignswithoutchoosinganotherunmarkedplace.421retainedphaseexclusions identifyh2²=-vwithv≠u;422ensuresM/Lquadratic.',retained_place_guard='This determinesfielddegreeforbothremainingcubic squaredroots andtheir square-root signs. Explicitretainedembedding maps andconicintersectioncoordinatesstillrequired.',remaining='Actualconicsubresultants and14coefficientpencilideal, originalcompact18/84/134andperiodcomparisons.',automatic_promotions=0,seconds=time.time()-start)
(D/'conic-second-extension-output-v3.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS degree',degree)
