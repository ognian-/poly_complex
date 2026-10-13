from sage.all import *
import json,hashlib,importlib.util
from pathlib import Path
P=Path(__file__).parent
out={'schema':'Theory400IndependentGeometryProbes-v1','automatic_promotions':0,'native_ports':0}
# Reconstruct all regular superelliptic eigenforms by local valuations.
forms=[]
for k in range(1,6):
 row=[]
 for i in range(6):
  finite=5-k # t-a=s^6 and z~s at each simple finite branch.
  infinity=5*k-6*i-7 # t=s^-6, z~s^-5, dt~s^-7 ds.
  if finite>=0 and infinity>=0:row.append(i)
 forms.append({'denominator_power':k,'regular_powers':row,'primitive_character':gcd(k,6)==1})
assert [len(x['regular_powers']) for x in forms]==[0,1,2,3,4]
out['primitive_forms']=forms
# Independently reconstruct Kunneth Hodge rows by polynomial convolution.
R=PolynomialRing(ZZ,names=('u','v'));u,v=R.gens()
hs=1+u*u+v*v+20*u*v+u*u*v*v;ha=(1+u)**2*(1+v)**2;hx=hs*ha
hh={f'{p},{p+2}':int(hx.monomial_coefficient(u**p*v**(p+2))) for p in range(3)}
assert list(hh.values())==[2,24,2]
out['HH_minus2']=hh
# Canonical residue subspace and exact invariant projection on a changed norm-one scalar.
K=GF(3**6,'a');a=K.gen();gen=K.multiplicative_generator();c=gen**13
R=PolynomialRing(K,names=('X','Y','Z'));X,Y,Z=R.gens();coords=vector([X,Y,Z]);F=X**28+Y**28+Z**28
monoms=[X**i*Y**j*Z**(25-i-j) for i in range(26) for j in range(26-i) if (i+1)%4==0 and (j+1)%14==0]
assert len(monoms)==3
rows=[]
for label,cc in [('baseline_norm',c),('changed_norm',c*gen**26)]:
 assert cc**28==-1
 U=matrix(K,[[cc,cc,0],[-cc**27,cc**27,0],[0,0,1]])
 V=matrix(K,[[1,0,0],[0,cc,cc],[0,-cc**27,cc**27]])
 for word,M in [('identity',identity_matrix(K,3)),('U',U),('V',V),('UV',U*V),('VU',V*U),('UVU',U*V*U)]:
  xx,yy,zz=M*coords
  assert xx**28+yy**28+zz**28==F
  poly=M.det()*xx**13*yy**6*zz**6
  invariant=sum(poly.monomial_coefficient(m)*m for m in monoms)
  # Closed group average through two cyclic geometric sums, independent of mask.
  alpha=gen**(728//4);beta=gen**(728//14)
  traceX=sum(alpha**i*poly(alpha**i*X,Y,Z) for i in range(4))/K(4)
  average=sum(beta**j*traceX(X,beta**j*Y,Z) for j in range(14))/K(14)
  assert average==invariant
  rows.append({'scalar':label,'word':word,'coefficients':[str(poly.monomial_coefficient(m)) for m in monoms],'nonzero_differential':bool(invariant),'trace_equals_56_average':K(56)*average==K(2)*invariant})
assert any(r['nonzero_differential'] for r in rows if r['scalar']=='changed_norm')
out['hermitian']={'field_modulus':str(K.modulus()),'canonical_invariants':list(map(str,monoms)),'rows':rows,'trace_multiplier_mod3':int(K(56)),'degree_p':56,'degree_q':98,'degrees_prime_to_characteristic':True,'char3_zero_differential_not_nonexistence':'multiplication-by-3 on every elliptic curve is nonzero but has zero differential'}
# Independent metric pullback from embedding Jacobian, with symplectic signs.
R=PolynomialRing(QQ,'q');q=R.gen();L=R.fraction_field();f=1-q*q
# ambient order theta,eta,q1,phi1,q2,phi2. Omega=dtheta^deta-dq1^dphi1+dq2^dphi2, source Definition 2.1.
D=matrix(L,[[1,0,0],[0,1,0],[0,1,0],[0,0,1],[0,1,0],[1,0,1]])
ambient=diagonal_matrix(L,[1,1,1/f,f,1/f,f]);omega=block_diagonal_matrix([matrix(L,[[0,1],[-1,0]]),matrix(L,[[0,-1],[1,0]]),matrix(L,[[0,1],[-1,0]])])
assert D.transpose()*omega*D==zero_matrix(L,3)
G=D.transpose()*ambient*D;assert G.det()==(f+2)**2
Gi=G.inverse();partial=lambda z,k:z.derivative(q) if k==1 else 0
Christ={}
for k in range(3):
 for i in range(3):
  for j in range(3):
   val=sum(Gi[k,l]*(partial(G[l,j],i)+partial(G[l,i],j)-partial(G[i,j],l))/2 for l in range(3))
   if val:Christ[f'{k},{i},{j}']=str(val)
assert len(Christ)==11
out['moment']={'pulled_back_metric':[[str(z) for z in row] for row in G],'determinant':str(G.det()),'pullback_symplectic_zero':True,'nonzero_Christoffels':Christ,'local_chart':'-1<q<1','global_frame_claim':False}
# New primitive11 puncture inputs exercise allowed localization and translation invariance.
spec=importlib.util.spec_from_file_location('one_motive',str(P.parent/'geometry/puncture_one_motive_service_v1.py'));mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
req={'schema':'Theory400PunctureOneMotiveRequest-v1','receiver':'marked-complex-abelian-surface-period-basis4','points':[['0','0','0','0'],['1/11','0','0','0'],['0','1/5','0','0']],'invert_primes':[5]}
a1=mod.check(req);req['invert_primes']=[5,11];a2=mod.check(req)
assert a1['extension_exponent']==55 and a1['remaining_exponent_after_localization']==11 and a2['split_after_localization']
req['points']=[['1/2','0','0','0'],['13/22','0','0','0'],['1/2','1/5','0','0']];a3=mod.check(req);assert a3['extension_exponent']==55
req['points'][1]=['3/2','0','0','0']
try:mod.check(req);raise RuntimeError('collision not rejected')
except ValueError as e:bad=str(e)
out['puncture_changed']={'exponent':55,'localize5_remaining':11,'localize5_11_split':True,'translate_preserved':True,'new_collision_rejected':bad}
(P/'independent-probes-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
print('PASS independent valuations, HH, finitefield canonical trace, changed norm scalar, ambient pullback metric, prime11 puncture controls')
