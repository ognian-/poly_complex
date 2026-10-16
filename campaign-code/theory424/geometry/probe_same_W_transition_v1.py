from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('r','v','u','s'));r,v,u,s=R.gens();K=R.fraction_field();tr=u/r;tv=s/v;rows=[]
for m in [2,3,4]:
 fr=v-tr**m;gr=s-v*tr;fv=v-tv**m;gv=u-r*tv;S=sum(tv**(m-1-j)*tr**j for j in range(m));T1=matrix(K,[[1,0],[-S/v,-r/v]]);T2=matrix(K,[[-r/v]]);dr1=matrix(K,[[fr,gr]]);dv1=matrix(K,[[fv,gv]]);dr2=matrix(K,[[-gr],[fr]]);dv2=matrix(K,[[-gv],[fv]]);assert dr1*T1==dv1 and dr2*T2==T1*dv2 and T1.det()==-r/v
 bad=matrix(K,[[1,0],[-S/v,r/v]]);assert dr1*bad!=dv1
 rows.append(dict(m=m,actual_stalk=m in [2,3],matrix=[list(map(str,z))for z in T1],inverse=[list(map(str,z))for z in T1.inverse()],degree2=str(T2[0,0]),f_r=str(fr),g_r=str(gr),f_v=str(fv),g_v=str(gv),exact_chain_isomorphism=True,wrong_orientation_rejected=True))
out=dict(schema='Theory424SameWDoubleOverlap-v1',status='PASS',receiver='Actual completed six A2/A3 normalization stalks, r and v inverted',rows=rows,determinant_transition='-r/v',Atiyah_logarithmic_transition='dlog(-r/v)=dr/r-dv/v',Ext_transition='The Hom complex of the regular Koszul complex has zero differential on B. Ext^0=B, Ext^1=B^2 with contragredient transition T1, and Ext^2=B with determinant transition -r/v under the stated map orientation.',guard='These actual completed double-overlap maps are not an algebraic global cover or the omitted conductor/eight-doublepoint cocycle. Full global Ext,d2, all16 reduced-semiregularity directions remain.',automatic_promotions=0)
(D/'same-W-transition-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual determinant transition -r/v')
