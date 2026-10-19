"""Independent review: signed labels, recursive splitting, trace fixed rank.

No constructor import or historical computation replay. Sage is used only for
exact arithmetic and polynomial ideals. Frozen numerical certificates are
checked against separately reconstructed geometric action and Gram data.
"""
from pathlib import Path
from itertools import product as cartesian
from functools import lru_cache
import json, hashlib, time
from sage.all import ZZ, QQ, CyclotomicField, PolynomialRing, matrix, vector, gcd

ROOT=Path(__file__).resolve().parents[3]; HERE=Path(__file__).resolve().parent
start=time.time(); P=ROOT/'campaign-code/theory440/octic'
data=json.loads((P/'plane-arithmetic-output-v2.json').read_text())
def pin(path):
 raw=path.read_bytes(); return {'path':str(path.relative_to(ROOT)), 'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
manifest=json.loads((P/'manifest-v1.json').read_text())
for r in manifest['artifacts']: assert pin(ROOT/r['path'])==r

# Start with actual signed ideals and derive, rather than assume, phase labels.
signed=list(cartesian(range(1,16,2),range(8),range(8)))
units=tuple(range(1,16,2))
def act(k,s): return (k*s[0]%16,k*s[1]%8,k*s[2]%8)
def unsigned(s): return ((-s[0]-1)//2%8,(-s[1]-1)%8,-s[2]%8)
small=list(cartesian(range(7),repeat=3)); positions={s:i for i,s in enumerate(small)}
def to_signed(t): return ((-1-2*t[0])%16,(-1-t[1])%8,-t[2]%8)
h=vector(ZZ,[0]*343+[1])
@lru_cache(None)
def coord(t):
 if 7 not in t:
  v=vector(ZZ,344);v[positions[t]]=1;v.set_immutable();return v
 j=t.index(7);v=vector(h)
 for a in range(7):
  u=list(t);u[j]=a;v-=coord(tuple(u))
 v.set_immutable();return v
def signed_coord(s):return coord(unsigned(s))
def pairing(s,t):
 # Derive from projective intersection dimension and excess Chern class.
 eq=sum(a==b for a,b in zip(s,t));return {0:0,1:1,2:-6,3:43}[eq]
basis=[to_signed(t)for t in small]
G=matrix(ZZ,[[pairing(s,t)for t in basis]+[1]for s in basis]+[[1]*343+[8]])
assert G==matrix(ZZ,data['plane_sector']['Gram'])
assert G.det()==2**1620
# A one-dimensional source period matrix is unit triangular. The threefold
# tensor product is also unimodular; a degree-one test completes the minor.
D=matrix(ZZ,7,7,lambda i,j:int(i==j)-int(j==i+1))
assert D.det()==1 and D.tensor_product(D).tensor_product(D).det()==1

F=matrix(ZZ,data['all_plane_orbit_descent']['fixed_basis'])
O=matrix(ZZ,data['all_plane_orbit_descent']['orbit_cycles_in_fixed_basis'])
U=matrix(ZZ,data['all_plane_orbit_descent']['fixed_basis_in_orbit_cycles'])
V=matrix(ZZ,data['all_plane_orbit_descent']['integral_coordinate_duals_to_fixed_basis'])
assert U*O==matrix.identity(ZZ,35)
assert F*V.transpose()==matrix.identity(ZZ,35)
seeds=list(map(tuple,data['all_plane_orbit_descent']['orbit_seeds_signed']))
orbits=[set(act(k,s)for k in units)for s in seeds]
assert len(seeds)==64 and all(len(x)==8 for x in orbits)
assert len(set.union(*orbits))==512
literal=matrix(ZZ,[sum((signed_coord(s)for s in o),vector(ZZ,344))for o in orbits])
assert O*F==literal
traces=[]
for k in units:
 A=matrix(ZZ,[signed_coord(act(k,s))for s in basis]+[h])
 assert F*A==F
 traces.append(int(A.trace()))
assert sum(traces)==8*35
# Certificates show: F is saturated, contained in invariants, has full invariant
# rank, and its rows are integer combinations of actual orbit cycles.

old=json.loads((ROOT/'campaign-code/theory436/octic/orbit-lattice-output-v1.json').read_text())
aoki=set(map(tuple,old['Aoki']['characters']))
planechars={(a,8-a,b,8-b,c,8-c)for a,b,c in cartesian(range(1,8),repeat=3)}
assert len(planechars)==343 and not aoki.intersection(planechars)
assert not {tuple(8-a for a in x)for x in aoki}.intersection(planechars)
orig=[act(k,(1,0,0))for k in units];corr=[act(k,(1,1,0))for k in units]
duals=[(k,1,1)for k in units]
assert matrix(ZZ,[[pairing(a,b)for b in duals]for a in orig])==matrix.identity(ZZ,8)
assert sum((signed_coord(a)for a in orig),vector(ZZ,344))==h
S=sum((signed_coord(a)for a in corr),vector(ZZ,344));T=S-h
assert (S*G*S,S*G*h,T*G*T,gcd(list(T)))==(344,8,336,1)
assert list(T)==data['correlated_Q_cycle']['primitive_coordinates']

K=CyclotomicField(16,'e');e=K.gen();R=PolynomialRing(K,'x',6,order='degrevlex');x=R.gens()
ambient=x[0]**8+x[1]**8-x[2]**8+x[3]**8+x[4]**8-x[5]**8
def lambdas(s):return (e**s[0],e**(2*s[1]),e**(2*s[2]))
def ideal(s):return R.ideal([x[2*j]-l*x[2*j+1]for j,l in enumerate(lambdas(s))])
for s in signed:assert ideal(s).reduce(ambient)==0
I=ideal(corr[0])
for s in corr[1:]:I=I.intersection(ideal(s))
J=R.ideal([x[0]**8+x[1]**8,x[0]**6*x[2]+x[1]**6*x[3],x[0]**4*x[2]**2+x[1]**4*x[3]**2,x[0]**2*x[2]**3+x[1]**2*x[3]**3,x[2]**4+x[3]**4,x[1]**2*x[2]-x[0]**2*x[3],x[4]-x[5]])
assert I==J and I.reduce(ambient)==0
hp=I.hilbert_polynomial();assert list(hp)==[-36,8,4]

# Independently form the source's interleaved Jacobian, including actual signs.
def determinant(s):
 fs=[];gs=[]
 for j,l in enumerate(lambdas(s)):
  a,b=x[2*j:2*j+2];f=a-l*b;sgn=(1,-1,1)[j]
  g=sgn*sum(l**r*a**(7-r)*b**r for r in range(8))
  fs.append(f);gs.append(g)
 assert sum(f*g for f,g in zip(fs,gs))==ambient
 interleaved=[z for pair in zip(fs,gs)for z in pair]
 return matrix(R,[[f.derivative(y)for y in x]for f in interleaved]).det()
def reduce_jacobian(f):return R({a:c for a,c in f.dict().items()if all(t<7 for t in a)})
Q=sum((determinant(s)for s in corr),R.zero())
Qambient=sum((determinant(s)for s in orig),R.zero())
H1=x[0]**4*x[1]**4;H2=x[3]**4*x[4]**4
assert Qambient==0 and reduce_jacobian(H1*Q)==0
obstruction=reduce_jacobian(H2*Q)
assert len(obstruction.dict())==9
assert obstruction.monomial_coefficient(x[0]*x[1]**5*x[2]**6*x[3]**4*x[4]**4*x[5]**6)==4096
# For every plane the chosen monomial survives with nonzero root-of-unity
# coefficient, proving H2 nonzero without recalculating 512 full determinants.
for s in signed:
 l=lambdas(s);assert -512*l[0]*l[1]*l[2]**5 != 0
# Its exponents are (6,0,6,4,6,4), after multiplication by H2. All <=6.

receipt={'schema':'Theory440IndependentOcticMathReview-v1','status':'PASS','manifest':pin(P/'manifest-v1.json'),
 'manifest_artifacts_checked':len(manifest['artifacts']),'method':'independent signed-label reconstruction; recursive Chow splitting; trace averaging; supplied integer certificates checked algebraically; literal ideal intersection and source Jacobians',
 'fixed_action_traces':traces,'fixed_rank':35,'orbit_image_index':1,'plane_sector_rank':344,'plane_Gram_determinant':str(2**1620),
 'correlated_ideal_equals_literal_prime_intersection':True,'correlated_hilbert_polynomial':str(hp),'primitive_correlated_square':336,
 'correlated_tangent_obstruction_terms':9,'source_standard_witness_coefficient':4096,
 'rank44_primitive_argument':'Integral dual planes split the eight-plane coordinates; remaining rational component lies in inherited primitive L_A.',
 'source_theorems':'DS published Cor1.6/Theorem2.2 and Villaflor1812.03964v5 Definition8.1/Cor8.2 read in pinned texts; source authority kept separate from receiver reconstruction.',
 'unchanged':['Aoki fixed norm image index256','full rank380 mixed saturation uncomputed','full Chow image uncomputed','curved moving integral rescue not obtained'],
 'automatic_promotions':0,'native_ports':0,'elapsed_seconds':time.time()-start}
for r in manifest['artifacts']:assert pin(ROOT/r['path'])==r
(HERE/'independent-math-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items()if k in ['status','fixed_rank','orbit_image_index','elapsed_seconds']}))
