from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
D=Path(__file__).parent;z=json.load(open(D/'work2-secondary-branch-v1.json'));P=PolynomialRing(QQ,'t');t=P.gen();R=P(z['radius']);period=vector(P,[P(q)for q in z['full85_periods']]);lo=QQ(967600)/347;hi=QQ(z['exact_KKT_interval'][1]);ys=[vector(QQ,z['dual'])for z in json.load(gzip.open('campaign-code/theory401/integral-history/work2-primary-2800-v1.json.gz','rt'))['solved_sectors']]
sectors=[list(n)for n in product(*z['all_boxes'])if sum(n[:81])==0];cert=[]
for nn in sectors:
 choices=[]
 for y in ys:
  gap=y*(period-vector(QQ,nn))-R
  if gap(lo)>=0 and gap(2800)>=0:
   cap=min(hi,-gap[0]/gap[1])if gap[1]<0 else hi
   choices.append((cap,gap,y))
 if not choices:
  # At the switch use a norm-one dual from an exact changed receiver LP.
  s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns)
  from fractions import Fraction
  sol=ns['M']['exact_sector']([Fraction(str(q(lo)-nn[i]))for i,q in enumerate(period)],[Fraction(1)+Fraction(i%3,5)for i in range(324)],True);y=vector(QQ,sol['dual']);gap=y*(period-vector(QQ,nn))-R;assert gap(lo)>=0;cap=min(hi,-gap[0]/gap[1])if gap[1]<0 else hi;choices.append((cap,gap,y));ys.append(y)
 cap,gap,y=max(choices,key=lambda r:r[0]);cert.append({'integer_periods':nn,'dual':list(map(str,y)),'gap':str(gap),'right_valid_until':str(cap)})
end=min(QQ(q['right_valid_until'])for q in cert);assert end>=2800;E=P(z['energy']);gaps=z['all80_supporting_secondary_gaps'];assert all(min(P(q['gap'])(lo),P(q['gap'])(end))>0 for q in gaps)
# The81primary sectors at2800 are the only possible secondary ties if all others have strict dual gaps.
raw=json.load(gzip.open('campaign-code/theory401/integral-history/work2-all2800-v1.json.gz','rt'));primary={tuple(r['integer_periods'])for r in raw['all_secondary_results']};strict=[]
for q in cert:
 if tuple(q['integer_periods'])not in primary:
  f=P(q['gap']);strict.append(min(f(lo),f(end)))
# On the left endpoint the old sector may tie primary; compare actual old minimum explicitly.
wall=z['wall_comparison'];assert QQ(wall['difference_new_minus_old'])<0
out={'schema':'Theory402Work2CertifiedSecondarySubinterval-v1','global_primary_interval':[str(lo),str(end)],'radius':str(R),'full_fixed_sector_KKT_interval':z['exact_KKT_interval'],'all_sector_dual_cover':cert,'all80_secondary_gaps_positive':True,'nonprimary_strict_endpoint_min':str(min(strict)),'old_sector_at_switch':wall,'next_global_certificate_event':[q for q in cert if QQ(q['right_valid_until'])==end],'guards':['If a nonprimary lower bound vanishes at an endpoint, it certifies radius only; the actual corresponding secondary minimizer must be checked before global secondary uniqueness at that endpoint.','KKT branch interval is exact; a limiting dual-certificate event alone is not a proved trueprimaryphase switch.','The full324 minimizer and ordered CM polynomial are inwork2-secondary-branch-v1.json.'],'automatic_promotions':0};(D/'work2-secondary-global-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('DONEglobalinterval',lo,end,float(end),'outsideprimary min',min(strict),flush=True)
