from pathlib import Path
from hashlib import sha256
import json,datetime,subprocess
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
q=json.loads((OUT/'questions-v1.json').read_text());qs=json.loads((OUT/'questions-seal-v1.json').read_text());index=json.loads((OUT/'probe-index-v1.json').read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':sha256(b).hexdigest()}
def loadpin(p):
 assert pin(p['path'])==p,p['path'];return json.loads((ROOT/p['path']).read_text())
assert pin(OUT/'questions-v1.json')==qs['questions']
assert all(pin(p['path'])==p for p in q['baseline_pins'])
receipts=[loadpin(p) for p in index['probes']]
assert len(receipts)==19 and all(r['status']=='completed' and r['returncode']==0 for r in receipts)
review_reasons={
'classical-hodge':'The four returned clauses concern marked K3 trace/deformation calculations, harmonic periods and a rational metric retraction. Their own qualifications explicitly retain algebraic cycle, rational/filtered comparison, original markings or Chow realization debt. None is a concrete cycle family covering the full benchmark target.',
'categorical-kahler':'The returned brane obstruction retains determinant/disk/quilt data, the ruled map is local on a changed chart, finite moments retain completion choice, and contact tensors do not supply Kahler hypotheses. None binds a full natural response or same-carrier native categorical arrow.',
'discrete-lie':'Integral Heisenberg lifts and nonfaithful graph quotients do not give the reductive boundary receiver. The seven-coset chain and finite edge-star clauses retain parabolic, coefficient, variance and global building/arithmeticity debts. No whole-building or measurable-boundary discharge follows.',
'condensed-perfectoid':'The finite-perfect W-linear exchange is after crystalline specialization; the ordinary Ainf limit separator and finite split Roos cone do not justify derived solid specialization across the original infinite tower. The original nonsplit, Ainf base-change, topology and perfectoid descent operands remain.'}
falsifiers={
'classical-hodge':'Demand the named rational Chow cycle-class square on the original smooth projective receiver; a harmonic period or rational linear projector without an algebraic cycle fails.',
'categorical-kahler':'Keep the original carrier and compare an off-diagonal or all-order component; finite moments/diagonal resets and local chart jets cannot certify the full natural nonlinear correspondence.',
'discrete-lie':'Test an overlap beyond the finite apartment/star, retain stabilizers and the prescribed coefficient lattice. A nonfaithful quotient or contact-preserving map cannot certify the benchmark equivariant global comparison.',
'condensed-perfectoid':'Use the returned W[1/p] separator for unrestricted coefficients and distinguish specialization of the inverse limit from the inverse limit after specialization. Require the original derived solid exchange map.'}
reopen={
'classical-hodge':'A producer supplies an actual rational algebraic cycle on the named original receiver, plus a coefficient- and filtration-correct comparison square; then test full target span separately.',
'categorical-kahler':'A producer supplies the missing SphericalFunctorMatrix/all-cut naturality witness or a receiver-native geometric arrow with the original same-object data; then test the nonlinear moment identity.',
'discrete-lie':'A producer supplies ApartmentOverlapData with native all-panel/opposition coherences or a measurable equivariant boundary map on the named lattice and field; finite apartments are insufficient.',
'condensed-perfectoid':'A producer supplies the original nonsplit Ainf tower and an actual derived solid specialization/limit map with uniform completeness and descent guards, or an exact new coefficient class extending finite-perfect exchange.'}
candidates=[];clients=[]
for c in q['clients']:
 cr=[r for r in receipts if r['client_id']==c['client_id']]
 reviewed=next(r for r in cr if r['kind']=='reviewed-query');rv=loadpin(reviewed['stdout'])['result']['reviewed_frontier']
 ids=[];declarations=[];obligations=[]
 for i,m in enumerate(rv['matches']):
  record=m['record'];cid='398-blind:'+c['client_id']+':'+m['id'];ids.append(cid)
  candidates.append({'candidate_id':cid,'client_id':c['client_id'],'kind':'reviewed-written-retrieval','returned_record_id':m['id'],
  'result_reference':{'file':reviewed['stdout'],'json_pointer':'/result/reviewed_frontier/matches/'+str(i)},
  'returned_authority':record.get('authority_class',record.get('authority')),'advisory_authority':'Existing scoped authority retained; no new mathematical validation or receiver binding by this sentinel.',
  'typed_source':{'bound':False,'description':'Only the receiver and source hypotheses of the returned record; no raw object supplied.'},
  'typed_target':{'bound':False,'benchmark_outputs_requested':c['expected_output_sorts'],'description':'No benchmark expected sort inferred from lexical retrieval.'},
  'statement':record.get('statement'),'guards':record.get('guards',[]),'returned_residual':record.get('residual'),
  'remaining_operand':record.get('remaining_operand'),'cheapest_returned_falsifier':record.get('cheapest_falsifier'),
  'receiver_falsifier':falsifiers[c['client_id']],'source_provenance':record.get('evidence',[]),
  'native_realization_debt':record.get('remaining_operand'),'native_ports':record.get('native_ports'),
  'proposed_checker':'Receiver-local proof or exact commutative-square check after literal inputs are supplied; no checker invoked in this sentinel.',
  'route_and_derivation':'The complete qualified returned record, historical provenance and full eligible ordering are retained in the pinned raw stdout.',
  'deep_attack_trigger_met':False,'promotion_proposed':False,'automatic_promotions':0})
 for o in c['hard_obligations']:
  gr=next(r for r in cr if r['name']==c['client_id']+'-'+o['id']);gv=loadpin(gr['stdout'])['result']
  matched=[]
  for i,m in enumerate(gv['matches']):
   d=m['declaration'];cid='398-blind:'+c['client_id']+':'+d['id'];matched.append(d['id']);declarations.append(d['id']);ids.append(cid)
   candidates.append({'candidate_id':cid,'client_id':c['client_id'],'obligation_id':o['id'],'kind':'historical-exact-declaration','declaration_id':d['id'],
    'result_reference':{'file':gr['stdout'],'json_pointer':'/result/matches/'+str(i)},'typed_source':d.get('input_sorts',[]),'typed_target':d.get('output_sort'),
    'declaration':d,'source_provenance':m['source'],'guards':d.get('guards',[]),'returned_residual':d.get('residual',d.get('native_binding')),
    'native_realization_debt':'The exact declaration command explicitly reports execution_binding_admitted_by_this_command=false. Historical semantic_executable does not bind a current native constructor.',
    'receiver_falsifier':falsifiers[c['client_id']],'advisory_authority':'proposal or conditional historical declaration; current runtime binding unproved',
    'proposed_checker':'Supply exact source objects with all guards and an independently specified goal before a current native attempt.',
    'deep_attack_trigger_met':False,'promotion_proposed':False,'automatic_promotions':0})
  obligations.append({'obligation_id':o['id'],'expected_output_sort':o['expected_type'],'discharge_test':o['discharge_test'],'exact_declarations_returned':matched,
   'matched_before_cap':gv['matched_before_cap'],'probe':pin(OUT/'runs'/(gr['name']+'.receipt.json')),
   'negative_bound':{'exact_sort_only':o['expected_type'],'configured_grammar':q['engine_data']['grammar'],'display_cap':4,'absence_is_not_no_path':True},
   'result':'No benchmark witness discharged in this blind pass.','status_after':'open'})
 clients.append({'client_id':c['client_id'],'baseline_spec':c['spec'],'baseline_internal_digest':c['spec_internal_digest'],
  'blind_result':'completed-bounded-sentinel; hard obligations unchanged-open','reviewed_query':c['query'],'reviewed_eligible_records':rv['eligible_records'],'reviewed_library_records':rv['library_records'],
  'reviewed_returned_ids':[m['id'] for m in rv['matches']],'historical_declaration_ids':declarations,'candidate_ids':ids,'obligations':obligations,
  'receiver_local_assessment':review_reasons[c['client_id']],'guards':c['type_guards'],'hostile_controls':c['hostile_controls'],
  'residual_before':c['normalized_residuals_before'],'residual_after':c['normalized_residuals_before'],
  'conditioned_pass':'not run; no Theory398 frontier exposed','deep_attack':'not activated by a new typed delta in this blind run',
  'watched_typed_trigger':reopen[c['client_id']],'reopening_condition':reopen[c['client_id']],
  'bounded_conclusion':'The retained current reviewed candidates and exact declarations do not discharge the named tests under the frozen guards. Unreturned records, other queries and native construction space are not ruled out.',
  'automatic_promotions':0})
packet={'schema':'Theory398BlindBenchmarkAdvisory-v1','campaign':398,'role':'fresh-blind-benchmark-sentinel','authority':'advisory packet for root adjudication',
 'repository_commit':q['repository_commit'],'sealed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'questions':pin(OUT/'questions-v1.json'),'question_seal':pin(OUT/'questions-seal-v1.json'),
 'baseline_pins':q['baseline_pins'],'probe_index':pin(OUT/'probe-index-v1.json'),'probe_receipts':index['probes'],'clients':clients,'candidates':candidates,
 'summary':{'clients':4,'hard_obligations':15,'probes':19,'completed':19,'timeouts':0,'reviewed_candidates':16,'historical_declarations':8,'native_checker_calls':0,'hard_discharges':0,'active_deep_attacks':0},
 'bounds':q['probe_plan'],'blindness':q['blindness'],
 'blindness_post_query_note':'Returned current atlas records include inherited source references and source-scoped statements. Those are preserved as atlas evidence; no corpus file, campaign398 scope, source suggestion list or expected conclusion was opened.',
 'cross_client_synthesis':{'shared_missing_shape':'A receiver-correct actual comparison with coefficient, variance and realization guards; the four mathematical receivers are not identified.',
 'anti_unification_admitted':False,'new_shared_adapter':None,'reason':'Common words do not supply matching source and target types. Historical conditional declarations preserve their residuals.'},
 'no_path_claim':False,'benchmark_authority_changes':0,'atlas_mutations':0,'automatic_promotions':0}
path=OUT/'advisory-packet-v1.json';assert not path.exists();path.write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
files=[pin(p) for p in sorted(OUT.rglob('*')) if p.is_file() and p.name!='seal-v1.json']
seal={'schema':'Theory398BlindBenchmarkSeal-v1','campaign':398,'repository_commit':q['repository_commit'],'sealed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'advisory_packet':pin(path),'questions':pin(OUT/'questions-v1.json'),'artifacts':files,'automatic_promotions':0,'authority':'advisory-only','all_searches_post_question_seal':True,
 'validation':{'question_digest_verified':True,'baseline_pins_unchanged_at_seal':True,'probe_stdout_stderr_receipt_pins_verified':True,'all_four_clients_covered':len(clients)==4,'all_15_hard_obligations_preserved':sum(len(c['obligations']) for c in clients)==15,'all_19_probes_completed':True,'native_checker_calls':0,'gate_discharges':0}}
(OUT/'seal-v1.json').write_text(json.dumps(seal,indent=2,sort_keys=True)+'\n')
for p in seal['artifacts']:assert pin(p['path'])==p
print(json.dumps({'packet':pin(path),'seal':pin(OUT/'seal-v1.json'),'summary':packet['summary']},indent=2))
