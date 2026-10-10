from pathlib import Path
import json, hashlib, collections

ROOT=Path('/home/ogi-agent/github/poly_complex')
HERE=ROOT/'campaign-code/theory369/review/integral'
AD=ROOT/'campaign-code/theory369/integral-history'
def pin(p):
    p=Path(p);b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def load(p):return json.loads(Path(p).read_text())
blind_path=ROOT/'campaign-code/theory369/blind/advisory-v1.json'
blind=load(blind_path)
controls=pin(HERE/'independent-controls-receipt-v1.json')
addition=pin(HERE/'semialgebraic-and-source-guard-receipt-v1.json')
proof=pin(HERE/'receiver-local-review-v1.md')
lie=pin(HERE/'filtered-Lie-reconstruction-v1.md')
rcf=pin(HERE/'semialgebraic-term-equality-probe-v1.md')

gate_feedback={
 'LIE-EQUIVARIANT-CHAIN-MAP':'Induced rank7 matrices are an actual Gamma module; no incidence chain comparison on the standing registered building/action receiver or its certificate is supplied.',
 'LIE-MEASURABLE-BOUNDARY-MAP':'The inherited D flag correspondence is H/Hprime equivariant after coefficient transport; it is not the standing registered full boundary action/certificate.',
 'LIE-APARTMENT-GLOBALIZATION':'The extended-apartment central shift is retained; signed coefficient transport does not supply native panel/opposition overlap data or the named hard certificate.',
 'LIE-COVOLUME-ARITHMETICITY':'SL3(Z) and the index7 span are actual arithmetic inputs, but no original theorem conclusion with the required lattice/field/covolume realization is derived by the coefficient example.',
 'COND-FINITE-FREE-COMPARISON':'D is a finite bounded free ordinary A=Z3[[x,y]] complex; no named condensed comparison counterpart/natural isomorphism with source hypotheses is provided.',
 'COND-SOLID-BASE-CHANGE':'Entry gcd/Smith and ordinary specialization x,y->3 do not implement completed solid base change or preserve a declared solid topology.',
 'COND-TENSOR-LIMIT-EXCHANGE':'No tower, transition maps, uniform completeness bound or actual completed tensor-limit exchange morphism appears in the finite receiver.',
 'COND-PERFECTOID-REALIZATION':'No specified perfectoid tower/site or effective descent cocycles/global section is supplied.'
}
halo_pins=[]
for client in ['discrete-lie','condensed-perfectoid']:
    old=next(c for c in blind['clients'] if c['client_id']==client)
    specpath=ROOT/old['spec_pin']['path'];spec=load(specpath)
    assert pin(specpath)==old['spec_pin']
    assert spec['hard_obligations']==old['hard_gates']
    assert spec['normalized_residuals']==old['normalized_residuals']
    assert spec['type_guards']==old['type_guards']
    if client=='discrete-lie':
        inputs=[pin(AD/'twisted-building-coefficient-receipt-v1.json'),controls]
        mathematical_advance='New nonextendable H sign, transported Hprime sign and actual induced rank7 signed integral Gamma module on inherited index7 correspondence; independently checked composite Schreier squares.'
        rejected=['rank1 Gamma character: Gamma perfect but chi(H) nontrivial','erasing central +1 apartment mark','signed module coerced to unital CP algebra','local coefficient/flag formula promoted as the original full hard certificate']
        reopening='Supply the actual marked equivariant flag/building chain comparison with induced coefficients and every registered action; retain H/Hprime restriction, augmentation and central mark before boundary/global rigidity certificates.'
    else:
        inputs=[pin(AD/'integral-source-controls-receipt-v1.json'),proof]
        mathematical_advance='New non-split finite perfect complex with horizontal lengths2,3, vertical Smith3,3^4 and actual x-adic nonstrictness; incoming-image quotient hostile distinguishes zero cohomology from kernel Z2.'
        rejected=['kernel-only target cohomology','ordinary finite specialization promoted to Nygaard/Ainf geometry','finite minor equality promoted to infinite completed tensor-limit exchange','finite free terms alone treated as the original finite-free condensed comparison']
        reopening='Provide named native filtered DG map and transitions at finite stages, actual condensed/solid coefficients and topology, then uniform tower/completeness and effective descent/exchange morphisms.'
    packet=dict(schema='Theory369FreshConditionedHaloIntegral-v1',role='fresh skeptical receiver-local reviewer after frozen blind pass',
      client_id=client,baseline_commit=blind['baseline_commit'],spec_version=spec['spec_version'],spec_pin=pin(specpath),spec_declared_digest=spec['digest'],
      frozen_blind_packet=pin(blind_path),target_interface=spec['target_interface'],
      exact_original_hard_gates=spec['hard_obligations'],exact_original_normalized_residual_ASTs=spec['normalized_residuals'],
      type_guards=spec['type_guards'],actual_new_reviewed_inputs=inputs,mathematical_advance=mathematical_advance,
      gate_reviews=[dict(gate_id=g['id'],expected_type=g['expected_type'],discharge_test=g['discharge_test'],
        actual_receiver_local_feedback=gate_feedback[g['id']],certificate_supplied=False,status='open')for g in spec['hard_obligations']],
      hostile_casts_rejected=rejected,reopening=reopening,normalized_residuals_strictly_reduced=False,
      new_native_discharges=0,broad_parent_closed=False,automatic_promotions=0,full_Source_calls=0,
      new_native_output_or_formal_proof=False,bounded_conclusion='ALL FOUR exact original gates and residual ASTs remain open/unchanged in this frozen reviewed slice; no universal impossibility claim.',
      root_adjudication_required=True)
    dest=HERE/(client+'-conditioned-halo-v1.json');dest.write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n');halo_pins.append(pin(dest))

discoveries=load(AD/'discoveries-v1.json')['discoveries']
sections={
 't369-integral-power-complete-smith-and-cone':1,
 't369-universal-graph-koszul-bar-degree4-and-B0':2,
 't369-positive-weight-Lie-resolution-labelled-cylinder':3,
 't369-actual-ruled-surface-full-weight5-jet-and-ramification':4,
 't369-nonlinear-EML-parity-and-algebraic-inverse-obstruction':5,
 't369-exact-full-fibre-history-and-status-future-law':6,
 't369-actual-diamond-clique-tree-nonabelian-embedding':7,
 't369-nonextendable-SL3-subgroup-sign-and-induced-rank7':8,
 't369-native-Work2-Lipschitz-nonuniform-families':9,
 't369-nonsplit-finite-filtered-minor-specialization':10,
 't369-full-Jacobian-same-event-prior-separation':11
}
rows=[]
for discovery in discoveries:
    did=discovery['discovery_id']
    rows.append(dict(discovery_id=did,review_section=sections[did],original_discovery=discovery,
      recommendation='ACCEPT scoped receiver-local result after explicit filtered-category qualification' if sections[did]==3 else 'ACCEPT scoped receiver-local written result with stated guards',
      authority_recommended='independently reconstructed written mathematics plus exact controls where indicated; source foundations explicitly imported; no native or formal claim',
      review_proof=proof,independent_exact_receipt=controls,
      required_append_only_qualification=lie if sections[did]==3 else None,
      broad_parent_completion=False,automatic_promotions=0))
coverage=load(AD/'pair-coverage-v1.json')['records']
family=collections.Counter(r['facet_mathematical_family']for r in coverage)
packet=dict(schema='Theory369FreshIntegralSkepticalAdvisory-v1',status='COMPLETE_BOUNDED_ADVISORY_ROOT_ADJUDICATION_REQUIRED',
 baseline=blind['baseline_commit'],reviewed_original_packet=pin(AD/'advisory-v1.json'),original_proof=pin(AD/'advisory-proof-v2.md'),
 eleven_receiver_local_reviews=rows,full_review=proof,independent_exact_control=controls,
 actual_new_probes=[dict(id='finite-real-algebraic-DAG-equality',facet='t367-supplied-smooth-effective-operations-undecidable-equality',proof=rcf,receipt=addition,
   authority='written receiver-local decidability reduction conditional on explicitly imported effective RCF foundation; exact example proofs and graph formula compiler executed',
   native_general_solver=False,original_full_argument_DAG_or_all_smooth_language=False),
  dict(id='actual-Conduche-identity-and-two-factorization-hostile',facets=['t368-general5-apex6-choice-coherence','t368-general7-apex8-choice-coherence'],receipt=addition,
   source_definition='2609.29967v1/source/conduche.tex lines1-35',authority='independently reconstructed finite-category guard failure; no imported higher freeness theorem',native_higher_adapter=False)],
 append_only_required_corrections=[dict(id='graded-versus-filtered-comparison',resolution=lie),
   dict(id='trajectory-toy-cost-and-hardcoded-guard-boundary',resolution=addition),
   dict(id='substantive-coverage-is-not-retention-count',details=dict(retained_pairs=420,parents=30,facets=137,distinct_family_probe_summaries=17,distinct_family_guard_summaries=17,
    facet_families=dict(family),root_cross_binding_needed=['weighted PDE actual analytic adjoint/domain probe','new actual real-algebraic DAG equality probe','new Conduche identity/unique-factorization probe','actual frontend residual/contract display and verifier resource evidence'],
    per_facet_substantive_completeness_certified_by_this_review=False))],
 conditioned_halo=halo_pins,total_original_halo_gates_retained=8,halo_discharges=0,
 native_outputs=0,formal_kernel_proofs=0,automatic_promotions=0,broad_parents_closed=0,
 all_writes_within_private_review_directory=True,mirrors_readonly=True)
(HERE/'advisory-v1.json').write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
print('PASS eleven scoped reviews, filtered qualification, two actual fresh probes and two conditioned halos with all eight original gates/ASTs')
