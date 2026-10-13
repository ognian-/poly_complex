from pathlib import Path
import json, hashlib, datetime
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent

def read(name):return json.loads((OUT/name).read_text())
def pin(p):
 p=Path(p);b=p.read_bytes()
 return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def write(name,value):
 p=OUT/name
 if p.exists():raise RuntimeError('Append-only output exists: '+str(p))
 p.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')

qdoc=read('questions-v1.json');specs={s['client_id']:s for s in read('client-specs-baseline-v1.json')['specs']}
interpretations={
 'classical-hodge':{
  'selected_record':'t388-actual-signed-cm11-metric-projectors',
  'hypothesis':'A geometric realization of the rational averaged projector might be a useful operand for cycle-class transport, if an actual correspondence on the same carrier is independently constructed.',
  'typed_source':'Actual signed norm-divisor lattice with declared integral action and rank-one projectors',
  'typed_target':'Desired CycleClassMap on the named smooth projective carrier with FilteredPeriodComparison',
  'assessment':'The returned projector is a lattice action and the record explicitly withholds Chow descent. A denominator of five does not by itself obstruct the Q-valued Hodge target: rational averaging is allowed there. The missing operand is geometric realization and its same-object filtered comparison, not the existence of a rational linear average.',
  'falsifier':'Produce equal rational lattice actions whose geometric cycle classes or filtered-period squares differ; an integral denominator alone is not a falsifier for a Q-cycle target.',
  'residual':'No actual Chow correspondence or commuting coefficient-correct filtered-period square was produced by these probes.',
  'checker':'On a supplied actual correspondence, compute proper push/flat pull, rational cycle class and filtered-period square with fixed carrier, codimension and coefficients.'},
 'categorical-kahler':{
  'selected_record':'t388-cube-optimal-composition-obstruction',
  'hypothesis':'The exact failure of local optimal sections to compose is a hostile control for any proposed response transport that assumes successive local optima define a natural global arrow.',
  'typed_source':'Actual finite addressed cube 27 -> 25 -> 23 -> 21 with its declared tangent-volume metric',
  'typed_target':'Desired OffDiagonalResponse and native GeometricMorphism on the original categorical Kahler carrier',
  'assessment':'The returned cube result compares finite metric sections; it supplies neither an off-diagonal response nor a categorical geometric arrow. Its stage-three positive energy defect is a relevant caution against assuming compositional naturality. It does not obstruct all compatible choices or all categorical reconstructions.',
  'falsifier':'A proposed local-to-global response rule that replaces composed sections by the global optimum without an explicit correction violates the retained section/metric data; a changed metric cannot certify preservation of the original response.',
  'residual':'The native categorical carrier map, full response identity and all-cut naturality remain separate missing operands.',
  'checker':'Given actual carrier maps and full response tensors, verify every naturality square, the off-diagonal identity, and preservation of the specified metric and response grading.'},
 'discrete-lie':{
  'selected_record':'t381-SL3-index7-rational-flag-building',
  'hypothesis':'The explicit rational flag map may serve as a receiver-local input to an action comparison if original module, augmentation and global building or measurable boundary maps are supplied.',
  'typed_source':'H = SL3(Z) intersection g SL3(Z) g^-1 with g = diag(2,1,1), acting on rational line-plane flags',
  'typed_target':'Desired original EquivariantChainMap with full action/augmentation and global building or measurable receiver',
  'assessment':'The result gives a rational-flag equivariant map under conjugation and finite cocycle checks. It does not identify the original benchmark chain complex or supply extended apartment framing, measurable boundary data, or a native global comparison. The two group indices seven do not imply a seven-sheeted coarse quotient cover.',
  'falsifier':'Erase stabilizers or infer a coarse quotient cover solely from subgroup index; alternatively supply an incidence chain on which the proposed original comparison fails an action or augmentation square.',
  'residual':'Original action-module/chain binding and extended apartment/boundary realization are absent from the returned typed data.',
  'checker':'For explicit original chains, verify boundary and augmentation commutators for every registered action, then overlap/opposition and measurable equivariance in the named receiver.'},
 'condensed-perfectoid':{
  'selected_record':'t381-projective-Nygaard-iteration-solid-perfect-exchange',
  'hypothesis':'Finite-perfect solid W coefficients admit the returned tensor-limit exchange after crystalline specialization; reuse would require a separate valid adapter from the original A_inf tower.',
  'typed_source':'Actual crystalline-specialized projective Nygaard tower at fixed finite dimension and cut over complete W, with finite-perfect solid W coefficients',
  'typed_target':'Desired FiniteFreeCondensedComparison followed by SolidBaseChange and TensorLimitExchange on the original named perfectoid tower',
  'assessment':'The result establishes a scoped post-specialization solid W exchange under finite-perfect dualizability. The search also returned an ordinary A_inf source limit whose specialization differs from the limit of finite specializations, explicitly leaving derived/solid exchange uncomputed. Neither assertion supplies the original A_inf completed comparison or effective perfectoid descent.',
  'falsifier':'Replace finite-perfect coefficients by W[1/p], move the limit through A_inf specialization without a derived comparison, or replace uniform completed topology by an ordinary coordinate-product topology.',
  'residual':'Original nonsplit A_inf tower, derived/solid specialization-limit map, complete topology, filtration/Frobenius compatibility and effective perfectoid descent remain.',
  'checker':'For an actual tower and coefficient object, verify finite perfection or substitute exact hypotheses, construct the derived completed base-change map and check transition/Frobenius and descent coherences.'}
}
clients=[];candidates=[];probes=[]
for q in qdoc['questions']:
 cid=q['client_id'];spec=specs[cid];intr=interpretations[cid]
 rp=OUT/(cid+'-reviewed-v1.json');rr=read(rp.name);reviewed=rr['result']['result']['reviewed_frontier']
 gp=OUT/(cid+'-grammar-v1.json');gr=read(gp.name);grammar=gr['result']['result']['result']
 ip=OUT/(cid+'-interfaces-v1.json');ir=read(ip.name)
 assert rr['returncode']==0 and gr['returncode']==0
 assert ir['returncode'] is None and ir['status']=='resource-timeout'
 selected=next((i,m) for i,m in enumerate(reviewed['matches']) if m['id']==intr['selected_record']);idx,match=selected;rec=match['record']
 cand_id='t399-blind-'+cid+'-advisory'
 candidates.append({
  'candidate_id':cand_id,'client_id':cid,'advisory_authority':'advisory receiver-local interpretation of frozen returned written records; no new theorem or promotion',
  'kind':'bounded baseline reuse hypothesis or hostile control','hypothesis':intr['hypothesis'],
  'typed_source':intr['typed_source'],'typed_target':intr['typed_target'],
  'statement':rec['statement'],'returned_authority':rec['authority_class'],'returned_record_id':rec['id'],
  'result_reference':{'manifest':pin(rp),'json_pointer':'/result/result/reviewed_frontier/matches/'+str(idx)+'/record'},
  'source_provenance':rec.get('evidence',[]),'guards':rec['guards'],'remaining_operand':rec['remaining_operand'],
  'receiver_local_assessment':intr['assessment'],'receiver_falsifier':intr['falsifier'],'native_realization_debt':intr['residual'],
  'proposed_checker':intr['checker'],'route_and_derivation':'Frozen independent question -> actual reviewed-only query -> returned qualified record -> exact grammar selector for the predeclared output type -> receiver-local scope comparison. No inferred native input or constructor call.',
  'deep_attack_trigger_met':False,'promotion_proposed':False,'native_ports':rec.get('native_ports',0),'automatic_promotions':0})
 clients.append({
  'client_id':cid,'baseline_spec':pin(ROOT/'benchmark-clients'/f'{cid}-v31.json'),'baseline_internal_digest':spec['digest'],
  'obligations':[h['id'] for h in spec['hard_obligations']],'question':q['question'],
  'reviewed_query':q['query'],'reviewed_returned_ids':[m['id'] for m in reviewed['matches']],
  'reviewed_eligible_records':reviewed['eligible_records'],'reviewed_library_records':reviewed['library_records'],
  'historical_declaration_ids':[m['declaration']['id'] for m in grammar['matches']],
  'historical_declarations':[m['declaration'] for m in grammar['matches']],
  'typed_interface_probe':{'output_sort':q['primary_output_sort'],'given':[],'catalogue':False,'status':'bounded-resource-outcome-unexamined','budget_seconds':90,'elapsed_seconds':ir['elapsed_seconds'],'native_checker_calls':0,'interface_availability_determined':False},
  'blind_result':'Actual reviewed retrieval and exact declaration probes completed; native interface discovery exhausted the fixed 90-second budget without output.',
  'receiver_local_assessment':intr['assessment'],'candidate_ids':[cand_id],
  'guards':spec['type_guards'],'hostile_controls':spec['hostile_controls']+[q['hostile_control'],intr['falsifier']],
  'residual_before':spec['normalized_residuals'],'residual_after':spec['normalized_residuals'],
  'watched_typed_trigger':q['trigger'],'deep_attack':{'trigger_met':False,'executed':False,'reason':'No supplied native benchmark input or complete original receiver map; existing conditional declarations and lexical retrieval alone do not meet the frozen trigger.'},
  'bounded_conclusion':'No benchmark obligation is discharged by this sentinel. No construction absence is established. Frozen queries, display caps, zero supplied raw inputs and resource limits bound the observation.',
  'reopening_condition':q['trigger']+' Re-examine native availability under an explicitly larger verified resource budget if needed.',
  'conditioned_pass':'Reserved for root after a typed frontier delta; absent from this blind packet.','automatic_promotions':0})
 for p in [rp,gp,ip]:probes.append(pin(p))
packet={
 'schema':'Theory399BlindBenchmarkAdvisoryPacket-v1','campaign':'Theory399','role':'fresh blind four-client sentinel','repository_commit':qdoc['repository_commit'],
 'sealed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'authority':'advisory only; root adjudication required',
 'automatic_promotions':0,'atlas_mutations':0,'benchmark_authority_changes':0,'no_path_claim':False,
 'blindness':{'questions_frozen_before_search':True,'question_pin':pin(OUT/'questions-v1.json'),'current_campaign_plans_read':False,'current_campaign_expected_conclusions_read':False,'successor_execution_scope_read':False,'literature_intake_read':False,'constructor_chosen':False,'allowed_baseline_exposure':['AGENTS.md','benchmark-halo-protocol.md','search-manual.md','search-current.json and frozen Theory398 public interfaces','v31 standing client specifications','Theory398 public halo status','prior blind packet schema keys only']},
 'blindness_post_query_note':'Returned public written records contain retained historical source associations and pending operands. These were returned only after question freeze and were not followed into the corpus. No Theory399 expected result or literature suggestion was consumed.',
 'bounds':dict(qdoc['bounds'],native_interface_wall_budget_seconds=90,native_interface_concurrency=2,grammar_fallback='One exact output-sort selector per frozen question, limit 4, explicitly frozen after resource signal',configuration='theory398-search-current-v1.json',reviewed_ranking_limitation='Full qualified-record lexical overlap can rank repeated guards and contextual terms; no source/receiver similarity is promoted.'),
 'baseline_pins':read('baseline-pins-v1.json')['pins'],'question_seal':pin(OUT/'questions-v1.json'),'questions':qdoc['questions'],
 'capabilities':{'source_rules':427,'source_interfaces':439,'current_dispatch_union_rules':430,'current_dispatch_union_interfaces':440,'separately_callable_checked_services':200,'reviewed_records':1654,'native_inputs_supplied':0,'native_checker_calls':0,'info':pin(OUT/'capability-info-v1.json'),'policy_view':pin(OUT/'policy-view-prepare-v1.json')},
 'probe_receipts':probes,'clients':clients,'candidates':candidates,
 'cross_client_synthesis':{'shared_residual_signature':'A typed comparison on the original receiver is still missing; coefficient, carrier, topology, grading and naturality data cannot be omitted.','common_adapter_admitted':False,'reason':'The four residuals have different receiver categories and no common typed map is supplied. Generic comparison language does not anti-unify them into one constructor.','orthogonal_signal':'Finite metric-optimum noncomposition is a useful hostile control, but is not itself a categorical response obstruction.','search_feedback':'Public reviewed retrieval is successful but generic Hodge/Kahler queries rank repeated guard text; exact declaration lookup preserves distinct conditional input types and residuals. Native interface resource bounds leave availability unexamined.'},
 'summary':{'standing_clients':4,'standing_hard_obligations':15,'discharged':0,'reviewed_queries_succeeded':4,'exact_grammar_queries_succeeded':4,'historical_conditional_declarations_found':4,'native_interface_timeouts':4,'deep_attacks':0,'automatic_promotions':0}
}
write('advisory-packet-v1.json',packet)
# Validate the actual observations and frozen packet before sealing.
assert len(clients)==4 and sum(len(c['obligations']) for c in clients)==15
assert all(c['residual_before']==c['residual_after'] for c in clients)
assert all(c['native_ports']==0 and not c['promotion_proposed'] for c in candidates)
assert hashlib.sha256((OUT/'questions-v1.json').read_bytes()).hexdigest()=='dc1699c18347f8404b9f8e43ae25b41b0f8d18bd1964c4f55070f051346e7f7a'
for p in packet['baseline_pins']:
 assert pin(ROOT/p['path'])==p, 'baseline changed before blind seal: '+p['path']
write('validation-v1.json',{'schema':'Theory399BlindPacketValidation-v1','status':'PASS','clients':4,'hard_obligations_retained':15,'successful_search_or_declaration_receipts':8,'native_resource_timeouts':4,'question_digest_unchanged':True,'baseline_digest_checks':len(packet['baseline_pins']),'automatic_promotions':0})
files=[pin(p) for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='manifest-v1.json']
write('manifest-v1.json',{'schema':'Theory399BlindAdvisorySeal-v1','campaign':'Theory399','sealed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'artifacts':files,'authority':'advisory; root alone adjudicates','automatic_promotions':0,'packet':pin(OUT/'advisory-packet-v1.json')})
print(json.dumps({'packet':pin(OUT/'advisory-packet-v1.json'),'manifest':pin(OUT/'manifest-v1.json'),'validation':'PASS'}))
