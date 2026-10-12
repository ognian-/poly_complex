"""Root-only assembly of already adjudicated Theory383 inputs; no admission by generation."""
from pathlib import Path
from hashlib import sha256
import json

R=Path(__file__).resolve().parents[3]
D='campaign-code/theory383/'
O=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
 b=x.encode() if isinstance(x,str) else (json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
 f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)

s=read(O+'selected-records-input-v1.json')
assert s['root_adjudicated'] and s['automatic_promotions']==0
rs=s['records'];assert len(rs)==28
values=[
 dict(A_cubic_rank=10,A_square_51_rank=60,Smith='all units',remaining_blocks=['A2(4,2)','A3(2,1,1)'],all_powers=False),
 dict(chain_ranks=[285,1200,1000],cohomology_ranks=[10,45,120],boundary_ranks=[275,880],linear_subcomplex_DGA_ideal=False,cubic_weight_denominators=[2,3]),
 dict(K3_monodromy_multiplicities=[1,5,4,4],algebraic_H2_lower_bound=14,curve_genera=[10,2],blowups=12,graph_degree=6,invariant_tensor_rank=16,CM15_four_H1=False),
 dict(residual_class='2h2-S',degree=3,irreducible=True,AJ_square=2,AJ_pair_g=6,complement_mod_known_span=0),
 dict(Rees_equation='Y2-X3-a*s4*X-b*s6',central='cusp times Gm',integral=True,torus_two_boundary_variant='ZW=t',variant_central_integral=False,original_log_kappa=1),
 dict(two_node_local_free=3,single_nonfree_supports=4,single_multiplicity=2,double_nonfree_supports=1,double_multiplicity=4,total=15,Chow_independence=False),
 dict(Maslov=0,unmarked_component='S1',marked_component='T2',energy_weights=['2*pi*(1+l)','2*pi*(1-l)'],background=0,source_brane_identified=False),
 dict(character_center='3/(5-3*zeta6)',denominator_norm=19,uniform_center='1/(3-zeta6)',uniform_norm=7,harmonic_gauge_inferred=False),
 dict(actual_DGA_map=True,image_ranks_H1_H2_H3=[4,6,4],target_H3=84,puncture_cokernel=80,cocycle_evaluations=4212,AW_products=34425,strict_multiplication2_equivariance=False),
 dict(parameter_interval=['1/4','1/2'],radius='min(t/7,(1-t)/8)',wall='7/15',global_diagonal_integer_sectors=True,full_negative_square=False),
 dict(arity=5,identity='dV-Vd=E4R-FRDelta+HQDelta-QHDelta+RFDelta',powers=[1,2,3],source_degrees=[0,1,2],patterns=33,all_arity=False),
 dict(actual_cells=1215,cohomology='Lambda<=3 Z4 plus Z80[3]',H3=84,relative_degree4_rank=81,relative_boundary_rank=80,ordinary_integral_DGA_formality=True,E_infinity=False),
 dict(input='(delta e0-delta e36)/2',radius='1/2',minimizer_count=2,stabilizer_swaps=True,equivariant_optimal_selector=False),
 dict(weight9_Lyndon_rank=670,cycle_rank=88,boundary_Smith='88 units',weight10_Lyndon_rank=1584,weight10_kernel=300,weight10_known=176,weight10_new_rational=124,weight10_integral_saturation=False),
 dict(module='Lambda_Z(x,y[,z])/(ax,by)',second_kernel_ranks=[7,14],Smith='all units',power_degree='m^(|I|+j)',arbitrary_presentations=False),
 dict(same_two_register_finite_degree_rational_encoder=False,extra_register='r=2^length',branch_determinant='1/2',fourth_register='wprime=2w',floor_seams_removed=False),
 dict(original_term='M6(x,y)=6xy',changed_receiver='[n:d] with d nonzero',scalar_multiplication_term=False,source376_radices=[7,49],physical_Jacobian=1,Lean_scope='algebraic pair semantics only'),
 dict(group='SL3(Z)',cosets=7,coefficient_ranks=[7,21],type_shift=-1,volume_shift=-1,original_sign_transported=True,normal_CP_channel=False),
 dict(source_chain_ranks=[1,573,1713,1711],target_chain_ranks=[1,3,3,1],central_torus_H1_image=0,H2_surjective_rank=2,H3_image=0,contact_period=1,carrier_equivariance='coherent based homotopy'),
 dict(shape_guard='positive integers',producer='finite fair-bit Erlang rejection',all_stops_counted=True,Fisher='g2 Var under unshifted partition',common_shift_kernel=True,noninteger_producer=False),
 dict(original_epsilon='1/4',original_q=100,amplitude='1/1000',quotient_upper='1.961646393',certified_scalar_gap_lower='2.7549e-6',global_optimum=False),
 dict(normal_density_cap='0<=h<=M0',dimension_uniform_finite_amplifications=True,heat_bound='L_D(P_t)<=exp(K_D t)L_D',finite_cell='quotient seminorm',finite_Dirac_realization=False),
 dict(total_shape='A>0',kernel='NB(A,r), Mult(m,p), Dirichlet(alpha+n)',degree_k='(A)_k/(A+k)_k*r^k*2F1(k,k;A+2k;r)',zero_restart='stopping-time coordinate CIR',iid_zero_excursions=False),
 dict(critical_u='3+delta',crossover='delta sqrt(h)',central_toral_ratio='K3/A3*h^(-1/2)*exp(-delta log(h)/2)/delta',escaping_label='delta log(n) -> Exp(1)',Nielsen_metric_cross_term='4B da db',original_generator_preserved=False),
 dict(original_u=2,Stieltjes_density='exp(-H(a))*sin(pi exp(-a))/pi',a='sqrt(3r/4)',density_x1=['0.13457044','0.14047190'],central_Mellin_certified=True,finite_FoxH_parameters=False),
 dict(envelope='6 exp(-a)',acceptance='1/6',law='X=3 Exp/(4a2)',independent_finite_prefix_legs=True,countable_dampings='1+1/n',finite_features_identify=False),
 dict(prime=3,CM_order='Z3[i]',F='(-phi(xi)*phi(y),phi(x))',Nygaard='xi^r Ae1 plus xi^(r-1) Ae2',twist='inverse Frobenius',finite_cases=1024,geometric_adapter='see independent review and exact root qualifications'),
 dict(ordinary_source_limit='aAe1 plus bAe2 isomorphic A2',limiting_valuations=['(12r-3)/8','(12r-9)/8'],W_specialized_limit=0,ordinary_tensor_commutes=False,R1lim_computed=False,derived_solid_comparison=False),
]
assert len(values)==len(rs)
freeze(O+'coordinate-specs-v1.json',dict(root_adjudicated=True,automatic_promotions=0,
 coordinates=[[r['id'][5:],r['id'],v] for r,v in zip(rs,values)]))
groups=[
 (41986,'CM11 higher integral cycles and literal original poly cochain maps',[0,1,8]),
 (41987,'Actual K3 graph, cubic residual cycle and retained character gauge',[2,3,7]),
 (41988,'Supported Rees degeneration, torsion closure and original disk components',[4,5,6]),
 (41989,'Work2 phase wall, integral X3 and higher filling relations',[9,10,11,12,13,14]),
 (41990,'Initialized encoders, projective EML and actual machine branches',[15,16]),
 (41991,'Integral building coefficient transfer and contact cohomology transport',[17,18]),
 (41992,'Conditional Gamma and original Thorin Mellin and Stein producers',[19,24,25]),
 (41993,'Finite RDIC improvement, Dirac quotients and critical Ricci memory',[20,21,22,23]),
 (41994,'Integral CM Nygaard windows and the nonzero original source limit',[26,27]),
]
families={r['id']:r.get('canonical_family',r['id'][5:]) for r in rs}
for a,b in [(8,1),(25,24),(27,26)]:families[rs[a]['id']]=families[rs[b]['id']]
phasepaths=['geometry/before-search-v1.json','geometry/question-proposal-probe-feedback-v1.json',
 'geometry/literal-source-reads-v1.json','integral-history/before-construction-question-freeze-v1.json',
 'integral-history/question-proposal-probe-feedback-v1.json','integral-history/building-sign-reopening-question-v1.json',
 'analytic/questions-frozen-v1.json','analytic/question-proposal-probe-feedback-v1.json',
 'analytic/new-source-exposure-v1.json','root/prismatic/prospective-question-v1.json',
 'root/prismatic/source-proposal-v1.json','root/prismatic/question-proposal-probe-feedback-v1.json']
freeze(O+'record-assembly-input-v2.json',dict(root_adjudicated=True,automatic_promotions=0,
 work_groups=[dict(number=n,title=t,record_ids=[rs[i]['id'] for i in ix]) for n,t,ix in groups],
 families=families,source_context=dict(phase_evidence=[pin(D+p) for p in phasepaths],
 source_before_constructor_qualification='Fresh blind freeze precedes conditioned readers; prospective queries and later cross-line reopenings retain their actual chronology. A source match does not authorize a receiver theorem.',
 after_feedback_retained=True,literal_source_actions=46,paper_execution_effort_receipt=O+'paper-execution-effort-reconciliation-v1.json'),
 halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],
 hard_gates=15,hard_gates_closed=0,original_ASTs_unchanged=True,
 conditioned=[pin(D+p) for p in ['geometry/conditioned-halo-v1.json','analytic/conditioned-halo-v1.json',
 'integral-history/coverage-receipt-v1.json','review-geometry/review-v1.json','review-integral/review-v1.json',
 'review-analytic/review-v1.json','review-prismatic/review-v1.json']],
 root_conclusions=[
 'Hodge: actual CM11 higher divisor blocks are integrally saturated; the resolved K3 graph yields a nonzero abelian H2 correspondence, while the generic KS hypothesis fails. Cubic conic residual remains in the known span. CM15/CM19 rational H1 and nonproduct cup producers, prescribed tensors and integral marking remain pending.',
 'Categorical Kahler: known original Maslovzero disk components have compact oriented evaluation tori with unequal energies at changed level. Two-node torsion closure and one Chow fibre equation are explicit. Source brane signs, other components, full MC/quilt and Chow independence remain pending.',
 'Discrete Lie: exact seven-coset integral and signed coefficient transfers, with ordered building faces and type/volume shifts. Actual graph-contact carrier has H2 surjection but kills the central H1 and all H3; based coherent homotopies do not supply strict physical or faithful original realization.',
 'Condensed perfectoid: the source-dependent CM window retains inverse-Frobenius divisors and a nonzero ordinary source limit before specialization. The finite checker supplies divisor arithmetic only. R1lim, derived/solid completed specialization, descent and original carrier maps remain pending.'
 ],blind_native_no_path_bound='Fresh source-free four-client sentinels; native427/439 and15 original AST gates unchanged. Every no-path remains bounded by frozen atlas, grammar, visible slice, policy and budget.')))
services=read('atlas-deltas/theory383/checked-source-services-v1.json')
assert services['inherited_services']==41
freeze(O+'publication-contract-v1.json',dict(root_adjudicated=True,automatic_promotions=0,
 record_count=len(rs),coordinate_count=len(rs),work_count=len(groups),first_work_number=41986,
 new_checked_services=services['new_services'],new_native_rules=0,new_native_interfaces=0))
freeze(O+'continuity-change-reason-v1.txt','Theory383 extends the complete Theory382 successor with28 reviewed local clauses, independently checked source services, a selective projective EML kernel and precise obstructions. It conserves63 parents/557 facets/2298 bindings/46 literal actions/5307 contexts and86 completed whole inputs. All newly completed clauses become inputs and all remaining guards and original producers enter Theory384; no broad closure or automatic promotion.\n')
freeze(O+'successor-primary-frontier-v1.txt','Theory384 consumes the Work2 diagonal wall, complete weight9 integral gate, actual X3 DGA formality and strict CM11 operator defect; advances off-diagonal/weighted sectors, integral weight10, actual power homotopies and original geometry; tests projective EML and full machine jets with declared receiver semantics; uses certified sparse integer elimination on both unfinished CM11 blocks, actual K3 integral2/3 maps and prescribed tensor hypotheses, nonproduct CM15/19 theta/cup producers and outside-span Fano cycles; pursues source-induced disk orientations, same-stack Chow localization and proper Rees support; extends original conditional and Thorin producers, Dirac realization, excursion intensity and Ricci critical comparisons; computes the derived unspecialized Nygaard source and specialization cone. Every other original binding, source action and completed input remains mandatory, with protected paper-to-execution, fresh blind/corpus/review and trajectory lanes.\n')
print(json.dumps(dict(status='ROOT-ASSEMBLY-INPUTS-FROZEN',coordinates=len(rs),works=len(groups),mathematical_families=len(set(families.values())))))
