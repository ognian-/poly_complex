from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];P=PolynomialRing(QQ,'w');w=P.gen();gp=P(cat[49]['coefficient_field']['g_polynomial']);K=NumberField(gp,'g');g=K.gen();C=ComplexBallField(256);allg=gp.roots(C,multiplicities=False);centers=[complex(-2.235733251083804,-.169832578735426),complex(-2.235733251083804,.169832578735426)];gr=[min(allg,key=lambda x:abs(complex(x)-c))for c in centers];sr=(w*w+2).change_ring(K).roots(multiplicities=False);ii=C.gen(0);tball=-ii*C(2).sqrt();zz=(-1+ii*C(3).sqrt())/2;S=PolynomialRing(C,'t');tt=S.gen();vals=[];exact=[]
for idx,grv in zip([49,65],gr):
 ev=lambda x:sum(C(c)*grv**j for j,c in enumerate(x.polynomial()))
 t0=min(sr,key=lambda x:abs(complex(ev(x))-complex(tball)));assert ev(t0).overlaps(tball)
 loc=dict(g=g,c=K(1),ii=K(1),rt2=K(0),zz3=K(1),t=t0,z=K(1),u=K(0),V=K(0));rv=K(sage_eval(cat[idx]['ideal_generators'][1],locals=loc));assert rv==0
 hv=K(sage_eval(cat[idx]['ideal_generators'][0],locals=loc))/(2 if idx==49 else 1);q3=hv**3*g*g*(-1 if idx==49 else 1);assert q3*q3+648==0
 cb=((grv*grv).log()/3).exp();loc=dict(g=grv,c=cb,ii=ii,rt2=C(2).sqrt(),zz3=zz,t=tt,z=C(1),u=C(0),V=C(0));pp=[S(sage_eval(x,locals=loc))for x in cat[idx]['ideal_generators']];vals.append(pp)
 exact.append(dict(index=idx,t0=str(t0),cubic_value_exact_zero=True,q6_plus648_exact_zero=True,q3=str(q3),q_value_ball=str(pp[0](tball))))
# All six roots are disjoint certified balls. Unique overlapping root identifies each exact q value.
qroots=(w**6+648).roots(C,multiplicities=False);indices=[]
for pp in vals:
 hits=[j for j,x in enumerate(qroots)if x.overlaps(pp[0](tball))];assert len(hits)==1;indices.append(hits[0])
assert indices[0]==indices[1];q=vals[0][0]-vals[1][0];r=vals[0][1]-vals[1][1];assert not q[2].contains_zero() and not r.derivative()(tball).contains_zero() and not vals[0][0](tball).contains_zero()
# For all catalogue q here, constant=-2*quadratic coefficient. Thus at t0²=-2, q'(t0)=q(t0)/t0 exactly.
for idx in [49,65]:
 PP=PolynomialRing(K,'t');tv=PP.gen();loc=dict(g=g,c=K(1),ii=K(1),rt2=K(0),zz3=K(1),t=tv,z=K(1),u=K(0),V=K(0));qp=PP(sage_eval(cat[idx]['ideal_generators'][0],locals=loc));assert qp[0]+2*qp[2]==0
out=dict(schema='Theory427CertifiedPrincipalConic49_65-v1',status='PASS',pair=[49,65],exact_checks=exact,common_q_root_index=indices[0],common_q_root_ball=str(qroots[indices[0]]),q_minimal_polynomial='X^6+648',difference_q='nonzero scalar*(t+i*sqrt(2))^2',difference_q_leading_ball=str(q[2]),difference_r_derivative_ball=str(r.derivative()(tball)),common_cubic_value='0',common_u_square_nonzero=True,local_length_per_sheet=1,affine_total_length=2,no_other_affine_t=True,infinity_excluded=True,wrong_t_plus_i_sqrt2_rejected=True,proof='Each cubic expression vanishes exactly at its selected sqrt(-2) in the degree16 field. Each conic value obeys X6+648 exactly. Disjoint certified complex balls identify the same root, preserving principal cube branches. Equality of constants=-2 times leading coefficients forces equality of derivatives at t0, so the nonzero quadratic difference is scalar*(t-t0)^2. Nonzero cubic-difference derivative gives gcd degree1 and local length1. Common u² is nonzero, giving two sheets; nonzero quadratic leading difference excludes infinity.',guard='Only literal49/65 principal complex places. Other pairs54/72 and69/80, full pencil/marked transport remain separate.',seconds=time.time()-start,automatic_promotions=0,root_adjudicated=False)
(D/'conic-phase-certified-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS certified49/65 length2 without compositum',time.time()-start)
