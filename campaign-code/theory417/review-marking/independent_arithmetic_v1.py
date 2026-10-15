from sage.all import *
from pathlib import Path
import json,gzip,hashlib,time
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;t0=time.time()
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
 p=ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
fp='campaign-code/theory417/root/marking/principal174-compilation-v1.json';cp='campaign-code/theory410/root/marking/catalog-Chow-data-v1.json';pp='campaign-code/theory417/root/marking/product312-compilation-v1.json';mp='campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json';qp='campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz';ap='campaign-code/theory416/root/marking/anti-monodromy-candidate-v2.json'
f=read(fp);c=read(cp);p=read(pp);H=matrix(ZZ,f['relation_basis']);A=matrix(ZZ,f['NS_class_matrix'])
# Saturation from the ambient Smith invariants, not producer's computed kernel equality.
hs=[abs(a) for a in H.elementary_divisors() if a];assert hs==[1]*174 and A.rank()==18 and H*A==0
K=matrix(ZZ,c['divisor_relations']);ks=[abs(a)for a in K.elementary_divisors()if a];assert ks==[1]*156
E=matrix(ZZ,p['principal174_coordinates']);assert E*H==K.augment(zero_matrix(ZZ,156,18))
G=matrix(ZZ,c['generator_Hodge40']);L=zero_matrix(ZZ,312,352)
for j in range(2):
 for i in range(156):
  for a in range(174):L[156*j+i,2*a+j]=K[i,a]
assert L*G==0 and G.rank()==40 and [abs(a)for a in L.elementary_divisors()if a]==[1]*312
# Last four generator rows are independent modulo all products.
assert G[:348].rank()==36 and G[:350].rank()==38 and G.rank()==40
old=read(f['old114_compilation']['path']);S=E[:,:90]*matrix(ZZ,old['old_relation_function_exponents']);C24=E[:,90:114];C60=E[:,114:]
assert S*matrix(ZZ,old['old_function_divisors'])+C24*matrix(ZZ,old['new_function_divisors'])+C60*matrix(ZZ,f['new60_divisors'])==K.augment(zero_matrix(ZZ,156,18))
deg=[]
for i in range(156):
 extra=4*sum(abs(v)for v in C24[i])+sum(abs(v)*d for v,d in zip(C60[i],f['new60_degrees']))
 dn=sum(max(0,v)*d for v,d in zip(S[i],old['old_homogeneous_weights']))+extra
 dd=sum(max(0,-v)*d for v,d in zip(S[i],old['old_homogeneous_weights']))+extra
 assert dn==dd;deg.append(int(dn))
assert deg==p['function_degrees_before_cancellation'];print('Independent integral kernels and all156 recipe expansions PASS',flush=True)
m=read(mp);q=json.load(gzip.open(ROOT/qp,'rt'));labels=sorted(map(int,m['right_representation']),reverse=True);ident=m['original_identity_label'];non=[g for g in labels if g!=ident]
acts={g:matrix(ZZ,m['right_representation'][str(g)]).inverse().transpose()for g in labels};mul=q['quotient_multiplication']
assert all(acts[g]*acts[h]==acts[mul[g][h]]for g in labels for h in labels)
# Reversed labels and coboundary rows; Smith torsion combined with rational finite-group acyclicity.
pairs=[(g,h)for h in non for g in non];d1=zero_matrix(ZZ,392,56)
for i,(g,h)in enumerate(pairs):
 for j,x in enumerate(non):
  block=(acts[g] if x==h else zero_matrix(ZZ,8))+(identity_matrix(ZZ,8)if x==g else zero_matrix(ZZ,8))-(identity_matrix(ZZ,8)if x==mul[g][h]else zero_matrix(ZZ,8))
  d1[8*i:8*i+8,8*j:8*j+8]=block
s1=[abs(a)for a in d1.elementary_divisors()if a];h2=[int(a)for a in s1 if a>1];assert len(s1)==48 and h2==[2]*4
d0=block_matrix(ZZ,[[acts[g]-identity_matrix(ZZ,8)]for g in non]);assert d1*d0==0
s0=[abs(a)for a in d0.elementary_divisors()if a];h1=[int(a)for a in s0 if a>1];assert len(s0)==8 and h1==[2]*4
z=m['original_central_minus1_label'];assert acts[z]==-identity_matrix(ZZ,8) and matrix(QQ,2,2,q['actual_section_lifts'][z])==-identity_matrix(QQ,2)
print('Independent Q8 alternate Smith proof PASS',flush=True)
perms=[tuple(r['anti_conic_permutation'])for r in read(ap)['results']];identity=tuple(range(96));group={identity};todo=[identity]
while todo:
 a=todo.pop()
 for b in perms:
  v=tuple(a[b[i]]for i in range(96))
  if v not in group:group.add(v);todo.append(v)
orb0={g[0]for g in group};pairs={(g[0],g[12])for g in group};assert len(group)==144 and len(orb0)==48 and len(pairs)==144
assert len([g for g in group if g[0]==0])==3
# Differential multiplication map in reversed coefficient order.
R=PolynomialRing(QQ,['A2','A1','A0','B3','B2','B1','B0']);A2,A1,A0,B3,B2,B1,B0=R.gens();T=PolynomialRing(R,'s');s=T.gen();aa=A0*s**2+A1*s+A2;bb=B0*s**3+B1*s**2+B2*s+B3
columns=[-3*aa**2*s**j for j in range(3)]+[2*bb*s**j for j in range(4)];J=matrix(R,7,7,lambda i,j:columns[j][i]);rr=aa.resultant(bb)
assert J.det()==-432*rr**2 # reversing A group(3) and B group(4) changes sign
riemann=1+ZZ(144)/2*(-2+sum(QQ(1)-QQ(1)/e for e in [3,2,3,6]));assert riemann==49
out=dict(schema='Theory417IndependentArithmeticReview-v1',automatic_promotions=0,inputs=[pin(x)for x in [fp,cp,pp,mp,qp,ap]],
 independent_methods=['Ambient Smith saturation avoids producer kernel equality method.','Q8 reversed normalized labels and H2 from Smith d1 plus rational finite group acyclicity; no reliance on producer mod101 d2 rank.','Direct permutation closure, coefficient multiplication differential with reversed coordinates.'],
 full192_kernel=dict(rank=174,ambient_smith_nonzero=hs,NS_rank=18),original352_kernel=dict(rank=312,ambient_saturated=True,product_rank=36,plus_axes_rank=38,full_rank=40,all156_shared_function_expansions=True,basis_degree_range=[min(deg),max(deg)]),
 q8=dict(H2=h2,H1=h1,d1_rank=48,d0_rank=8,actual_action_homomorphism=True,central_lift_minus_I2=True,central_module_minus_I8=True),cover=dict(group_order=144,first_orbit=48,first_stabilizer=3,ordered_pair_orbit=144,pair_stabilizer=1,reversed_Jacobian_constant=-432,original_Jacobian_constant=432,genus=int(riemann)),elapsed_seconds=time.time()-t0)
(D/'independent-arithmetic-receipt-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS independent arithmetic',time.time()-t0)
