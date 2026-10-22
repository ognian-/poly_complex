"""Standalone exact polynomial, period, lattice and arithmetic verification.
Run: sage -python verify_v1.py. No repository imports; no output mutation.
"""
from pathlib import Path
import sys,json,time
from itertools import product as iproduct
from sage.all import *
P=Path(__file__).resolve().parent;S=P/'supplement'
sys.path.insert(0,str(S))
import orbit_core_v1 as core
start=time.time();checks=[]
def load(name):return json.loads((S/name).read_text())
def done(name):checks.append(name);print('PASS '+name,flush=True)

def geometry():
 a=load('linkage-scroll-certificate-v1.json');Q=PolynomialRing(QQ,'x');L=NumberField(Q(a['field_polynomial']),'a')
 R=PolynomialRing(L,6,'x');x=R.gens();x0,x1,x2,x3,x4,x5=x
 z=L(a['zeta8']);c=L(a['c']);s=z-z**3
 assert z**4==-1 and c**2==z+z**3 and s**2==2
 F=x0**8+x1**8-x2**8+x3**8+x4**8-x5**8;assert F==R(a['F'])
 A=x0*x1;B=x3*x4;U=x0**4+x1**4;V=x3**4+x4**4;C=x2**4;D=x5**4;K=s*A*A;M=s*B*B;T=prod(x)
 q=[A*x5*x5-B*x2*x2,K*U-C*V,K*K-V*V+M*M];assert q==list(map(R,a['unsaturated_Q']))
 I=R.ideal(list(map(R,a['surface']['generators'])));IQ=R.ideal(q)
 assert I==IQ.saturation(R.ideal(T))[0] and I.radical()==I and I.quotient(R.ideal(T))==I
 for row in a['saturation_memberships']:
  assert T**row['coordinate_product_power']*R(row['generator'])==sum(R(co)*f for co,f in zip(row['multipliers'],q))
 assert list(I.hilbert_polynomial())==[1184,-512,64]
 J=R.ideal(F,q[0],q[1]);E=J.quotient(I)
 assert E==R.ideal(list(map(R,a['residual']['generators'])))
 ZZ=[R.ideal(x2*x2-cc*A,x5*x5-cc*B,U-cc*cc/s*V)for cc in [c,-c,z*z*c,-z*z*c]]
 union=ZZ[0]
 for Zi in ZZ[1:]:union=union.intersection(Zi)
 for Zi,record in zip(ZZ,a['four_residual_ideals']):
  assert Zi==R.ideal(list(map(R,record['generators']))) and Zi.radical()==Zi and Zi.saturation(R.ideal(x))[0]==Zi
 T0=R.ideal(x0,x2,F);T1=R.ideal(x1,x2,F);support=union.intersection(T0).intersection(T1)
 P6=PolynomialRing(L,['k','l','v','a0','b0','u0']);k,l,v,a0,b0,u0=P6.gens()
 target=P6.ideal(k*b0-l*a0,k*u0-v*a0,l*u0-v*b0,v*v-k*k-l*l,u0*u0-a0*a0-b0*b0,v*u0-k*a0-l*b0)
 assert target.is_prime() and 2*target.hilbert_polynomial()[2]==4
 phi=P6.hom([K,M,V,C,D,U],R);pull=R.ideal([phi(f)for f in target.gens()]).saturation(R.ideal(x))[0]
 opposite=R.ideal(A*x5*x5+B*x2*x2,q[1],q[2]).saturation(R.ideal(T))[0]
 assert pull.radical()==pull and pull.saturation(R.ideal(T))[0]==pull
 assert (I+opposite).dimension()==2 and (I+E).dimension()==2
 assert R.ideal(K,M,V,C,D,U).radical()==R.ideal(x)
 exact=[(I.intersection(E),J),(E.saturation(R.ideal(T))[0],union),(E.radical(),support),(pull,I.intersection(opposite)),(I.quotient(R.ideal(T)),I)]
 for row,(left,right) in zip(a['exact_ideal_equalities'],exact):
  lg=list(map(R,row['left_generators']));rg=list(map(R,row['right_generators']))
  assert R.ideal(lg)==left and R.ideal(rg)==right
  for f,coeff in zip(lg,row['left_in_right_lifts']):assert f==sum(R(q)*g for q,g in zip(coeff,rg))
  for f,coeff in zip(rg,row['right_in_left_lifts']):assert f==sum(R(q)*g for q,g in zip(coeff,lg))
  assert list(left.groebner_basis())==list(map(R,row['common_reduced_Groebner_basis']))==list(right.groebner_basis())
 assert T0.reduce(s*B*B*x1**4-V*x5**4)!=0
 # Corrupt a genuine supplied multiplier: this must fail algebra, regardless of hashes.
 witness=a['saturation_memberships'][0];coeff=list(map(R,witness['multipliers']));coeff[0]+=1
 assert sum(co*f for co,f in zip(coeff,q))!=T**witness['coordinate_product_power']*R(witness['generator'])
 done('global ideal identities, saturation, radicality, boundary unit and corrupted-multiplier rejection')

def lattices():
 K,L,R,x,F,z,c,s,D,PS=core.setup();ii=z*z;r=c/z
 a=load('orbit-lattice-output-v1.json');A=a['Aoki'];f=load('full-pham-output-v2.json');g=load('galois-marking-output-v1.json');h=load('rank37-corollary-v1.json')
 chars,co=core.terms('Z_c');assert chars==list(map(tuple,A['characters']))
 phases=list(map(tuple,A['phases']));pattern=lambda w:tuple(sum(x*y for x,y in zip(alpha,w))%8 for alpha in chars)
 keys=[pattern(w)for w in phases];assert len(set(keys))==128
 assert {pattern((0,)+w)for w in iproduct(range(8),repeat=5)}==set(keys)
 MA=matrix(ZZ,[core.flatten(core.phase_vector('Z_c',w))/1024 for w in phases])
 H=matrix(ZZ,A['integral_basis_coefficients']);U=matrix(ZZ,A['integral_basis_in_orbit_generators']);C=matrix(ZZ,A['orbit_in_integral_basis'])
 assert MA==matrix(ZZ,A['orbit_coefficient_matrix']) and U*MA==H and C*H==MA and H.rank()==36
 GA=matrix(ZZ,core.gram([core.phase_vector('Z_c',w)for w in phases],chars));G=matrix(ZZ,A['Gram'])
 assert U*GA*U.transpose()==G and C*G*C.transpose()==GA
 assert list(G.elementary_divisors())==[32]*4+[128]*16+[512]*16 and G.det()==2**276
 exponent={6:5,4:2,2:3}
 weights=[co[j]*r**(exponent[alpha[2]]+exponent[alpha[5]])*z**(-(alpha[2]+alpha[5])//2)*prod(1-z**(-q)for q in alpha)/(ii*8**7)for j,alpha in enumerate(chars)]
 periods={k:QQ(sum(weights[j]*z**k[j]for j in range(36)))for k in keys}
 assert sorted(periods.values())==[-1]*4+[0]*120+[1]*4
 P128=matrix(ZZ,[[periods[tuple((a+b)%8 for a,b in zip(ki,kj))]for kj in keys]for ki in keys])
 assert P128==matrix(ZZ,f['all_orbit_Pham_period_matrix'])
 B=U*P128;assert B==matrix(ZZ,f['integral_basis_Pham_period_matrix']) and C*B==P128
 BF=B.augment(matrix(ZZ,36,1));dual=matrix(ZZ,f['integral_dual_cycles_in_Pham_plus_plane']);assert BF*dual.transpose()==identity_matrix(ZZ,36)
 E37=matrix(ZZ,[[0]*128+[1]]+list(BF));assert E37*matrix(ZZ,h['explicit_dual_cycles_in_Pham_plus_plane']).transpose()==identity_matrix(ZZ,37)
 K16=CyclotomicField(16,'eta');eta=K16.gen();Rp=PolynomialRing(K16,6,'y');y=Rp.gens();sub=Rp.hom([y[0],y[1],y[0],y[3],eta*y[1],y[3]],Rp)
 assert sub(y[0]**8+y[1]**8-y[2]**8+y[3]**8+y[4]**8-y[5]**8)==0
 assert all(alpha[0]+alpha[2]!=8 for alpha in chars)
 done('literal determinant, 32768 phases, period normalization, integral basis, Gram and rank36/rank37 unit duals')
 actions=[];embeddings=[];pivot=H.pivots();Hinv=H.matrix_from_columns(pivot).inverse()
 for row in g['field_embeddings']:
  power=row['zeta_image_power'];sign=1 if row['label'].endswith('+1')else -1;cp=sign*c*(1 if power in [1,3]else ii)
  def sigma(t,power=power,cp=cp):return sum(K(L(t)[j])[k]*z**(power*k)*cp**j for j in range(2)for k in range(4))
  sig8=matrix(QQ,[core.flatten([sigma(c**j*z**k)])for j in range(2)for k in range(4)])
  transformed=matrix.block([[H.matrix_from_columns(range(8*j,8*j+8))*sig8 for j in range(36)]])
  T=matrix(ZZ,transformed.matrix_from_columns(pivot)*Hinv)
  assert T==matrix(ZZ,row['Aoki_basis_action']) and T*H==transformed and T*G*T.transpose()==G
  w=row['literal_seed_phase'];x0,x1,x2,x3,x4,x5=x
  fs=[x2*x2-c*x0*x1,x5*x5-c*x3*x4,x0**4+x1**4-ii*(x3**4+x4**4)]
  phase=R.hom([z**b*q for b,q in zip(w,x)],R)
  conjugates=[R({ex:sigma(co)for ex,co in f0.dict().items()})for f0 in fs]
  assert phase(fs[0])==z**(2*w[2])*conjugates[0] and phase(fs[1])==z**(2*w[5])*conjugates[1] and phase(fs[2])==conjugates[2]
  actions.append(T);embeddings.append((row['label'],sigma,cp))
 labels=[r[0]for r in embeddings]
 for i,(_,sigma,_) in enumerate(embeddings):
  for j,(_,tau,_) in enumerate(embeddings):
   k=next(k for k,(_,rho,cp)in enumerate(embeddings)if rho(z)==sigma(tau(z))and cp==sigma(tau(c)))
   assert g['composition_table'][i][j]==labels[k] and actions[j]*actions[i]==actions[k]
 I=identity_matrix(ZZ,36);fixed=matrix.block([[T-I for T in actions]]).left_kernel().basis_matrix();assert fixed.nrows()==6
 N=sum(actions,matrix(ZZ,36,36));NC=matrix(ZZ,[fixed.row_module().coordinate_vector(row)for row in N.rows()]);ns=[int(q)for q in NC.elementary_divisors()if q]
 assert ns==[1,1,2,2,8,8]
 done('literal scheme conjugations, 64 group laws, fixed lattice saturation and norm index256')
 return B,dual,H,U,G,a

if __name__=='__main__':
 geometry();lattices();print(json.dumps({'schema':'Theory442PortableOcticVerification-v1','status':'PASS','checks':checks,'seconds':time.time()-start,'automatic_promotions':0,'scope':'exact finite certificates; written analytic and geometric arguments remain necessary'},indent=2))
