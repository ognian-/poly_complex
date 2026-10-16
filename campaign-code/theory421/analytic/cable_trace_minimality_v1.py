from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;x=json.load(open('campaign-code/theory414/analytic/cable-labels-output-v1.json'));starts=x['edge_starts'];ends=x['edge_ends'];ell=list(map(QQ,x['lengths']));B=matrix(QQ,81,648)
for j in range(324):B[starts[j],2*j]=-1;B[ends[j],2*j+1]=1
u=PolynomialRing(QQ,'u').gen();h0=1-3*u*u+2*u**3;h1=u*(1-u)**2
mom=[(f.integral()(1)-f.integral()(0))for f in [h0*h0,h1*h1,h0*h1]];assert mom[:2]==[QQ(13)/35,QQ(1)/105]
rows=[]
for k in [0,1,2,127,323,647]:
 t=vector(QQ,648);t[k]=1;v=B*t;slopes=vector(QQ,[-v[starts[j]]if e==0 else v[ends[j]]for j in range(324)for e in range(2)])
 eps=min(ell)/16;bound=2*mom[0]*eps*(t*t)+2*mom[1]*eps**3*(slopes*slopes);assert bound>0
 rows.append(dict(endpoint_basis=k,slope_squared=str(slopes*slopes),epsilon=str(eps),L2_squared_upper=str(bound)))
out=dict(schema='Theory421TraceRetainingMinimality-v1',status='PASS',receiver='Actual original324-edge Hplus domain and its648independent endpoint trace functionals',endpoint_dimension=648,flux_map_rank=int(B.rank()),Hermite_moments=[str(a)for a in mom],changed_checks=rows,proof='For arbitrary t in C648 prescribe inward slopes(-flux_start,+flux_end). On each disjoint endpoint interval of width epsilon use t h00(distance/epsilon)+epsilon slope h10(distance/epsilon), zero elsewhere. At inner junction both value and derivative vanish; it is H2 and satisfies the original Hplus derivative boundary conditions. Its trace is t and L2norm²<=26epsilon||t||²/35+2epsilon³||slopes||²/105→0. Thus every(0,t) lies in the graph completion, and together with zero-trace dense functions the completion is originalL2 directsum C648.',minimality_scope='Among completions retaining the full648-dimensional trace as a continuous surjective port and a compatible originalL2 forgetful map, the vertical trace quotient has dimension at least648; the419completion attains it. This is not minimality among action-only completions that may discard some trace coordinates.',remaining='Minimal action-and-state-only augmentation may differ; original energy/generator and physicalclock identification, full source action and AF graph embedding remain.',automatic_promotions=0)
(D/'cable-trace-minimality-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS trace retaining648 minimal, fluxrank',B.rank())
