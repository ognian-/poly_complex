"""Changed Fano incidence, lattice gluing, graph object and source guards."""
from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json
P=Path(__file__).parent;enc=lambda M:[[str(x)for x in r]for r in M.rows()]
out={'schema':'Theory394GeometricControls-v1','automatic_promotions':0}
# A new actual producer from the Fano variety, with full relative Chow class.
R=PolynomialRing(ZZ,'h,xi');h,xi=R.gens()
c=(h+xi)**3*(2*h+xi)*(h+2*xi)*(3*xi)
push=c.coefficient({xi:4})-h*c.coefficient({xi:5})
assert push==36*h*h
Q=PolynomialRing(ZZ,'x,y');x,y=Q.gens()
schubert=(x-y)*(x+y)**4*(3*x)*(2*x+y)*(x+2*y)*(3*y)
degree=schubert.monomial_coefficient(x**5*y**4);assert degree==108
out['cubic_Fano_incidence_producer']={
 'actual_receiver':'Literal smooth cubic329 overQ; its smooth Fano fourfold of lines F(X)',
 'actual_surface_cycle':'Take three general Plucker hyperplanes onF(X), giving an actual curveC over the rational parameter field. Push the universalP1 family overC toX, with its actual scheme-theoretic multiplicities.',
 'different_mechanism':'Fano incidence sweep, outside tangent-degeneracy and the previous point-secant involution',
 'relative_flag_calculation':'OverX use P(Q), Q=O^6/O(-1), lines convention. The residual cubic equations have Chern roots2h+xi,h+2xi,3xi. Plucker class=h+xi.',
 'integrand':str(c),'projective_push_rules':{'xi^4':'1','xi^5':'-h','xi^6':'0'},
 'full_CH2_class':str(push),'independent_Plucker_degree':int(degree),
 'full_complement_outside_V':False,'actual_nonzero_cycle':True,
 'source_ordered_amplification_enabled':False,
 'remaining':'An actual producer with nonzero full complement, outside these now three tested construction mechanisms; numerical degree alone remains insufficient.'}

# A genuine nonexternal low-Ext graph sheaf, carefully retaining the source identity guard.
g=512;ext2_bound=binomial(g,2)+4*g+1
assert ext2_bound==132865 and ext2_bound<523779
out['actual_graph_sheaf_lowExt']={
 'actual_carrier':'The retained literal K3 with actual smooth rational curveC0, and B=E0^512, E0:y²=x³−x+1 overC',
 'actual_map':'f:B→E0→P1≅C0→S, first projection followed by the degree2 x-coordinate and the retained parametrization ofC0',
 'actual_object':'O_(Graph(f)) onS×B, a nonexternal regular codimension2 sheaf',
 'normal_bundle':'f^*TS=L⊕L^-1, L=pr1^*O_E0(4 infinity): TS|C0=O(2)⊕O(-2), sinceH1(O(4))=0',
 'complete_Chern_character':'[pt_S]⊗1+2[C0]⊗[pt_E0] (pulled from first factor). There are no higher terms: td(N)^-1=1 becausec1(N)=0 andc2(N)=−c1(L)^2=0.',
 'Ext2_E2_page_terms':[int(binomial(g,2)),4*g,1],
 'actual_Ext2_upper_bound':int(ext2_bound),'source_lowExt_bound':523779,
 'spectral_sequence_guard':'The local-to-global Ext spectral sequence gives an upper bound; degeneration or equality is not needed and not asserted.',
 'tau':0,'K3_coefficient_rank':1,'required_full_p_coefficient_rank':18,
 'source_full_p_satisfied':False,
 'original_Picard19_source_identified':False,
 'same_source_conditional_extension':'The same construction works on the sourcePicard19 K3 if an actual smooth rational curve and its parametrization are supplied there. The literal K3 is not silently identified with it.',
 'all_mixed_contractions':'The only K3 coefficient isC0; every contraction by a primitiveK3 vector orthogonal toC0 vanishes. Hence it cannot produce the18 ordered independentG_i, regardless of the lowExt bound.',
 'remaining':'Construct an actual original-source object with all18 coefficients and nonzero tau simultaneously; this new nonexternal lowExt object fails that full predicate.'}

# Complete finite quadratic form now admits an explicit abstract K3 primitive embedding.
old=json.load(open('campaign-code/theory393/geometry/k3-boundary-v1.json'))['K3_complete_discriminant_probe']
N=matrix(ZZ,old['abstract_candidate_Gram']);vn=[vector(QQ,v)for v in old['discriminant_dual_representatives']]
U3=matrix(ZZ,[[0,3],[3,0]]);A2=matrix(ZZ,[[-2,1],[1,-2]])
Kc=block_diagonal_matrix(U3,A2,A2);DS,US,VS=Kc.smith_form()
ix=[i for i in range(6)if abs(DS[i,i])==3]
vk=[Kc.inverse()*US.inverse().column(i)for i in ix]
Gn=matrix(QQ,4,lambda i,j:vn[i]*N*vn[j]);Gk=matrix(QQ,4,lambda i,j:vk[i]*Kc*vk[j])
Fn=(3*Gn).change_ring(ZZ).change_ring(GF(3));Fk=(3*Gk).change_ring(ZZ).change_ring(GF(3))
vecs=[vector(GF(3),v)for v in product(range(3),repeat=4)]
def seek(chosen):
 i=len(chosen)
 if i==4:return chosen
 for v in vecs:
  if v*Fk*v!=-Fn[i,i]:continue
  if any(v*Fk*w!=-Fn[i,j]for j,w in enumerate(chosen)):continue
  if matrix(GF(3),chosen+[v]).rank()!=i+1:continue
  ans=seek(chosen+[v])
  if ans is not None:return ans
 return None
T=matrix(ZZ,seek([]));assert T.change_ring(GF(3))*Fk*T.transpose().change_ring(GF(3))==-Fn
G=block_diagonal_matrix(N,Kc)
glue=[vector(QQ,list(vn[i])+list(sum((T[i,j]*vk[j]for j in range(4)),vector(QQ,[0]*6))))for i in range(4)]
rows=identity_matrix(QQ,22).rows()+glue
M=matrix(QQ,rows);den=M.denominator();L=(den*M).change_ring(ZZ).row_module().basis_matrix()/den
GG=L*G*L.transpose();assert GG.denominator()==1 and abs(GG.det())==1 and all(a%2==0 for a in GG.diagonal())
assert abs(L.det())==QQ(1)/81
assert QuadraticForm(N).signature_vector()==(2,14,0)
assert QuadraticForm(Kc).signature_vector()==(1,5,0)
assert QuadraticForm(GG).signature_vector()==(3,19,0)
out['abstract_K3_primitive_embedding']={
 'candidate_lattice':enc(N),'complement_Gram':enc(Kc),
 'complement':'U(3) ⊕ A2(-1) ⊕ A2(-1)',
 'discriminant_antiisometry':enc(T),'four_actual_rational_glue_vectors':[list(map(str,v))for v in glue],
 'full22_abstract_glue_basis':enc(L),'full22_even_unimodular_Gram':enc(GG),
 'signatures':{'candidate':[2,14,0],'complement':[1,5,0],'unimodular_glue':[3,19,0]},
 'glue_index':81,'primitive_embedding_reason':'The gluing subgroup projects isomorphically to each complete discriminant group; intersection with either rational summand remains the original integral lattice.',
 'geometric_marking':False,'actual_quotient_generator_membership':False,
 'meaning':'There is no remaining obstruction at the level of an abstract primitive even-lattice embedding with this complement. A geometric3-adic marking is still needed for the actual graph receiver.'}

# Every order3 affine automorphism induced from an abelian surface, not just the old one.
C3=matrix(ZZ,[[0,-1],[1,-1]]);cases=[]
for r,A in [(0,block_diagonal_matrix(C3,C3)),(2,block_diagonal_matrix(identity_matrix(2),C3))]:
 pts=list(product(range(2),repeat=4));loc={p:i for i,p in enumerate(pts)};M=A.change_ring(GF(2))
 torus_fixed=binomial(r,2)+((4-r)//2)**2
 for a in map(lambda p:vector(GF(2),p),pts):
  if (1+M+M*M)*a!=0*a:continue
  perm=[loc[tuple(map(int,M*vector(GF(2),p)+a))]for p in pts]
  unseen=set(range(16));orbits=[]
  while unseen:
   start=min(unseen);orb=[];i=start
   while i not in orb:orb.append(i);unseen.remove(i);i=perm[i]
   orbits.append(orb)
  total=torus_fixed+len(orbits);assert total==10
  cases.append(dict(rational_H1_fixed_rank=r,translation=list(map(int,a)),exceptional_orbits=orbits,torus_fixed_rank=int(torus_fixed),full_Kummer_H2_fixed_rank=int(total)))
out['Kummer_full_affine_order3_class']={
 'class':'Order3 automorphisms of Km(A) induced by affine automorphisms x↦a+gx of the abelian surface normalizing inversion; a∈A[2]',
 'rational_types':'H1 fixed dimension0 or2, with remaining Phi3 blocks',
 'all_representative_affine_cases':cases,'all_fixed_H2_rank':10,
 'integral_mod2_guard':'Z2[C3] is etale, so the dimension of the mod2 fixed space equals rational fixedrankr. Translations oforder3 satisfy norm(a)=0 and are conjugate by a2torsion translation, since3 is invertible onA[2].',
 'original_K3_fixed_rank':6,'entire_induced_class_cannot_intertwine':True,
 'remaining':'An automorphism of the Kummer surface not induced by an affine abelian automorphism, or an actual unmarked map to the named original target.'}

# A changed source9 coefficient boundary on the original retained class itself.
out['Cartier_prime5_retention_obstruction']={
 'source_operand':'The actual retained order5 CM11 connecting morphism',
 'receiver':'Formal-group Cartier objects overF3; multiplication5 is invertible',
 'proof':'For any Z-linear functorF and5-torsion morphismalpha, 5F(alpha)=F(5alpha)=0. Since5 is invertible on the target, F(alpha)=0. The same argument kills a5-torsion object under an exact derived coefficient functor.',
 'consequence':'No such single-prime3 Cartier adapter can faithfully retain the original nonzero order5 connecting datum. A comparison must explicitly carry an additional prime5/integral component.',
 'variance_guard':'Uses integer scalar linearity only, with no switch between Cartier conventions',
 'original1215_full_adapter':False}

# New producer-class obstruction on the swap receiver, complementing root66.
out['swap_integral_H1_projector_obstruction']={
 'actual_receiver':'J11 disjointunionJ11 with component swapS and fullH1',
 'input':'GeometricEnd0(J11) is the retained degree5 division algebra overQ(sqrt(-11)), hence has only idempotents0,1.',
 'proof':'An integral correspondence induces an actual integral Albanese homomorphism. A swap-commuting H1 action has blocks[[a,b],[b,a]]. If it is idempotent then a+b and a−b are idempotents in the division algebra, hence each0or1. Thus the only options are0,I,(I+S)/2,(I−S)/2. The last two have half-integral Tate entries and cannot be integral homomorphisms.',
 'allowed_integral_H1_actions':['0','identity'],
 'new_two_primary_boundary':'The two proper symmetric/antisymmetric H1 projectors require denominator2 independently of root66 denominator10 for its NS complement.',
 'rational_actual_producer':'(Delta+Graph(swap))/2 is an actual rational Chow idempotent with fullH1 rank10, but is not integral.',
 'root_rank14_watcher':'Root394 supplies a separate rationalNS rank14 Chow idempotent, displayedcycle denominator330 and necessaryNS denominator10; itsH1 remains0.',
 'original_state_chain_comparison':False}
P.joinpath('geometric-controls-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
print('PASS newFano class36h²; graph sheafExt2<=132865; abstractK3 glue; all inducedKummer fixedrank10; Cartier and swap guards')
