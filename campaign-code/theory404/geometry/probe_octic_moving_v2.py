from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;Q=PolynomialRing(QQ,'om');K=NumberField(Q.gen()**2+2,'om');om=K.gen();R=PowerSeriesRing(K,'u',default_prec=9);u=R.gen();src=json.load(open('campaign-code/theory403/geometry/octic-isogeny-output-v1.json'));v=R(src['subgroup_x_jet6'].replace('s','u').split('+ O(')[0]);a=R(8);b=8*(1+u)
# MakeonefurtherNewtonstep to precision8,not merelyreplayoldjet.
f=lambda v:3*v**4+32*v**3+48*(1+u)*v*v-64*(1+u)**2
v=v-f(v)/(12*v**3+96*v*v+96*(1+u)*v)
assert f(v).valuation()>=9
# Actualnormalized2isogenyandVélu3quotient.
a2=-2*a;b2=a*a-4*b;w=v+a+b/v
# w isxcoordinateofimageorder3point. VerifydivisionpolynomialofE2.
assert (3*w**4+4*a2*w**3+6*b2*w*w-b2*b2).valuation()>=9
t=6*w*w+4*a2*w+2*b2;ww=10*w**3+8*a2*w*w+6*b2*w
A4=b2-5*t;A6=-4*a2*t-7*ww
# CompareconstantcurvewithactualSage3quotienttofixsignformula.
E=EllipticCurve(K,[0,8,0,8,0]);XX=PolynomialRing(K,'x');xx=XX.gen();E2=EllipticCurve(K,[0,a2[0],0,b2[0],0]);e3=E2.isogeny(xx-K(w[0]));aa=e3.codomain().a_invariants();assert list(map(K,[0,a2[0],0,A4[0],A6[0]]))==list(aa)
bb2=4*a2;bb4=2*A4;bb6=4*A6;bb8=4*a2*A6-A4*A4;disc=-bb2*bb2*bb8-8*bb4**3-27*bb6**2+9*bb2*bb4*bb6;c4=bb2*bb2-24*bb4;j=c4**3/disc
assert j[0]==8000 and j[1]!=0
out={'schema':'Theory404MovingOcticNormalizedQuotient-v1','status':'PASS','actual_source':'E_u:y²=x³+8x²+8(1+u)x;literal403selectedetale3subgroup','selected_v_jet8':str(v),'first_quotient':{'a2':str(a2),'a4':str(b2),'x_map':'x+8+8(1+u)/x','y_map':'y*(1-8(1+u)/x²)'},'three_image_x_jet8':str(w),'normalized_final_a2':str(a2),'normalized_final_a4_jet8':str(A4),'normalized_final_a6_jet8':str(A6),'j_jet8':str(j),'j_origin':str(j[0]),'j_derivative':str(j[1]),'origin_codomain_matches_Sage':True,'quotient_differential':'BothnormalizedVélu maps pullbackdx/y identically; the finalisomorphismtoJ_t must have differentialomega-2 atorigin to recoveralpha.','source_branch_rigidification_not_assumed':True,'full24_class_columns':False,'degree64_resolution':False,'automatic_promotions':0}
(P/'octic-moving-output-v2.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS quotientjet8',j[1])
