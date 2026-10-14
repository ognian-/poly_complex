from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
D=Path(__file__).parent
read=lambda n:json.load(gzip.open(D/n,'rt')if n.endswith('.gz')else open(D/n))
checks=[]
def dec(x):
 m=matrix.zero(ZZ,*x['shape'])
 for i,j,v in x['entries']:m[i,j]=v
 return m
# Reconstruct the original matrices, but do not execute any409producer.
ns={'__file__':__file__};src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
c=read('work2-chamber-v1.json');P=PolynomialRing(QQ,names=('t','s'));t,s=P.gens();p=vector(P,c['full85_periods']);u=vector(P,c['scaled324']);R=P(c['radius']);n=vector(ZZ,c['actual_integer_periods']);lam=vector(P,c['multipliers']);corners=list(product(map(QQ,c['box']['t']),map(QQ,c['box']['s'])));act=dict(c['active_bounds'])
assert A*vector(P,[w[i]*u[i]for i in range(324)])==p-n
assert matrix(QQ,[[v.monomial_coefficient(t),v.monomial_coefficient(s)]for v in p]).rank()==2
g=2*u+B.T*lam
for j in range(324):
 if j not in act:assert g[j]==0
 for x in corners:
  assert abs(u[j](*x))<=R(*x)
  if j in act:assert -act[j]*g[j](*x)>=0
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((p[i]-norms[i]*R)(*x)for x in corners)),floor(max((p[i]+norms[i]*R)(*x)for x in corners))+1)for i in range(85)]
secs={tuple(v)for v in product(*boxes)if sum(v[:81])==0};assert secs=={tuple(v['integer_periods'])for v in c['all_sector_duals']}and len(secs)==81
for v in c['all_sector_duals']:
 y=vector(QQ,v['dual']);assert sum(abs(z)*w[j]for j,z in enumerate(A.T*y))<=1
 assert all((y*(p-vector(ZZ,v['integer_periods']))-R)(*x)>=0 for x in corners)
assert len(c['all80_secondary_gaps'])==80
for v in c['all80_secondary_gaps']:
 f=P(v['gap']);H=matrix(QQ,[[f.derivative(a).derivative(b)for a in [t,s]]for b in [t,s]])
 assert H[0,0]<=0 and H[1,1]<=0 and H.det()>=0
 assert min(f(*x)for x in corners)==QQ(v['minimum_at_corners'])>0
checks.append({'family':'work2','checks':'all85 equations, all324KKT, rank2, exact81sector box equality and dual norms, all80concave gap corner minima'})
# New signed maps and saved Smith witnesses reconstructed directly from JSON.
o=read('signed-module-v1.json.gz')
for r in o['rows']:
 a,b,c1=map(dec,r['maps']);assert a*b==0 and b*c1==0
 for j,d,e in [(1,a,b),(2,b,c1),(3,c1,matrix.zero(ZZ,c1.ncols(),0))]:
  z=d.right_kernel_matrix().T;rel=matrix(ZZ,z.solve_right(e));S=rel.smith_form()[0];h=next(x for x in r['homology']if x['degree']==j)
  assert h['free_rank']==z.ncols()-rel.rank();assert h['torsion']==[int(abs(v))for v in S.diagonal()if abs(v)>1]
  for tw in h['torsion_witnesses']:
   cycle=vector(ZZ,tw['cycle']);fill=vector(ZZ,tw['multiple_filler']);functional=vector(ZZ,tw['separating_functional']);order=ZZ(tw['signed_order']);coord=vector(ZZ,z.solve_right(cycle))
   assert d*cycle==0 and e*fill==order*cycle and functional*coord==1
   assert all(v%abs(order)==0 for v in functional*rel)
checks.append({'family':'signed','checks':'d2=0, integral Smith homology, explicit cycles/multiple fillers/mod2 separating functionals fordegrees6/7/8'})
# Independent cap coordinate boundary, including the exact original simplex labels.
sphere=json.load(open('campaign-code/theory407/integral-history/whisker-sphere-v1.json'));simp={int(k):v for k,v in sphere['simplices'].items()}if isinstance(sphere['simplices'],dict)else sphere['simplices'];caps=[set(x)for x in read('cap-relative-v1.json')['actual_cap_vertices']];idx=[{tuple(v):i for i,v in enumerate(simp[k])}for k in range(3)]
def bd(k,i):
 if k==0:return {}
 v=simp[k][i];return {idx[k-1][tuple(v[:j]+v[j+1:])]:(-1)**j for j in range(k+1)}
def tensorbd(a,i,b,j):
 out={}
 for h,c0 in bd(a,i).items():out[(a-1,h,b,j)]=c0
 for h,c0 in bd(b,j).items():out[(a,i,b-1,h)]=(-1)**a*c0
 return out
cap=read('cap-relative-v1.json');sep=tuple(cap['rows'][0]['separator_coordinate']);res={tuple(v[:4]):v[4]for v in cap['actual_residual']};assert res[sep]==1
allowed=[]
for a,b in [(1,2),(2,1)]:
 for i,j in product(range(len(simp[a])),range(len(simp[b]))):
  if not any(set(simp[a][i])<=q for q in caps)and not any(set(simp[b][j])<=q for q in caps):allowed.append((a,i,b,j));assert tensorbd(a,i,b,j).get(sep,0)==0
assert len(allowed)==864
checks.append({'family':'cap','checks':'original oriented simplicial boundaries reconstruct864allowed columns; coordinatefunctional annihilatesall andpairs1withresidual'})
# Saved AS3 models, current generator polynomial and actual curve operand.
J=matrix(QQ,[[0,1],[-1,0]]);Q=block_diagonal_matrix([3*J,-3*J,J]);F0=matrix(QQ,[[0,-3],[1,0]])
for r in read('as3-gluing-v1.json')['rows']:
 T=matrix(QQ,r['antiisometry_mod3']);BB=identity_matrix(QQ,6);BB[:2,:2]=identity_matrix(QQ,2)/3;BB[2:4,:2]=T/3;G=BB.T*Q*BB;F=matrix(QQ,r['F']);I=matrix(QQ,r['q0_pull_model']);RR=matrix(QQ,r['q0_push_model']);assert G.det()==1 and F.T*G*F==3*G and RR*I==3*identity_matrix(QQ,2)and I.T*G==J*RR and F*I==I*F0
checks.append({'family':'AS3','checks':'six integral model polarizations,degree3adjoints andF-intertwiners'})
L=matrix(QQ,json.load(open('campaign-code/theory407/integral-history/transfer-action-v1.json'))['M972_finite_action']['actual_vertex_generator']);poly=L.charpoly()
for r in read('group-unitary-v1.json')['spectral_separation_checks']:assert poly(QQ(r['offdiagonal_decay']))==QQ(r['diagonal_characteristic_value'])!=0
checks.append({'family':'unitary','checks':'six actualL81 characteristic evaluations recomputed'})
peer=json.load(open('campaign-code/theory409/analytic/period-transport-output-v1.json'));T=matrix(ZZ,peer['deck_matrix']);cc=read('curve-work2-v1.json')['new_nontrivial_compact_adapter'];PP=matrix(ZZ,cc['cycle_map']);MM=matrix(ZZ,cc['target_deck_matrix']);assert PP*T==MM*PP and PP.smith_form()[0].diagonal()==[1]*4 and (MM-1).det()==1
checks.append({'family':'curve','checks':'actualdeck intertwiner,surjectiveintegralP anduniquecompactfixedpoint'})
svc=read('service-validation-v1.json');assert len(svc['rows'])==16 and all(r['exit_code']==(0 if r['status']=='PASS'else 2)for r in svc['rows'])
(D/'certificate-verification-v1.json').write_text(json.dumps({'schema':'Theory409IntegralSecondCodePathVerification-v1','checks':checks,'status':'PASS','authority':'same-agent exact reconstruction; independent-agent rootreview remains required','automatic_promotions':0},indent=2)+'\n');print('PASS',len(checks),'certificate families')
