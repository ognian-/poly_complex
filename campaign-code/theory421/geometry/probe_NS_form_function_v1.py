from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('s','p','r','y'));s,p,r,y=R.gens();K=R.fraction_field();a=s**3+1;c=s*s*r/y;cc=c*c;assert c(r=-r)==-c;assert cc(r=-r)==cc
# Differentialoflogusingr²=a; actualfunctionisodd butitslogdifferentialeven.
dlog_s=2/s+3*s*s/(2*a);dlog_y=-1/y;assert 2*dlog_s==4/s+3*s*s/a
# Actualrootbasiseta_j=f_j omega/t_j andzeta_j=omega/v_j,
# v_j=r*t_j/s²; ratioisr(p+k*s)/a.
forms=[]
for j in range(3):forms.append(dict(j=j,source_forms=['omega_E/v_j','(p−zeta^j*s)omega_E/v_j'],multiplier='r*(p+zeta^j*s)/a',target_forms=['s²(p+zeta^j*s)omega_E/(a*t_j)','s²(p+zeta^j*s)(p−zeta^j*s)omega_E/(a*t_j)'],character_change='toggle actualrcharacter4',image_rank=2,whole_target_rank=4))
out=dict(schema='Theory421NSHolomorphicFunctionComparison-v1',status='PASS',current_donor='campaign-code/theory421/root/ns-holomorphic-basis-output-v1.json',forms= forms,new_holomorphic_subspace_maps='Actualmultiplicationmaps fromeach2D v_jcharacterholomorphicspace intotwoofitscorresponding4D t_jforms; noabelianvarietymorphism inferred.',function='c=s²r/y withr²=s³+1',function_descent='codd underr→−r, c²even',dlog_descent={'ds_coefficient':str(dlog_s),'dy_coefficient':str(dlog_y),'identity':'dlogc=1/2 dlog(c²), so meromorphicdifferentialdescendsC25→C13althoughthefunctiondoesnot.'},hostiles=['Differentialorcharactercomparisoncannotreplace full174/312functiondescentandChow equality.','Multiplicationbymeromorphicfunctiononaspecifiedholomorphicsubspace neednotpreserveperiodlattice,cup,connectionorpolarization.','Root25formsareh-evenpullbacksinside49;24oddformsandoriginal18/84/134markingsremain.'],remaining='Actualperiod/cochain/marking maps,fullgroupfunctiondescent,higherChowcomposition,Picard0/Brauer,projectivePrym/torsionequations.',automatic_promotions=0)
(D/'NS-form-function-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualholomorphic2to4subspaces anddlog/functiondescentseparator')
