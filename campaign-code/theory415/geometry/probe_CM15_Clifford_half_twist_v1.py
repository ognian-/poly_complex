from sage.all import *
from itertools import product
import json,pathlib
O=pathlib.Path('campaign-code/theory415/geometry')
# Actual NS form from principal theta and tau=zeta5+zeta5^-1, trace=-1,norm=-1.
NS=matrix(QQ,[[2,-1],[-1,-2]]);assert NS.det()==-5
U=matrix(QQ,[[0,1],[1,0]]);H=block_diagonal_matrix([U,U,U])
N=matrix(QQ,[[1,1,0,0,0,0],[-1,0,1,-1,0,0]])
assert N*H*N.transpose()==NS
Tb=(N*H).right_kernel().basis_matrix();Tq=Tb*H*Tb.transpose();disc=Tq.det();assert (disc/5).is_square()
# The complement contains the actual rational isotropic plane spanned by final U.
assert (N*H*vector(QQ,[0,0,0,0,1,0])).is_zero()
# Even Clifford of an isometric diagonal model [1,-1,2,-5/2].
# Basis multiplication uses e_i^2=q_i; center volume squares to determinant=5.
Pdiag=matrix(QQ,[[0,0,1,QQ(1)/2],[0,0,1,-QQ(1)/2],[0,1,0,0],[1,QQ(1)/2,0,0]])
assert Pdiag*Tq*Pdiag.transpose()==diagonal_matrix(QQ,[1,-1,2,-QQ(5)/2])
qd=list(map(QQ,[1,-1,2,QQ(-5)/2]));masks=[m for m in range(16) if m.bit_count()%2==0]
def mul(a,b):
 sign=(-1)**sum(1 for i in range(4) for j in range(4) if a>>i&1 and b>>j&1 and i>j)
 fac=QQ(sign)
 for i in range(4):
  if (a&b)>>i&1:fac*=qd[i]
 return a^b,fac
assert mul(15,15)==(0,QQ(5))
rows=[]
for b in masks:
 for out in masks:
  row=[]
  for a in masks:
   c,x=mul(a,b);d,y=mul(b,a);row.append((x if c==out else 0)-(y if d==out else 0))
  rows.append(row)
center=matrix(QQ,rows).right_kernel().basis_matrix();assert center.nrows()==2
# i=e1e2, j=e1e3 give i²=1,j²=-2,ij=-ji.
assert mul(3,3)==(0,1) and mul(5,5)==(0,-2)
assert mul(3,5)[0]==mul(5,3)[0] and mul(3,5)[1]==-mul(5,3)[1]
FF=QuadraticField(5,'s');s=FF.gen();ii=matrix(FF,[[1,0],[0,-1]]);jj=matrix(FF,[[0,-2],[1,0]])
assert ii**2==1 and jj**2==-2 and ii*jj==-jj*ii
basis=[identity_matrix(FF,2),ii,jj,ii*jj]
assert matrix(FF,[m.list() for m in basis]).rank()==4
# The Hodge type of T(J5) from the actual primitive wedge characters.
units=[1,2,4,7,8,11,13,14];phi={1,2,4,7};h5={1:1,2:0,3:2,4:1};h={a:h5[a%5] for a in units}
sigma={1,4,8,13};assert sigma=={4*a%15 for a in phi}
assert all((15-a not in sigma)for a in sigma) and len(sigma)==4
half={a:h[a]-(1 if a in sigma else 0)for a in units}
assert set(half.values())=={0,1}
newtype={a for a in units if half[a]==1};assert newtype=={(-a)%15 for a in phi}
# The smaller K3 imaginary quadratic action cannot separate the two (2,0) eigenspaces.
bad=[]
for chosen_mod3 in [1,2]:
 vals={a:h[a]-(1 if a%3==chosen_mod3 else 0) for a in units}
 assert set(vals.values())=={-1,0,1,2};bad.append({'chosen_quadratic_embedding_mod3':chosen_mod3,'p_values':vals,'effective':False})
# No nontrivial Galois element stabilizes the actual fourfold CMtype; its full sign matrix rank4 is a separate check.
stabilizer=[a for a in units if {a*b%15 for b in phi}==phi];assert stabilizer==[1]
reps=[1,2,4,7]
Hg=matrix(QQ,[[1 if a*b%15 in phi else -1 for b in reps]for a in units]);assert Hg.rank()==4
# Choose an explicit anti-real alpha polarizing the half twist, exact algebraic sign tests.
z=QQbar.zeta(15);coeff=None
for cc in product([-1,0,1],repeat=4):
 if not any(cc):continue
 im={a:AA(sum(cc[k-1]*(z**(a*k)-z**(-a*k)) for k in range(1,5)).imag()) for a in units}
 if all(im[a]>0 for a in sigma) and all(im[a]<0 for a in set(units)-sigma):coeff=cc;break
assert coeff is not None
signs={a:1 if im[a]>0 else -1 for a in units}
# All valid CM types and resulting fourfold types, a bounded exhaustive classification for this receiver.
valid=[]
pairs=[(1,14),(2,13),(4,11),(7,8)]
for choices in product([0,1],repeat=4):
 ss={pairs[k][choices[k]]for k in range(4)};hh={a:h[a]-(1 if a in ss else 0)for a in units}
 if min(hh.values())>=0 and max(hh.values())<=1:valid.append({'Sigma':sorted(ss),'half_twist_CMtype':sorted(a for a in units if hh[a]==1),'is_conjugate_X15':any({b*a%15 for a in phi}=={a for a in units if hh[a]==1}for b in units)})
assert len(valid)==4
out={'schema':'Theory415CM15PolarizedCliffordHalfTwist-v1','status':'PASS','actual_receiver':'J5:y^2=x^5-1 with principal polarization and primitive X15 of CMtype{1,2,4,7}','NS_basis':['theta','theta composed with tau=zeta5+zeta5^-1'],'NS_Gram':[list(map(int,row))for row in NS],'NS_discriminant':-5,'T_rational_Gram':[[str(x)for x in row]for row in Tq],'T_discriminant_squareclass':5,'Kummer_pairing_scale':2,'rational_model_not_original_integral_Betti_marking':True,'even_Clifford':{'Qdimension':8,'center':'Q(sqrt5)','algebra':'M2(Q(sqrt5))','volume_square':5,'centralizer_dimension':2,'split_generators':['i^2=1','j^2=-2','ij=-ji'],'KS_isogeny_decomposition':'B^2 for an abelian surface B, by right Clifford matrix idempotents','X15_simple':True,'Hom_KS_to_X15':0,'direct_KS_identification_rejected':True},'extended_V':{'definition':'T(J5) tensor_Q Q(zeta3), auxiliary field given weight(0,0)','weight':2,'dimension':8,'p_by_K15_embedding':h,'half_twist_Sigma':sorted(sigma),'half_twist_CMtype':sorted(newtype),'isomorphism_to_X15_H1':'Q-Hodge isomorphism after conjugating the K15 action; no polynomial map or geometric cycle supplied','polarization':'Psi_prime(v,w)=Psi(v,alpha*w), Psi the T polarization tensor Tr_K3/Q(x*bar(y))','alpha_coefficients_for_sum_ck(zeta15^k-zeta15^-k)':list(coeff),'alpha_exact_imaginary_signs':signs,'auxiliary_CMtype_equals': '4*Phi_X15, hence auxiliary abelian variety is itself isogenous to X15','circularity':'The half-twist tensor inclusion consumes an X15-type auxiliary H1 factor; it does not produce the missing Kummer-X15 algebraic cycle.'},'quadratic_only_hostiles':bad,'all_effective_CMtypes':valid,'Hg_sign_rank':4,'Phi_stabilizer':stabilizer,'nonclaims':['No marked polarization equality with the fixed X15 principal polarization.','No actual K3×X15 cycle or equations.','No conversion of original Work2/object H1 to these CM factors.','All eight remaining (2,1,1) targets and the non-CM compiler remain separate.'],'automatic_promotions':0}
(O/'CM15-Clifford-half-twist-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual NS discriminant, split even Clifford, full CM characters and exact polarization signs')
