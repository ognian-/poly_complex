from pathlib import Path
import json,gzip,hashlib,datetime
P=Path(__file__).resolve().parent;G=P.parent/'geometry';ROOT=P.parents[2]
def get(p):
    p=Path(p);return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
def pin(p):
    p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(name,x):
    (P/name).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def check(ref):
    p=Path(ref['path']);p=p if p.is_absolute()else ROOT/p
    b=p.read_bytes();assert len(b)==ref['bytes']and hashlib.sha256(b).hexdigest()==ref['sha256'],ref['path']
    return str(p)

complete=get(G/'complete-seal-v2.json');sealed=[]
for key in ['primary','integration_candidates','supplement','services','dependencies','coverage']:sealed.append(check(complete[key]))
for f in ['primary-seal-v1.json','mapping-supplement-seal-v1.json']:
    d=get(G/f)
    for ref in d.get('files',[]):sealed.append(check(ref))
source=get(G/'source-read-receipts-v1.json')
source_audit=[]
for row in source['sources']:
    path=check(row['pin']);lines=Path(path).read_text().splitlines(keepends=True)
    groups=[]
    for c in row.get('chapters',[]):
        # The primary span digest uses the joined exact lines without final newline.
        raw=''.join(lines[c['start_line']-1:c['end_line']])
        digest=hashlib.sha256(raw.encode()).hexdigest()
        if digest!=c['span_sha256']:
            digest=hashlib.sha256(raw.rstrip('\n').encode()).hexdigest()
        assert digest==c['span_sha256'],c['label']
        groups.append(dict(label=c['label'],range=[c['start_line'],c['end_line']],span_sha256=digest))
    source_audit.append(dict(pin=row['pin'],groups=groups))

assignment=get(G/'compact-assignment-v1.json')
bindings=get(G/'all592-binding-passes-v1.json.gz')['rows'];facets=get(G/'all200-facet-passes-v1.json.gz')['rows'];parents=get(G/'all16-parent-passes-v1.json')['rows'];actions=get(G/'all12-literal-source-action-passes-v1.json')['rows'];family_inputs=get(G/'receiver-family-probes-v1.json')['rows']
assert len(bindings)==592 and len(facets)==200 and len(parents)==16 and len(actions)==12
assert [r['ordinal']for r in bindings]==list(range(592))
assert {r['facet_id']for r in facets}=={r['facet_id']for r in assignment['facets']}
assert {r['commitment_id']for r in parents}=={r['commitment_id']for r in bindings}
for i,(a,b)in enumerate(zip(assignment['bindings'],bindings)):
    assert(a['commitment_id'],a['facet_id'])==(b['commitment_id'],b['facet_id'])
    for key in ['all_context_refs','latest_coverage_ref','latest_residual_refs','completed_clause_refs']:
        assert a.get(key,[])==b.get(key,[]),(i,key)
for f in facets:
    assert sorted(f['bindings'])==[b['ordinal']for b in bindings if b['facet_id']==f['facet_id']]
assert all(not r['full_parent_closed']for r in bindings+facets+parents+actions)
write('input-audit-v1.json',dict(status='PASS',immutable_files_checked=len(set(sealed)),source_pins=source_audit,counts=dict(bindings=592,facets=200,parents=16,literal_source_actions=12),all_binding_context_references_and_prior_residuals_retained=True,full_context_mathematical_claims_not_automatically_accepted=True,automatic_promotions=0))

extra_qualifications=[
 'Exact integer coordinate retraction and independent zero-weight count establish rank240 saturation for this block. Actual polarization/divisor and Hodge-torus marking are inherited geometric inputs.',
 'Exact integer coordinate retraction and independent zero-weight count establish rank1205 saturation for this block; no all-powers integral theorem.',
 'Accept the first weight2 bilinear component on trivial coefficients for m=2,3,4, including the independent opposite sign and prism hostile. Signed coefficient variance and higher components remain open.',
 'Effectivity uses proper intersection, finiteness of the Gauss map and characteristic-zero separability; finite two-dimensional Eckardt fibres are allowed.',
 'Actual surface existence uses 3L very ampleness and Bertini; the factor and nonproduct proof are geometric, while parity kills only this fundamental-class producer.',
 'Smooth Hodge existence on the declared hyperbolic metric is proved; no numerical period or equality with the discrete/measure-centered gauges. The review adds the full Laurent pairing separately.',
 'The particular primitive two-parameter equation is nonflat. This is not an impossibility result for all compactifications or multi-Rees constructions.',
 'The independent row is local only. G12 companion correction: swapped polarization vectors lie in the same stability chamber; universal graph-equivariance and global Cartier/theta descent remain unsupplied.',
 'Independent edge-cochain, polygon-cup and deck reconstruction verifies the two actual source curves. The K3 graph and all exceptional entries remain absent.',
 'Accept finite M512(Q) matrices and their induced 1024-dimensional H1 actions. The public output checks a 19-dimensional subspace; full cap-kernel identification requires the written exterior/source argument and actual receiver hypotheses.',
 'The rank18 tensor and diagonal Kunneth/Serre lower bound apply exactly to split nonzero Perf(S) external line-bundle summands, including shifts.',
 'A source-conditioned written cap-trace implication. Exponential separation requires Lefschetz coefficient injectivity as well as Vandermonde; no missing-object Ext map was executed.',
 'Accept the logical homology-injection dichotomy for the actual nonzero curvature class. It does not construct a cancelling disk, determinant isomorphism or quilt/MC morphism.'
]
records=[]
for c,q in zip(get(G/'candidate-records-v2.json')['rows'],extra_qualifications):
    auth='independently-reconstructed-scoped-written-argument-with-exact-computational-ingredients'
    if 'pure-algebraic' in c['id']:auth='independently-reviewed-source-conditioned-written-implication'
    if 'brane-injection' in c['id']:auth='independently-reconstructed-guarded-source-applicability-dichotomy'
    guards=list(c['guards'])
    if 'Clifford' in c['id']:guards+=['d is a rational matrix parameter, not an ample-class existence constructor.','Full cap-kernel equality is not established by the finite output alone.']
    if 'genus2-local' in c['id']:guards+=['Separating phi and its swap select the same (0,0) stability chamber; only the vector changes.']
    records.append(dict(id=c['id'],verdict='QUALIFY',decision='accept-scoped-with-mandatory-qualifications',admissible=True,authority=auth,qualification=q,reviewed_statement=c['statement'],retained_residual=c['residual'],remaining_operand=c['remaining_operand'],reviewed_current_guards=guards,parents=c['parents'],watched_facets=c['watched_facets'],accepted_existing_bindings=c['receiver_targets'],proof_sections=c['proof_sections'],full_parent_closed=False,native_ports=0,automatic_promotions=0))

overrides=[]
def override(facet,application,residual,evidence,authority='independently-reconstructed-direct-receiver-test'):
    matching=[r for r in facets if r['facet_id']==facet];assert len(matching)==1,facet
    f=matching[0]
    overrides.append(dict(facet_id=facet,binding_ordinals=f['bindings'],reviewed_application=application,remaining_operand=residual,authority=authority,evidence=[pin(e)for e in evidence],full_parent_closed=False,original_question_and_guards_retained=True,automatic_promotions=0))
override('t371-frontier-positive-characteristic-cubic-coefficient-recursion','Direct recursion for Y+Y³=X over F4 and F9 through order7, with unit D=1+3h² and a critical-point hostile rejecting nonzero linear input.','The literal operation/coordinate receiver, lower coefficients, denominator units and real/positive syntax boundaries remain. No native or real EML comparison follows.',[P/'independent-exact-v1.json'])
override('t374-GF4-Milnor-DR-coefficient-separator-remaining-operand','Actual F4 and changed F16 K1 modulo3 each have order3 and Frobenius quotient action2, whereas relative differentials over F2 vanish by separability.','A coefficient-correct Milnor-to-de Rham, native, topological or crystalline comparison remains absent; no scalar regrading.',[P/'independent-exact-v1.json'])
override('370-frontier-certified-Gamma-normalization-DAG','Consume the independently reviewed analytic rational-Gamma unconditional/Fisher and initialized common-event Gamma1 pullback producers; neither is an outward-rounded normalization DAG.','Execute the original outward-rounded shared-normalization schedule with a declared cost/error budget and actual operation DAG; no Gamma algebraic relation, rational surface map or cycle inferred.',[P.parent/'review-analytic/review-v1.json'],'named-peer-reviewed-producer-application')
jet_ids=['371-geometry-full-cubic-jet-native-object-adapter','371-geometry-real-cubic-jet-normal-coordinate-metric-adapter','t370-retained-metric-spin-jet','t371-global-EML-volume-compensated-cubic-map-and-Hamiltonian-flow','t371-global-cubic-inverse-full-third-jet','t374-graph-metric-and-complete-nonlinear-jet-separators-remaining-operand','369-frontier-full-jet-native-EML-object-adapter','369-geometry-actual-theta-full-jet-constructor','t368-later-actual-ruled-surface-nonlinear-third-jet-quotient','t369-real-algebraic-derivative-DAG-graph-dimension-and-metric']
for facet in jet_ids:
    override(facet,'The independently reviewed integral lane supplies all eight ordered third derivatives of actual projective N/D chart branches, retaining every chart denominator and the external pair signature. This is the available changed full-jet producer; the octagon alone supplied no such jet.','An actual marked map into the original ruled/metric/response receiver, its full operation and scalar signature, analytic remainder and any brane/Floer comparison remain missing. External pair arithmetic does not supply scalar extraction.',[P.parent/'review-integral/review-v1.json'],'named-peer-reviewed-producer-application')
write('root-coverage-overrides-v1.json',dict(schema='Theory385GeometryRootCoverageOverrides-v1',rows=overrides,primary_history_unchanged=True,automatic_promotions=0))

families=[]
for i,r in enumerate(family_inputs):
    fs=[f for f in facets if f['new_family_ref']['json_pointer']==f'/rows/{i}'];bs=sorted(b for f in fs for b in f['bindings'])
    q='Accept the declared receiver-local family application only; every literal original completion test and prior guard remains pending. Binding multiplicity is not independent experimental evidence.'
    if i==5:q+=' The primary metric-to-jet applications were nominal guard checks. Apply the direct characteristic-field tests and named integral full-jet overrides; remaining metric/native maps are still absent.'
    if i==7:q+=' The Gamma normalization facet requires the analytic producer override; X3 cochains are not a Gamma schedule.'
    if i==8:q+=' G12 does supply one rigidified separating family. Correct its false chamber obstruction: the vector changes, the stability chamber does not.'
    if i==12:q+=' The direct Hermitian q=2,r=2 cycle calculation adds a source receiver; neither it nor curve markings identifies an original Fermat/native period cone.'
    families.append(dict(family=r['family'],decision='accept-guarded-family-application-with-review-qualifications',binding_count=len(bs),binding_ordinals=bs,facet_ids=[f['facet_id']for f in fs],qualification=q,remaining_operand=r['precise_residual'],direct_overrides=[x['facet_id']for x in overrides if x['facet_id']in {f['facet_id']for f in fs}],full_parent_closed=False,facet_closed=False,automatic_promotions=0))
assert sorted(b for r in families for b in r['binding_ordinals'])==list(range(592))
write('coverage-family-review-v1.json',dict(schema='Theory385GeometryCoverageFamilyReview-v1',counts=dict(bindings=592,facets=200,parents=16,literal_actions=12),frozen_payload=pin(G/'complete-seal-v2.json'),families=families,full_coverage_not_independent_training_samples=True,nominal_only_primary_applications_repaired_or_qualified=True,root_coverage_overrides=pin(P/'root-coverage-overrides-v1.json'),root_adjudication_required=True,automatic_promotions=0))

chapter_qualifications={
 'starting-mirrors':'Retain Picard19 mirror S, non-CM E, complex/Novikov field identification, integral grading, spin and cohomology normalization. No identification with retained K3.',
 'clifford-mukai':'Rational matrices and trace-monomial scalar commutant independently reconstructed. Geometric Mukai/cup identification still uses the source dictionary; matrix parameter d gives no ample class.',
 'immersed-representative':'Retain n514, actual immersion, positive integer homology multiple, H2 quotient/injection, odd double-point degrees, finite clean incidence and common area denominator. No immersion constructed.',
 'immersed-floer-object':'Retain sphere exclusion, fixed immersion, locally finite nonnegative energy monoid, linked signs and trace identity. The output is an uncurved residue-field object after coefficient enlargement, not an asserted Novikov bounding cochain.',
 'finite-fukaya-comparison':'Retain common disk/sphere-free J, clean/ordinary finite labels, continuation and ordered-copy comparison, product gradings and ordinary perfect hull. No actual comparison functor implemented.',
 'controlled-perfect-complex':'Retain proper ambient category, full smooth proper subcategory, Serre shift, split generators and perfect relative traces before representability/splitting. Split-line obstruction applies to its exact limited class.',
 'cap-trace-deformation':'Retain Todd-adjusted HKR cap-trace factorization, rational Hodge class, exterior exponential separation, actual controlled Ext bound and semiregularity. Pure algebraic contradiction is conditional on these inputs.',
 'degree-and-specialization':'Retain primitive ray degree, actual dominant family, rational isometry/Buskin passage and prescribed full-KS specialization hypotheses. No all-K3 theorem imported or actual family to retained K3 supplied.'}
review_actions=[]
for a in actions:
    i=a['ordinal'];qual='Accept this bounded receiver test and its exact missing operand; the literal source action and original target remain pending.'
    evidence=[pin(G/'primary-proofs-v1.md')]
    result=a['receiver_specific_result']
    if i==8:
        result='Actual rigidified separating-node stable line-bundle gluing survives. The swapped phi vectors lie in the same chamber and select multidegree(0,0); graph stabilizer/equivariant universal gluing and target theta cycles remain missing.'
        qual='Mandatory correction of the primary chamber claim; no false chamber obstruction is retained.';evidence+=[pin(P/'independent-exact-v1.json')]
    if i==9:
        result='In addition to the actual CM11 cycle saturation, the review enumerates all27 lines on the smooth Hermitian cubic over F4, computes their geometric Gram rank7 and unit nonzero Smith entries, and exhibits seven cycle generators with unimodular Gram and integral coordinates.'
        qual='This is a direct source r2,q2 receiver. Higher/general Hermitian cycles and original native-period identification remain pending.';evidence+=[pin(P/'independent-exact-v1.json')]
    if i==10:
        result='Full marked genus2 polygon cocycles reconstruct the Laurent pairing matrix with det1 and M(q inverse)=-transpose M(q); primary and changed torsion parameters are checked with cover degree normalization.'
        qual='The full character/pairing part is directly supplied. Actual source divisors and a proper higher Gale target correspondence remain missing.';evidence+=[pin(P/'independent-bilinear-laurent-v1.json')]
    review_actions.append(dict(ordinal=i,commitment_id=a['commitment_id'],qualification=qual,reviewed_result=result,remaining_operand=a['question_to_proposal_to_probe_to_feedback']['feedback'],evidence=evidence,original_action_ref=a['literal_action_ref'],literal_action_completed=False,full_parent_closed=False,automatic_promotions=0))
write('source-review-v1.json',dict(schema='Theory385GeometrySourceReview-v1',input_audit=pin(P/'input-audit-v1.json'),actions=review_actions,primary_external_reads=source_audit,K3_chapter_groups=[dict(label=k,qualification=v,authority='source-scoped-with-independent-scoped-algebraic-review',source_theorem_imported=False)for k,v in chapter_qualifications.items()],extra_exact_source_read=[dict(path='../poly-assist/sources/arxiv/2609.17506v1/source/Singular-hitting-measure.tex',lines=[595,737],result='Full Laurent pairing implemented'),dict(path='../poly-assist/sources/arxiv/2610.01731/source/HodgeStd-padic.tex',lines=[90,170],additional_lines=[1721,1749],result='Actual q2 r2 generator pairing implemented')],new_source_theorem_imported=False,new_source_producer_pending=True,read_only_corpus=True,automatic_promotions=0))
write('paper-execution-effort-v1.json',dict(estimated_substantive_effort=12,protected_paper_to_execution=5,unit='Estimated relative active research/implementation units, counted once; not wall-clock or CPU',implementation=[dict(task='Actual Hermitian source generator/Gram receiver and denominator hostile',units=1.5),dict(task='Full marked Laurent pairing and changed torsion receiver',units=1),dict(task='Coefficient-specific recursion and changed finite-field Milnor/DR probes',units=1),dict(task='Public candidate-dispatcher transport and fresh hostile inputs',units=1.5)],excluded=['source reading','certificate replay','coverage administration','review prose','unchanged example-only replay'],protected_fraction=5/12,native_composable_constructors=0,separately_callable_public_services=1,written_results=True,automatic_promotions=0))
write('review-v1.json',dict(schema='Theory385GeometryIndependentReview-v1',baseline='c8165ff56db26598f423b0965f8768276d168f59',input_seals=[pin(G/'complete-seal-v2.json')],overall='ACCEPT-SCOPED-WITH-MANDATORY-QUALIFICATIONS',records=records,independent_checks=[pin(P/f)for f in ['input-audit-v1.json','independent-exact-v1.json','independent-bilinear-laurent-v1.json','independent-services-v1.json']],proof=pin(P/'review.md'),root_cross_line_qualification='Root prismatic and peer signed/history/jet producers are named reviewed inputs, not duplicate reconstructions; apply explicit root-coverage overrides. No original target map follows from a nearby receiver.',mandatory_corrections=['Separating polarization vector changes but chamber is invariant.','Public service timeout normalized from310 to300.','Nominal metric-based coefficient/Gamma/jet coverage repaired or explicitly qualified.'],root_adjudicated=False,automatic_promotions=0))
write('seal-v1.json',dict(schema='Theory385GeometryIndependentReviewSeal-v1',status='COMPLETE-ADVISORY-REVIEW',campaign='theory385',lane='review-geometry',sealed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),primary_seal=pin(G/'complete-seal-v2.json'),files=[pin(p)for p in sorted(P.iterdir())if p.is_file()and p.name!='seal-v1.json'],record_count=len(records),checked_service_count=1,coverage=dict(bindings=592,facets=200,parents=16,literal_actions=12),independent_exact_reconstruction=True,qualification='Scoped results only; mandatory corrected chamber and transport guard; direct source supplements retain all broader parents.',estimated_substantive_effort=12,protected_paper_to_execution=5,root_authority_mutated=False,primary_files_modified=False,automatic_promotions=0,native_ports=0,whole_parent_closures=0,intentional_padding_hostile_files=[]))
print('PASS assembled and sealed geometry review',len(records),'records',len(families),'families',len(overrides),'coverage overrides')
