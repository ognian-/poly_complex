from sage.all import *
from pathlib import Path
from itertools import product
import json,hashlib
D=Path(__file__).parent;I=D.parent/'integral'
# Read inherited construction solely to recover the actual original 85x324 matrix.
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':str(D/'check_work2_v1.py')};exec(src[:src.index('out=[]')],ns)
A=ns['A']; rows=list(A.T.pivots()); w=vector(QQ,[1+QQ(j%3)/5 for j in range(324)]);B=A.matrix_from_rows(rows)*diagonal_matrix(w);Ki=(B*B.T).inverse()
def sectors(per,rad,corners):
 norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
 boxes=[range(ceil(min((per[i]-norms[i]*rad)(*c)for c in corners)),floor(max((per[i]+norms[i]*rad)(*c)for c in corners))+1)for i in range(85)]
 return {tuple(z)for z in product(*boxes)if sum(z[:81])==0}
def kkt(u,rad,active,lm,Q,corners):
 g=2*Q*u+B.T*lm;aa=dict(active)
 assert all(g[j](*c)==0 for c in corners for j in range(324)if j not in aa)
 for c in corners:
  assert all(abs(z(*c))<=rad(*c)for z in u)
  assert all(sg*g[j](*c)<=0 and u[j](*c)==sg*rad(*c)for j,sg in active)
def support(per,rad,cert,corners,key):
 ss=sectors(per,rad,corners); assert ss=={tuple(z[key])for z in cert} and len(ss)==81
 for z in cert:
  y=vector(QQ,z['dual']);assert sum(abs(v)*w[j]for j,v in enumerate(A.T*y))<=1
  g=y*(per-vector(ZZ,z[key]))-rad;assert all(g(*c)>=0 for c in corners)
 return ss
p=json.load(open(I/'work2-next-dual-v1.json'));R=PolynomialRing(QQ,'s');s=R.gen();u=vector(R,p['scaled324']);per=vector(R,p['full85_periods']);rad=R(p['radius']);n=vector(ZZ,p['integer_periods']);cs=[(QQ(x),)for x in p['globally_certified_interval']];act=p['active_bounds']
assert A*diagonal_matrix(w)*u==per-n
kkt(u,rad,act,vector(R,p['multipliers']),identity_matrix(QQ,324),cs);ss=support(per,rad,p['all_sector_duals'],cs,'integer_periods');E=u*u;mingap=[]
for nn in ss:
 if vector(ZZ,nn)==n:continue
 b=vector(R,[per[j]-nn[j]for j in rows]);g=b*Ki*b-E;assert g.degree()<=2 and g[2]<=0;mg=min(g(*c)for c in cs);assert mg>0;mingap.append(mg)
assert (rad-u[111])==0 and (rad-u[20])(cs[-1][0])==0 and (rad-u[20]).derivative()!=0
assert abs(u[20](cs[-1][0]+QQ(1)/10**6))>rad(cs[-1][0]+QQ(1)/10**6)
old=json.load(open('campaign-code/theory415/integral-history/work2-next-dual-v1.json'));assert all(u[j](cs[0][0])==R(old['scaled324'][j])(cs[0][0])for j in range(324));assert (202,-1)in map(tuple,act)
res={'branch':{'all85_equations':True,'all81_sectors':True,'all80_strict_secondary_gaps':True,'minimum_endpoint_gap':str(min(mingap)),'transverse_event':[20,1],'111_identically_active':True,'joins_previous_branch':True}}
print('PASS branch',flush=True)
p3=json.load(open(I/'work2-threephase-v1.json'));R3=PolynomialRing(QQ,names=('t','s','h'));xx=R3.gens();up=vector(R3,p3['scaled324']);perp=vector(R3,p3['periods85']);rp=R3(p3['radius']);cs3=[tuple(map(QQ,z))for z in p3['corners']];assert A*diagonal_matrix(w)*up==perp-n
assert matrix(QQ,[[f.derivative(x)for f in perp]for x in xx]).rank()==3
for c,lm in zip(cs3,p3['corner_KKT_duals']):kkt(up,rp,p3['active_bounds'],vector(R3,lm),identity_matrix(QQ,324),[c])
ss3=support(perp,rp,p3['all_sector_duals'],cs3,'sector');mins=[]
for nn in ss3:
 if vector(ZZ,nn)==n:continue
 b=vector(R3,[perp[j]-nn[j]for j in rows]);g=b*Ki*b-up*up;H=matrix(QQ,[[g.derivative(x).derivative(y)for y in xx]for x in xx]);assert (-H).is_positive_semidefinite();mg=min(g(*c)for c in cs3);assert mg>0;mins.append(mg)
res['threephase']={'rank':3,'corners':8,'sectors':81,'positive_concave_competitor_gaps':80,'minimum_corner_gap':str(min(mins))};print('PASS threephase',flush=True)
# Exact inverse energies; independently rebuild Q from the original signed PD permutation.
import sys
sys.path.insert(0,'apoly');import theory345_overlap as C
pd=json.load(open('campaign-code/theory413/integral-history/work2-poincare-metric-v2.json'));PD=matrix(ZZ,324)
for i,j,z in pd['PD_signed_permutation']:PD[i,j]=z
res['inverse']=[]
for z in json.load(open(I/'work2-inverse-optimizer-v1.json'))['cases']:
 r=z['axis_resistance'];W=PD.T*diagonal_matrix(QQ,[r[C.decode_cell(1,j)[1][0]]for j in range(324)])*PD;Q=diagonal_matrix(w)*W*diagonal_matrix(w);uv=vector(QQ,z['scaled324']);pv=vector(QQ,z['full85_periods']);rv=QQ(z['primary_radius']);assert A*diagonal_matrix(w)*uv==pv-n
 kkt(vector(R,uv),R(rv),z['active_bounds'],vector(R,z['KKT_multipliers']),Q,[(QQ(1)/4,)])
 energy=uv*Q*uv;assert energy==QQ(z['secondary_energy']);oldv=vector(QQ,[f(QQ(1)/4)for f in u]);assert oldv*Q*oldv>energy
 kval=(B*Q.inverse()*B.T).inverse();gs=[]
 for nn in ss:
  if vector(ZZ,nn)==n:continue
  bb=vector(QQ,[pv[j]-nn[j]for j in rows]);g=bb*kval*bb-energy;assert g>0;gs.append(g)
 res['inverse'].append({'axis_resistance':r,'energy':str(energy),'all80_positive_gap_min':str(min(gs))})
 print('PASS inverse',r,flush=True)
(D/'work2-checks-v1.json').write_text(json.dumps({'status':'PASS','automatic_promotions':0,'checks':res},indent=2)+'\n')
