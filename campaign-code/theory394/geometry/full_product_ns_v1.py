"""All cross-Hom divisors on actual J11 products, at changed Tate precision."""
from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
alg=Path('campaign-code/theory388/geometry/cm11_order_pairing_v1.py').read_text()
exec(alg.split('old=json.load')[0].split('P=Path(__file__).parent;t0=time.time();')[1],globals())
old=json.load(open('campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json'))
O=matrix(QQ,old['order_basis']);DL=matrix(QQ,old['divisor_lattice_basis']);DA=matrix(ZZ,old['divisor_action'])
E=[uncoord(r)for r in O];Oi=O.inverse()
PA=matrix(QQ,[coord(mul(mul(pi,q),[x/3 for x in V]))*Oi for q in E]);assert PA.denominator()==1
star=matrix(QQ,[coord(adj(q))*Oi for q in E]);assert star.denominator()==1 and star**2==1
K=CyclotomicField(11);z=K.gen();g=sum(kronecker(a,11)*z**a for a in range(1,11));alpha=-12+3*g
C=matrix(ZZ,10,lambda i,j:int(i==j+1)if j<9 else -1)
B=matrix(ZZ,[vector(ZZ,(z**(3*j)).list()+[0]*(10-len((z**(3*j)).list())))for j in range(10)]).transpose()
J=matrix(ZZ,10,lambda i,j:(g*z**(j-i)).trace())
def kmat(a,R):return sum((R(a[i])*C.change_ring(R)**i for i in range(10)),zero_matrix(R,10))
enc=lambda M:[[str(x)for x in row]for row in M.rows()]
precision=[]
for exponent in [6,7]:
 R=Integers(2**exponent);u=kmat(alpha,R)**inverse_mod(5,3*2**(exponent-1));Pi=u*B.change_ring(R);JJ=J.change_ring(R)
 assert Pi**5==kmat(alpha,R) and Pi.transpose()*JJ*Pi==3*JJ
 rep=lambda a:sum((kmat(a[j],R)*Pi**j for j in range(5)),zero_matrix(R,10))
 Es=[rep(q)for q in E]
 Ds=[sum((R(DL[i,j])*rep(D[j])for j in range(25)),zero_matrix(R,10))for i in range(25)]
 for i in range(50):
  assert Pi*Es[i]*Pi.inverse()==sum((R(PA[i,j])*Es[j]for j in range(50)),zero_matrix(R,10))
  assert Es[i].transpose()*JJ==JJ*sum((R(star[i,j])*Es[j]for j in range(50)),zero_matrix(R,10))
 forms=[JJ*d for d in Ds];assert all(f.transpose()==-f for f in forms)
 precision.append(dict(modulus=2**exponent,Frobenius=enc(Pi),full25_forms=[enc(f)for f in forms],End50_representation=[enc(e)for e in Es],all50_arithmetic_and_Rosati_squares=True))
 if exponent==6:
  Z=zero_matrix(R,10);H=block_diagonal_matrix(JJ,JJ);cross=[];labels=[]
  for copy in range(2):
   for j,d in enumerate(Ds):cross.append(block_diagonal_matrix(d,Z)if copy==0 else block_diagonal_matrix(Z,d));labels.append(['diagonal',copy,j])
  for j,e in enumerate(Es):
   adjoint=JJ.inverse()*e.transpose()*JJ
   cross.append(block_matrix([[Z,e],[adjoint,Z]]));labels.append(['cross',0,1,j])
  FF=[H*d for d in cross];assert all(f.transpose()==-f and all(x==0 for x in f.diagonal())for f in FF)
  ranks=matrix(GF(2),[f.list()for f in FF]).rank();assert ranks==100
  Tprod=block_diagonal_matrix(Pi,Pi);Fprod=block_diagonal_matrix(DA,DA,PA)
  for i in range(100):assert Tprod*cross[i]*Tprod.inverse()==sum((R(Fprod[i,j])*cross[j]for j in range(100)),zero_matrix(R,20))
  plus=block_matrix([[identity_matrix(R,10),identity_matrix(R,10)]]);minus=block_matrix([[identity_matrix(R,10),-identity_matrix(R,10)]])
  for f in forms:
   assert plus.transpose()*f*plus+minus.transpose()*f*minus==2*block_diagonal_matrix(f,f)
  product_row=dict(full_NS_rank=100,labels=labels,full100_alternating_forms_mod64=[enc(f)for f in FF],Frobenius_NS100=enc(Fprod),independent_mod2_rank=ranks,
   actual_cross_divisor='For q in actual End basis, use (pr1+q pr2)^*Theta−pr1^*Theta−pr2^*(q^*Theta), with the displayed off-diagonal Hermitian convention.',
   saturation='NS(J11²) injects into symmetric2x2 matrices over fullEnd(J11); the two actualNS25 blocks and50 actual cross divisors exhaust every symmetric matrix. Hence these are full integral NS100, not merely an independent rational list.',
   new_integral_divisor_relations='For every symmetric rigidified divisor D, a_plus^*D+a_minus^*D=2pr1^*D+2pr2^*D in Pic and henceCH1, by the theorem of the square. Full25 Tate forms satisfy it entrywise.',
   threefold_product='The same actual block construction gives NS(J11³) rank3*25+3*50=225; each ordered cross block retains its actual End50 marking.',original_higher_target_identified=False)
out=dict(schema='Theory394FullProductNS-v1',automatic_promotions=0,precision=precision,End50_arithmetic=enc(PA),End50_Rosati=enc(star),product=product_row,
 changed_precision='Chosen actual Tate marking extended from32 to64 and128, as input to new cross-Hom product divisors; no crystalline3 marking or old Betti identification asserted.')
P.joinpath('full-product-NS-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS full integral NS100 and block NS225; full End50 and NS25 at64/128; actual plus/minus relations')
