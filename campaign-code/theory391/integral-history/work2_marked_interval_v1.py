from pathlib import Path
from fractions import Fraction as Q
import json,gzip
from sage.all import matrix,vector,QQ,PolynomialRing
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,cochain=ns['A'],ns['cochain'];r=json.load(open(D/'work2-next-breakpoint-v1.json'));P=PolynomialRing(QQ,'t');t=P.gen();u=vector(P,[P(z)for z in r['u']]);end=QQ(r['parameter_interval'][1]);w=matrix.diagonal(QQ,[1+QQ(i%3)/5 for i in range(324)]);pp=[]
for tt in[0,1]:
 a=Q(113,250)+Q(tt,100000);b=(83-48*a)/131;f=cochain(a,b);pp.append(A*vector(QQ,[QQ(f.get(i,0))for i in range(324)]))
period=vector(P,pp[0])+t*vector(P,pp[1]-pp[0]);n=vector(P,r['repaired_sector']);assert A*w*u==period-n
old=json.load(open('campaign-code/theory390/integral-history/work2-exact-pivot-dual-v1.json'));nw=vector(P,old['winner_periods']);v=period-n;vw=period-nw;witness=None
for i in range(85):
 for j in range(i+1,85):
  q=v[i]*vw[j]-v[j]*vw[i]
  if q.degree()<=1 and q(14)*q(end)>0:witness=(i,j,q);break
 if witness:break
assert witness
out=dict(schema='Theory391MarkedIntervalRank-v1',tests=[1,55],all85_affine_period_identities_checked=True,interval=['14',str(end)],right_endpoint_decimal=float(end),marked_rank_witness=dict(period_rows=witness[:2],minor=str(witness[2]),left_value=str(witness[2](14)),right_value=str(witness[2](end))),proof='The two marked period vectors have a nonzero affine2x2minor of one sign at both endpoints, hence throughout theclosedinterval. Thus theactualweightedcochainvectors cannotbeproportional; theirpositiveEuclideanmetric Gramdeterminant isstrictlypositive throughout. CayleyMenger=-4Gram retainsorientationagnosticarea, whileperiodroworder retains thechosenmarkedorientation.',hostile='Dropping the85periodmap or usingtheoldunrepairedloserpolynomial fails thecomparison. Gram positivity saysnothingabout missinggeometric85/95attachment.',automatic_promotions=0)
(D/'work2-marked-interval-rank-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(float(end),witness)
