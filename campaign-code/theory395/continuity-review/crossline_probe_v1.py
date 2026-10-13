"""New exact cross-line comparisons, with no imported authority decisions."""
from common_v1 import *
from fractions import Fraction as F
from sage.all import matrix, ZZ, QQ
q=read(OUT/'crossline-question-freeze-v1.json')
a=read('campaign-code/theory395/integral-history/af-source-refinement-v1.json')
g=read('campaign-code/theory395/geometry/rees-integral-descent-v1.json')
# Common six-tail matrix receiver: independently reconstruct conditional maps.
I=matrix.identity(QQ,6)
def unit(i,j):return matrix(QQ,6,6,{(i,j):1})
def E0(x):return x.trace()/6*I
def E2(x):return matrix(QQ,2,2,lambda i,j:sum(x[3*i+k,3*j+k]for k in range(3))/3).tensor_product(matrix.identity(QQ,3))
L=matrix(QQ,36,36,lambda r,c:(4*(E2(unit(c//6,c%6))-E0(unit(c//6,c%6)))+8*(unit(c//6,c%6)-E2(unit(c//6,c%6))))[r//6,r%6])
C=matrix(QQ,36,36,lambda r,c:(16*(unit(c//6,c%6)-E0(unit(c//6,c%6))))[r//6,r%6])
assert L*C==C*L
assert sorted(L.eigenvalues())==[0]+[4]*3+[8]*32
assert sorted(C.eigenvalues())==[0]+[16]*35
# x is binary offdiagonal tensor identity; y is ternary offdiagonal.
x=unit(0,3)+unit(1,4)+unit(2,5);y=unit(0,1)
flat=lambda x:matrix(QQ,36,1,x.list())
assert C*flat(x)==16*flat(x) and C*flat(y)==16*flat(y)
assert L*flat(x)==4*flat(x) and L*flat(y)==8*flat(y)
ratios=[]
for k in range(21):
 b=F(26*6**k-6,5);t=F(46*6**k-6,5);r=6**(k+1)
 assert F(2,3)<=b/r<F(13,15) and F(4,3)<=t/r<F(23,15)
 assert b/r==F(13,15)-F(1,5*6**k) and t/r==F(23,15)-F(1,5*6**k)
 ratios.append(dict(k=k,source_binary=str(b),source_ternary=str(t),coarse_fractional_eigenvalue=r,binary_ratio=str(b/r),ternary_ratio=str(t/r),detail_multiplicity=35*36**k))
# Derived integral descent: actual module matrices, not split eigensum.
S=matrix(ZZ,g['H1_involution']);H=matrix(ZZ,g['integral_sum_difference_matrix']);I4=matrix.identity(ZZ,4)
assert H.det()==4 and S*S==I4
assert S*H==H*matrix.diagonal(ZZ,[1,1,-1,-1])
Nm=I4+S;dm=S-I4
assert dm*Nm==0 and Nm*dm==0
# In row convention, compare saturated integral kernel with exact image.
assert dm.right_kernel().basis_matrix().row_module(ZZ)==Nm.transpose().row_module(ZZ)
assert Nm.right_kernel().basis_matrix().row_module(ZZ)==dm.transpose().row_module(ZZ)
D,_,_=H.smith_form();snf=[int(abs(D[i,i]))for i in range(4)];assert snf==[1,1,2,2]
P=Nm/2;assert P*P==P and P*S==P and P[0,0]==QQ(1)/2
Qmat=matrix(ZZ,2,4,[[1,0,-1,0],[0,1,0,-1]])
assert all(v%2==0 for v in (Qmat*H).list()) and all(v%2==0 for v in (Qmat*S-Qmat).list())
# Connecting H0(M/B) -> H1(B) on representative e0,e1: (S-I)e_i is
# minus the corresponding sign basis. This is invertible modulo2.
connecting=H.inverse()*dm*matrix(ZZ,4,2,[[1,0],[0,1],[0,0],[0,0]])
assert connecting==matrix(ZZ,4,2,[[0,0],[0,0],[-1,0],[0,-1]])
Pint=matrix(ZZ,4,4,[[1,0,0,0],[0,1,0,0],[1,0,0,0],[0,1,0,0]])
assert Pint*Pint==Pint and Pint*S!=S*Pint
out=dict(schema='Theory395IndependentCrosslineProbe-v1',question_freeze=pin(OUT/'crossline-question-freeze-v1.json'),source_pins=[pin('campaign-code/theory395/integral-history/af-source-refinement-v1.json'),pin('campaign-code/theory395/geometry/rees-integral-descent-v1.json')],af=dict(finite_common_receiver='M2 tensor M3 with actual ordered conditional expectations; nontracial base tensor factor retained unchanged',coarse_spectrum={'0':1,'16':35},source_spectrum={'0':1,'4':3,'8':32},commutator_zero=True,source_not_scalar_function_of_coarse=True,witness='Two exact vectors in the same coarse16 eigenspace have source eigenvalues4 and8.',alpha='log(6)/log(16)',sharp_comparison='(2/3) L_coarse^alpha <= L_source <= (23/15) L_coarse^alpha',scope='Common actual refined PF filtration with root coarse endpoints and source inserted M2 stages. Finite matrix comparison is checked; global claim requires the declared same-tail embedding.',domain='Dom L_source = Dom L_coarse^alpha; equal graph norms up to stated positive constants. Form domain = Dom L_coarse^(alpha/2).',scalar_subordination='The Bernstein power lambda^alpha with 0<alpha<1 gives a different normal UCP phi-preserving semigroup; it is comparable, not equal, to L_source.',heat='Matrix-tail spectral abscissa2 for both L_source and L_coarse^alpha; base factor changes prefactor, not abscissa. L_coarse has abscissa log36/log16.',rows=ratios),rees=dict(original_module='Z[C2]^2',haar_snf=snf,quotient='(Z/2)^2 with trivial C2 action',positive_group_cohomology_original=0,split_positive_cohomology='(Z/2)^2 in every positive degree',connecting_matrix=[[int(v)for v in row]for row in connecting.rows()],connecting_H0_quotient_to_H1_split_isomorphism=True,averaging_projection_denominator=2,integral_nonequivariant_split_exists=True,integral_equivariant_split_exists=False,missing_operand='Full nearby-cycle complex and original95 marked integral/MHS comparison; retain extension 0 -> Haar eigenlattice -> original lattice -> (Z/2)^2 -> 0, not only eigenspaces.'),automatic_promotions=0,native_composition=False,root_adoption_required=True,whole_parent_closed=False)
save('crossline-probe-v1.json',out)
print('PASS: independent common M6 comparison and exact Rees extension/connecting map.')
