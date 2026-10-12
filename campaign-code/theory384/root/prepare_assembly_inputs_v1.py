"""Serialize root-reviewed inputs; requires prior explicit mathematical admission."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]; D='campaign-code/theory384/'; O=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
 b=x.encode() if isinstance(x,str) else (json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
 f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
s=read(O+'selected-records-input-v1.json');assert s['root_adjudicated'] and s['automatic_promotions']==0
rs=s['records'];assert len(rs)==32
values=[
 dict(A_square_42=dict(shape=[9450,350],rank=170,Smith='all units'),A_cube_211=dict(shape=[4500,150],rank=130,Smith='all units'),all_blocks=False),
 dict(actual_X3_power_homotopy=True,powers=[2,3],equations_each=999540,source_weight_bound=3,primitive_rank=10,target_H3=84,punctures=80,strict_derivation_homotopy=False,A_infinity_homotopy=False),
 dict(proper_cubic='Y2W=X3+a*s4*XW2+b*s6*W3',resolved_central_components=['E','P1'],multiplicities=[1,1],elliptic_response_on_resolved_fibre=True,irreducible_cusp_retains_H1=False),
 dict(one_node_genus=2,specialized_nonzero_2torsion_cycle='15[zero]',conductor_translation='tau=p-q',degree_zero_class_before_conductor='4tau',two_test_row_rank=1,global_Chow_independence=False),
 dict(geometric_parameter_guard='0<l<1',boundary_classes=[[0,1],[0,-1]],spin_multiplier='(-1)^delta_out for both disks',lower_energy_class='epsilon_minus*rho^-1[T2]',curved_equation='d b_E0 + epsilon_minus*rho^-1[T2] + R_E0=0',source_absolute_sign=False,MC_solution=False),
 dict(character='(zeta6,1,-1,1)',energy_weights=['1/2','1/6','1/6','1/6'],harmonic_gauge='3*zeta6/7',centered_gauge='(6+9*zeta6)/19',harmonic_Hessian='7/3',smooth_metric_realized=False),
 dict(refined_incidence_class='2g-s',its_effectivity_proved=False,new_effective_divisor='5g',new_pair_g=30,new_square=150,new_outside_span=False),
 dict(actual_surface='Fano lines on Fermat cubic threefold',q=5,pg=10,H1_rank=10,CM19_simple_H1_rank=18,CM19_H1_map=0,nonproduct=True),
 dict(CM15_split_primes=[61,151],embeddings=8,rational_symplectic_rank=48,spherical_switch_phase=1,opposite_lift_phase=-1,common_nonproduct_surface_H1=False,ordered_four_cup=False),
 dict(candidate_tensor_rank=16,candidate_Smith='2^4,6^12',actual_K3_complement_discriminant='3^4',conditional_index=81,conditional_cokernel='(Z/3)^4',actual_integral_marking=False,rank8_candidate_Hasse_at_2_3=[1,-1],KS_target_Hasse_at_2_3=[-1,1],all_K3_source_object='controlled perfect complex on K3 x E^512; unconstructed'),
 dict(offdiagonal_radii=['(a+b)/14','(1-a)/8'],weighted_radius='min(8t/69,4(1-t)/41)',weighted_wall='69/151',weighted_interval=['2/5','47/100'],new_sector='n1=-1,n40=1',all_sectors_on_stated_regions=True,full_square=False),
 dict(arity=6,identity='dW+Wd=E5V-FVDelta+HRDelta-QQDelta+RHDelta-VFDelta',public_powers=[1,2,3],public_source_degree_bound=2,patterns=33,public_W_zero=True,expanded_power3_degree3='bounded resource stop',twisted_character_counterexample='p0d(edge)=-2'),
 dict(powers=[2,4],H3_rank=84,puncture_rank=80,relative_degree4_rank=81,commuting_square='B P4=F3 B',quotient_power='m^3',relative_top_sum_power='m^4',attaching_Fox_words_recovered=False),
 dict(optimal_radius='1/2',optimal_fibre_size=2,fixed_integral_radius=1,sharp_loss=2,universal_equivariant_selector=False),
 dict(weight10_matrix=[1584,300],Smith='1^297,2^3',saturation_index=8,quotient='(Z/2)^3',primitive_witness_denominator=2,weight11_bracket_terms=91,all_degree3_boundaries_classified=False),
 dict(third_exterior_generators=5,rank3_exterior_kernel_Zrank=18,Smith='all units',coupled_relation='c(x+y+z)',shear_determinant=1,power_weight='m^(coefficient_degree+4)',primitive_X3_H1_quotient_map=False),
 dict(full_source376_finite_prefix_inverse=True,radices=[33,49],retained_lengths=True,checked_prefix_cases=522,four_register_determinant=1,full_Cantor_or_stationary_law=False,connected_discrete_control_seam=False),
 dict(overlap_charts=['((28x+27)/(21x+22),49y-1)','((36x+35)/(13x+14),49y-9)'],nonzero_second_jets=True,original_EML_terms='projective6-product and pair inverse',new_scalar_multiplication_term=False,variable_exponent_congruence=False),
 dict(source_rules=7,normalized_machines=2,allowed_tuples=[62,174],rejected_tuples=[98,234],instruction_membership_checked=True,halting_and_history_guards=True,source_physical_gluing=False),
 dict(ordered_cosets=7,building_boundary_checks=147,tagged_K_square='7K',transpose_on_coinvariants='7T^-1',integral_projector=False,complex_framing='SL3(C), P1 stacky rays2,-3',Q2_comparison_functor=False),
 dict(source_group='F570 x Z3',target='integral Heisenberg',all_homomorphisms_top_pullback=0,faithful_embedding=False,changed_carrier_chain_ranks=[1,3,3,1],original_attachments_preserved=False),
 dict(shapes='positive half integers',unconditional_failure_bound='8.941e-8 for positive fixture',Fisher_error='4g2(d+beta)',physical_bit_law_certified=False,arbitrary_shape=False),
 dict(amplitude='1/1000',sufficient_certificate_threshold=[10,11],noncommuting_receiver='M3 tensor M2',tested_corner='ascent',universal_optimum=False),
 dict(actual_finite_Dirac=True,partition='two original sine half-cells',equal_cell_masses='1/2',relative_kernel='diagonal M_r',quotient_distortion_upper='12.842',normal_CP_return=True,vanishing_refinement_error=False),
 dict(CIR_guard='0<A<1,b>0',local_time_normalization='n(T_h<zeta)=1/s(h)',mark='Dirichlet(alpha)',height_intensity_fixture='0.3418448728',excursion_duration_clock_transform=False,physical_fraction_autonomous=False),
 dict(central_joint_tail='exp(-y) z^(1-u/2)',uniform_error='2delta+16/h2+2(exp(4u/(3pi2h))-1)',y_range=[0,4],z_range=[1,8],full_spectral_law=False,original_generator_intertwining=False),
 dict(original_u_range='0<u<=2',implemented_u=[1,'3/2'],u1_density_x1=['0.137069','0.146892'],Gamma_factor='Gamma(u/2) retained',explicit_finite_Gamma_list_rejected=True,all_finite_FoxH_lists_rejected=False),
 dict(typed_local_independent_composition=True,damping_features=[1,2],atomic_competitor_nodes=[0,'1/2',4],positive_weights=True,finite_features_identify=False,native_lowering=False),
 dict(source376_rules_validated=True,history_components=['E','p|1'],selection='U<eta',normalizer='eta',conditional_density='49^2/eta',Gamma_map='-log(U/eta)',history_Gamma_independent=True,source_Cantor_stationary_law=False),
 dict(H0_completed_Witt_source='W^2',H1_completed_Witt_source='B',B_descends_to_W=True,B_residue='Q0 plus Q1',Cp_each_Q_nonzero=True,specialized_finite_tower_derived_limit=0,comparison_isomorphism=False,solid_realization=False),
 dict(actual_curve='y2=x3-x',prime=3,CM_field='Q3(i)',Lubin_Tate_uniformizer=-3,special_endomorphism='[-3]=(x9,y9)',G_K_matrix='diag(u_g*h_g,phi(u_g*h_g))*g',h_g='conjugate(chi_LT(g))^-1',divided_target='fG=q_g^r Gf',full_GQ3_coset_constructed=False),
 dict(CM11_point_counts_n1_to5=[4,10,28,82,364],zeta_numerator='1+24T5+243T10',Newton_slopes=['1/5 multiplicity5','4/5 multiplicity5'],elliptic_slopes=['1/2','1/2'],crystalline_H1_Hom_both_directions=0,higher_tensor_routes_excluded=False),
]
assert len(values)==len(rs)
freeze(O+'coordinate-specs-v1.json',dict(root_adjudicated=True,automatic_promotions=0,coordinates=[[r['id'][5:],r['id'],v]for r,v in zip(rs,values)]))
groups=[
 (41995,'CM11 integral product blocks and actual original X3 power homotopies',[0,1,12]),
 (41996,'K3 marked lattice targets and new geometric cycle producers',[9,6,7,8]),
 (41997,'Proper Rees response, nodal Chow relation and source brane guards',[2,3,4,5]),
 (41998,'Work2 weighted sectors, integral index8 and higher coherence',[10,11,13,14,15]),
 (41999,'Full source376 control and nonlinear projective EML overlaps',[16,17,18]),
 (42000,'Signed building transpose and all-homomorphism Heisenberg obstruction',[19,20]),
 (42001,'Half-integer Gamma, positive Thorin and retained-history laws',[21,26,27,28]),
 (42002,'Finite Dirac response, noncommuting RDIC and excursion observables',[22,23,24,25]),
 (42003,'Derived CM specialization failure, arithmetic descent and CM11 slopes',[29,30,31])]
families={r['id']:r.get('canonical_family',r['id'][5:])for r in rs}
for a,b in [(12,1),(18,16),(28,16),(27,26)]:families[rs[a]['id']]=families[rs[b]['id']]
phasepaths=['geometry/before-search-v1.json','geometry/question-proposal-probe-feedback-v1.json',
 'geometry/literal-source-reads-v1.json','geometry/source-fallback-receipt-v1.json',
 'integral-history/before-construction-question-freeze-v1.json','integral-history/question-proposal-probe-feedback-v1.json',
 'analytic/questions-frozen-v1.json','analytic/question-proposal-probe-feedback-v1.json','analytic/source-exposure-v1.json',
 'root/prismatic/prospective-questions-v1.json','root/prismatic/search-feedback-v1.json']
freeze(O+'record-assembly-input-v2.json',dict(root_adjudicated=True,automatic_promotions=0,
 work_groups=[dict(number=n,title=t,record_ids=[rs[i]['id']for i in ix])for n,t,ix in groups],families=families,
 source_context=dict(phase_evidence=[pin(D+p)for p in phasepaths],source_before_constructor_qualification='Fresh blind freeze precedes conditioned readers. Prospective atlas queries and actual source reads precede constructors; later source-card reopening retains its real chronology. Full source owner repaired and separately verified; matches remain advisory.',after_feedback_retained=True,literal_source_actions=46,paper_execution_effort_receipt=O+'paper-execution-effort-reconciliation-v1.json'),
 halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=15,hard_gates_closed=0,original_ASTs_unchanged=True,
 conditioned=[pin(D+p)for p in ['geometry/conditioned-halo-v1.json','analytic/conditioned-halo-v1.json','integral-history/coverage-receipt-v1.json','review-geometry/review-v1.json','review-integral/review-v1.json','review-analytic/review-v1.json','review-prismatic/review-v1.json']],
 root_conclusions=[
 'Hodge: two larger CM11 blocks are integrally saturated and actual X3 power homotopies exist. K3 index81 remains conditional on geometric marking. New effective Fano5g stays in the old span. CM15 finite phases and a new CM19 nonproduct-surface obstruction retain the missing actual common-surface cups. Fresh all-K3 perfect-complex source is a guarded producer question.',
 'Categorical Kahler: proper Rees resolution retains the elliptic response on its reducible central fibre; nodal Chow localization gives a dependent fibre test. Disk spin changes link both signs and force a same-energy curved residual. Actual source brane, MC/quilt and universal Chow independence remain pending.',
 'Discrete Lie: signed transpose satisfies K2=7K integrally; a complex toric framing is explicit, with no Q2 functor inferred. Every homomorphism F570 x Z3 to the integral Heisenberg group kills the orientation pullback; changed attachments or another target category are required.',
 'Condensed perfectoid: original CM source has nonzero completed-derived Witt specialization W2 in H0 and defect B in H1, with B descending to W and nonzero Cp residue defects. Actual CM-field LT descent and CM11 slope obstruction are constructed. Solid realization, full GQ3 coset and original-carrier tensors remain pending.'
 ],blind_native_no_path_bound='Fresh four-client blind sentinels; native427/439 and15 original AST gates unchanged. No-path is bounded by frozen atlas, grammar, visible slice, policy and search budget.')))
services=read('atlas-deltas/theory384/checked-source-services-v1.json');assert services['inherited_services']==55
freeze(O+'publication-contract-v1.json',dict(root_adjudicated=True,automatic_promotions=0,record_count=len(rs),coordinate_count=len(rs),work_count=len(groups),first_work_number=41995,new_checked_services=services['new_services'],new_native_rules=0,new_native_interfaces=0))
freeze(O+'continuity-change-reason-v1.txt','Theory384 advances the complete Theory383 frontier with32 qualified receiver-local clauses and independently checked finite services. All63 parents,557 facets,2298 bindings,46 source actions,5307 contexts and86 completed whole inputs persist. New completed clauses become inputs; every remaining producer and guard enters Theory385. No broad closure or automatic promotion.\n')
print(json.dumps(dict(status='ROOT-ASSEMBLY-INPUTS-FROZEN',coordinates=len(rs),works=len(groups),mathematical_families=len(set(families.values())))))
