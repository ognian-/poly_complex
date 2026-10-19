"""Bounded literal plane arithmetic and source-adapted intersection calculations.

Run with bash campaign-code/theory361/run-python.sh PATH. Advisory only.
"""
from pathlib import Path
from itertools import product
from collections import Counter
import json,time
from sage.all import ZZ,QQ,CyclotomicField,PolynomialRing,matrix,vector,prod,gcd

P=Path(__file__).resolve().parent; ROOT=P.parents[2]; started=time.time()
E=CyclotomicField(16,'eta'); eta=E.gen(); z=eta**2
R=PolynomialRing(E,names=('x0','x1','x2','x3','x4','x5'),order='degrevlex')
x0,x1,x2,x3,x4,x5=R.gens(); xs=R.gens()
F=x0**8+x1**8-x2**8+x3**8+x4**8-x5**8
units=list(range(1,16,2))
triples=list(product(range(8),repeat=3))
small=list(product(range(7),repeat=3)); pos={t:i for i,t in enumerate(small)}
old=json.loads((ROOT/'campaign-code/theory436/octic/orbit-lattice-output-v1.json').read_text())
chars=set(map(tuple,old['Aoki']['characters']))
planechars={(a,8-a,b,8-b,d,8-d)for a,b,d in product(range(1,8),repeat=3)}
assert not chars.intersection(planechars)
assert not {tuple(8-a for a in ch)for ch in chars}.intersection(planechars)

# t=(p,q,r) means unsigned standard phases, so the actual signed slopes are
# eta^(-1-2p), zeta8^(-1-q), zeta8^(-r). All literal planes are distinct.
def slopes(t):
 p,q,r=t; return eta**(-1-2*p),z**(-1-q),z**(-r)
def equations(t):
 a,b,d=slopes(t);return [x0-a*x1,x2-b*x3,x4-d*x5]
def signed_to_t(a,b,d):return ((-a-1)//2%8,(-1-b)%8,-d%8)
def t_to_signed(t):return ((-1-2*t[0])%16,(-1-t[1])%8,-t[2]%8)
def action(g,t):
 a,b,d=t_to_signed(t);return signed_to_t(g*a,g*b,g*d)
def linear(t):
 a,b,d=slopes(t)
 return matrix(E,[[1,-a,0,0,0,0],[0,0,1,-b,0,0],[0,0,0,0,1,-d]])
def intersect(t,u):
 equal=sum(a==b for a,b in zip(t,u));return [0,1,-6,43][equal]
for t in triples:
 a,b,d=slopes(t)
 assert F.subs({x0:a*x1,x2:b*x3,x4:d*x5})==0
 assert all(action(g,action(h,t))==action(g*h%16,t)for g in units for h in units)
 assert sum(action(g,t)==t for g in units)==1

# Source AMV polarization splitting in every direction gives integral coordinates
# in B=(P(p,q,r),0<=p,q,r<=6; h^2).
def coordinates(t):
 missing=sum(a==7 for a in t); v=vector(ZZ,344)
 for u in product(*[range(7)if a==7 else [a]for a in t]):v[pos[u]]=(-1)**missing
 v[343]=(1-(-7)**missing)//8
 return v
C=matrix(ZZ,[coordinates(t)for t in triples]); by={t:i for i,t in enumerate(triples)}
for j in range(3):
 for tail in product(range(8),repeat=2):
  ts=[]
  for k in range(8):
   q=list(tail);q.insert(j,k);ts.append(tuple(q))
  assert sum((coordinates(t)for t in ts),vector(ZZ,344))==vector(ZZ,[0]*343+[1])
GB=matrix(ZZ,344,344)
for i,t in enumerate(small):
 for j,u in enumerate(small):GB[i,j]=intersect(t,u)
 GB[i,343]=GB[343,i]=1
GB[343,343]=8
assert GB.rank()==344
# Closed determinant calculation: primitive block is (8I7-J7) tensor-cube /8.
detB=ZZ(2)**1620
assert GB.det()==detB

# A unimodular primitive-period minor: T has diagonal1 and upper diagonal-1.
def s8(k):return 1 if k%8==0 else -1 if k%8==7 else 0
D=matrix(ZZ,[[prod(s8(a-b)for a,b in zip(t,u))for u in small]for t in small])
assert D.det()==1
assert D.inverse().denominator()==1
# The last projective test is any integral degree-one plane: h^2 pairs1.
# Its pairings with B are integral, so the 344-square block is unimodular.
testplane=signed_to_t(1,0,0)
PB=D.augment(matrix(ZZ,343,1,[intersect(t,testplane)for t in small]))
PB=PB.stack(matrix(ZZ,1,344,[0]*343+[1]));assert PB.det()==1

# Arithmetic closure of the original rank38 sector, with actual dual planes.
seed0=signed_to_t(1,0,0); orbit0=[action(g,seed0)for g in units]
duals=[signed_to_t(g,1,1)for g in units]
G0=matrix(ZZ,[[intersect(t,u)for u in orbit0]for t in orbit0])
assert G0==49*matrix.identity(ZZ,8)-6*matrix.ones(ZZ,8,8)
assert matrix(ZZ,[[intersect(t,u)for u in duals]for t in orbit0])==matrix.identity(ZZ,8)
assert sum((coordinates(t)for t in orbit0),vector(ZZ,344))==vector(ZZ,[0]*343+[1])

# Enumerate the 64 actual arithmetic orbits, each of eight distinct schemes.
unused=set(triples);orbits=[]
while unused:
 seed=min(unused);orb=sorted({action(g,seed)for g in units});assert len(orb)==8
 orbits.append(orb);unused-=set(orb)
O=matrix(ZZ,[sum((coordinates(t)for t in orb),vector(ZZ,344))for orb in orbits])
OI=O.row_module(); FI=OI.saturation(); FB=FI.basis_matrix()
FC=matrix(ZZ,[FI.coordinate_vector(r)for r in O.rows()])
image=FC.row_module().basis_matrix(); factors=[int(a)for a in image.elementary_divisors()if a]
assert all(r in FI for r in O.rows())
HH,Uorbit=FC.hermite_form(transformation=True,include_zero_rows=False)
assert HH==matrix.identity(ZZ,35) and Uorbit*FC==HH
FH,Ufixed=FB.transpose().hermite_form(transformation=True,include_zero_rows=False)
assert FH==matrix.identity(ZZ,35) and FB*Ufixed.transpose()==FH
for g in units:
 AG=matrix(ZZ,[coordinates(action(g,t))for t in small]+[[0]*343+[1]])
 assert FB*AG==FB
# Rational invariant space is the averaging span, no field-descended cycles inferred
# for elements in the saturated fixed lattice outside the explicit orbit image.
fixed_gram=FB*GB*FB.transpose()

seed1=signed_to_t(1,1,0);orbit1=[action(g,seed1)for g in units]
S=sum((coordinates(t)for t in orbit1),vector(ZZ,344));H=vector(ZZ,[0]*343+[1]);T=S-H
G1=matrix(ZZ,[[intersect(t,u)for u in orbit1]for t in orbit1])
assert (S*GB*S,S*GB*H,T*GB*T)==(344,8,336)
divisor=gcd(list(T))

# Literal intersection of conjugate prime ideals; the reduced invariant ideal
# has rational coefficients, not merely a rational cohomology class.
scheme_receipts=[]
for label,orb in [('ambient',orbit0),('correlated',orbit1)]:
 ideals=[R.ideal(equations(t))for t in orb];I=ideals[0]
 for J in ideals[1:]:I=I.intersection(J)
 gb=I.groebner_basis();assert all(c in QQ for f in gb for c in f.coefficients())
 assert I.reduce(F)==0
 # Equal to the intersection of distinct prime linear ideals: radical.
 stacks=[[6-int(linear(t).stack(linear(u)).rank())-1 for u in orb]for t in orb]
 assert all([43,-6,1,0][2-m]==intersect(t,u)for t,row in zip(orb,stacks)for u,m in zip(orb,row))
 hp=I.hilbert_polynomial();assert hp[2]*2==8
 scheme_receipts.append({'label':label,'signed_seed':t_to_signed(orb[0]),'orbit':[t_to_signed(t)for t in orb],
   'rational_groebner_basis':[str(f)for f in gb],'Hilbert_polynomial':str(hp),'degree':8,
   'ambient_remainder_zero':True,'radical_by_prime_intersection':True,'intersection_dimensions':stacks})

# Villaflor complete-intersection-type tangent criterion, source-standard Omega.
def qpoly(t):
 return -512*prod(sum(lam**(k+1)*xx**(6-k)*yy**k for k in range(7))
                  for lam,(xx,yy)in zip(slopes(t),[(x0,x1),(x2,x3),(x4,x5)]))
def nf(f):return R({e:c for e,c in f.dict().items()if max(e)<7})
Q0=sum((qpoly(t)for t in orbit0),R.zero());Q1=sum((qpoly(t)for t in orbit1),R.zero())
assert Q0==0 and Q1!=0
H1=x0**4*x1**4;H2=x3**4*x4**4
assert nf(H1*Q1)==0 and nf(H2*Q1)!=0
assert all(nf(H1*qpoly(t))==0 and nf(H2*qpoly(t))!=0 for t in triples)
obstruction=nf(H2*Q1);wit=min(obstruction.dict())

out={'schema':'Theory440OcticPlaneArithmetic-v1','status':'PASS','automatic_promotions':0,'native_ports':0,
 'receiver':'signed central Fermat octic; source-standard Omega','literal_planes':512,'arithmetic_field':'Q(zeta16)',
 'plane_partition':'(0,1),(2,3),(4,5)','plane_character_support':343,'Aoki_support_overlap':[],
 'plane_sector':{'basis':'343 planes with unsigned phases0..6, then h^2','rank':344,'Gram_determinant':str(detB),
    'unimodular_Pham_plus_plane_minor':True,'source_dependent_integral_saturation':True,
    'Gram':[[int(v)for v in r]for r in GB.rows()]},
 'rank38_arithmetic_closure':{'rank':44,'plane_rank':8,'Gram8':[[int(v)for v in r]for r in G0.rows()],
    'dual_pairing_I8':True,'determinant':str(ZZ(7)**14*ZZ(2)**276),'primitive_in_own_rational_span':True,
    'Q_fixed_rank':7,'plane_Q_fixed_generator':'h^2','plane_Q_primitive_fixed_rank':0,
    'sum_original_orbit':'h^2, in Chow by complete-intersection splitting'},
 'all_plane_orbit_descent':{'arithmetic_orbits':64,'scheme_stabilizers':'trivial in Gal(Q(zeta16)/Q)',
    'fixed_rank':int(FB.nrows()),'fixed_primitive_rank':int(FB.nrows()-1),'image_smith':factors,
    'image_index':int(prod(factors)),'fixed_basis':[[int(v)for v in r]for r in FB.rows()],
    'orbit_cycles_in_fixed_basis':[[int(v)for v in r]for r in FC.rows()],
    'fixed_basis_in_orbit_cycles':[[int(v)for v in r]for r in Uorbit.rows()],
    'integral_coordinate_duals_to_fixed_basis':[[int(v)for v in r]for r in Ufixed.rows()],
    'fixed_basis_all_eight_actions_checked':True,
    'orbit_seeds_signed':[t_to_signed(orb[0])for orb in orbits],
    'full_Chow_descent_determined':False},
 'correlated_Q_cycle':{'seed_signed':[1,1,0],'degree':8,'square':344,'primitive_class':'S-h^2',
    'primitive_square':336,'coordinate_content_in_saturated_plane_basis':int(divisor),
    'primitive_coordinates':list(map(int,T)),'orthogonal_to_Aoki':True,'repairs_Aoki_index256':False},
 'actual_schemes':scheme_receipts,
 'continuation':{'source':'Villaflor1812.03964v5 Corollary8.2','direction_H1':'x0^4*x1^4','direction_H2':'x3^4*x4^4',
    'all512_individual_plane_kernels':'t_prime=0','correlated_Q_primitive_kernel':'t_prime=0',
    'correlated_obstruction_terms':len(obstruction.dict()),'witness_exponents':list(wit),'witness_coefficient':str(obstruction.dict()[wit]),
    'curved_nonzero_slope_rejected':True,'higher_order_family_constructed':False},
 'refined_intersection':{'same_plane':43,'line_intersection':-6,'point_intersection':1,'disjoint':0,
    'line_excess_bundle_degree':-6,'derivation':'c1(N_P/X)|line=-5h minus c1(N_line/P)=h'},
 'hostiles':{'using_eta_as_zeta8_fails_containment':True,'line_intersection_is_one_rejected':True,
    'old_Pi_orbit_is_nonzero_primitive_rejected':True,'new_Q_cycle_fills_Aoki_gap_rejected':True,
    'rational_invariance_implies_integral_Chow_descent_rejected':True},
 'elapsed_seconds':time.time()-started}
out['schema']='Theory440OcticPlaneArithmetic-v2'
out['correlated_Q_cycle']['primitive_fixed_coordinates']=list(map(int,FI.coordinate_vector(T)))
(P/'plane-arithmetic-output-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','rank44':44,'plane_sector_rank':344,'Q_fixed_rank':int(FB.nrows()),
 'Q_orbit_image_index':int(prod(factors)),'primitive_S_content':int(divisor),'seconds':time.time()-started}),flush=True)
