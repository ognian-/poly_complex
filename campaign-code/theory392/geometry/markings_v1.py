from sage.all import *
from pathlib import Path
from itertools import combinations,product
import json
P=Path(__file__).parent;enc=lambda M:[[str(x) for x in r] for r in M.rows()]
out={'schema':'Theory392GeometryMarkings-v1','automatic_promotions':0}
# Full saturated integral Kummer H2 marking, by actual pillowcase tori and even eights.
pairs=list(combinations(range(4),2));pts=list(product(range(2),repeat=4));loc={v:i for i,v in enumerate(pts)}
def sign(I,J):return 0 if set(I)&set(J) else (-1)**sum(i>j for i in I for j in J)
W=matrix(ZZ,6,lambda i,j:sign(pairs[i],pairs[j]));G=block_diagonal_matrix(2*W,-2*identity_matrix(ZZ,16))
rows=list(identity_matrix(QQ,22).rows());hyp=[]
for av in pts[1:]:
 for eps in [0,1]:
  supp=[i for i,v in enumerate(pts) if sum(a*b for a,b in zip(av,v))%2==eps];assert len(supp)==8
  x=vector(QQ,22);[x.__setitem__(6+i,QQ(1)/2) for i in supp];rows.append(x);hyp.append(supp)
for j,pair in enumerate(pairs):
 supp=[i for i,v in enumerate(pts) if all(v[k]==0 for k in range(4) if k not in pair)]
 x=vector(QQ,22);x[j]=QQ(1)/2
 for i in supp:x[6+i]=-QQ(1)/2
 rows.append(x)
M=matrix(QQ,rows);L=(2*M).change_ring(ZZ).row_module().basis_matrix()/2;LG=L*G*L.transpose()
assert abs(L.det())==QQ(1)/2**11 and LG.denominator()==1 and abs(LG.det())==1 and all(x%2==0 for x in LG.diagonal())
old=json.load(open('campaign-code/theory391/geometry/higher-products-kummer-v1.json'))['proper_Kummer_target'];U=matrix(ZZ,old['actual_u_H1'])
U2=matrix(ZZ,6,lambda i,j:U.matrix_from_rows_and_columns(pairs[i],pairs[j]).det())
perm=old['exceptional_2torsion_permutation'];Q=matrix(ZZ,16,lambda i,j:int(perm[i]==j));action=block_diagonal_matrix(U2,Q)
mark_action=L*action*L.inverse();assert mark_action.denominator()==1
extra=2*L[:,6:];assert extra.denominator()==1
metric=L*action*G*action.transpose()*L.transpose()-180*extra*extra.transpose();assert metric==361*LG
out['Kummer_saturated_graph']={'receiver':'Actual Km(A6) from the proper genus7 factor, graph of u=2+3tau resolved at all2880 preimage-pair points','ordered_H1_basis':old['integral_source_H1_basis'],'natural_Gram':enc(G),'saturated_basis':enc(L),'saturated_Gram':enc(LG),'index':2**11,'even_unimodular':True,'half_even_eights_count':len(hyp),'six_pillowcase_classes':'(q_*T_ij - sum_{alpha in T_ij[2]} E_alpha)/2; actual oriented real2tori quotient and strict transform, not all algebraic classes','graph_H2_pushdown':enc(mark_action),'full_extra_coefficients_per_180_preimages':enc(extra),'all_2880_exceptional_terms_retained':True,'exact_full_pullback_metric_multiple':361,'ordered_Poincare_pairing':'Exterior pairs use e0,e1,e2,e3 orientation; wedge sign(I,J); geometric torus marking fixes signs.','original_named_Gale_target_identified':False}
# Changed actual CM11 hyperelliptic-arc integral lift of branch marking.
n=10;C=matrix(ZZ,n,lambda i,j:int(i==j+1) if j<n-1 else -1);J=matrix(ZZ,n,lambda i,j:1 if j==i+1 else -1 if i==j+1 else 0)
assert C**11==1 and C.transpose()*J*C==J
Q=identity_matrix(ZZ,n)+C;M=Q.inverse();assert abs(Q.det())==1 and M.denominator()==1
JB=M.transpose()*J*M;assert JB.change_ring(GF(2))==matrix(GF(2),n,lambda i,j:int(i!=j))
K=CyclotomicField(11);z=K.gen();Jold=matrix(ZZ,10,lambda i,j:(((z-z**-1)/11)*z**(i-j)).trace());assert Jold==J
out['CM11_integral_arc_branch_marking']={'receiver':'C11 over C with ordered roots zeta^j and infinity; integral lifts of branch2torsion marking, then prime-to3 smooth specialization with retained path','arc_basis':'c_i is oriented lift of arc from zeta^i to zeta^(i+1), i0..9; c10=-sum c_i','integral_branch_lift_columns':enc(M),'zeta_action':enc(C),'arc_intersection':enc(J),'branch_lift_intersection':enc(JB),'mod2_interpretation':'c_i=delta_i+delta_(i+1), hence M=(I+C)^-1 carries cyclic arc basis to chosen integral lifts of delta_i','full_characteristic3_NS25_to_char0_NS5_identification':False,'remaining':'Special-only Frobenius/divisor action needs an actual compatible prime-to3 Tate comparison; no Betti lift of NS25 inferred.'}
# Determine whether inherited 3-primary target data fixes the geometric embedding.
old=json.load(open('campaign-code/theory389/geometry/K3-primitive-object-v1.json'))['graph_half_marking'];G3=matrix(ZZ,old['full_gram']);G0=G3/3;F=GF(3);rad=G0.change_ring(F).right_kernel();v=vector(F,json.load(open('campaign-code/theory390/geometry/secondary-geometry-probes-v1.json'))['K3_3primary']['candidate_v']);assert v in rad
R=rad.basis_matrix();B=matrix(QQ,list(identity_matrix(ZZ,16).rows())+[vector(ZZ,r)/3 for r in R]);LR=(3*B).change_ring(ZZ).row_module().basis_matrix()/3;GR=LR*G3*LR.transpose()
assert GR.denominator()==1 and all(a%2==0 for a in GR.diagonal())
# This maximally radical lift is a candidate only; no replacement of actual geometric embedding.
out['K3_radical_receiver_probe']={'Ghalf_div3_mod3_rank':G0.change_ring(F).rank(),'radical_dimension':rad.dimension(),'old_two_orbit_candidates_in_radical':bool(v in rad),'abstract_radical_overlattice_index':str(1/abs(LR.det())),'abstract_radical_Gram_det':str(GR.det()),'abstract_radical_basis':enc(LR),'actual_geometric_membership':False,'precise_dependency':'Need actual quotient map K→K/F*H2. Integrality against the admitted half-graph lattice alone imposes no such map; abstract radical gluing supplies a concrete candidate of the complete required index, not a geometric promotion.'}
P.joinpath('markings-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS Kummer saturated index2048 metric361; CM11 integral arc/branch marking; K3 radicaldim',rad.dimension())
