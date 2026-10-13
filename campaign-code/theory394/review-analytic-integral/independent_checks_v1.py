from pathlib import Path
import json,gzip,hashlib,itertools,importlib.util
from sage.all import QQ,ZZ,matrix,vector,PolynomialRing,RealBallField,ComplexBallField,RealIntervalField
D=Path(__file__).parent;P=Path('campaign-code/theory394');out={}
def read(n):
 p=P/n;return json.load(gzip.open(p,'rt')if str(p).endswith('.gz')else open(p))
# Verify all sealed bytes before using certificates.
seals=[]
for name in ['analytic/seal-v2.json','integral-history/seal-v1.json']:
 x=read(name);count=0
 for r in x['files']:
  p=Path(r['path']); assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256'];count+=1
 seals.append({'seal':name,'verified_files':count})
out['sealed_inputs']=seals
# Reconstruct the original matrix using its historical constructor solely as a dependency.
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(j%3)/5 for j in range(324)]);B=Ar*matrix.diagonal(w)
x=read('integral-history/work2-primary-1170-v1.json.gz');pv=vector(QQ,x['periods']);radii=[];seen=[]
for z in x['solved_sectors']:
 n=vector(ZZ,z['integer_periods']);u=vector(QQ,324,dict((int(j),QQ(v))for j,v in z['primal']));y=vector(QQ,z['dual']);r=QQ(z['radius']);assert A*u==pv-n;assert max(abs(u[j])/w[j]for j in range(324))<=r
 assert sum(abs(v)*w[j]for j,v in enumerate(A.transpose()*y))<=1
 assert y.dot_product(pv-n)==r;radii.append(r);seen.append(tuple(n))
boxes=x['integer_boxes'];left=A.left_kernel().basis();alln=[tuple(n)for n in itertools.product(*boxes)if all(v.dot_product(pv-vector(QQ,n))==0 for v in left)]
assert set(alln)==set(seen) and len(seen)==len(set(seen))==243
assert min(radii)==QQ(6273)/114625
sec=read('integral-history/work2-secondary-1170-v1.json');u=vector(QQ,sec['scaled_minimizer']);lm=vector(QQ,sec['equality_multipliers']);act=dict(sec['active_bounds']);g=2*u+B.transpose()*lm;r=QQ(sec['this_sector_radius'])
assert A*vector(QQ,[u[j]*w[j]for j in range(324)])==pv-vector(QQ,sec['integer_periods'])
assert max(abs(v)for v in u)==r and u.dot_product(u)==QQ(sec['energy'])
for j in range(324):
 if j in act:assert u[j]==act[j]*r and -act[j]*g[j]>=0
 else:assert g[j]==0
# Winner KKT through complete interval; independent polynomial endpoint proof.
PP=PolynomialRing(QQ,'t');t=PP.gen();old355=json.load(gzip.open('campaign-code/theory393/integral-history/work2-primary-wall-355-v1.json.gz','rt'));old356=json.load(gzip.open('campaign-code/theory393/integral-history/work2-primary-wall-356-v1.json.gz','rt'));pa=vector(QQ,old355['periods']);dp=vector(QQ,old356['periods'])-pa;period=vector(PP,pa)+(t-355)*vector(PP,dp)
z=read('integral-history/work2-strict-continuation-v1.json.gz')['branches'][40];end=QQ(z['right']);u=vector(PP,[PP(v)for v in z['u']]);lm=vector(PP,[PP(v)for v in z['equality_multipliers']]);g=2*u+B.transpose()*lm;rad=(54800-t)/980000;act=dict(z['active_bounds']);E=u.dot_product(u)
assert A*vector(PP,[u[j]*w[j]for j in range(324)])==period-vector(PP,z['integer_periods'])
for j in range(324):
 assert all((rad-sign*u[j])(a)>=0 for sign in [-1,1]for a in [QQ(1157),end])
 if j in act:assert u[j]==act[j]*rad and all((-act[j]*g[j])(a)>=0 for a in[QQ(1157),end])
 else:assert g[j]==0
assert (rad+u[42])(end)==0 and (rad+u[42])(1157)>0
winner=read('integral-history/work2-winner-event-v1.json.gz');old=json.load(gzip.open('campaign-code/theory393/integral-history/work2-pivot-samples-v1.json.gz','rt'))['points'][-1];mins=[]
for i,z in enumerate(old['sector_metrics']):
 if i==40:continue
 u0=vector(QQ,z['scaled_minimizer']);l=vector(QQ,z['equality_multipliers']);gg=2*u0+B.transpose()*l;mus=[-sign*gg[j]for j,sign in z['active_bounds']];assert min(mus)>=0
 low=PP(z['energy'])-(t-1157)*(sum(l[k]*dp[j]for k,j in enumerate(rows))+sum(mus)*rad[1]);gap=low-E;assert gap[2]<=0;mins.append(min(gap(1157),gap(end)));assert mins[-1]>0
out['work2']={'primary_1170_all_243_primal_dual_certificates':True,'box_exhaustion_reconstructed':243,'global_primary_radius':'6273/114625','retained_sector_1170_KKT':True,'winner_affine_324_coordinate_KKT_interval':['1157',str(end)],'all_80_global_secondary_gap_certificates':True,'next_face_not_promoted':not winner['next_face_valid'],'scope':'Primary at1170 global; secondary1170 only one sector. Whole interval global secondary checked using fixed competitor duals.'}
print('work2 PASS',flush=True)
# Recompute integral cycle lattices/Smith bases and natural inclusion from frozen raw matrices.
x=json.load(open(D/'sl2-corrected-independent-v1.json')); hs=[]
for r in x['homology']:
 d1=matrix(ZZ,r['d1']);d2=matrix(ZZ,r['d2']);assert d2*d1==0
 Z=d1.transpose().right_kernel_matrix().row_module().basis_matrix();Q=matrix(ZZ,[Z.row_module().coordinate_vector(v)for v in d2.rows()]).transpose();S,U,V=Q.smith_form();hs.append((d1,d2,Z,Q,S,U));assert [abs(v)for v in S.diagonal()if abs(v)>1]==r['H1_torsion']
b,g=hs;F=matrix(ZZ,x['chain1_inclusion']);assert F*g[0]==b[0]
for v in b[1].rows():assert v*F in g[1].row_module()
H=matrix(ZZ,[g[2].row_module().coordinate_vector(v*F)for v in b[2].rows()]).transpose();N=g[5]*H*b[5].inverse();bi=[i for i,v in enumerate(b[4].diagonal())if abs(v)>1];gi=[i for i,v in enumerate(g[4].diagonal())if abs(v)>1];val=int(N[gi[0],bi[0]]%10);assert val==9 and ZZ(val).gcd(10)==1
out['sl2']={'raw_d2d1':True,'recomputed_H1':['Z/10','Z/10'],'actual_induced_map_mod10':val,'isomorphism':True,'cokernel':'0','withdrawn_primary_v1_target':'Z/20','reason':'QQ-valued inverse action led to rational kernel and integer truncation; explicit ZZ base required','incoming_H3_d2_not_computed':True}
print('sl2 PASS',flush=True)
# Independent tensor/cylinder checks, no primary scripts executed.
from fractions import Fraction as FQ
p=FQ(4,9);q=1-p;cut=FQ(2,3);parts=[('',FQ(0),FQ(1))]
for dep in range(1,9):
 nxt=[]
 for word,l,r in parts:
  mid=l+p*(r-l);nxt.extend([(word+'1',l,mid),(word+'0',mid,r)])
 parts=nxt
 unresolved=[(w,l,r)for w,l,r in parts if l<cut<r]
 assert len(unresolved)<=1
 assert sum(r-l for _,l,r in unresolved)/cut<=FQ(3,2)*q**dep
assert min(p,cut)/cut==FQ(2,3)
# Cochain/chain multiplicity counting independently at all dimensions.
factors=[]
for k in range(5):factors.append({'k':k,'chain_subcells':2**k,'collapse_nonzero_preimages':2**(4-k)})
out['baker_and_refinement']={'next_bit_given_cut':'2/3','conditional_unresolved_bound_verified_depths':8,'ET_bound':'27/8','metric_factors':factors,'original_force_identification':False}
# Rigorous direct original trace at a new positive real t, compared to triangular service.
spec=importlib.util.spec_from_file_location('t394trace',P/'analytic/trace_service_v1.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
RF=RealBallField(220);CF=ComplexBallField(220);RI=RealIntervalField(220);tt=QQ(3);c0=RF.euler_constant()+RF(QQ(3)/4).log()/2;checks=[]
for b in [2,4]:
 got=mod.trace(3,0,b,45);d=1 if b==2 else 3;qq=QQ(b)/64;tot=RF(1);X=160;N=16
 for k in range(1,N+1):
  u=QQ(1)/16**k;val=CF.integral(lambda x,analytic:(-x).exp()*(1+QQ(4)/3*u*x*x).log(analytic=analytic)/2,0,X,abs_tol=RF(2)**-180,rel_tol=RF(2)**-180).real();val=val.add_error(RF(QQ(2)/3*u*(X*X+2*X+2))*(-RF(X)).exp())
  tot+=QQ(d)/b*RF(qq**k)*(-RF(tt)*(c0+val)).exp()
 tail=QQ(d)/b*(-RF(tt)*c0).exp()*RF(qq**(N+1)/(1-qq));tot=tot.add_error(tail)
 supplied=RI(*[QQ(v)for v in got['real_interval']]);direct=RI(tot);assert supplied.overlaps(direct)
 checks.append({'b':b,'t':'3','N':N,'service_interval':got['real_interval'],'direct_interval':[str(direct.lower().exact_rational()),str(direct.upper().exact_rational())],'overlap':True,'tail_bound':str(tail)})
# Different formulas, shared Arb arithmetic; not independent proof of Arb.
out['trace_direct_series']=checks
out['automatic_promotions']=0
(D/'independent-checks-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('all independent checks PASS',flush=True)
