from pathlib import Path
from sage.all import *
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*matrix.diagonal(w);r=json.load(open(D/'work2-next-wall-v1.json'));z=json.load(open(D/'work2-postwall-release-v1.json'))['results'][0];xx=vector(QQ,z['full324_minimizer']);uv=vector(QQ,[xx[i]/w[i]for i in range(324)]);RR=QQ(z['radius']);old=json.load(gzip.open('campaign-code/theory395/integral-history/work2-all1170-v1.json.gz','rt'));orig=json.load(gzip.open('campaign-code/theory394/integral-history/work2-primary-1170-v1.json.gz','rt'));win=old['all_secondary_results'][old['winner_indices'][0]];nn=vector(QQ,win['integer_periods']);pp=A*xx+nn;p0=vector(QQ,orig['periods']);R0=QQ(orig['feasible_radius']);E=uv*uv;gaps=[]
for b in old['all_secondary_results']:
 if b['index']==win['index']:continue
 bv=vector(QQ,b['scaled_minimizer']);lm=vector(QQ,b['equality_multipliers']);gr=2*bv+B.transpose()*lm;mus=[-sg*gr[i]for i,sg in b['active_bounds']];lb=QQ(b['energy'])-sum(lm[k]*(pp[i]-p0[i])for k,i in enumerate(rows))-sum(mus)*(RR-R0);assert lb>E;gaps.append(str(lb-E))
exc=[]
for b in r['all162_exclusions']:
 yy=vector(QQ,b['dual']);gap=yy*(pp-vector(QQ,b['integer_periods']))-RR;assert gap>0;exc.append(str(gap))
y=vector(QQ,r['phase_polyhedron']['primary_dual']);assert y*(pp-nn)==RR and sum(abs(a)*b for a,b in zip(y*A,w))==1
out=dict(schema='Theory396Work2PostwallGlobalWinner-v1',test=1,t=z['t'],released_coordinate=z['removed'],all80_secondary_gaps=gaps,all162_primary_gaps=exc,all85periods=list(map(str,pp)),global_radius=str(RR),global_secondary_energy=str(E),full324_minimizer=z['full324_minimizer'],endpoint='actualpostwallexactpoint; thenewintervalKKTbranchanditsnexteventremain',automatic_promotions=0)
(D/'work2-postwall-global-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('postwallglobalwinner',z['t'],'release',z['removed'])
