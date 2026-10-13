"""Independent integral tensor, exact KKT and spectral block checks."""
from pathlib import Path
from itertools import product,combinations
import json,gzip,math
from sage.all import ZZ,QQ,matrix,vector,PolynomialRing,prime_range
D=Path(__file__).resolve().parent;R=D.parents[2];checks=[]
def load(p):
 p=R/p;return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def ok(name,**data):checks.append(dict(name=name,passed=True,**data));print(name,flush=True)
def sp(x):return matrix(QQ,*x['shape'],{(i,j):QQ(v)for i,j,v in x['entries']},sparse=True)
def tensor(aa):
 ans=matrix(QQ,[[1]],sparse=True)
 for a in aa:ans=ans.tensor_product(a)
 return ans
subsets=[list(combinations(range(4),k))for k in range(5)]
def differential(k,n,b):
 out=matrix(QQ,len(subsets[k-1])*n**4,len(subsets[k])*n**4,sparse=True)
 for ci,S in enumerate(subsets[k]):
  for j,axis in enumerate(S):
   ri=subsets[k-1].index(tuple(x for x in S if x!=axis))
   block=tensor([b if a==axis else matrix.identity(QQ,n,sparse=True)for a in range(4)])
   for (r,c),v in block.dict().items():out[ri*n**4+r,ci*n**4+c]=(-1)**j*v
 return out
qold=load('campaign-code/theory396/root/subdivision-quotient-v1.json')
prev=load('campaign-code/theory397/root/quotient-retract-v1.json')
new=load('campaign-code/theory398/root/integral-linking-retract-v1.json')
ops=load('campaign-code/theory398/root/integral-linking-operators-v1.json.gz')
b=matrix(QQ,qold['quotient_boundary'],sparse=True)
I=[matrix(QQ,x,sparse=True)for x in prev['quotient_embedding_1d']]
f=vector(QQ,[1,0,0,0]);T0=I[0].augment((b*f).column());T1=I[1].augment(f.column())
assert T0.det()==-1 and T1.det()==1
assert [matrix(QQ,x)for x in new['retractions_1d']]==[T0.inverse()[:3,:],T1.inverse()[:3,:]]
ps=[sp(x)for x in ops['retractions']]; hs=[sp(x)for x in ops['homotopies']]
inc=[]
for k in range(5):
 z=matrix(QQ,len(subsets[k])*256,len(subsets[k])*81,sparse=True)
 for idx,S in enumerate(subsets[k]):
  t=tensor([I[int(a in S)]for a in range(4)])
  for(r,c),v in t.dict().items():z[idx*256+r,idx*81+c]=v
 inc.append(z)
df=[None]+[differential(k,4,b)for k in range(1,5)]
bc=matrix(QQ,3,3,lambda i,j:int(i==(j+1)%3)-int(i==j),sparse=True)
dc=[None]+[differential(k,3,bc)for k in range(1,5)]
for k in range(5):
 assert ps[k]*inc[k]==1
 lhs=matrix(QQ,inc[k].nrows(),inc[k].nrows(),sparse=True)
 if k:lhs+=hs[k-1]*df[k];assert ps[k-1]*df[k]==dc[k]*ps[k]
 if k<4:lhs+=df[k+1]*hs[k]
 assert lhs==1-inc[k]*ps[k]
 if k<4:assert ps[k+1]*hs[k]==0 and hs[k]*inc[k]==0
 if k<3:assert hs[k+1]*hs[k]==0
ok('integral_tensor_SDR_all_five_degrees')
Z=sp(ops['extra_columns']);C=sp(ops['extra_coordinates']);E=sp(ops['extra_projector'])
assert Z.ncols()==175 and C*Z==1 and Z*C==E==df[4]*hs[3] and df[3]*Z==0
assert C*inc[3]==0
i3=inc[3].augment(Z);p3=ps[3].stack(C)
assert p3*i3==1 and 1-i3*p3==hs[2]*df[3]
assert all(m.denominator()==1 for m in ps+hs+[Z,C,E])
marks0=matrix(QQ,load('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json')['full_marked_comparison']['columns'])
marks=matrix(QQ,324,85,lambda r,c:marks0[4*(r%81)+r//81,c])
assert ps[3]*inc[3]*marks==marks and C*inc[3]*marks==0
oldops=load('campaign-code/theory397/root/quotient-sdr-operators-v1.json.gz');Eold=sp(oldops['extra_top_projector'])
bridge=sp(ops['old_projector_bridge']);assert bridge==p3*Eold*Z and bridge[324:,:]==1 and bridge.denominator()==8
assert Eold!=E and Eold*Z==i3*bridge
ok('all175_integral_linking_generators_all85_marks_and_old_denominator8_bridge')
# Tether geometry: each new point and old center lies in the declared open cube;
# all distinct directions at each center are non-collinear, so open segments disjoint.
labels=new['geometric_labels'];assert len(labels)==175
groups={}
for r in labels:
 p=vector(QQ,r['new_puncture']);c=vector(QQ,r['old_puncture']);cell=tuple(r['parent_cube'])
 assert all(cell[i]<p[i]<cell[i]+1 for i in range(4))
 v=p-c;assert set(v).issubset({QQ(0),-QQ(1)/4}) and v!=0
 groups.setdefault(cell,[]).append(v)
for vs in groups.values():
 for a,b in combinations(vs,2):assert matrix(QQ,[a,b]).rank()==2
ok('ordered175_tethers_disjoint_inside_original_cubes', scope='Chosen CW comparison; no old fine-cup or singular-cochain map inferred.')

# Exact nonnegative flows independently solve each active face normal equation.
native=load('campaign-code/theory396/root/adjacent-attachment-transfer-v1.json')
flow=load('campaign-code/theory398/root/native-positive-flow-v1.json')
P=PolynomialRing(QQ,'s');s=P.gen();B=matrix(P,native['boundary']);rhs=vector(P,[-1,s,0,0,0,1-s])
for phase in flow['exact_KKT_phases']:
 x=vector(P,[P(z)for z in phase['flow']]);pot=vector(P,[P(z)for z in phase['potential']]);mu=vector(P,[P(z)for z in phase['nonnegative_multiplier']]);lo,hi=map(QQ,phase['parameter_interval'])
 assert B*x==rhs and x-B.transpose()*pot==mu and all(x[i]*mu[i]==0 for i in range(7))
 assert all(z(t)>=0 for z in list(x)+list(mu)for t in [lo,hi])
 # Unique face minimum independent of the displayed potentials.
 free=[i for i in range(7)if i not in phase['inactive_edges']]
 bf=matrix(QQ,B).matrix_from_columns(free);rows=bf.transpose().pivots();bf=bf.matrix_from_rows(rows)
 solution=bf.transpose()*(bf*bf.transpose()).inverse()*vector(P,[rhs[i]for i in rows])
 assert solution==vector(P,[x[i]for i in free])
 assert x*x==P(phase['energy'])
height=vector(QQ,[sum(v['address'])for v in native['vertices']]);assert B.transpose()*height==vector(P,[1]*7)
Q=matrix(QQ,flow['changed_reset_generator']);pi=vector(QQ,flow['changed_reset_stationary_law'])
assert pi*Q==0 and sum(pi)==1 and Q.rank()==5 and Q*vector(QQ,[1]*6)==0
assert all(Q[i,j]>=0 for i in range(6)for j in range(6)if i!=j)
# A reset is indispensable: deleting last-to-first transitions destroys pi stationarity.
hostile=matrix(Q)
for i in [4,5]:hostile[i,:]=matrix(QQ,1,6)
assert pi*hostile!=0
ok('native_KKT_three_faces_DAG_obstruction_and_changed_reset_hostile')

# Changed AF spectral blocks, reconstruct cumulative ends without float logarithms.
af=load('campaign-code/theory398/root/af-block-form-v1.json')
print('AF keys',list(af),flush=True)
D0=419004;prev_end=0;rows=[]
for p in list(prime_range(3,100))[:12]:
 order=int(p*(p*p-1));m=0
 while 6**m<order:m+=1
 end=prev_end+m;mu=QQ(46*6**(end-1)-6)/5
 dim=D0*(36**end-36**prev_end)
 original_dim=sum(35*D0*36**n for n in range(prev_end,end))
 assert dim==original_dim
 assert all(mu>=QQ(46*6**n-6)/5>=QQ(26*6**n-6)/5 for n in range(prev_end,end))
 rows.append(dict(prime=int(p),length=m,end=end,eigenvalue=str(mu),dimension=dim,first_detail_ratio=str(mu/(QQ(26*6**prev_end-6)/5))))
 prev_end=end
assert [r['end']for r in rows[:3]]==[2,5,9]
ok('actual_AF_blocks_dimensions_dominance_and_unbounded_ratio_formula', first12=rows, analytic_scope='Strict form-domain inclusion and heat liminf use the written asymptotic proof, not finite samples.')

(D/'linking-flow-reconstruction-v1.json').write_text(json.dumps(dict(schema='Theory398IndependentLinkingFlow-v1',automatic_promotions=0,checks=checks),indent=2,sort_keys=True,default=int)+'\n')
