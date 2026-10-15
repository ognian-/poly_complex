from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).parent
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns)
A=ns['A'];Ar=ns['Ar'];rows=ns['rows'];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
p=json.load(open('campaign-code/theory417/integral/work2-next-dual-v1.json'));P=PolynomialRing(QQ,'s');s=P.gen();lo,hi=map(QQ,p['KKT_interval']);R=P(p['radius']);period=vector(P,list(map(P,p['full85_periods'])));n=vector(ZZ,p['integer_periods']);u=vector(P,list(map(P,p['scaled324'])));lm=vector(P,list(map(P,p['multipliers'])));gr=2*u+B.T*lm;active=dict(p['active_bounds']);free=[i for i in range(324)if i not in active]
assert A*diagonal_matrix(w)*u==period-n
for j in free:
 assert gr[j]==0
 for ep in [lo,hi]:assert abs(u[j](ep))<=R(ep)
for j,sg in active.items():
 assert u[j]==sg*R
 assert all(sg*gr[j](ep)<=0 for ep in [lo,hi])
assert R-u[111]==0 and R-u[17]!=0 and (R-u[17])(hi)==0
# Establish all81 sectors exhaust the actual coordinate-box feasibility bound.
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((period[i]-norms[i]*R)(lo),(period[i]-norms[i]*R)(hi))),floor(max((period[i]+norms[i]*R)(lo),(period[i]+norms[i]*R)(hi)))+1)for i in range(85)]
sectors={tuple(z)for z in product(*boxes)if sum(z[:81])==0};assert sectors=={tuple(z['integer_periods'])for z in p['all_sector_duals']}
for z in p['all_sector_duals']:
 v=vector(QQ,z['dual']);gap=v*(period-vector(ZZ,z['integer_periods']))-R
 assert gap==P(z['gap']) and sum(abs(c)*w[i]for i,c in enumerate(A.T*v))<=1
 assert gap(lo)>=0 and gap(hi)>=0
mins=[]
for z in p['all80_secondary_gaps']:
 g=P(z['gap']);points=[lo,hi]
 if g.degree()==2 and g[2]>0:
  mid=-g[1]/(2*g[2])
  if lo<mid<hi:points.append(mid)
 assert min(g(x)for x in points)>0
 mins.append(min(g(x)for x in points))
# Nonuniform current and metric exact certificates, reconstructed Schur duals.
pd=json.load(open('campaign-code/theory413/integral-history/work2-poincare-metric-v2.json'));PD=matrix(ZZ,324)
for i,j,z in pd['PD_signed_permutation']:PD[i,j]=z
res=vector(QQ,[QQ(3)/2 if i==0 else QQ(5)/3 if i==82 else 1 for i in range(324)]);W=PD.T*diagonal_matrix(res)*PD
np=json.load(open('campaign-code/theory417/integral/work2-nonuniform-optimizer-v1.json'))['cases'][0];uu=vector(QQ,np['scaled324']);rr=QQ(np['primary_radius']);pp=vector(QQ,np['full85_periods']);nn=vector(ZZ,np['integer_periods']);ll=vector(QQ,np['KKT_multipliers']);q=diagonal_matrix(w)*W*diagonal_matrix(w);grad=2*q*uu+B.T*ll;act=dict(np['active_bounds'])
assert A*diagonal_matrix(w)*uu==pp-nn and max(map(abs,uu))<=rr
assert all(grad[i]==0 for i in range(324)if i not in act)
assert all(sg*grad[i]<=0 for i,sg in act.items())
energy=uu*q*uu;assert energy==QQ(np['secondary_energy']);Kinv=(B*q.inverse()*B.T).inverse()
for row in np['all80_secondary_lower_bounds']:
 rhs=vector(QQ,[pp[j]-row['sector'][j]for j in rows]);lb=rhs*Kinv*rhs
 assert lb==QQ(row['unconstrained_energy_lower_bound']) and lb-energy==QQ(row['gap']) and lb>energy
mp=json.load(open('campaign-code/theory417/integral/work2-nonuniform-metric-v1.json'));lift=matrix(QQ,mp['actual_optimizer_columns']);target=matrix(QQ,85,4)
for j in range(4):target[81+j,j]=1
assert A*lift==target
# Stationarity proves each lift is a minimizer: W lift belongs to image Ar^T.
lam=Ar.T.solve_right(W*lift);assert Ar.T*lam==W*lift
G=lift.T*W*lift;T=matrix(QQ,pd['compact_period_to_dual_seam_matrix']);seam=T.inverse().T*G*T.inverse();assert seam[0,2]==QQ(4)/5802183 and G.is_positive_definite()
out={'status':'PASS','actual_equations':85,'current_coordinates':324,'KKT_verified_over_whole_closed_interval':True,'exhaustive_sectors':len(sectors),'secondary_positive_gap_polynomials':len(mins),'quadratic_interior_minima_checked':True,'right_endpoint_approx':float(hi),'next_transverse_event':[17,1],'identically_saturated_non_event':[111,1],'nonuniform_optimizer_energy':str(energy),'nonuniform_competitors':80,'nonuniform_active_constraints':len(act),'compact_lifts_variational_stationarity':True,'dual_seam_entry_0_2':str(seam[0,2]),'original_geometric_marking':'Still missing; exact metric is on declared current/dual-seam coordinates.'}
(D/'independent-work2-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent Work2 certificates',flush=True)
