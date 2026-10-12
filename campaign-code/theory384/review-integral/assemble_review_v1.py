"""Assemble advisory review after independent mathematical reconstruction."""
from pathlib import Path
from collections import Counter
import json,gzip,hashlib,datetime
OUT=Path(__file__).resolve().parent;SRC=OUT.parent/'integral-history'
def load(p):
 p=Path(p);return json.loads(gzip.open(p,'rt').read()if p.suffix=='.gz'else p.read_text())
def save(n,d):
 p=OUT/n;b=(json.dumps(d,indent=2,sort_keys=True)+'\n').encode()
 p.write_bytes(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);b=p.read_bytes()
 try:name=str(p.relative_to(Path.cwd()))
 except ValueError:name=str(p)
 return dict(path=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,ptr=''):return dict(manifest=pin(p),json_pointer=ptr)

family_qualifications={
 'new-nonlinear-metric-and-universal-top-controls':
 'The determinant-one branch has unequal metric eigenvalues and the changed projective chart has nonzero Hessian. This checks an actual local map, not a normal-state, generator, forcing, common metric or physical seam square. The Heisenberg orientation obstruction applies only to the declared graph-times-torus source and nilmanifold target.',
 'all-graph-torus-Heisenberg-top-obstruction':
 'Every homomorphism from F570 times Z3 to the integral Heisenberg group kills the target orientation by the written centralizer factorization. A changed relation and orientation three-cell change the source carrier; no original X3 puncture-to-cell map, faithful extension or all-category obstruction is supplied.',
 'weight10-torsion-and-saturation':
 'The quotient (Z/2)^3 and index 8 are for the explicitly declared 300-column attachment lattice inside the complete integral joint-face kernel. Do not identify this with homology of an enlarged degree-three model without its full boundary image. The primitive denominator-two witness and 91-term weight-eleven face are exact; the whole next kernel and all weights remain open.',
 'marked-relative-X3-powers':
 'The power operators m=2,4 retain all 84 marked H3 coordinates, with 80 puncture directions, and commute with the actual relative boundary. Retaining labels does not fix punctures individually. The character-minus-one counterexample rejects the ordinary local-system projection; attaching/Fox and geometric realization data remain separate.',
 'full376-control-and-prefix-inverse':
 'The actual generic seven-rule table is validated for a separately specified normalized finite machine, including the universal history != P guard. All-length inversion is a written finite-prefix theorem with retained lengths, nonempty pops and specified blank tail; the public numeric service is bounded. It gives no original initialized Cantor, stationary all-tail law or smooth physical control embedding.',
 'validated-projective-nonlinear-overlap':
 'Both legal branches and the prefix overlap are validated before the changed projective chart is differentiated. Its exact nonlinear jets are external projective-pair data with denominator guards, not original scalar multiplication or reciprocal terms. Naive componentwise variable exponentiation fails projective congruence.',
 'actual-power-versus-geometric-type':
 'Original X3 powers retain the 80 puncture directions missing from the four-dimensional compact top quotient. The separately reviewed CM11 p=3 slopes 1/5,4/5 obstruct a direct F-linear H1 arrow to or from the elliptic slope-1/2 receiver; this is not an obstruction to every higher tensor or correspondence. Actual marked variety, cycle and original-carrier maps remain required.',
 'original-offdiagonal-and-anisotropic-sector':
 'The global formulas hold on the two stated negative-period triangles with the fixed four compact periods, and on 2/5 <= t <= 47/100 for weights 1+(j mod 3)/4 with wall 69/151. The proof exhausts integer sectors there, not the full negative square, all weights, or every wall minimizer.',
 'sharp-cellular-equivariant-loss':
 'Sharp factor-two loss is proved for the actual symmetric two-edge orbit: no fixed feasible point at radius below 1 and the fixed zero enters at 1. Three neighboring point fibres are separate exact checks. No universal controlled-loss selector, all-stabilizer classification or geometric normalization follows.',
 'third-exterior-integral-kernel':
 'The named signed integral exterior presentation has the full rank-18 third kernel. The coupled c(x+y+z) relation reduces only after the explicit unimodular shear. Scalar power is semilinear with the resolution grading; no fixed-action E-linear automorphism, arbitrary presentation, non-unimodular coupling or field-Schreyer theorem over Z is claimed.',
 'signed-transfer-transpose-and-complex-frame':
 'K^2=7K and TTdagger=7id hold on the tagged ordered chains; on the original induced-sign coinvariants Tdagger=7T^-1. Normalization requires 1/7. The complex toric framed bundle is a separate SL3(C) source object; its Q2 bundle-to-lattice functor, native coefficients, CP state and Hodge support remain missing.',
 'sixth-coherence-and-character-square':
 'The sixth signed defect is closed by the Hom differential and ordered Koszul cancellation; the integral carrier contraction proves a fixed sixth ordinary-coefficient comparison. Public powers 1..3, degrees <=2 give bounded zero outputs. The 18-minute degree-three power-three timeout gives no conclusion. No all-arity or twisted-coefficient result follows.',
 'full-control-finite-law-and-top-guard':
 'The fresh literal validator can feed the explicitly changed finite-prefix Lebesgue mixture. Conditioning the same U<eta event gives Gamma(1,1) independently of retained history, with exact density and a commutative CP interpretation. This does not identify the original initialized/stationary Cantor history law or the native normal-state, generator, core, metric and forcing square.',
 'derived-CM-specialization-and-integral-controls':
 'Use the separately pinned independent prismatic review: on its actual completed Witt receiver H0=W^2 and H1=B_W=B, both residue defects nonzero for C=C3. G_K descent needs the completed algebraic-closure action and fG=q^rGf. This is not a solid realization, whole G_Q3 action, original X3 coefficient adapter or geometric H1 map. The separate d2 Smith(2,6,0) control is not the source SL2 filtration.',
 'new-sector-torsion-control-trajectory':
 'The new weighted sector and index-eight lattice defect are independently checked discoveries. Shared family applications and companion fixtures are correlated. Source search failures carry no mathematical absence claim; learned proposals, holdouts and equal-budget policy evaluation remain root-owned and cannot promote authority.',
 'nonlinear-common-selection-and-fine-law':
 'The changed nonlinear density is normalized on its actual interval and the 1134-graph common event has distinct fine-profile conditional laws. These finite receiver facts do not produce an original Fermat selection map, initialized recorder law, universal fold selector or normal state.',
 'integral-17-character-averaging-guard':
 'N^2=17N is for a chosen cyclic C17 subgroup. The inherited full Artin-Schreier group is (Z/17)^4 and its full norm squares to 17^4 times itself. Neither gives an integral averaging projector; cyclotomic discriminant 17^15 and characteristic-17 versus characteristic-zero coefficient guards remain. No Milnor/dlog/Cartier comparison is supplied.'}

candidate_families=[
 ('t384-original-Work2-offdiagonal-weighted-newsector','original-offdiagonal-and-anisotropic-sector','work2-independent-v1.json'),
 ('t384-integral-cubical-sixary-and-character-obstruction','sixth-coherence-and-character-square','public-service-boundary-v1.json'),
 ('t384-actual-X3-relative-marked-power','marked-relative-X3-powers','power-independent-v1.json'),
 ('t384-actual-cellular-sharp-equivariant-loss','sharp-cellular-equivariant-loss','filling-independent-v1.json'),
 ('t384-Heisenberg-weight10-integral-index8','weight10-torsion-and-saturation','lie-independent-v1.json'),
 ('t384-exterior-third-coupled-kernel','third-exterior-integral-kernel','exterior-independent-v1.json'),
 ('t384-full376-finite-prefix-length-inverse','full376-control-and-prefix-inverse','source376-independent-v1.json'),
 ('t384-projective-EML-nonlinear-overlap-jets','validated-projective-nonlinear-overlap','jets-independent-v1.json'),
 ('t384-source376-all-seven-control-validator','full376-control-and-prefix-inverse','source376-independent-v1.json'),
 ('t384-signed-SL3-transpose-and-complex-framing','signed-transfer-transpose-and-complex-frame','transpose-independent-v1.json'),
 ('t384-all-graph-torus-Heisenberg-H3-obstruction','all-graph-torus-Heisenberg-top-obstruction','source-controls-independent-v1.json')]
records=load(SRC/'candidate-records-v1.json');byid={r['id']:r for r in records}
assert set(byid)=={r[0]for r in candidate_families}
bindings=load(SRC/'all753-binding-passes-v1.json.gz')['rows'];full=load(SRC/'full-input-v1.json.gz')
keys=lambda r:(r['commitment_id'],r['facet_id'])
assert len(bindings)==753 and len(set(map(keys,bindings)))==753
assert set(map(keys,bindings))==set(map(keys,full['incidences']))
original={keys(r):r for r in full['incidences']}
counts=dict(bindings=753,facets=len({r['facet_id']for r in bindings}),parents=len({r['commitment_id']for r in bindings}),
    literal_source_actions=22,shared_family_count=len(family_qualifications),completed_binding_inputs=19,new_completed_clause_inputs=13)
assert counts['facets']==260 and counts['parents']==30
freq=Counter(r['shared_math_family']for r in bindings);assert set(freq)==set(family_qualifications)

prismatic_review=pin(OUT.parent/'review-prismatic/fullmathreview.md')
prismatic_seal=pin(OUT.parent/'review-prismatic/seal-v1.json')
coverage=[]
for i,r in enumerate(bindings):
 key=keys(r);old=original[key];family=r['shared_math_family']
 assert r['all_historical_context_refs']==old['all_context_refs']
 registered=old['original_registered_context']
 expected_request=registered.get('explicit_prospective_request',registered.get('question',old['facet_id'])) if isinstance(registered,dict) else str(registered)
 assert r['logical_application']['binding_specific_original_request']==expected_request
 original_residual=r['literal_original_remaining_operand'];latest=r['logical_application']['latest_receiver_residual'];current=r['remaining_operand']
 expected_operand=registered.get('current_remaining_operand',old['original_operative_row'].get('remaining_operand')) if isinstance(registered,dict) else old['original_operative_row'].get('remaining_operand')
 assert original_residual==expected_operand
 render=lambda v:v if isinstance(v,str) else json.dumps(v,sort_keys=True)
 retained='Original registered operand: '+render(original_residual)+' Latest root-qualified residual: '+render(latest)+' Current target obligation: '+render(current)
 q=dict(commitment_id=r['commitment_id'],facet_id=r['facet_id'],family_id=family,family=family,
    actual_theory384_binding_ref=ref(SRC/'all753-binding-passes-v1.json.gz',f'/rows/{i}'),
    full_original_binding_ref=r['full_original_and_current_binding_ref'],
    mandatory_qualification=family_qualifications[family],retained_residual=retained,
    retained_missing_producer=r['missing_producer'],review_status='reviewed-new-application-with-precise-residual',
    reviewed_receiver_application=dict(original_question=r['logical_application']['binding_specific_original_request'],
      original_completion_test=r['logical_application']['current_completion_test'],
      receiver_local_application=r['facet_receiver_application'],parent_application=r['parent_receiver_application'],
      qualification_overrides_any_broader_primary_wording=family_qualifications[family],
      original_operand=original_residual,latest_operand=latest,current_operand=current),
    all_historical_context_refs=r['all_historical_context_refs'],full_parent_closed=False,automatic_promotions=0)
 if family in ('derived-CM-specialization-and-integral-controls','actual-power-versus-geometric-type'):
  q['additional_reviewed_input']=[prismatic_review,prismatic_seal]
 coverage.append(q)
save('coverage-family-qualifications-v1.json.gz',dict(schema='Theory384IntegralFamilyQualifications-v1',counts=counts,
    family_reviews=[dict(family_id=f,binding_count=freq[f],mandatory_qualification=q,verdict='ADMIT-BOUNDED-APPLICATION',
      independent_family_not_binding_count=True,automatic_promotions=0)for f,q in family_qualifications.items()],
    binding_qualifications=coverage,all_historical_and_current_contexts_preserved=True,
    shared_family_receipts_are_not_independent_mathematics=True,automatic_promotions=0))

source=load(SRC/'all22-source-action-probes-v1.json.gz')['rows'];assert len(source)==len(full['source_actions'])==22
source_reviews=[]
for i,r in enumerate(source):
 inherited=next(a for a in full['source_actions']if a['inventory_ordinal']==r['ordinal'])
 assert r['literal_source_action']==inherited
 for evidence in r['evidence']:assert pin(evidence['path'])==evidence
 quals='Retain every literal source hypothesis, category, coefficient ring, variance, completion test and source-to-receiver guard. A changed independent receiver example is not the original theorem or a completed broader source action.'
 cid=r['commitment_id']
 if cid=='t356-source-inseparable':quals+=' '+family_qualifications['integral-17-character-averaging-guard']
 if cid in ('prismatic-filtered-native-receiver','t356-source-filtration'):quals+=' '+family_qualifications['derived-CM-specialization-and-integral-controls']
 if cid in ('poly-work2-polynomial-extension','compiler-general-seven-fillers'):quals+=' '+family_qualifications['weight10-torsion-and-saturation']
 if cid in ('dispatch-recorder-native-compiler-adapter','376-object-retained-transition','recorder-simultaneous-routing'):
  quals+=' '+family_qualifications['full376-control-and-prefix-inverse']
 source_reviews.append(dict(commitment_id=cid,inventory_ordinal=r['ordinal'],primary_ref=ref(SRC/'all22-source-action-probes-v1.json.gz',f'/rows/{i}'),
    actual_changed_test=r['actual_changed_test'],receiver_argument=r['receiver_argument'],retained_residual=r['remaining_operand'],
    mandatory_qualification=quals,original_source_action_completed=False,full_parent_closed=False,
    verdict='ADMIT-BOUNDED-SOURCE-ACTION',automatic_promotions=0))
save('source-action-review-v1.json',dict(schema='Theory384IntegralSourceActionReview-v1',source_actions=source_reviews,
    all_literal_fields_compared=True,source_excerpt_check=pin(OUT/'source-read-review-v1.json'),
    independent_control_reconstruction=pin(OUT/'source-controls-independent-v1.json'),automatic_promotions=0))
save('coverage-integrity-v1.json',dict(status='PASS',counts=counts,all_binding_keys_equal=True,
    all_original_registered_questions_and_operands_equal=True,all_literal_historical_contexts_equal=True,
    all_literal_source_actions_equal=True,full_input=pin(SRC/'full-input-v1.json.gz'),
    no_full_parent_closed=True,automatic_promotions=0))

review_records=[]
for ident,family,evidence in candidate_families:
 r=byid[ident]
 row=dict(id=ident,record_id=ident,verdict='ADMIT',authority='Independently reconstructed receiver-local written mathematics with exact bounded computational checks; not formally verified.',
   qualification=family_qualifications[family],mandatory_qualification=family_qualifications[family],
   retained_residual=r['remaining_operand'],independent_reconstruction=family_qualifications[family],
   evidence=[pin(OUT/'reconstruction-v1.md'),pin(OUT/evidence)],root_adjudicated=False,
   full_parent_closed=False,automatic_promotions=0)
 if 'weight10' in ident:
  row['reviewed_statement']='The explicitly declared 300-column integral weight-ten attachment lattice has quotient (Z/2)^3 and index 8 in the complete integral joint-face kernel. An explicit primitive z is outside that subgroup while 2z lies in it; [z,x] is a new 91-term weight-eleven matching face retaining both endpoint labels.'
  row['evidence'].append(pin(OUT/'lie-columns-independent-v1.json'))
 if ident in ('t384-full376-finite-prefix-length-inverse','t384-source376-all-seven-control-validator','t384-projective-EML-nonlinear-overlap-jets'):
  row['additional_source_anchors']=load(OUT/'source376-independent-v1.json')['sources']
 review_records.append(row)

reports=['reconstruction-v1.md','independent-checks-v1.json','secondary-checks-v1.json','lie-columns-independent-v1.json',
    'source-controls-independent-v1.json','coverage-integrity-v1.json']
review=dict(schema='Theory384IntegralIndependentReview-v1',status='PASS-WITH-EXPLICIT-SCOPE-QUALIFICATIONS',
    created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),baseline='918eebaeb7f1dac3f7d63c2eb8b85b85b600ddef',
    role='Fresh independent skeptical mathematical/source and executable-contract reviewer',primary_seal=pin(SRC/'primary-seal-v1.json'),
    records=review_records,counts=counts,evidence=[pin(OUT/f)for f in reports],
    coverage=pin(OUT/'coverage-family-qualifications-v1.json.gz'),source_review=pin(OUT/'source-action-review-v1.json'),
    additional_prismatic_input=[prismatic_review,prismatic_seal],
    mandatory_root_changes=[
      'Qualify the index-eight quotient by the explicitly declared 300-column attachment lattice; do not claim the full boundary image of an enlarged degree-three model.',
      'Add the actual source376 primary spans 145–285 and 654–760 to the recorder/validator/projective-overlap source anchors.',
      'State N^2=17N for a chosen cyclic C17 subgroup. The inherited full (Z/17)^4 norm has coefficient 17^4.',
      'Apply the separately accepted prismatic review qualifications to every cross-line derived-limit/CM11 application.',
      'Retain the 18-minute expanded sixth-comparison timeout as no mathematical conclusion, and keep public degree<=2 zero outputs separate from the written fixed-sixth existence proof.'],
    effort=dict(total_substantive_estimated_units=4.5,new_paper_to_execution_implementation=1.5,
      actual_protected_work=['independent full literal recorder rules and prefix/length implementation',
        'independent signed exterior third-kernel and coupled receiver implementation',
        'independent nonlinear projective jet and signed transpose source adapters'],
      administration_reading_and_unchanged_replay_credit=0,estimates_not_elapsed_time=True),
    selective_Lean=dict(new_formal_proof=False,reason='Receiver-local proofs, exact matrices and service/source guards are the useful validation boundary here.'),
    automatic_promotions=0,native_ports=0,whole_facets_closed=0,no_new_atlas_authority=True,root_adjudicated=False)
save('review-v1.json',review)

# Complete transitive repository dependencies for the four separately callable services.
deps={
 't384-sixary':['campaign-code/theory383/integral-history/cubical_fiveary_v1.py',
  'campaign-code/theory382/integral-history/cubical_fourary_v1.py','campaign-code/theory381/integral-history/cubical_ternary_v1.py',
  'campaign-code/theory380/integral-history/cubical_power_homotopy_v1.py'],
 't384-exterior-third':['campaign-code/theory383/integral-history/exterior_second_v1.py','campaign-code/theory382/integral-history/exterior_two_relation_v1.py'],
 't384-validator':['campaign-code/theory383/integral-history/source376_projective_branch_v1.py','campaign-code/theory383/integral-history/eml_projective_v1.py'],
 't384-overlap':['campaign-code/theory384/integral-history/source376_validator_v1.py','campaign-code/theory383/integral-history/source376_projective_branch_v1.py','campaign-code/theory383/integral-history/eml_projective_v1.py']}
service_to_family={'t384-sixary':'sixth-coherence-and-character-square','t384-exterior-third':'third-exterior-integral-kernel',
 't384-validator':'full376-control-and-prefix-inverse','t384-overlap':'validated-projective-nonlinear-overlap'}
outputs={'t384-sixary':'CubicalSixaryResult-v1','t384-exterior-third':'ExteriorThirdResult-v1',
 't384-validator':'Source376ValidatedResult-v1','t384-overlap':'ProjectiveOverlapResult-v1'}
bounds={'t384-sixary':dict(power=[1,3],source_degree=[0,2],axes=[0,3]),
 't384-exterior-third':dict(a_b_c_power=[1,30],exterior_rank=3),
 't384-validator':dict(states_max=6,alphabet_max=4,composed_radix_max=99,input_pair_integer_absolute_max=1000000,direct_cli_byte_limit=50000),
 't384-overlap':dict(underlying_validator_bounds=True,two_actual_legal_branches=True,input_pair_integer_absolute_max=1000000,nonzero_chart_denominators=True)}
services=[]
for s in load(SRC/'public-services-v1.json'):
 ident=s['id'];paths=deps[ident]+['campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh']
 implementation=Path(s['script']);implementation=implementation.relative_to(Path.cwd())
 row=dict(service_id=ident,input_schema=s['input_schema'],output_schema=outputs[ident],implementation=pin(implementation),
   dependencies=[pin(p)for p in paths],launcher='campaign-code/theory361/run-python.sh',
   public_invocation=f'./campaign-code/theory361/run-python.sh {implementation} --input {OUT.relative_to(Path.cwd())}/{ident}-positive-input-v1.json',
   max_seconds=120,max_input_bytes=10000,resource_bounds={**bounds[ident],
      'outer_dispatcher_input_bytes':10000,'runtime_claim':'Declared finite domain and enforced outer timeout only; no complexity theorem.'},
   mandatory_runtime_qualification='Separately callable exact checked instance; no native grammar composition. The direct CLIs use json.loads and do not reject duplicate keys. Outer byte/time guards are distinct from direct parser behavior. '+family_qualifications[service_to_family[ident]],
   authority='Independently reviewed separately callable bounded exact checker with written receiver-local proof.',
   reviewed_boundary_tests=pin(OUT/'public-service-boundary-v1.json'),review=pin(OUT/'review-v1.json'),proof=pin(OUT/'reconstruction-v1.md'),
   source_provenance=pin(OUT/'source-read-review-v1.json'),reviewed=True,review_recommendation='ADMIT-CHECKED-INSTANCE',
   native_composable=False,native_ports=0,automatic_promotions=0,root_adjudicated=False)
 for public,label in [('positive','positive'),('changed','fresh-changed'),('hostile','fresh-hostile')]:
  row[public+'_input']=pin(OUT/(ident+'-'+label+'-input-v1.json'))
  row[public+'_output']=pin(OUT/(ident+'-'+label+'-output-v1.json'))
 services.append(row)
save('reviewed-service-contracts-v1.json',dict(schema='Theory384IntegralReviewedServices-v1',service_count=4,
    services=services,native_composable=False,automatic_promotions=0))

# Recheck all frozen primary artifacts before sealing the review.
for x in load(SRC/'primary-seal-v1.json')['artifacts']:assert pin(x['path'])==x
files=sorted(p for p in OUT.iterdir()if p.is_file()and p.name!='review-seal-v1.json')
save('review-seal-v1.json',dict(schema='Theory384IntegralIndependentReviewSeal-v1',authority='Advisory; root adjudication required',
    artifacts=[pin(p)for p in files],review=pin(OUT/'review-v1.json'),services=pin(OUT/'reviewed-service-contracts-v1.json'),
    primary_seal=pin(SRC/'primary-seal-v1.json'),automatic_promotions=0,native_ports=0))
print('Review sealed:',len(review_records),'records;',len(coverage),'bindings;',len(source_reviews),'source actions;',len(services),'services')
