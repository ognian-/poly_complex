from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('r','v','u','s'));r,v,u,s=R.gens();K=R.fraction_field();w=r+v;tr=u/r;tv=s/v;tw=(u+s)/w;rows=[]
for m in [2,3,4]:
 div=lambda a,b:sum(a**(m-1-j)*b**j for j in range(m))
 drv=matrix(K,[[1,0],[-div(tv,tr)/v,-r/v]])
 dvw=matrix(K,[[1,0],[-div(tw,tv)/w,v/w]])
 drw=matrix(K,[[1,0],[-div(tw,tr)/w,-r/w]])
 ideals=[(v-tr**m,s-v*tr),(v-tv**m,u-r*tv),(v-tw**m,u-r*tw)]
 for (a,b,T) in [(0,1,drv),(1,2,dvw),(0,2,drw)]:
  da=matrix(K,[ideals[a]]);db=matrix(K,[ideals[b]]);assert da*T==db
  ka=matrix(K,[[-ideals[a][1]],[ideals[a][0]]]);kb=matrix(K,[[-ideals[b][1]],[ideals[b][0]]]);assert ka*T.det()==T*kb
 assert drv*dvw==drw
 assert dvw.T*drv.T==drw.T # precomposition reverses chain-map composition.
 derivative_checks=[]
 for x in [r,v,u,s]:
  diff=lambda A:A.apply_map(lambda z:z.derivative(x))
  assert diff(drv)*dvw+drv*diff(dvw)==diff(drw)
  assert drv.det().derivative(x)/drv.det()+dvw.det().derivative(x)/dvw.det()==drw.det().derivative(x)/drw.det()
  derivative_checks.append(str(x))
 bad=matrix(K,dvw);bad[1,1]=-bad[1,1];assert drv*bad!=drw
 rows.append(dict(m=m,actual_stalk=m in [2,3],third_coordinate=str(tw),third_regular_sequence=list(map(str,ideals[2])),r_from_v=[list(map(str,z))for z in drv],v_from_w=[list(map(str,z))for z in dvw],r_from_w=[list(map(str,z))for z in drw],triple_chain_identity=True,triple_Hom_precomposition=True,determinant_cocycle=[str(T.det())for T in [drv,dvw,drw]],Atiyah_derivative_coordinates=derivative_checks,wrong_orientation_rejected=True))
out=dict(schema='Theory425SameWActualPunctureTriple-v1',status='PASS',receiver='Same actual completed A2/A3 normalization-pushforward charts; D(r),D(v),D(r+v) on the existing affine puncture',rows=rows,coverage='D(r) union D(v) union D(r+v)=complement V(r,v). On normalization v=t^m this omits r=t=0, the conductor point. The third chart improves overlap coherence without adding the missing conductor.',source_application='2609.34830 common-coordinate frame compatibility is implemented on the actual free Koszul charts. Its globally locally-free foliation theorem does not apply to normalization-pushforward at the conductor.',exact_missing_producer='An algebraic resolution/transition on a chart containing the conductor origin and the actual eight double points, plus its restriction maps to these puncture charts. Without it Cech global Ext and d2 cannot be formed on a covering of the same object.',remaining='Full algebraic global cover, conductor/eight-doublepoint cocycles, global Ext/d2, marked Atiyah trace and all16 reduced-semiregularity directions remain.',root_adjudicated=False,automatic_promotions=0)
(D/'same-W-triple-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual puncture triples')
