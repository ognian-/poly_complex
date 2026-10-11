#!/usr/bin/env python3
"""Validate actual captures and freeze scoped blind feedback; no promotions."""
import hashlib,json,pathlib
from datetime import datetime,timezone
R=pathlib.Path(__file__).resolve().parents[3]; O=pathlib.Path(__file__).resolve().parent

def pin(p):
 p=str(p); b=(R/p).read_bytes(); return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,obj):
 with (O/name).open('x') as f: json.dump(obj,f,sort_keys=True,indent=2); f.write('\n')
def rel(p): return str(p.relative_to(R))
q=json.loads((O/'question-manifest-v1.json').read_text())
x=json.loads((O/'execution-manifest-v1.json').read_text())
preseal=json.loads((O/'question-proposal-seal-v1.json').read_text())
for key in ('question_proposal_manifest','frozen_runner','given_inputs','manual_feedback_already_frozen'):
 assert pin(preseal[key]['path'])==preseal[key]
for previous in preseal['completed_probe_receipts']:
 for key in ('receipt','stdout','stderr'): assert pin(previous[key]['path'])==previous[key]
assert all(q['frozen_utc']<run['start_utc'] for run in x['runs'])
assert x['pins_unchanged']
for p in q['source_pins']: assert pin(p['path'])==p
assert x['question_pin']==pin(rel(O/'question-manifest-v1.json'))
interpretations=json.loads((O/'manual-feedback-v1.json').read_text())
clients=[]; reads=[]; hard_count=0; successes=0; selected_evidence={}
for spec in q['clients']:
 cid=spec['client_id']; folder=O/(cid+'--written')
 wreceipt=json.loads((folder/'receipt-v1.json').read_text()); assert wreceipt['returncode']==0
 w=json.loads((folder/'stdout.json').read_text())['result']['reviewed_frontier']
 assert w['library_records']==458
 assert w['native_checker_calls']==0 and w['Source_instances']==0 and not w['receiver_scope_binding']
 rows=w['matches']; assert len(rows)==4
 for m in rows:
  r=m['record']; assert r['semantic_executable'] is False and r['native_ports']==0 and not r['receiver_scope_binding'] and r['automatic_promotions']==0
  assert r.get('remaining_operand')
  assert m['id'] in interpretations['records'],m['id']
  reads.append({'client_id':cid,'record_id':m['id'],'query_capture':pin(rel(folder/'stdout.json')),'authority_class':r['authority_class'],'guards':r['guards'],'remaining_operand':r['remaining_operand'],'receiver_assessment':interpretations['records'][m['id']],'not_a_native_binding':True})
  for p in r['evidence']:
   assert pin(p['path'])==p
   selected_evidence[p['path']]=p
 gates=[]
 for h in spec['hard_obligations']:
  f=O/(cid+'--'+h['expected_type']); receipt=json.loads((f/'receipt-v1.json').read_text()); hard_count+=1
  original_rejection=None
  if receipt['returncode'] and (O/(cid+'--'+h['expected_type']+'-retry')/'receipt-v1.json').exists():
   original_rejection=pin(rel(f/'receipt-v1.json'))
   f=O/(cid+'--'+h['expected_type']+'-retry');receipt=json.loads((f/'receipt-v1.json').read_text())
   assert receipt['source_pins_unchanged']
  entry={'obligation':h,'client_type_guards':spec['type_guards'],'probe_receipt':pin(rel(f/'receipt-v1.json')),'residual_before':next(r['ast'] for r in spec['normalized_residuals'] if r['obligation_id']==h['id'])}
  if original_rejection: entry['preserved_initial_metadata_rejection']=original_rejection
  if receipt['returncode']==0:
   r=json.loads((f/'stdout.json').read_text())['result']; successes+=1
   assert r['output_sort']==h['expected_type'] and r['checker_calls']==0 and r['automatic_promotions']==0
   assert r['matched_interfaces']==[] and r['requests']==[] and r['holes']==[] and r['sort_matching_combinations_before_cap']==0 and not r['truncated'], (cid,h,r)
   entry.update(exact_sort_match_count=0,requested_bindings=0,native_payload_guard_checks=0,reason='No installed macro interface has this literal output sort; no raw object was supplied, no catalogue requested, no path search or constructor executed.',status='unchanged-open')
  else:
   entry.update(status='unchanged-open-unresolved-probe',reason='Native visibility probe stopped before a usable result. Return code '+str(receipt['returncode'])+'; no empty result inferred.',native_payload_guard_checks=0)
  entry['residual_after']=entry['residual_before']; gates.append(entry)
 clients.append({'client_id':cid,'spec_version':spec['spec_version'],'spec_content_digest':spec['digest'],'spec_byte_pin':next(p for p in q['source_pins'] if p['path']=='benchmark-clients/'+cid+'-v31.json'),'written_query':w['query'],'eligible_records':w['eligible_records'],'displayed_record_ids':[m['id'] for m in rows],'hard_gate_feedback':gates,'manual_client_feedback':interpretations['clients'][cid],'conditioned_delta_seen':False,'receipt':'Blind baseline: no hard discharge or typed deep-attack trigger established within this question/display/native-interface budget. Preserve existing spec, residuals and guards.','reopen':'An actual producer with the literal expected type, receiver-bound original guarded target, or a strictly reduced named residual; review main campaign delta separately.'})
assert hard_count==15
save('record-read-feedback-v1.json',{'schema':'Theory376BlindReadFeedback-v1','records':reads,'pinned_returned_record_evidence':list(selected_evidence.values()),'proof_excerpts_actually_read':interpretations['proof_files_read'],'authority':'advisory manual receiver comparison, not new proof reconstruction','automatic_promotions':0})
extra=['apoly/theory368_live_search_current.py','theory368-search-revision-dependencies.json','theory367-operational-contract-v2.json','apoly/theory269_search.py','apoly/theory270_live_search.py','apoly/theory367_interfaces.py']
save('advisory-v1.json',{'schema':'Theory376BlindBenchmarkAdvisory-v1','sealed_utc':datetime.now(timezone.utc).isoformat(),'role':'fresh blind benchmark sentinel','baseline_commit':q['baseline_commit'],'questions':pin(rel(O/'question-manifest-v1.json')),'execution':pin(rel(O/'execution-manifest-v1.json')),'read_feedback':pin(rel(O/'record-read-feedback-v1.json')),'question_proposal_seal':pin(rel(O/'question-proposal-seal-v1.json')),'version_capture':pin(rel(O/'current-info/stdout.json')),'runtime_qualification':'Initial SolidBaseChange probe rejected changed metadata. Its original stdout/stderr and receipt are immutable; the separately frozen one-retry plan records root-reported top-level file creation as a possible, unproven cause. The gate feedback distinguishes initial rejection from the later actual result.','native_backend':{'owner':'Theory368','native_rules':427,'native_interfaces':439,'pins':[pin(p) for p in extra]},'reviewed_library_records':458,'clients':clients,'hard_gate_count':hard_count,'hard_discharges':[],'all15_retained_open':True,'successful_exact_native_interface_probes':successes,'native_checker_calls':0,'native_payload_guards_evaluated':False,'actual_reachability_limit':'Only exact registered macro output sorts were inspected with empty supplied objects; no typed path search, semantic guard execution, catalogue inference, global nonexistence proof or missing map construction. Reviewed visibility is complete only for stored full_eligible_order, while mathematical manual reading covers the four displayed records per question.','orthogonal_surprise':{'record':'t371-native-Work2-retained-nearest-integer-ties','observation':'A Borel Z-equivariant selector in a Work2 phase quotient is not a measurable map for a named lattice action on the benchmark boundary. Its half-integer obstruction retains choices but changes no rigidity gate.','authority':'receiver-type separator based on the already pinned statement, no theorem replay'},'hostile_controls':interpretations['hostile_controls'],'falsifiers':['A returned reviewed row with a genuine admitted native port and all literal original receiver guards would invalidate this no-trigger advisory.','An installed exact output-sort match must be inspected with supplied raw inputs and independent receiver goal before any discharge.','A changed atlas/grammar/source or campaign-local delta reopens the bounded statement.'],'no_ops':['All four standing client hard-gate states unchanged in this blind pass.'],'intentionally_deferred':['Deep attacks absent a typed trigger.','Native payload execution because no literal benchmark receiver inputs were supplied.','Conditioned sentinel belongs to root after the frontier delta.'],'automatic_promotions':0,'atlas_mutated':False,'corpus_read':False,'authority':'advisory; root alone adjudicates'})
files=[p for p in sorted(O.rglob('*')) if p.is_file() and p.name!='seal-v1.json']
seal={'schema':'Theory376BlindSeal-v1','sealed_utc':datetime.now(timezone.utc).isoformat(),'baseline_commit':q['baseline_commit'],'artifacts':[pin(rel(p)) for p in files],'advisory':pin(rel(O/'advisory-v1.json')),'automatic_promotions':0,'read_only_authority_boundary':True,'all_frozen_pins_unchanged':True}
save('seal-v1.json',seal)
print(json.dumps({'advisory':pin(rel(O/'advisory-v1.json')),'seal':pin(rel(O/'seal-v1.json')),'successful_exact_native_interface_probes':successes,'hard_gates_open':hard_count}))
