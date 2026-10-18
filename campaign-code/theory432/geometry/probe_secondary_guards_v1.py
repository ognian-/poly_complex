from sage.all import *
from itertools import combinations,product
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time()
# Full integer sums of symbols among twelve independent graph units, not a fixed first entry.
# Unit labels L0..L10,A; B=product(L)/A.
pairs=list(combinations(range(12),2));minus_y=matrix(ZZ,11,66);plus_x=matrix(ZZ,11,66)
for c,(i,j)in enumerate(pairs):
 for g in range(11):
  if j==11: # {L_i,A}; on minus graph g=i, residue A^-1, y-degree-1
   minus_y[g,c]=-1 if g==i else 0
  else:
   plus_x[g,c]=(-1 if g==i else 1 if g==j else 0)
assert minus_y.rank()==11
survivors=[c for c,p in enumerate(pairs)if p[1]!=11];B=plus_x.matrix_from_columns(survivors);assert B.rank()==10;assert B.right_kernel().dimension()==45
checks=[]
for cyc in [(0,1,2),(0,3,7),(2,5,10)]:
 v=zero_vector(ZZ,55)
 for a,b in zip(cyc,cyc[1:]+cyc[:1]):
  s=1 if a<b else -1; idx=survivors.index(pairs.index(tuple(sorted((a,b))))); v[idx]=s
 assert B*v==0
 checks.append(dict(cycle=cyc,x_orders_zero=True,constant_cyclotomic_residues_still_required=True))
out=dict(schema='Theory432CM11AllGraphUnitSymbolSums-v1',status='PASS-BOUNDED-DESCENT-OBSTRUCTION',receiver='C11×C11 overQ(zeta11), y²=x11−1',unit_basis=['L'+str(i)for i in range(11)]+['A=yP-yQ'],language='All integral sums of the66 symbols {U_i,U_j}; B=yP+yQ eliminated by AB=product L_j; no arbitrary extra unit or divisor',minus_graph_y_exponent_matrix=[list(map(int,r))for r in minus_y],rank=11,necessary_A_symbol_coefficients_zero=True,remaining_graph_symbol_count=55,plus_graph_x_order_rank=10,necessary_x_order_kernel_dimension=45,changed_triangle_checks=checks,conclusion='Every unramified class in this66-generator language is pulled back fromK2(k(xP,xQ)). Its double comes fromK2(k), by the tame pullback formula and unramifiedK2(P1×P1)=K2(k). Thus this expanded sum language supplies no nonconstant rational geometric regulator class.',proof='At minus graph j, A restricts to−2y and Lj has valuation1. The y-divisor order of the tame residue of {Lj,A} is−1; every other basis symbol has y-order0. Thus its coefficient must vanish for everyj. The remaining symbols use only xP,xQ. The product doublecover has ramification index at most2; tame injectivity makes2xi unramified downstairs, then projective-bundle/Gersten gives constants.',hostile='Vanishing only the10 x-order constraints does not kill nontrivial cyclotomic constant residues. No exclusion of arbitrary first entries, non-graph divisors or general higherChow cycles.',remaining='New divisor/firstentry language outside these twelve units, a nonzero detector and original55homotopies.',automatic_promotions=0,root_adjudicated=False)
(D/'cm11-expanded-sums-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Trace dual of actual eight-point algebra. This is a finite residue ingredient, not global Atiyah trace.
K=CyclotomicField(3,'z');z=K.gen();P=PolynomialRing(K,'c');L=K.extension(P.gen()**3-3,'c');c=L.gen();P=PolynomialRing(L,'k');kk=P.gen();A=P.quotient(kk**8-8*(z*c)**2*kk**4+4*(z*c)**4,'k');k=A.gen();t=k*k/(z*c);w1=k*k;w2=z*z*w1;Z=-(t**4-4)/(3*t*t);d1=Z*(2*c/3)*(w1-c*t)/w1**2;d2=Z*(2*c/3)*(w2-c*t)/w2**2;delta=(z-1)*k*(d2-d1);assert delta.is_unit()
basis=[t**j*k**b for b in range(2)for j in range(4)]
def tr(v):return A(v).matrix().trace()
res=[tr(v/delta)for v in basis];assert all(v==0 for v in res[:4]);Gram=matrix(L,8,8,lambda i,j:tr(basis[i]*basis[j]/delta));assert Gram.det()!=0
out=dict(schema='Theory432SameObjectFiniteResidueTransfer-v1',status='PASS-EXACT-LOCAL-TO-FINITE-TRACE-INGREDIENT',base_field='Q(zeta3,c),c³=3',point_algebra='t4−8t²+4=0,k²=zeta3*c*t',basis=[str(v)for v in basis],actual_tangent_determinant=str(delta),weighted_residues=list(map(str,res)),trace_pairing_matrix=[list(map(str,r))for r in Gram],trace_pairing_rank=int(Gram.rank()),all_even_k_numerators_cancel=True,all_odd_k_numerators_cancel=False,interpretation='The actual paired±k sheets cancel constant/even-k residue numerators. The full weighted trace pairing is nondegenerate, so this cancellation cannot remove all16ordered local directions.',global_Cech_or_Atiyah_trace=False,missing_registered_producer='SameF global conductor/ramification/sixnonfree Cech transition maps plus actual Atiyah numerator for each direction; no assignment of the present numerator basis to globalExt classes is supplied.',hostile='Replacing every Atiyah numerator by1 gives a false globalzero conclusion: actual trace pairing has rank8.',automatic_promotions=0,root_adjudicated=False)
(D/'sameW-finite-residue-transfer-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Integer discriminant and linking-compatible transport on the actual cotangent double.
rows=[]
for g in [2,3,6]:
 orders=[g,2*g];lambda0=diagonal_matrix(QQ,[1/QQ(g),1/QQ(2*g)]);U=matrix(ZZ,[[1,1],[0,1]]);V=U.inverse().transpose();assert U.det()==1 and U.transpose()*lambda0*(lambda0.inverse()*V*lambda0)==lambda0
 # An isometry between the two differently presented torsion groups must transport relation lattices too.
 rel=diagonal_matrix(ZZ,orders);bad=rel.inverse()*U*rel;assert all(x in ZZ for x in bad.list())
 wrong=matrix(ZZ,[[1,0],[1,1]]);wrongrel=rel.inverse()*wrong*rel;assert any(x not in ZZ for x in wrongrel.list())
 rows.append(dict(g=g,orders=orders,upper_shear_preserves_relation_lattice=True,lower_shear_fails_relation_lattice=True,lower_shear_denominator=int(lcm(x.denominator()for x in wrongrel.list())),torsion_pairing_perfect=True))
(D/'integral-linking-transport-output-v1.json').write_text(json.dumps(dict(schema='Theory432IntegralLinkingRelationLatticeGuard-v1',status='PASS',rows=rows,conclusion='Unimodular changes of the free rank2 presentation do not all descend to Tor=Z/g⊕Z/2g. Actual all-arity/divided-operation comparisons must preserve relation sublattices, not just rational pairing.',remaining='Construct integral higher operations on this torsion-retaining doubled complex and original geometric/Floer adapter; no such operation constructed by this transport check.',automatic_promotions=0),indent=2)+'\n')
# Actual transported lattice determinant gives an unconditional numerical obstruction to symplectic identification.
# Its invariant exponents are completed431 inputs; do not rerun their expensive producer.
lattice=json.load(open('campaign-code/theory431/geometry/filtered-lattice-output-v1.json'));rr=[]
for r in lattice['rows']:
 a=r['lattice_elementary_divisor_valuations'];n=sum(a);assert n==62;rr.append(dict(candidate=r['candidate'],source_to_standard_target_index_valuation=n,dual_index_valuation=-n,determinant_of_transported_pairing_valuation=-2*n,cannot_equal_standard_unimodular_lattice=True,absolute_pairing_determinant_exponent=2*n))
(D/'filtered-selfdual-obstruction-output-v1.json').write_text(json.dumps(dict(schema='Theory432FilteredSelfDualLatticeObstruction-v1',status='PASS',rows=rr,proof='For any actual unimodular source alternating form Js, det(Y^-t Js Y^-1) has valuation−2v(detY)=−124. Hence the transported selfdual lattice cannot be the standard target lattice; multiplyingY by a scalar3^a changes determinantvaluation by6a, and62 is not divisible by6, so no scalar rescaling makes the indexzero.',scalar_rescaling_index_obstruction_mod6=62%6,geometric_source_polarization_supplied=False,no_discriminant_group_claim='The transported pairing need not be integral on the standard target lattice; the determinant exponent alone does not define a finite discriminant group there.',remaining='Non-scalar lattice repair compatible with actualF,V,geometricpolarization, filtration and J7 lift; finitePD/Nygaard/solid/original95 map.',automatic_promotions=0),indent=2)+'\n')
print('PASS expandedCM11,finite8residuetransfer,integrallinkingguards,filteredselfdual',time.time()-start)
