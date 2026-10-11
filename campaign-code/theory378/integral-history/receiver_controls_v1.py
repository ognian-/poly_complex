from pathlib import Path
from fractions import Fraction as Q
import json,sys,itertools,math
O=Path(__file__).resolve().parent;sys.path.insert(0,str(O));import finite_cochain_v1 as K
rows={}
def put(name,data,argument,missing):rows[name]=dict(executed_data=data,argument=argument,remaining_operand=missing,full_parent_closed=False,automatic_promotions=0)
# No unknownnonsingular metric inferred from the actualrank3topologicalmap.
Dleft=[[3,0,0,0],[0,0,0,0],[0,1,0,0],[0,0,-2,0]];Dright=[[0,0,0,0],[-3,0,0,0],[0,1,0,0],[0,0,-2,0]]
metric=lambda D:[[sum(D[k][i]*D[k][j]for k in range(4))for j in range(4)]for i in range(4)]
assert metric(Dleft)==metric(Dright)==[[9,0,0,0],[0,1,0,0],[0,0,4,0],[0,0,0,0]]
put('metric-jet-state',dict(left_derivative=Dleft,right_derivative=Dright,metric=metric(Dleft),coordinate_y0_pullback=['3*x0 for0<x0<2/3','2 for2/3<x0<1'],slope_jump=-3,source_axis3_energy=1,pushed_axis3_energy=0),'The literal rank3 staircase has different first jets across x0=2/3 although the degenerate pullback metric agrees. Its y0 pullback is not C1; the second weak derivative contains -3 times the seam delta. Its killed source vector e3 has positive flat energy and zero pushed energy. This rejects a global analytic jet, fullmetric isometry, positive4volume prior, prescribedforce inverse or heat/core intertwiner for this map.','Actual smooth marked original chart/state/reference/core/force comparison; the selected continuous chainmap remains valid.')
A=[[2,0,0,0],[-1,0,0,0],[0,1,0,0],[0,0,-2,0]];chars=[dict(target_sign_axis=k,restricted_source_parities=[x%2 for x in A[k]])for k in range(4)]
put('twist-derived',dict(A=A,characters=chars,kernel_direction=3,source_resolution='R --(t3-1)--> R',after_semilinear_change='R_A --0--> R_A',derived_Hminus1='R_A',derived_H0='R_A'),'Coefficient restriction follows the actual pi1 map A. Target sign onaxis0 restricts trivially, while target sign onaxis1 restricts tosourceaxis0. The source Laurent multiplication t3-1 is injective, but under t3→1 its free resolution becomes zero. The nonzero derived Hminus1 proves this ordinary coefficient change is not flat; exterior/degree ranks cannot erase it.','Actual matching twisted local systems and derived native comparisons; no silent fixed-sign or underived tensor cast.')
# Rational syzygies do not imply an integral saturated basis after denominator clearing.
e=dict(schema='FiniteExteriorKernelInput-v1',variables=1,target_rank=1,generators=[[[a,0]]for a in[2,3,5]])
r=K.exterior(e);basis=r['rational_kernel_basis'];assert r['kernel_dimension']==4
cleared=[]
for v in basis:
 q=list(map(Q,v));den=math.lcm(*(x.denominator for x in q));cleared.append([int(den*x)for x in q])
missing=[-4,0,1,0,1,0];assert sum(a*b for a,b in zip([2,0,3,0,5,0],missing))==0
assert all(v[2]%2==0 and v[4]%2==0 for v in cleared)
put('integral-exterior-saturation',dict(rational_kernel=basis,cleared_basis=cleared,missing_integral_syzygy=missing,index_at_least=2),'The actual E=Lambda_Q(x) presentation with constant coefficients(2,3,5) has a complete rational kernel. Its free-variable basis, after individual denominator clearing, has even second and third constant components, while(-4,1,1) is an integral syzygy. Thus this natural clearing procedure misses a genuine integral vector. This is a concrete guard for transferring the executable field kernel into the integral receiver.','Actual saturated integral kernel/Smith comparison and higher resolutions; Q completeness does not establish them.')
# Changed groupobserver nonunitary and rawhistory/eventstate distinct.
M=[[-107,5832],[-2,109]];MTM=[[sum(M[k][i]*M[k][j]for k in range(2))for j in range(2)]for i in range(2)];assert MTM!=[[1,0],[0,1]]
put('group-normal-state',dict(native_two_cell_matrix=M,MtransposeM=MTM,trace_of_killed_group_generator_before=0,after=1),'The new faithful graph SL2 matrices are nonunitary, and native rank3 pi1 kills e3. Hence neither the graph assignment nor the rank3 group quotient is the required canonical trace-preserving unitary normal state map: tau(lambda_e3)=0 would become tau(1)=1. The positive raw-history code is a separate nonunitary monoid receiver.','Actual original81/fullgroup CP correspondence, normalized state, expectation and core maps; no obstruction to all possible ancillary/correspondence routes follows.')
# Primitive-loop affine quarter-cocycle obstruction through rank3.
put('affine-period-history',dict(killed_source_loop=[0,0,0,1],translation_before='1/4',target_identity_translation=0),'A prescribed additive affine cocycle assigning1/4 to the killed loop cannot factor through this rank3 fundamental-group map. Retaining exact integer deck carries fixes seam bookkeeping but does not restore this discarded primitive period or a lost raw history.','Original cubic logarithmic period, all affine characters and metric chart comparison.')
# Frobenius raises the same map's structural distinction.
p=5;assert[(x**p-x)%p for x in range(p)]==[0]*p
put('positive-characteristic',dict(characteristic=p,AS_map_values=[0]*p,AS_derivative_modp=4,power_Frobenius_derivative=0,prime_to_p_mod2_degree_scalar=1),'The actual map x^5-x has five distinct F5 preimages of0 and invertible derivative-1. A formal inverse branch cannot be a global field inverse. The inseparable Frobenius differential is0 while its prime-to5 graded scalar modulo2 is1. Applying the real EML clone macros here would require a different field/branch and cannot reuse the global real inverse contract.','Original95 integral/cochain/DGA and crystalline observer square with declared coefficients.')
# Actual sourcefinitekernel versusfinitefiltered derivedtotalhomology.
put('finite-filtered-derived',dict(complex='Z --9--> Z',integral_Hminus1=0,integral_H0='Z/9',derived_mod3_differential=0,derived_mod3_groups=['F3','F3'],underived_tensor_groups=[0,'F3']),'The free complex is an actual perfect finite receiver. Derived mod3 base change preserves both displayed free terms and kills the differential, producing two nonzero cohomological degrees; tensoring its H0 alone drops Hminus1. This changed9-thickness control prohibits importing finite-minor length equalities as derived, tower or solid exactness.','Actual geometric/Frobenius filtered transitions and inverse-limit/tensor comparison.')
# Scalarphaseprofiles compose withrank3, but selectedchoicefloorscarry.
put('period-choice-entropy',dict(native_rank3_compact_degree2_rank=3,native_rank3_compact_degree3_rank=1,correction_commutator_nonzero_entries=[54,75],integer_coherence='q_(PQ)=Pq_Q+q_PQh'),'The actual richer maps retain some compactperiod information while killing the entirepuncture pi3 action. Centeredcochain normalization doesnot strictly commute with eitherpullback; its exactintegercarry is retained and composescoherently. Therefore a scalar/radius or degree2stabilizer classification cannot select the fullnative object orbit or history law without these markings.','Arbitrary84period minimizer orbits, original operation/metric adapters and fullretained history remain.')
# Abelian surface marks and Hodge fourperiod are different fromH1vectors.
put('H1-four-cup',dict(original_H1_rank=4,original_H4=0,rank3_compact_H3_action_rank=1,standard_puncture_pi3_action=0),'The rank3 construction genuinely realizes three independent degree-one directions and a nonzero compactdegree3 action, yet every degree4 cup onX3 vanishes. Consequently it supplies neither the surfacefundamentalclass nor the nonzero ordered CM15 period. An actual smoothprojective surface with rationalHodge maps mustbe used separately; existenceofH1 maps alone is a weaker condition.','Actual CM15same-surface nonzero orderedfourcup, correctmixedfactors, divisor-kernel cycles andintegralgluing.')
# Further receiver comparisons of the newly constructed maps and macros.
import history_matrix_v1 as H
u=[(H.non[0],1)];v=[(H.non[1],1)];w=H.comm(u,H.comm(u,v));M=H.group_encode(w);assert M!=H.I
put('heisenberg-pbw',dict(Heisenberg_relator='[a,[a,b]]',native_graph_word=w,SL2_image=list(M)),
'The exact chosen faithful freegraph generators fail the Heisenberg centrality relation: [a,[a,b]] has nonidentity image. A faithful graph observer is not a representation of the named Heisenberg quotient, its PBW algebra, a central Lie cylinder or a marked tensor/connection comparison. The exterior checker enforces its different alternating sign/square relations explicitly.',
'Actual receiver group/Lie relations and coefficient-preserving universal enveloping or higher comparison.')
pts=[dict(x=[a,b],f=[(2*a+1)%3,0])for a in range(3)for b in range(3)]
put('real-cubic-positive-characteristic',dict(real_function='x^3+x+1',real_derivative='3x^2+1>0',F9='F3[i]/(i^2+1)',F9_points=pts,fibre_over_one=[[0,0],[0,1],[0,2]],derivative_mod3=1),
'The actual real bijection used by the new EML macro theorem becomes a three-to-one map on F9: (a+bi)^3+(a+bi)+1=2a+1. Its formal derivative remains the unit1. Thus this changed field does not provide the actual global inverse pair required by the macro theorem.',
'Actual declared field inverse branch, original graded/DGA and geometric object comparison.')
rows['H1-four-cup']['executed_data']['Hodge_rank3_impossible']=True
rows['H1-four-cup']['argument']+=' The image of a weight-one Hodge morphism is stable under the real complex structure, so its real rank must be even. Rank3 is excluded for any complex structures on those real4-spaces; rank2 and other surfaces are not excluded.'
(O/'receiver-controls-v1.json').write_text(json.dumps(dict(schema='Theory378ChangedReceiverControls-v1',groups=rows,automatic_promotions=0),indent=2)+'\n');print(json.dumps(dict(groups=len(rows),integral_syzygy_hostile=True,metric_seam=True)))
