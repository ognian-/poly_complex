"""Root's concrete coordinates, work grouping, source/halo and publication contract."""
from pathlib import Path
from hashlib import sha256
import json

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory382/'
O = D+'root/'

def read(p):
    return json.loads((R/p).read_bytes())

def pin(p):
    b=(R/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())

def freeze(p,x):
    b=x.encode() if isinstance(x,str) else (json.dumps(x,sort_keys=True,ensure_ascii=False,
        indent=2,allow_nan=False)+'\n').encode()
    f=R/p
    if f.exists():
        assert f.read_bytes()==b,p
    else:
        f.write_bytes(b)
    return pin(p)

rs=read(O+'selected-records-input-v1.json')['records']
assert len(rs)==27
values=[
 dict(power=2,codimension=2,actual_divisors=20,products=210,ambient=4845,
      Kunneth_ranks=[10,40,65,40,10],nonzero_Smith_factors='165 copies of1',primes=[23,67]),
 dict(Q1=55,Q2=100,H2=45,H1=0,projection_F_equivariant=True,
      section_F_equivariant='up to retained homotopy',integral_weight_complement_at2=False),
 dict(ordered_pair_partitions=6,CM15_selected_fourcups=0,CM19_full_mixed_component=0,
      producer_class='smooth proper surfaces dominated by products of curves; rational Hodge guards'),
 dict(base_change=6,nearby='actual smooth K3',central_H2=23,nearby_H2=22,nearby_H1=0,
      specialization='(aC+bF,beta) -> beta+aE',primitive_kernel='Z(C,-E)'),
 dict(small_disk_Maslov=0,small_disk_area='2*pi at level0',other_cap_Maslov=4,
      parametrized_index=4,marked_local_moduli_dimension=2,global_signed_count_supplied=False),
 dict(unlabelled_degree=15,separating_orbits=[6,9],nonseparating_free=7,
      nonfree_supports=4,nonfree_multiplicity=2,Chow_independence_inferred=False),
 dict(original_open_log_Kodaira=1,changed_logCY_open_log_Kodaira=0,
      generically_finite_surface_morphism=False,elliptic_product_map_rank_at_most=1),
 dict(surface_class='9h^2-2[S]',degree=21,pairing_with_S=13,
      residual_bundle_degree=-21,geometrically_irreducible=True,generic_degree=1,
      residual_mod_known_span=0),
 dict(mixed_region='-1/2<=a<=0,0<=b<=1/2',negative_region='-1/4<=a,b<=0',
      chamber_vertices=[7,13],negative_half_corner_radius='1/16',changed_weight_radius='4/675'),
 dict(component='fourary R',identity='dR+Rd=E3Q-(QF+FQ)Delta+(HH)Delta',
      bounded_powers=[1,2,3],source_degrees=[0,1,2],patterns=33,full_A_infinity=False),
 dict(original_cells=1215,section_generators=15,H3_source=85,H3_target=4,H3_kernel=80,
      strict_counital_projection=True,coalgebra_section=False,dual_truncated_DGA=True),
 dict(parameter_samples=['2/5','1/2','3/5'],complete_minimizer_fibres=[1,2,1],
      midpoint_stabilizer='affine J -> delta(e)-J',equivariant_integral_selector=False),
 dict(module='Lambda_Z(x,y[,z])/(a*x,b*y)',a_b='positive integers',g='gcd(a,b)',
      syzygies=['(x,0)','(0,y)','((b/g)y,(a/g)x)'],left_module=True,integral_kernel_saturated=True),
 dict(weight=9,Lyndon_dimension=670,joint_face_kernel=88,known_boundary_rank=48,
      new_fillers=40,integral_window=[321,8],window_Smith='eight units',full_integral_resolution=False),
 dict(initialized_prefix='00',transition='(s/4+2^(n-2),4)',
      forbidden_encoders='all fixed finite-degree polynomial maps on the same two registers',
      extra_registers_excluded=False),
 dict(coefficient_field='F2',polynomial_binary_clone_size=8,
      polynomial_unscaled_multiplication=False,inverse_signature_handled_by='separate full mod3 record'),
 dict(graph_rank=570,source_torus_rank=3,changed_t1_image='Z=[X,Y]',
      central_contact_loop_period=1,t1_H1_image=0,carrier_equivariance='based homotopy',faithful=False),
 dict(group='SL3(Z)',correspondence_indices=[7,7],field='Q2',vertex_type_shift=-1,
      extended_volume_shift=-1,retained_ray_scales=[1,2,3],complex_stacky_framing=False),
 dict(conditional_law='Dirichlet tilt exp(-g*(b-min(b)).P)',
      unshifted_Hessian='g^2 Cov(P)',metric_kernel='common rate shifts',
      shifted_normalizer_smooth_at_ties=False,full_finite_prefix_sampler=False),
 dict(scalar_critical_bracket=['1.4979762847011444','1.4979762847017264'],
      original_epsilon='1/4',original_q=100,angular_ratio_upper='0.589',
      descent_threshold_lower='0.88159',global_optimum=False),
 dict(state_receiver='continuous C*-algebra fixed-K state fibre, each finite amplification',
      Pauli_direction_norm=1,Pauli_Clifford_norm=2,whole_normal_state_compactness=False),
 dict(total_shape='A>0',correlation='A integral_0^1 v^A/(v+exp(bt)-1) dv',
      total_zero_inaccessible='A>=1',first_spectral_moment_finite='A>1',
      second_spectral_moment_finite='A>2',continuous_fractions_through_hit=False),
 dict(fixed_lattice_ODE='ell prime=0,h^3=h0^3+12t',normalized_Haar_state='unchanged',
      normalized_central_mass_limit=0,fixed_u='u>3',raw_central_exponent='2-u/2',
      normal_fixed_label_probability_limit=False),
 dict(Thorin_shape='u/2',Mellin_strip='1-u/2<Re(z)<3/2',
      vertical_decay='exp(-pi*abs(t)/2) times polynomial',
      explicit_tail_line='u2,c1',central_Mellin_evaluator=False,
      finite_two_leg_statistic_may_be_negative=True),
 dict(curve='E/F3:y^2=x^3-x',F_matrix=[[0,-3],[1,0]],
      Smith_exponents=['s(r-1)+floor(s/2)','s(r-1)+ceil(s/2)'],
      Hodge_line='V M/3M',unramified_F_stable_rank_one_lift=False,
      actual_Witt_semilinearity_retained=True),
 dict(receiver='crystalline-specialized odd elliptic Nygaard tower in solid W',
      homotopy_inverse_limit='M[-1]',finite_perfect_tensor_exchange=True,
      localization_exchange=False,Ainf_limit_first_comparison=False),
 dict(signature='1,+,-,f=t^3+t+1,unique real inverse f',coefficient_field='F3',
      simultaneous_real_Q3_embedding='written proof',binary_affine_clone_size=27,
      unscaled_product=False,reciprocal_on_nonempty_open=False,
      rational_generated_constants='integers',Lean_scope='residue syntax only'),
]
assert len(values)==len(rs)
freeze(O+'coordinate-specs-v1.json',dict(root_adjudicated=True,automatic_promotions=0,
    coordinates=[[r['id'][5:],r['id'],v] for r,v in zip(rs,values)]))

groups=[
 (41977,'CM11 square integral cycles and strict geometric cochains',[0,1]),
 (41978,'Product-dominated Hodge obstructions and actual cubic residual surface',[2,7]),
 (41979,'Actual K3 specialization, regular moment disks and universal torsion cycles',[3,4,5,6]),
 (41980,'Signed Work2 chambers, strict exterior comparison and higher integral relations',[8,9,10,11,12,13]),
 (41981,'Initialized polynomial encoders and full inverse EML obstruction',[14,15,26]),
 (41982,'Original graph contact maps and actual Q2 building correspondence',[16,17]),
 (41983,'Unequal-rate Gamma metric and original-law Mellin and Stein execution',[18,23]),
 (41984,'Original angular RDIC descent, relative metrics and retained radial Ricci laws',[19,20,21,22]),
 (41985,'Geometric supersingular Nygaard flags and solid iteration limit',[24,25]),
]
families={r['id']:r['id'][5:] for r in rs}
for a,b in [(1,0),(11,8),(10,9),(26,15),(25,24)]:
    families[rs[a]['id']]=families[rs[b]['id']]
phasepaths=['geometry/before-search-v1.json','geometry/question-proposal-probe-feedback-v1.json',
 'geometry/primary-source-reads-v1.json','integral-history/before-construction-question-freeze-v1.json',
 'integral-history/after-discovery-search-feedback-v1.json','analytic/questions-frozen-v1.json',
 'analytic/question-proposal-probe-feedback-v1.json','analytic/new-source-exposure-v1.json',
 'root/nygaard/prospective-question-v1.json','root/nygaard/source-and-proposal-v1.json',
 'root/nygaard/question-proposal-probe-feedback-v1.json','root/eml-inverse/question-proposal-probe-feedback-v1.json']
freeze(O+'record-assembly-input-v2.json',dict(root_adjudicated=True,automatic_promotions=0,
    work_groups=[dict(number=n,title=t,record_ids=[rs[i]['id'] for i in inds]) for n,t,inds in groups],
    families=families,source_context=dict(phase_evidence=[pin(D+p) for p in phasepaths],
      source_before_constructor_qualification='Fresh blind packet precedes conditioned primary source lanes. Prospective primary questions, later cross-line feedback and the explicitly retrospective root inverse-EML discovery receipt retain their actual chronology.',
      after_feedback_retained=True,literal_source_actions=46,
      paper_execution_effort_receipt=O+'paper-execution-effort-reconciliation-v1.json'),
    halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],
      hard_gates=15,hard_gates_closed=0,
      conditioned=[pin(D+p) for p in ['geometry/conditioned-halo-v1.json',
         'analytic/conditioned-halo-v1.json','integral-history/coverage-receipt-v1.json',
         'review-geometry/review-v1.json','review-integral/review-v1.json','review-analytic/review-v1.json']],
      original_ASTs_unchanged=True,
      root_conclusions=[
       'Hodge: actual CM11 square divisor products form the saturated rank165 integral Tate lattice, and a strict geometric cochain quotient is supplied. The new proper K3 specialization has nearby H1zero. Product-dominated CM15/CM19 surfaces give zero selected cups. The cubic residual surface is actual, irreducible and birational, but stays in the known span. Exceptional cycle and prescribed tensor targets remain open.',
       'Categorical Kahler: original response disks have Maslovzero and direct regularity, with a local evaluation family. The unlabelled genus2 torsion cycle has actual separating and nonseparating limits. Global signed counts, bounding cochains, quilt/continuation and categorical support comparisons remain.',
       'Discrete Lie: the actual index7 correspondence acts on Q2 lattices/apartments and scaled rays with type/volume shifts. Actual graph Nielsen maps have a changed central-circle carrier quotient, retaining pi1/contact period but killing its H1 class. Complex stacky framing, faithful original group and coherent metric/native realization remain.',
       'Condensed perfectoid: an actual supersingular odd Raynaud receiver supplies finite Nygaard cones, geometric Hodge flags and compatible nullhomotopies. The specialized solid Witt iteration limit is proved, with finite-perfect exchange and a localization hostile. Ainf limit-first vanishing, original poly/CM11 maps and perfectoid descent remain.'
      ],
      blind_native_no_path_bound='Fresh source-free four-client sentinels; native427/439 and15 original AST gates unchanged. No unchanged empty-given selector replay. Any no-path is bounded by frozen atlas, grammar, visible slice, policy and budget.')))
freeze(O+'publication-contract-v1.json',dict(root_adjudicated=True,automatic_promotions=0,
    record_count=27,coordinate_count=27,work_count=9,first_work_number=41977,
    new_checked_services=9,new_native_rules=0,new_native_interfaces=0))
freeze(O+'continuity-change-reason-v1.txt',
    'Theory382 extends the complete Theory381 successor with27 reviewed receiver-local clauses '
    'and9 bounded services. It consumes exact new coalgebra, EML and cubic-component answers '
    'as inputs, preserves all63 parents/557 facets/2298 bindings/46 literal source actions/5307 '
    'contexts and86 completed whole inputs, and carries every remaining original producer and '
    'guard into the discovery-driven Theory383 scope. No broad closure or automatic promotion.\n')
freeze(O+'successor-primary-frontier-v1.txt',
    'Theory383 advances the complete conserved frontier through the reviewed changed-test '
    'portfolio: remaining signed integer sectors and higher comparisons; actual geometric '
    'X3/exterior and graph/contact maps with H1/cup obstructions; exact signature-aware EML '
    'and initialized encoders; CM11 higher-degree integral cycles, K3 monodromy and explicit '
    'product-curve domination, new CM15/CM19/cubic producers; genuine conditional sampling and '
    'RDIC angular amplitude/core bounds; central Mellin evaluation, radial boundary structure '
    'and fixed-lattice Ricci observation; original brane/Chow gluing; actual integral prismatic '
    'lifts and Ainf source comparison. Every other inherited binding and source action remains '
    'mandatory, with at least25 percent paper-to-execution and all recurring lanes.\n')
print(json.dumps(dict(status='ROOT-ASSEMBLY-INPUTS-FROZEN',coordinates=27,works=9,
                      first_work=41977,mathematical_families=len(set(families.values())))))
