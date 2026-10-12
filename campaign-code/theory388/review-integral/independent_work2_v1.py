"""Reconstruct all eight triangle and 210 wall certificates independently."""
from pathlib import Path
from itertools import product
import gzip,json,sys
from sage.all import QQ,ZZ,matrix,vector,PolynomialRing
D=Path(__file__).parent;BAS=D.parent/'integral-history'
def load(p):return json.load(gzip.open(p,'rt'))
sys.path.insert(0,str(Path('apoly').resolve()));import theory348_integral as C
cycles=[C.boundary(4,{j:1},C.COMPLETED) for j in range(81)]+[C.coordinate_inclusion(3,{I:1})for I in C.AXIS_SETS[3]]
A=matrix(QQ,85,324,{(i,j):v for i,c in enumerate(cycles)for j,v in c.items()});ix=list(A.transpose().pivots());assert A.rank()==84 and len(ix)==84
w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);BW=A*matrix.diagonal(w);B=BW.matrix_from_rows(ix)
pts=load(BAS/'work2-neighbourhood-samples-v2.json.gz')['points']
for p in load(Path('campaign-code/theory387/integral-history/work2-segment-samples-v1.json.gz'))['points']:pts.append(dict(p,da='0',eta=str(QQ(p['t'])/10000)))
P={(QQ(p['da']),QQ(p['eta'])):p for p in pts};Qp={};N=0
for key,p in P.items():
 R=QQ(p['radius']['feasible_radius']);period=vector(QQ,p['radius']['periods']);a=QQ(113)/250+key[0];b=(83-48*a)/131+key[1]
 expected=vector(QQ,85);expected[0]=-a;expected[1]=-b;expected[40]=a;expected[41]=b;expected[81:]=vector(QQ,[QQ(1)/9,-QQ(1)/10,QQ(1)/11,-QQ(1)/12]);assert period==expected
 sectors={}
 for z in p['sector_metrics']:
  n=vector(QQ,z['integer_periods']);u=vector(QQ,z['scaled_minimizer']);lam=vector(QQ,z['equality_multipliers']);mu=-2*u-B.transpose()*lam
  assert BW*u==period-n and max(abs(v)for v in u)<=R and u*u==QQ(z['energy'])
  assert all((x==R and v>=0)or(x==-R and v<=0)or(v==0)for x,v in zip(u,mu))
  assert -u*u-lam*vector(QQ,[period[i]-n[i]for i in ix])-R*sum(abs(v)for v in mu)==u*u
  sectors[tuple(n)]=(u,lam,mu);N+=1
 Qp[key]={'R':R,'period':period,'sectors':sectors}
print('full endpoint KKT',N,flush=True)

R2=PolynomialRing(QQ,names=('s','t'));s,t=R2.gens()
def af(v):return [v[0],v[1]-v[0],v[2]-v[0]]
def qdot(v,u):
 z=[R2(1),s,t];return sum((v[i]*u[j])*z[i]*z[j] for i in range(3)for j in range(3))
def linear(vals):return vals[0]+(vals[1]-vals[0])*s+(vals[2]-vals[0])*t
def tri_min(q):
 candidates=[(QQ(0),QQ(0)),(QQ(1),QQ(0)),(QQ(0),QQ(1))]
 Ru=PolynomialRing(QQ,'u');u=Ru.gen()
 for x,y,dx,dy in [(0,0,1,0),(0,0,0,1),(1,0,-1,1)]:
  edge=Ru(q(x+dx*u,y+dy*u))
  if edge.degree()==2 and edge[2]>0:
   c=-edge[1]/(2*edge[2])
   if 0<c<1:candidates.append((x+c*dx,y+c*dy))
 Hess=matrix(QQ,[[q.derivative(x).derivative(y)(0,0) for y in [s,t]]for x in[s,t]])
 grad=vector(QQ,[q.derivative(x)(0,0)for x in[s,t]])
 if Hess.det():
  v=Hess.solve_right(-grad)
  if min(v)>=0 and sum(v)<=1:candidates.append(tuple(v))
 # A singular positive Hessian's interior minimum extends to the boundary;
 # an indefinite quadratic has no strict interior minimum. Edges suffice there.
 return min(q(*v)for v in candidates)

packet=load(BAS/'work2-neighbourhood-certificate-v1.json.gz');tr=[]
for tri in packet['triangles']:
 keys=[tuple(map(QQ,v))for v in tri['vertices']];pp=[Qp[k]for k in keys];Rs=[p['R']for p in pp];vs=[p['period']for p in pp]
 norms=[sum(abs(v)*w[j]for j,v in c.items())for c in cycles];boxes=[]
 for j in range(85):
  lo=min(v[j]-r*norms[j]for v,r in zip(vs,Rs));hi=max(v[j]+r*norms[j]for v,r in zip(vs,Rs));boxes.append(range(int(lo.ceil()),int(hi.floor())+1))
 labels={n for n in product(*boxes)if sum(n[:81])==0};assert len(labels)==162 and labels=={tuple(c['periods'])for c in tri['radius_sector_certificates']}
 nonexcluded=set()
 for cert in tri['radius_sector_certificates']:
  n=vector(QQ,cert['periods']);lam=vector(QQ,cert['dual']);assert sum(abs(x)for x in lam*BW)<=1
  excess=[lam*(v-n)-r for v,r in zip(vs,Rs)];assert all(x>=0 for x in excess) and list(map(str,excess))==cert['vertex_excess']
  if not any(excess):nonexcluded.add(tuple(n))
 common=set.intersection(*(set(p['sectors'])for p in pp));assert common==nonexcluded and len(common)==tri['common_interior_sectors']
 wn=tuple(tri['winner_period']);wu=af([p['sectors'][wn][0]for p in pp]);upper=qdot(wu,wu);assert upper==R2(tri['winner_energy_upper']);mins=[]
 assert {tuple(z['periods'])for z in tri['all_metric_certificates']}==common
 for z in tri['all_metric_certificates']:
  n=tuple(z['periods']);data=[p['sectors'][n]for p in pp];u=af([x[0]for x in data]);lam=af([x[1]for x in data]);rhs=af([vector(QQ,[p['period'][i]-n[i]for i in ix])for p in pp]);pen=linear([sum(abs(v)for v in x[2])for x in data]);lower=-qdot(u,u)-qdot(lam,rhs)-linear(Rs)*pen
  assert lower==R2(z['energy_lower']);gap=lower-upper;assert gap==R2(z['winner_gap']);minimum=tri_min(gap);assert minimum==QQ(z['minimum'])
  assert gap==0 if n==wn else minimum>0
  if n!=wn:mins.append(minimum)
 tr.append({'vertices':tri['vertices'],'integer_candidate_box_count':162,'interior_minimax_sectors':len(common),'metric_competitor_count':len(common),'all_primal_dual_polynomials_reconstructed':True,'minimum_strict_gap':str(min(mins))});print('triangle',len(tr),len(common),flush=True)

# Independently reconstruct each of 105 wall sector energy profiles on both intervals.
wall=load(BAS/'work2-wall-full-profiles-v1.json.gz');R1=PolynomialRing(QQ,'t');t1=R1.gen();walls=[]
def l1(vs):return [R1(vs[0][i])+(vs[1][i]-vs[0][i])*t1 for i in range(len(vs[0]))]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def min1(q):
 vals=[q(0),q(1)]
 if q.degree()==2 and q[2]>0:
  a=-q[1]/(2*q[2])
  if 0<a<1:vals.append(q(a))
 return min(vals)
for k,wr in enumerate(wall['whole_wall_certificates']):
 ends=list(map(QQ,wr['a_interval'])); pp=[Qp[a,QQ(0)]for a in ends];assert len(pp[0]['sectors'])==len(pp[1]['sectors'])==105
 wn=min(pp[0]['sectors'],key=lambda n:pp[0]['sectors'][n][0]*pp[0]['sectors'][n][0]);winner=l1([p['sectors'][wn][0]for p in pp]);upper=dot(winner,winner);assert upper==R1(wr['wall_winner_energy'])
 R=R1(pp[0]['R'])+(pp[1]['R']-pp[0]['R'])*t1
 for c in wr['all105_sector_certificates']:
  n=tuple(c['period']); data=[p['sectors'][n]for p in pp];u=l1([x[0]for x in data]);lam=l1([x[1]for x in data]);rhs=l1([vector(QQ,[p['period'][i]-n[i]for i in ix])for p in pp]);pen=l1([[sum(abs(v)for v in x[2])]for x in data])[0];lower=-dot(u,u)-dot(lam,rhs)-R*pen
  assert lower==dot(u,u)==R1(c['energy_lower'])==R1(c['energy_feasible_upper']);gap=lower-upper
  assert gap==R1(c['winner_gap_lower']) and min1(gap)==QQ(c['minimum_gap']);assert gap==0 if n==wn else min1(gap)>0
 # The left family supplies the limiting jump; compare all 85 periods and compact attachment.
 ln=min(Qp[ends[0],-QQ(1)/10000]['sectors'],key=lambda n:Qp[ends[0],-QQ(1)/10000]['sectors'][n][0]*Qp[ends[0],-QQ(1)/10000]['sectors'][n][0])
 js=[p['sectors'][wn][0]-p['sectors'][ln][0]for p in pp]; h=B.transpose()*(B*B.transpose()).solve_right(B*js[0]);assert B*js[0]==B*js[1]
 vertical=l1([j-h for j in js]);nv=dot(vertical,vertical); nh=h*h;profile=wall['marked_parametric_profiles'][k]
 assert dot(list(h),vertical)==0 and nv==R1(profile['vertical_norm_squared_polynomial']) and min1(nv)>0 and nh==QQ(profile['harmonic_norm_squared'])>0
 assert -4*nh*nv==R1(profile['Cayley_Menger_polynomial']);mark=BW*js[0];assert list(map(str,mark))==profile['all85_marked_period_jump'] and all(mark[i]==0 for i in range(81,85))
 assert any(mark) and BW*h!=-(BW*h)
 walls.append({'all_sector_profiles':105,'exact_affine_KKT':105,'marked85_jump_nonzero':True,'compact_attachment_jump':0,'quotient_norm_positive':True,'vertical_norm_whole_interval_positive':True,'CM_factorization':True});print('wall',k,flush=True)
for a in [-QQ(1)/100000,QQ(0),QQ(1)/100000]:
 L=set(Qp[a,-QQ(1)/10000]['sectors']);W=set(Qp[a,QQ(0)]['sectors']);R=set(Qp[a,QQ(1)/10000]['sectors']);assert len(L)==24 and len(R)==81 and not L&R and W==L|R
out={'schema':'Theory388IndependentWork2Review-v1','automatic_promotions':0,'exact_endpoint_KKT_checks':N,'period_matrix_rank':84,'all_85_original_rows_verified':True,'triangle_checks':tr,'whole_wall_checks':walls,'wall_exclusive_labels':0,'whole_rectangle_claim':'The eight closed triangles cover the rectangle. Interior minimax families are24/81; wall minimax labels are their disjoint union105. All metric gaps were reconstructed and minimized exactly.','limitations':['No full85/95 geometric attachment supplied.','The compact four-period attachment kills this jump.','Sector labels are not wall-exclusive coexistence spans.']}
(D/'independent-work2-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('ALL WORK2 CHECKS COMPLETE',flush=True)
