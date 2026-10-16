from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];P=PolynomialRing(QQ,'w');w=P.gen();gp=P(cat[49]['coefficient_field']['g_polynomial']);K=NumberField(gp,'g');g=K.gen();CB=ComplexBallField(256);roots=gp.roots(CB,multiplicities=False);centers=[complex(-2.235733251083804,-.169832578735426),complex(-2.235733251083804,.169832578735426)];gr=[min(roots,key=lambda x:abs(complex(x)-c))for c in centers];sr=(w*w+2).change_ring(K).roots(multiplicities=False)
rows=[]
for idx,grv in zip([49,65],gr):
 ev=lambda x:sum(CB(c)*grv**j for j,c in enumerate(x.polynomial()))
 t0=min(sr,key=lambda x:abs(complex(ev(x))-complex(0,-sqrt(2.))))
 # cubic expression coefficient ii stripped: square will recover the full B value.
 loc=dict(g=g,c=K(1),ii=K(1),rt2=K(0),zz3=K(0),t=t0,z=K(1),u=K(0),V=K(0));rv=K(sage_eval(cat[idx]['ideal_generators'][1],locals=loc));r2=rv*rv*(-1 if idx==65 else 1);mp=r2.minpoly();print('r2',idx,'degree',mp.degree(),str(mp),time.time()-start,flush=True)
 # q=c*phase*H, phase zeta3 or 1+zeta3: their cubes are1 or-1.
 loc.update(zz3=K(1));qv=K(sage_eval(cat[idx]['ideal_generators'][0],locals=loc))/(2 if idx==49 else 1);q3=qv**3*g*g*(-1 if idx==49 else 1);qm=q3.minpoly();print('q3',idx,'degree',qm.degree(),str(qm),time.time()-start,flush=True)
 rows.append(dict(index=idx,t0=str(t0),r2=str(r2),r2_minpoly=str(mp),q3=str(q3),q3_minpoly=str(qm),r2_ball=str(ev(r2)),q3_ball=str(ev(q3))))
assert rows[0]['r2_minpoly']==rows[1]['r2_minpoly'];assert rows[0]['q3_minpoly']==rows[1]['q3_minpoly']
out=dict(schema='Theory427ConicReducedPhaseInvariants-v1',status='PASS-POWER-INVARIANTS',rows=rows,seconds=time.time()-start,automatic_promotions=0,remaining='Certify selected equal powers select same root and retained sign/cube phase; then local common-root uniqueness.' )
(D/'conic-smallphase-stage-v1.json').write_text(json.dumps(out,indent=2)+'\n')
