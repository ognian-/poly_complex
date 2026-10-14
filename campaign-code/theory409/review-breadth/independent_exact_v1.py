"""Independent reviewer reconstruction; no Theory409 producer imports or execution."""
from sage.all import *
from pathlib import Path
from itertools import product, combinations
import json,gzip,sys,hashlib
ROOT=Path('/home/ogi-agent/github/poly_complex');D=ROOT/'campaign-code/theory409/review-breadth'
I=ROOT/'campaign-code/theory409/integral-history';A0=ROOT/'campaign-code/theory409/analytic'
def read(p):return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
def sparse(x):return matrix(ZZ,*x['shape'],{(i,j):ZZ(v)for i,j,v in x['entries']})
out=[]
def done(f,**kw):out.append(dict(family=f,status='PASS',**kw));print(f,flush=True)
sys.path.insert(0,str(ROOT/'apoly'));import theory348_integral as C
cy=[C.boundary(4,{i:1},C.COMPLETED)for i in range(81)]+[C.coordinate_inclusion(3,{x:1})for x in C.AXIS_SETS[3]]
A=matrix(QQ,85,324,[[v.get(j,0)for j in range(324)]for v in cy]);ix=list(A.T.pivots());w=vector(QQ,[1+QQ(j%3)/5 for j in range(324)]);B=A.matrix_from_rows(ix)*diagonal_matrix(w)
ch=read(I/'work2-chamber-v1.json');P=PolynomialRing(QQ,names=('t','s'));t,s=P.gens()
p=vector(P,ch['full85_periods']);R=P(ch['radius']);u=vector(P,ch['scaled324']);n=vector(ZZ,ch['actual_integer_periods']);lam=vector(P,ch['multipliers']);act=dict(ch['active_bounds']);corners=list(product(map(QQ,ch['box']['t']),map(QQ,ch['box']['s'])))
assert A*vector(P,[w[j]*u[j]for j in range(324)])==p-n
assert matrix(QQ,[[v.monomial_coefficient(t),v.monomial_coefficient(s)]for v in p]).rank()==2
g=2*u+B.T*lam
for j in range(324):
 assert j in act or g[j]==0
 for c in corners:
  assert abs(u[j](*c))<=R(*c)
  if j in act:assert -act[j]*g[j](*c)>=0
norm=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((p[i]-norm[i]*R)(*c)for c in corners)),floor(max((p[i]+norm[i]*R)(*c)for c in corners))+1)for i in range(85)]
sectors={tuple(v)for v in product(*boxes)if sum(v[:81])==0}
assert len(sectors)==81 and sectors=={tuple(v['integer_periods'])for v in ch['all_sector_duals']}
for v in ch['all_sector_duals']:
 y=vector(QQ,v['dual']);assert sum(abs(z)*w[j]for j,z in enumerate(A.T*y))<=1
 assert all((y*(p-vector(ZZ,v['integer_periods']))-R)(*c)>=0 for c in corners)
old=read(ROOT/'campaign-code/theory401/integral-history/work2-all2800-v1.json.gz')['all_secondary_results'];saved={v['index']:v for v in ch['all80_secondary_gaps']}
branch=read(I/'work2-next-branch-v1.json');U=PolynomialRing(QQ,'t');pbase=vector(QQ,[U(v)(2800)for v in branch['full85_periods']]);rbase=U(branch['radius'])(2800);E=u*u
mins=[]
for z in old:
 if z['integer_periods']==list(n):continue
 v=vector(QQ,z['scaled_minimizer']);l=vector(QQ,z['equality_multipliers']);a=dict(z['active_bounds']);gg=2*v+B.T*l
 assert B*v==vector(QQ,[(pbase-vector(ZZ,z['integer_periods']))[i]for i in ix]) and v*v==QQ(z['energy'])
 assert all(abs(v[j])<=rbase for j in range(324))
 assert all(gg[j]==0 for j in range(324)if j not in a) and all(-a[j]*gg[j]>=0 for j in a)
 mu=sum(-a[j]*gg[j]for j in a)
 gap=v*v-l*vector(P,[(p-pbase)[i]for i in ix])-mu*(R-rbase)-E
 assert gap==P(saved[z['index']]['gap'])
 H=matrix(QQ,[[gap.derivative(x).derivative(y)for y in [t,s]]for x in [t,s]])
 assert H[0,0]<=0 and H[1,1]<=0 and H.det()>=0
 mn=min(gap(*c)for c in corners);assert mn>0;mins.append(mn)
assert len(mins)==80
# Also verify every H7--H8 endpoint certificate, not merely interior chamber.
brp=vector(U,branch['full85_periods']);bru=vector(U,branch['scaled324']);brR=U(branch['radius']);brn=vector(ZZ,branch['integer_periods']);bract=dict(branch['active_bounds']);lo,hi=map(QQ,branch['KKT_interval'])
assert A*vector(U,[w[j]*bru[j]for j in range(324)])==brp-brn
for ep,lv in zip([lo,hi],branch['endpoint_multipliers']):
 grad=2*vector(QQ,[v(ep)for v in bru])+B.T*vector(QQ,lv)
 assert all(abs(v(ep))<=brR(ep)for v in bru)
 assert all(grad[j]==0 for j in range(324)if j not in bract)
 assert all(-sg*grad[j]>=0 for j,sg in bract.items())
done('work2',original_matrix_shape=[85,324],rank=int(A.rank()),sectors=81,secondary_supports=80,minimum_gap=str(min(mins)),H8=str(hi))

# Independent oriented boundary construction on the literal sphere.
sphere=read(ROOT/'campaign-code/theory407/integral-history/whisker-sphere-v1.json');S=sphere['simplices'];S={int(k):v for k,v in S.items()}if isinstance(S,dict)else S
index=[{tuple(v):i for i,v in enumerate(S[k])}for k in range(3)]
def db(k,i):
 return {}if k==0 else {index[k-1][tuple(S[k][i][:j]+S[k][i][j+1:])]:(-1)**j for j in range(k+1)}
def tensorbd(q):
 a,i,b,j=q;v={}
 for h,c in db(a,i).items():v[a-1,h,b,j]=c
 for h,c in db(b,j).items():v[a,i,b-1,h]=(-1)**a*c
 return v
def linearbd(chain):
 v={}
 for q,z in chain.items():
  for e,c in tensorbd(q).items():v[e]=v.get(e,0)+z*c
 return {q:z for q,z in v.items()if z}
cap=read(I/'cap-relative-v1.json');caps=list(map(set,cap['actual_cap_vertices']));res={tuple(v[:4]):ZZ(v[4])for v in cap['actual_residual']};sep=tuple(cap['rows'][0]['separator_coordinate']);allowed=[]
for a,b in [(1,2),(2,1)]:
 for i,j in product(range(len(S[a])),range(len(S[b]))):
  if not any(set(S[a][i])<=c for c in caps)and not any(set(S[b][j])<=c for c in caps):allowed.append((a,i,b,j))
assert len(allowed)==864 and res[sep]==1 and all(tensorbd(q).get(sep,0)==0 for q in allowed)
weak={tuple(v[:4]):ZZ(v[4])for v in cap['rows'][1]['filler']};assert len(weak)==248 and linearbd(weak)==res
full={tuple(v[:4]):ZZ(v[4])for v in cap['weaker_relative_H4']['full_H4_filler']};fund=vector(ZZ,sphere['fundamental_cycle'])
required=[]
for v in cap['weaker_relative_H4']['incompatible_kernel_coefficients']:
 a,i,b,j=v['coordinate'];ratio=-QQ(full.get((a,i,b,j),0))/(fund[i]*fund[j]);assert str(ratio)==v['required_coefficient'];required.append(ratio)
assert set(required)=={QQ(-1),QQ(0),QQ(1)}
done('cap',strong_allowed_columns=864,weak_integral_terms=248,H4_incompatible_coefficients=list(map(str,required)))

# Exact independent Smith reconstruction from the supplied integral maps and witnesses.
sg=read(I/'signed-module-v1.json.gz');ss=[]
for r in sg['rows']:
 d1,d2,d3=map(sparse,r['maps']);ds=[None,d1,d2,d3,matrix(ZZ,d3.ncols(),0)]
 assert d1*d2==0 and d2*d3==0
 for h in r['homology']:
  k=h['degree'];Z=ds[k].right_kernel_matrix().T;rels=matrix(ZZ,Z.solve_right(ds[k+1]));sm=rels.smith_form()[0]
  tors=[int(abs(x))for x in sm.diagonal()if abs(x)>1]
  assert tors==h['torsion'] and Z.ncols()-rels.rank()==h['free_rank']==0
  for tw in h['torsion_witnesses']:
   cycle=vector(ZZ,tw['cycle']);fill=vector(ZZ,tw['multiple_filler']);f=vector(ZZ,tw['separating_functional']);o=ZZ(tw['signed_order']);coord=vector(ZZ,Z.solve_right(cycle))
   assert ds[k]*cycle==0 and ds[k+1]*fill==o*cycle and f*coord==1 and all(x%abs(o)==0 for x in f*rels)
  ss.append([r['internal_degree'],k,tors])
done('signed',homology=ss,authority='independent exact homology and torsion-witness reconstruction; general twisted-action proof reviewed in writing')

# Construct graph boundaries, cycles and deck maps directly rather than trusting saved ranks.
bd=matrix(ZZ,5,24);Z=matrix(ZZ,24,20);de=matrix(ZZ,24)
for i in range(4):
 for k in range(6):bd[i,6*i+k]=-1;bd[i+1,6*i+k]=1;de[6*i+(k+1)%6,6*i+k]=1
 for k in range(5):Z[6*i+k,5*i+k]=1;Z[6*i+k+1,5*i+k]=-1
T=matrix(ZZ,Z.solve_right(de*Z));assert bd*Z==0 and bd.rank()==4 and T**6==1
assert [abs(x)for x in (T-1).smith_form()[0].diagonal()if abs(x)>1]==[6]*4
assert Z.column_module()==bd.right_kernel()
curve=read(I/'curve-work2-v1.json')['new_nontrivial_compact_adapter'];PP=matrix(ZZ,curve['cycle_map']);M=matrix(ZZ,curve['target_deck_matrix']);J=sparse(curve['actual324edge_map']);HH=matrix(ZZ,curve['explicit_deck_chain_homotopy'])
edge=matrix(ZZ,4,24)
for i in range(4):
 for k in range(1,6):edge[:,6*i+k]=edge.column(6*i+k-1)-PP.column(5*i+k-1)
assert edge*Z==PP and edge*de-M*edge==HH*bd and PP*T==M*PP
assert PP.smith_form()[0].diagonal()==[1]*4 and abs((M-1).det())==1
import theory345_overlap as CC
targetbd=matrix(ZZ,81,324)
for j in range(324):
 for i,c in CC._boundary(1,{j:1}).items():targetbd[i,j]=c
assert targetbd*J==0
loops=matrix(ZZ,324,4)
for k in range(4):
 for i,c in CC.inclusion(1,{(k,):1}).items():loops[i,k]=c
assert J==loops*edge
done('curve',vertices=5,edges=24,integral_H1_rank=20,target_H1_surjection=True,deleted_fixed_point_determinant=int((M-1).det()))

# PD valuation formula checked on independent broad carry grid; Legendre proof is written.
vp=lambda n:sum(ZZ(n)//3**k for k in range(1,1+ZZ(n).nbits()))
num=0
for denom in [1,3,9,27]:
 for a in range(10*denom):
  q=QQ(a)/denom;j=floor(3*q/10)
  for n0 in range(30):
   assert vp(3*n0+j)-vp(n0)==n0
   targetq=3*q-10*j;targetn=3*n0+j
   assert ((targetq+10*(targetn%3))/3,targetn//3)==(q,n0);num+=1
assert factorial(3)==6 and factorial(9)//factorial(3)==60480 and (81*6//9)%81==54
done('PD_Nygaard',independent_exact_carry_valuations=num,intrinsic_precision_counterexample=54,authority='full basis/universal property reviewed in writing; this calculation only verifies finite formulas')

# Actual AS3 finite gluing possibilities from mod3 commutation, followed by integral checks.
N=matrix(GF(3),[[0,0],[1,0]]);valid=[]
for vals in product(range(3),repeat=4):
 Qm=matrix(GF(3),2,2,vals)
 if Qm.det()==1 and Qm*N==N*Qm:valid.append(tuple(int(x)for x in Qm.list()))
assert len(valid)==6
J2=matrix(QQ,[[0,1],[-1,0]]);Q6=block_diagonal_matrix(3*J2,-3*J2,J2);F0=matrix(QQ,[[0,-3],[1,0]])
for row in read(I/'as3-gluing-v1.json')['rows']:
 TT=matrix(QQ,row['antiisometry_mod3']);assert tuple(int(x)%3 for x in TT.list())in valid
 BB=identity_matrix(QQ,6);BB[:2,:2]=identity_matrix(QQ,2)/3;BB[2:4,:2]=TT/3;G=BB.T*Q6*BB
 F=matrix(QQ,row['F']);V=3*F.inverse();pull=matrix(QQ,row['q0_pull_model']);push=matrix(QQ,row['q0_push_model'])
 assert G.det()==1 and all(x in ZZ for x in G.list()+F.list()+V.list()) and F.T*G*F==3*G
 assert push*pull==3*identity_matrix(QQ,2) and pull.T*G==J2*push and F*pull==pull*F0
done('AS3',compatible_marked_models=6,actual_q0_selection=False)

# Scalar force and half-density conjugation in formal differentiation.
x,y,t0,aa,bb=SR.var('x y t A B0');K=function('K')(t0);rho=1+x;k=K.diff(t0)
vel=vector(SR,[k/rho,aa*rho**2+bb+(1+4*aa)*t0-2*aa*K]);pressure=-k.diff(t0)*x-(k*k+k)/rho-y
res=[]
for i in range(2):
 lhs=rho*(vel[i].diff(t0)+vel[0]*vel[i].diff(x)+vel[1]*vel[i].diff(y))
 rhs=(rho*vel[i].diff(x)).diff(x)+(rho*vel[i].diff(y)).diff(y)+[0,x][i]-pressure.diff([x,y][i]);res.append((lhs-rhs).simplify_full());assert res[-1]==0
assert ((rho*vel[0]).diff(x)+(rho*vel[1]).diff(y)).simplify_full()==0
f=function('f')(x);h=f/sqrt(rho);conj=(-sqrt(rho)/rho*(rho*h.diff(x)).diff(x)).simplify_full();assert (conj+f.diff(x,2)+f/(4*rho**2)).simplify_full()==0
done('force_cable',PDE_residual=list(map(str,res)),half_density_potential='-1/(4*(1+x)^2)',guard='spatial rho>0; trajectory rho0^2+2K(t)>0; one common K and T')

# Retained all81 normalization: recompute the original transition and every likelihood.
L=matrix(QQ,read(ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json')['boundary_capacitance']);h=1/(2*max(L[i,i]for i in range(81)));tr=identity_matrix(QQ,81)-h*L;q=lcm(v.denominator()for v in tr.list());AA=matrix(ZZ,q*tr)
recs=read(I/'recorder-lowering-v1.json')['rows'];paircount=0
for rr in recs:
 req=read(I/('recorder-'+rr['kind']+'-input-v1.json'));v=vector(ZZ,req['counts']);mass=sum(v);groups=req['partition'];hist=req['history']
 for j,b in enumerate(hist):
  if j:v=AA*v
  v=vector(ZZ,[z if i in groups[b]else 0 for i,z in enumerate(v)])
 nxt=AA*v;posterior=[QQ(z)/sum(v)for z in v];ncoarse=[sum(nxt[i]for i in g)/(q*sum(v))for g in groups];history=sum(v)/(mass*q**(len(hist)-1));cp=rr['result']['original_result']['canonical_pairs']
 expected=[history]+posterior+ncoarse;actual=[cp['history']]+cp['posterior']+cp['next_coarse']
 assert len(expected)==len(actual)
 for z,(a,b)in zip(expected,actual):assert QQ(a)/QQ(b)==z and gcd(ZZ(a),ZZ(b))==1;paircount+=1
 assert all(n>0 for n in rr['result']['recorder']['all_seven_rule_counts'])
done('allpair',canonical_pairs_recomputed=paircount,scope='partition/history-specialized uniformly bounded family, controls independent of count values')

parts=read(ROOT/'campaign-code/theory402/root/positive-retained-work2-output-v1.json')['changed_metrics'];dpp=[]
for rr in read(I/'conditional-kernel-recorder-v1.json')['rows']:
 req=rr['request'];gs=parts[req['partition_index']]['partition'];E=matrix(QQ,81);S0=req['conditioned_vertices']
 for g0 in gs:
  for i,j in product(g0,repeat=2):E[i,j]=QQ(1)/len(g0)
 inv=E.matrix_from_rows_and_columns(S0,S0).inverse();Ec=E-E.matrix_from_columns(S0)*inv*E.matrix_from_rows(S0)
 saved=matrix(QQ,rr['result']['original_result']['full_fine_kernel']);assert saved==Ec and Ec*Ec==Ec and Ec.rank()==len(gs)-len(S0)
 assert all(n>0 for n in rr['result']['recorder']['all_seven_rule_counts']);dpp.append(int(Ec.rank()))
done('conditional_DPP',Schur_kernel_ranks=dpp,guard='condition inclusion S, residual selection T; distinct from history posterior')

# Spectral diagonal-MASA extraction uses actual L81, all six forbidden coincidences.
LL=matrix(QQ,read(ROOT/'campaign-code/theory407/integral-history/transfer-action-v1.json')['M972_finite_action']['actual_vertex_generator']);char=LL.charpoly();unit=read(I/'group-unitary-v1.json')
for rr in unit['spectral_separation_checks']:assert char(QQ(rr['offdiagonal_decay']))==QQ(rr['diagonal_characteristic_value'])!=0
done('full120_inner_unitary',six_offdiagonal_rates_avoid_actual_L_spectrum=True,group_argument='written use of inherited Hamming automorphism order and SL2(F5) perfectness/normal closure')

(D/'independent-exact-output-v1.json').write_text(json.dumps({'schema':'Theory409IndependentBreadthExactReview-v1','checks':out,'automatic_promotions':0},indent=2)+'\n')
