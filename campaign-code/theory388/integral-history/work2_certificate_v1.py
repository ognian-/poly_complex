from pathlib import Path
from itertools import product
import json,gzip
from sage.all import matrix,vector,QQ,PolynomialRing
D=Path(__file__).parent
ns={'__file__':__file__};s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();exec(s[:s.index('out=[]')],ns);A,Ar,rows,C=[ns[k]for k in('A','Ar','rows','C')];w=[QQ(1)+QQ(i%3)/5 for i in range(324)];B=Ar*matrix.diagonal(QQ,w)
points=json.load(gzip.open(D/'work2-neighbourhood-samples-v2.json.gz','rt'))['points'];assert len(points)==6
old=json.load(gzip.open('campaign-code/theory387/integral-history/work2-segment-samples-v1.json.gz','rt'))['points']
for p in old:points.append(dict(p,da='0',eta=str(QQ(p['t'])/10000)))
P={(QQ(p['da']),QQ(p['eta'])):p for p in points};ring=PolynomialRing(QQ,names=['s','t']);ss,tt=ring.gens()
def affine(vs):return[ring(vs[0][i])+(vs[1][i]-vs[0][i])*ss+(vs[2][i]-vs[0][i])*tt for i in range(len(vs[0]))]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def qmin(q):
 # exactminimumquadraticonclosedstandardtriangle.
 cand=[(QQ(0),QQ(0)),(QQ(1),QQ(0)),(QQ(0),QQ(1))]
 for x,y,dx,dy in[(0,0,1,0),(0,0,0,1),(1,0,-1,1)]:
  r=PolynomialRing(QQ,'u');u=r.gen();f=r(q(x+dx*u,y+dy*u));
  if f.degree()==2 and f[2]>0:
   a=-f[1]/(2*f[2]);
   if 0<a<1:cand.append((x+dx*a,y+dy*a))
 Hess=matrix(QQ,[[q.derivative(v).derivative(w0)(0,0)for w0 in[ss,tt]]for v in[ss,tt]])
 if Hess.det()!=0:
  z=Hess.solve_right(-vector(QQ,[q.derivative(v)(0,0)for v in[ss,tt]]))
  if z[0]>=0 and z[1]>=0 and sum(z)<=1:cand.append(tuple(z))
 return min([(q(*z),z)for z in cand],key=lambda x:x[0])
triangles=[];duals=[]
for p in points:
 for r in p['radius']['solved_sectors']:
  lam=tuple(QQ(v)for v in r['dual'])
  if lam not in duals:duals.append(lam)
dualnorm={lam:sum(abs(v)*ww for v,ww in zip(vector(QQ,lam)*A,w))for lam in duals}
# Splitata=0 soallfourhalfneighbourhoodtriangleson eachsidehaveexactpinnedvertices.
for xa,xb in[(QQ(-1)/100000,QQ(0)),(QQ(0),QQ(1)/100000)]:
 for ya,yb in[(QQ(-1)/10000,QQ(0)),(QQ(0),QQ(1)/10000)]:
  for keys in[[(xa,ya),(xb,ya),(xb,yb)],[(xa,ya),(xb,yb),(xa,yb)]]:
   pp=[P[k]for k in keys];RR=[QQ(p['radius']['feasible_radius'])for p in pp];pv=[vector(QQ,p['radius']['periods'])for p in pp];mm=[{tuple(z['integer_periods']):z for z in p['sector_metrics']}for p in pp];common=set.intersection(*(set(d)for d in mm));boxes=[]
   for i,c in enumerate(ns['cycles']):
    norm=sum(abs(v)*w[j]for j,v in c.items());lo=min(p[i]-R*norm for p,R in zip(pv,RR));hi=max(p[i]+R*norm for p,R in zip(pv,RR));boxes.append(list(range(int(lo.ceil()),int(hi.floor())+1)))
   candidates=[n for n in product(*boxes)if sum(n[:81])==0];radiuscert=[];unresolved=[]
   for n in candidates:
    found=None
    for lam in duals:
     norm=dualnorm[lam]
     if norm>1:continue
     excess=[dot(lam,p-vector(QQ,n))-R for p,R in zip(pv,RR)]
     if min(excess)>=0:
      found={'periods':n,'dual':list(map(str,lam)),'vertex_excess':list(map(str,excess)),'interior_minimax':not any(excess)}
      if n in common or any(excess):break
    if found is None:unresolved.append(n)
    else:radiuscert.append(found)
   assert not unresolved
   # Genericinteriorwinnerseenatnonwallvertices; samecandidatechecked againstallcommonsectorcompetitors.
   nonwall=next(j for j,k in enumerate(keys)if k[1]!=0);best=pp[nonwall]['sector_metrics'][pp[nonwall]['best_indices'][0]];wn=tuple(best['integer_periods']);wu=affine([list(map(QQ,dd[wn]['scaled_minimizer']))for dd in mm]);upper=dot(wu,wu);radius=affine([[r]for r in RR])[0];metriccert=[]
   for n in sorted(common):
    vals=[mm[j][n]for j in range(3)];u=[vector(QQ,z['scaled_minimizer'])for z in vals];l=[vector(QQ,z['equality_multipliers'])for z in vals];mu=[-2*u[j]-B.transpose()*l[j]for j in range(3)];ll=affine(l);muu=affine(mu);pen=affine([[sum(abs(v)for v in m)]for m in mu])[0];rhs=affine([[pv[j][i]-n[i]for i in rows]for j in range(3)]);qvec=[sum(B[j,i]*ll[j]for j in range(B.nrows()))+muu[i]for i in range(324)];lower=-dot(qvec,qvec)/4-dot(ll,rhs)-radius*pen;gap=lower-upper;val,where=qmin(gap);metriccert.append({'periods':n,'energy_lower':str(lower),'winner_gap':str(gap),'minimum':str(val),'argmin':list(map(str,where)),'strict_or_same':n==wn or val>0,'winner_exact':bool(gap==0)if n==wn else None})
   triangles.append({'vertices':[[str(a),str(b)]for a,b in keys],'parameter':'(da,eta)=v0+s(v1−v0)+t(v2−v0), s>=0,t>=0,s+t<=1','radius':str(radius),'common_interior_sectors':len(common),'radius_sector_certificates':radiuscert,'winner_period':wn,'winner_feasible_affine_cochain':[[str(v)for v in row]for row in zip(*[list(map(QQ,dd[wn]['scaled_minimizer']))for dd in mm])],'winner_energy_upper':str(upper),'all_metric_certificates':metriccert,'all_competitor_gaps_positive':all(z['strict_or_same']for z in metriccert),'winner_affine_exact':next(z['winner_exact']for z in metriccert if tuple(z['periods'])==wn)})
   print('triangle',keys,'common',len(common),'metric',triangles[-1]['all_competitor_gaps_positive'],'affineexact',triangles[-1]['winner_affine_exact'],flush=True)
# WalllineandcentraljumpmarkedCayleyorthogonalfactorization; affineendpointcomponents retained.
wall=[]
for aa in[QQ(-1)/100000,QQ(0),QQ(1)/100000]:
 p=P[aa,0];winner=p['sector_metrics'][p['best_indices'][0]];u=vector(QQ,winner['scaled_minimizer']);minus=P[aa,-QQ(1)/10000];wn=tuple(minus['sector_metrics'][minus['best_indices'][0]]['integer_periods']);lim=next(z for z in p['sector_metrics']if tuple(z['integer_periods'])==wn);jump=u-vector(QQ,lim['scaled_minimizer']);per=B*jump;h=B.transpose()*(B*B.transpose()).solve_right(per);v=jump-h;assert h*v==0 and B*v==0;gh=h*h;gv=v*v;G=matrix(QQ,[[jump*jump,jump*v],[jump*v,v*v]]);assert G.det()==gh*gv
 cm=matrix(QQ,[[0,1,1,1],[1,0,jump*jump,v*v],[1,jump*jump,0,h*h],[1,v*v,h*h,0]]);assert cm.det()==-4*gh*gv
 wall.append({'da':str(aa),'wall_winner_period':winner['integer_periods'],'left_limit_period':list(wn),'jump':list(map(str,jump)),'period_jump':list(map(str,per)),'harmonic_jump':list(map(str,h)),'vertical_jump':list(map(str,v)),'quotient_squared_norm':str(gh),'vertical_squared_norm':str(gv),'Gram_determinant':str(G.det()),'Cayley_Menger':str(cm.det()),'factorization':'CM(0,jump,vertical)=-4||harmonic||²||vertical||²; quotientfactorzeroiffallmarkedperiodjumpzero; verticalfactorzeroiffnosubspacecoboundaryshape','equal_metric_different_period':'Twoorientedsegments(0,h),(0,−h)havesameGramanddistancebutoppositemarkedperiodcolumns; hnonzero checked','same_original_attachment':'Sendcompactfourperiodsbyroot387physicalcompactlogperiodcolumn; starrowskilledincompletedtorus. Fullverticalobserverremainscochainfunctional.'})
assert all(QQ(x['quotient_squared_norm'])>0 and QQ(x['vertical_squared_norm'])>0 for x in wall)
out={'schema':'Theory388Work2NeighbourhoodCertificate-v1','domain':'|a−113/250|<=1/100000, |b−(83−48a)/131|<=1/10000','triangles':triangles,'wall_profiles':wall,'wall_only_sectors':'105 on eta=0 vs24left,81right; exactall85rowperiodrelation retained','qualification':'Trianglecertificates include metriclowerbounds and explicitfail flags; failuredoesnotproveabsenceofwinner, onlyneedrefinement. Wallglobalcomparison mustbe separatelycertifiedalongtwoasegments.','automatic_promotions':0};(D/'work2-neighbourhood-certificate-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0))
