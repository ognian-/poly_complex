from sage.all import *
from pathlib import Path
from itertools import product
import json,hashlib,datetime,time
D=Path(__file__).parent
started=time.monotonic()
def pin(p):
 b=Path(p).read_bytes();return {'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
# Actual transported circle: the sign agrees with d(A)+[B,A].
R=PolynomialRing(ZZ,names=['g','a00','a01','a10','a11','b00','b01','b10','b11','s'])
g,a00,a01,a10,a11,b00,b01,b10,b11,s=R.gens()
A=matrix(R,2,[a00,a01,a10,a11]);B=matrix(R,2,[b00,b01,b10,b11]);I=identity_matrix(R,2);T=matrix(R,[[1,g],[0,1]]);Ti=matrix(R,[[1,-g],[0,1]])
phi=T*A*Ti;deltaB=(I+B)*phi-A*(I+B)
f=(I+B).det()-1
vf=sum(f.derivative(x)*deltaB[i,j]for x,(i,j)in zip([b00,b01,b10,b11],[(0,0),(0,1),(1,0),(1,1)]))
assert vf==0 and f==B.trace()+B.det()
# Finite gauge change P=I+sE12, an integral invertible matrix over every base.
P=matrix(R,[[1,s],[0,1]]);Pi=matrix(R,[[1,-s],[0,1]])
Bp=Pi*(I+B)*T*P*Ti-I
assert (I+Bp).det()==(I+B).det()
# The inherited hostile commutator and the exact quadratic defect.
AA=diagonal_matrix(R,[1,-1]);BB=matrix(R,[[0,0],[1,0]])
comm=(AA*BB-BB*T*AA*Ti).trace();assert comm==2*g
hostile=diagonal_matrix(R,[s,-s]);assert hostile.trace()==0 and (I+hostile).det()-1==-s**2
R2=PolynomialRing(GF(2),'s');s2=R2.gen();assert (identity_matrix(R2,2)+diagonal_matrix(R2,[s2,-s2])).det()-1==s2**2
# A nonzero corrected determinant-one path with nonzero trace starts at second order.
Bc=matrix(R,[[s**2,s],[s,0]]);assert (I+Bc).det()==1 and Bc.trace()==s**2
# Exact determinant-polarization: the first possible missing term.
polar=(A+B).det()-A.det()-B.det();assert polar==A.trace()*B.trace()-(A*B).trace()
det={'coefficient':'Z[g,a_ij,b_ij,s], plus F2[s]/s^3 hostile','f':str(f),'gauge_vector':[[str(x)for x in row]for row in deltaB.rows()],'directional_derivative':str(vf),'finite_upper_unipotent_gauge_invariant':True,'all_invertible_gauge_proof':'(I+Bprime)T=P^-1((I+B)T)P; determinants cancel over any commutative ring.','inherited_trace_commutator':str(comm),'trace_zero_hostile_determinant_defect':str(-s**2),'mod2_hostile_survives':True,'corrected_path':[[str(x)for x in row]for row in Bc.rows()],'corrected_path_trace':str(Bc.trace()),'polarized_quadratic_correction':str(polar),'source_mechanism_boundary':'Source requires cyclic trace and complex coefficients; the actual cellular trace fails cyclicity. Integral determinant reconstruction is independent receiver-local mathematics motivated by that guard, not an imported semiregularity theorem.','unproved':['integral derived trace-fiber equivalence','higher coherences on cellular cone','Floer/physical maps']}
# Actual ramification coordinate-change class; no global chart asserted.
S=PolynomialRing(ZZ,names=['q','U','B','H','a']);q,U,b,H,a=S.gens();Phi=matrix(S,[[U,-q*b],[-b,U]]);Phip=matrix(S,[[a*U,-a*a*q*b],[-b,a*U]])
D0=diagonal_matrix(S,[1,a]);D1=diagonal_matrix(S,[a,a*a]);assert D0*Phip==Phi*D1
# Koszul total free resolution: F0=R²,F1=R²+R²,F2=R².
d1=Phi.augment(H*identity_matrix(S,2));d2=(-H*identity_matrix(S,2)).stack(Phi)
d1p=Phip.augment(H*identity_matrix(S,2));d2p=(-H*identity_matrix(S,2)).stack(Phip)
C1=block_diagonal_matrix(D1,D0);C2=D1
assert d1*C1==D0*d1p and d2*C2==C1*d2p and d1*d2==0
cech={'coordinate_change':'zprime=a*z, qprime=a²q, Uprime=aU, Bprime=B, Hprime=H; a a unit','D0':list(map(list,D0.rows())),'D1':list(map(list,D1.rows())),'F1_transition':list(map(list,C1.rows())),'F2_transition':list(map(list,C2.rows())),'chain_squares_exact':True,'determinants':[str(D0.det()),str(C1.det()),str(C2.det())],'bounded_conclusion':'The actual ramification resolution has compatible unequal-degree transition maps for this restricted coordinate-change class. This is not an actual global cover, a global Ext dimension or d2.'}
# Actual source action on projective cylinders; higher power reconstructed directly.
K=QuadraticField(2,'rt');rt=K.gen()
def canon(v,m):
 j=next(i for i,x in enumerate(v)if x%2);u=power_mod(v[j],-1,m);return tuple((u*x)%m for x in v)
def cells(n):
 m=2**n;return sorted({canon(v,m)for v in product(range(m),repeat=3)if any(x%2 for x in v)})
C=cells(1)
def compression(power):
 n=power+1;Cn=cells(n);normal=K(1)/(2**power);E=matrix(K,len(Cn),7);V=matrix(K,len(Cn),7)
 for i,x in enumerate(Cn):
  E[i,C.index(canon(x,2))]=normal;z=x;rho=K(1)
  for j in range(power):
   if z[0]%2:z=(z[0],2*z[1],2*z[2]);rho/=2
   else:z=(z[0]//2,z[1],z[2]);rho*=rt
  V[i,C.index(canon(z,2))]=normal*rho
 assert E.T*E==1 and V.T*V==1
 return E.T*V
G=compression(1);G2=compression(2);G3=compression(3)
U=matrix(K,7)
for j,x in enumerate(C):U[C.index(canon((x[0]+x[1],x[1],x[2]),2)),j]=1
M2=G2-G*G;M3=G3-G*G*G;loss=identity_matrix(K,7)-G.T*G
assert loss*loss==loss and loss.rank()==3
# G is not strict: rank3 projection defect means four singular values1.
noncomm=G*U-U*G
compression_result={'field':'Q(sqrt2)','basis7':C,'G2':list(map(list,G2.rows())),'G2_minus_Gsquare':list(map(list,M2.rows())),'memory_rank_at2':int(M2.rank()),'memory_rank_at3':int(M3.rank()),'G_shear_commutator_rank':int(noncomm.rank()),'defect_rank':3,'strict_contraction_rejected':True,'source_Ando_pair_rejected':bool(noncomm),'actual_source_powers_preserved':True,'bounded_conclusion':'At n=2,3 only. A semigroup dilation of G compresses to G^n by definition; it recovers actual source powers only where the computed memory difference vanishes. Group inversion and original PF state/clock remain separate.'}
out={'schema':'Theory417SourceSurpriseExactProbes-v1','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'proposal_freeze':pin(D/'proposal-freeze-v1.json'),'implementation':pin(__file__),'determinant':det,'same_W_transition':cech,'compression':compression_result,'automatic_promotions':0,'authority':'advisory exact symbolic computations with written algebraic reconstruction; no atlas mutation','runtime_seconds':time.monotonic()-started}
(D/'exact-probes-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
print('PASS determinant and same-W transition; memory ranks',M2.rank(),M3.rank(),'commutator',noncomm.rank())
