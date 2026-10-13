from pathlib import Path
from sage.all import *
from fractions import Fraction as Q
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text().replace('1e-7','1e-10').replace("'ftol':1e-12","'ftol':1e-14");ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*matrix.diagonal(w)
r=json.load(open(D/'work2-next-wall-v1.json'));p=r['phase_polyhedron']['changed_independent_phase'][0];pp=vector(QQ,p['full85_periods']);xx=vector(QQ,p['full324_minimizer']);R=QQ(p['radius']);u=vector(QQ,[xx[i]/w[i]for i in range(324)]);y=vector(QQ,r['phase_polyhedron']['primary_dual']);old=json.load(gzip.open('campaign-code/theory395/integral-history/work2-all1170-v1.json.gz','rt'));orig=json.load(gzip.open('campaign-code/theory394/integral-history/work2-primary-1170-v1.json.gz','rt'));win=old['all_secondary_results'][old['winner_indices'][0]];n=vector(QQ,win['integer_periods']);p0=vector(QQ,orig['periods']);R0=QQ(orig['feasible_radius']);E=u*u;gaps=[]
for b in old['all_secondary_results']:
 if b['index']==win['index']:continue
 uv=vector(QQ,b['scaled_minimizer']);lm=vector(QQ,b['equality_multipliers']);gr=2*uv+B.transpose()*lm;mus=[-sg*gr[i]for i,sg in b['active_bounds']];lb=QQ(b['energy'])-sum(lm[k]*(pp[i]-p0[i])for k,i in enumerate(rows))-sum(mus)*(R-R0);assert lb>E;gaps.append(str(lb-E))
exc=[]
for b in r['all162_exclusions']:
 yy=vector(QQ,b['dual']);gap=yy*(pp-vector(QQ,b['integer_periods']))-R;assert gap>0;exc.append(str(gap))
glob=json.load(gzip.open('campaign-code/theory393/integral-history/work2-global-interval-v1.json.gz','rt'))
for i,box in enumerate(glob['integer_boxes']):
 bound=sum(abs(A[i,j])*w[j]for j in range(324))/18
 assert set(range(ceil(pp[i]-bound),floor(pp[i]+bound)+1)).issubset(box)
(D/'work2-independent-phase-v1.json').write_text(json.dumps(dict(schema='Theory396IndependentPhaseGlobalCertificate-v1',all80gaps=gaps,all162gaps=exc,phase=p,global_unique=True,automatic_promotions=0),indent=2)+'\n')
# Exact changedpostwallretainedsector QP via inheritedchecker onnewinput (new execution).
P=PolynomialRing(QQ,'t');t=P.gen();oldx=vector(P,[P(x)for x in r['full324']]);sectorperiod=A*oldx+n;qq=ceil(QQ(r['global_interval'][1]));rr=P(r['radius'])(qq);trial=ns['metric']([Q(str(a(qq)))-int(b)for a,b in zip(sectorperiod,n)],[Q(str(z)) for z in w],rr,{i:Q(str(a(qq)))for i,a in enumerate(oldx)if a(qq)})
newact=set(map(tuple,trial['active_bounds']));oldact=set(map(tuple,json.load(open('campaign-code/theory395/integral-history/work2-new-chamber-v1.json'))['active_bounds']));assert newact!=oldact
out=dict(schema='Theory396Work2Changed84PhaseAndPostwallPivot-v1',test=1,changed_independent_phase_global_unique=True,all80_secondary_gaps=gaps,all162_primary_gaps=exc,full85periods=p['full85_periods'],full324minimizer=p['full324_minimizer'],postwall_t=str(qq),postwall_secondary=trial,postwall_active_added=sorted(newact-oldact),postwall_active_removed=sorted(oldact-newact),guard='Theindependentphaseexamplehasglobaluniqueprimary/secondaryproofintheoriginal243sectorcover. Thepostwallpointisnewexactretained-sectorQP; allothersectorsecondaryoptimaatthatnewpointanditsnextchamberarenotclaimeduntilseparatelycertified.',automatic_promotions=0)
(D/'work2-phase-pivot-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,default=str)+'\n');print('globalindependentphase;postwall',qq,'added',newact-oldact,'removed',oldact-newact)
