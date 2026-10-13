from sage.all import *
from pathlib import Path
import json,itertools
D=Path(__file__).parent;A=D.parent/'analytic';R=RealIntervalField(270);B=RealBallField(290);data=json.loads((A/'richer-family-certificate-v1.json').read_text());cells=data['parameter_cells'];mom=list(map(QQ,json.loads((A/'moment-probe-output-v1.json').read_text())['moments']));T=2/R.pi().sqrt()*(5*(R(B.euler_constant())+R(QQ(3)/4).log()/2)).exp();powers=list(map(QQ,range(6)))+[QQ(-5)/2,QQ(-3)/2,QQ(-1)/2]
def eval(v):
 z=list(v[:4])+[R(25)];w=v[4:];return vector(R,[sum(a*b**p for a,b in zip(w,z)) for p in powers])
def jac(v):
 z=list(v[:4])+[R(25)];w=v[4:];return matrix(R,9,9,lambda i,j:powers[i]*w[j]*z[j]**(powers[i]-1) if j<4 else z[j-4]**powers[i])
rows=[];failures=[]
for i,j in itertools.combinations(range(64),2):
 a,b=cells[i],cells[j];shared=[]
 for k in ['p1','p2']:
  lo=max(QQ(a[k][0]),QQ(b[k][0]));hi=min(QQ(a[k][1]),QQ(b[k][1]));shared.append((lo,hi))
 if any(lo>hi for lo,hi in shared) or sum(lo==hi for lo,hi in shared)!=1:continue
 bounds=[]
 for k in range(9):
  lo=max(QQ(a['center'][k])-QQ(a['radii'][k]),QQ(b['center'][k])-QQ(b['radii'][k]));hi=min(QQ(a['center'][k])+QQ(a['radii'][k]),QQ(b['center'][k])+QQ(b['radii'][k]));bounds.append((lo,hi))
 if any(lo>=hi for lo,hi in bounds):failures.append({'cells':[i,j],'reason':'box intersection empty'});continue
 center=vector(R,[(lo+hi)/2 for lo,hi in bounds]);radius=vector(QQ,[(hi-lo)/2 for lo,hi in bounds]);X=vector(R,[R(lo,hi) for lo,hi in bounds]);C=matrix(QQ,9,9,[v.center().exact_rational() for v in jac(center).list()]).inverse().change_ring(R);target=vector(R,[R(x) for x in mom[:6]]+[T,3*T*R(*shared[0]),T*R(*shared[1])]);offset=C*(eval(center)-target);K=identity_matrix(R,9)-C*jac(X);con=max(sum(abs(K[r,s]).upper()*radius[s]/radius[r] for s in range(9)) for r in range(9));selfmap=max((abs(offset[r]).upper()+sum(abs(K[r,s]).upper()*radius[s] for s in range(9)))/radius[r] for r in range(9));passed=con<1 and selfmap<1
 rows.append({'cells':[i,j],'intersection_contraction_upper':str(con.exact_rational()),'intersection_selfmap_upper':str(selfmap.exact_rational()),'passed':bool(passed)})
 if not passed:failures.append({'cells':[i,j],'reason':'contraction bound failed','contraction':str(con),'selfmap':str(selfmap)})
out={'schema':'Theory398FiveScaleAdjacentCellGluingReview-v1','method':'For each adjacent parameter-cell pair, prove a contraction in the intersection of their variable boxes for every target on the common parameter edge; uniqueness in each primary box then identifies their solutions.','adjacent_edges':len(rows),'rows':rows,'failures':failures,'all_glued':len(rows)==112 and not failures,'automatic_promotions':0};(D/'gluing-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'edges':len(rows),'failures':failures,'max_selfmap':max(float(QQ(r['intersection_selfmap_upper'])) for r in rows)}))
