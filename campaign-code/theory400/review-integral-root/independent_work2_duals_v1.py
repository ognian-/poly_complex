from sage.all import *
from pathlib import Path
import json,gzip,sys,os
os.chdir('/home/ogi-agent/github/poly_complex');D=Path('campaign-code/theory400/review-integral-root');sys.dont_write_bytecode=True;sys.path.insert(0,str(Path('apoly').resolve()));import theory348_integral as C
load=lambda p:json.load(gzip.open(p,'rt')if p.endswith('.gz')else open(p));cycles=[C.boundary(4,{v:1},C.COMPLETED)for v in range(81)]+[C.coordinate_inclusion(3,{I:1})for I in C.AXIS_SETS[3]];A=matrix(QQ,[[c.get(i,0)for i in range(324)]for c in cycles]);rows=list(A.T.pivots());Ar=A.matrix_from_rows(rows);w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w);P=PolynomialRing(QQ,'t');t=P.gen();r=load('campaign-code/theory400/integral-history/work2-next-wall-v1.json');x=vector(P,r['full324']);u=vector(P,[x[i]/w[i]for i in range(324)]);R=P(r['radius']);lo,hi=map(QQ,r['global_interval']);prev=load('campaign-code/theory395/integral-history/work2-all1170-v1.json.gz');win=prev['all_secondary_results'][prev['winner_indices'][0]];n=vector(QQ,win['integer_periods']);period=A*x+n;dp=vector(QQ,[q[1]for q in period]);old={b['index']:b for b in prev['all_secondary_results']};E=u*u
for gap in r['all80_energy_gaps']:
 b=old[gap['index']];uv=vector(QQ,b['scaled_minimizer']);bl=vector(QQ,b['equality_multipliers']);gr=2*uv+B.T*bl;mus=[-sg*gr[i]for i,sg in b['active_bounds']];assert all(q>=0 for q in mus);lower=P(QQ(b['energy']))-(t-1170)*(sum(bl[k]*dp[i]for k,i in enumerate(rows))+sum(mus)*R[1]);assert lower==P(gap['lower']);assert lower-E==P(gap['gap']);assert P(gap['gap'])[2]<=0
for ex in r['all162_exclusions']:
 yy=vector(QQ,ex['dual']);assert sum(abs(q)*v for q,v in zip(yy*A,w))<=1;pp=vector(QQ,ex['integer_periods']);gap=yy*(period-pp)-R;assert gap==P(ex['gap'])and min(gap(lo),gap(hi))>0
# Full 243 sector coverage uses exact inherited boxes; no claim beyond first new integer.
out=dict(schema='Theory400IndependentWork2DualReview-v1',secondary_affine_support_reconstructions=80,primary_unit_dual_exclusions=162,all_pass=True,automatic_promotions=0)
(D/'independent-work2-duals-results-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(out)
