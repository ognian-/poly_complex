"""Validate and seal this advisory lane once; no authoritative/global writes."""
from make_records_v1 import *
import ast
assert not (D/'seal-v1.json').exists(),'sealed v1 must not be overwritten'
coverage=read(D/'coverage-v1.json');records=read(D/'proposed-records-v1.json')['records'];sources=read(D/'source-read-receipts-v1.json')['rows'];opening,tests=materialized()
follow=[]
for i,s in enumerate(sources):
 ms=s['consumer_mechanism_ids'];ns=[n for n in per if any(k in per[n]for k in ms)]
 follow.append(dict(source_id=s['id'],source_body=s['source_body'],version=s['version'],source_read=ref(D/'source-read-receipts-v1.json',f'/rows/{i}'),consumer_test_ordinals=ns,current_actual_application=s['actual_source_to_receiver_action'],remaining=' '.join(M[k]['precise_missing_original_producer']for k in ms),guard=' '.join(M[k]['guard']for k in ms),falsifier='An exact source hypothesis, normalizer, branch, operator or state mismatch rejects the proposed transfer.',next_exact_test=' '.join(M[k]['next_exact_test']for k in ms),source_specific_original_predicates_preserved=True,independent_credit_beyond_family=0,automatic_promotions=0))
save('new-source-followups-v1.json',dict(schema='Theory425AnalyticNewSourceFollowups-v1',rows=follow,automatic_promotions=0))
halo=[]
for client,ms,result in [('Hodge',['period','metric'],'Actual varying selected octic periods and root original-class obstruction sharpen the analytic input; no original marked cycle/Chow or K3 transport is inferred.'),('categorical-Kahler',['quantum','npt'],'Actual entropy AC and full conditional NPT descent advance the analytic receiver; no Hamiltonian/Floer or geometric metric adapter is supplied.'),('discrete-Lie',['af','boundary'],'Source-amenable F2 action with invariant state is obstructed; the separate Z marginal has quantitative normal-state escape. Original unsuspended building and PF action maps remain.'),('condensed-perfectoid',['witt'],'Actual singular V root formulas and infinite PD choices sharpen the producer guard; derived/prismatic Nygaard and solid maps remain.')]:
 halo.append(dict(client=client,conditioned_delta=result,mechanisms=[ref(D/'mechanism-comparisons-v1.json','/mechanisms/'+k)for k in ms],benchmark_parent_closed=False,automatic_promotions=0))
blind=Path('campaign-code/theory425/blind/advisory-packet-v1.json')
save('conditioned-halo-surprise-v1.json',dict(schema='Theory425AnalyticConditionedHalo-v1',blind_pass='Frozen and independently root-adjudicated before this lane; no blind execution credit here.',blind_packet=pin(blind)if blind.exists()else'Root owns exact blind425 packet',rows=halo,orthogonal_surprise='A retrieved fractional Gamma source has a noninteger first pole contradicting its entire claim; k0 octic total period is exactly constant despite nonzero transport/detail commutator; infinitely many classical PD choices do not choose a Nygaard comparison.',automatic_promotions=0))
lit=read(D/'literal-results-v1.json.gz')
save('current-donor-consumption-v1.json',dict(schema='Theory425AnalyticCurrentDonors-v1',peer_record_manifests=lit['current_peer_files'],actual_cable_donor=pin('campaign-code/theory425/integral-history/cable-stinespring-v1.json'),actual_original_class_obstruction=pin('campaign-code/theory425/root/octic-original-class-obstruction-v1.md'),comparison='All available current peer records are read in the exact literal consumer views. Root record88 preserves completed fixed174/312 operands and separates moving support/composition/original marking. The cable donor gives actual domain/generator memory; root original-class obstruction preserves relative V1 cycles. Each donor is limited to its receiver, with the full original predicate retained.',pending_peer_joins=lit['pending_peer_producer_joins'],own_execution_credit=0,automatic_promotions=0))
# Validation is coverage/integrity only; root fresh independent mathematical review remains mandatory.
assert coverage['tests']==25 and set(coverage['test_ordinals'])==set(opening['ordinal_list'])
assert len(lit['rows'])==1450 and [r['current_array_index']for r in lit['rows']]==opening['literal_bindings']['mandatory_literal_binding_indices']
assert len(read(D/'discovery-consumer-results-v1.json.gz')['rows'])==len(opening['discovery_consumers'])==2099
assert len(read(D/'source-action-results-v1.json.gz')['rows'])==sum(len(t['source_specific_consumer_followups'])for t in tests.values())==279
assert len(read(D/'discussion-consumer-results-v1.json')['rows'])==3
assert all(r['full_parent_closed']is False and r['automatic_promotions']==0 for r in records)
assert all(r['actual_returncode']==r['expected_returncode']for r in read(D/'public-checks-v1.json')['rows'])
for p in D.glob('*.py'):ast.parse(p.read_text(),filename=str(p))
checked={};references=0
def walk(v):
 global references
 if isinstance(v,dict):
  if 'manifest'in v and'json_pointer'in v:
   deref(v);references+=1
  elif 'path'in v and'sha256'in v:
   p=v['path']
   if p not in checked:checked[p]=pin(p)
   assert checked[p]['sha256']==v['sha256'],('hash mismatch',p)
   if 'bytes'in v:assert checked[p]['bytes']==v['bytes'],('byte mismatch',p)
  else:
   for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
for p in sorted(D.glob('*.json*')):
 if p.name.startswith('query-'):continue
 walk(read(p))
validation=dict(schema='Theory425AnalyticReferenceValidation-v1',status='PASS-INTEGRITY-AND-COMPLETE-OWN-COVERAGE',checked_distinct_pins=len(checked),checked_scoped_references=references,python_AST_files=len(list(D.glob('*.py'))),public_cases=len(read(D/'public-checks-v1.json')['rows']),full_original_test_payloads=True,pending_peer_joins=len(lit['pending_peer_producer_joins']),independent_mathematical_review=False,automatic_promotions=0)
save('reference-validation-v1.json',validation)
views=['literal-results-v1.json.gz','peer-only-owned-results-v1.json.gz','discovery-consumer-results-v1.json.gz','source-action-results-v1.json.gz','discussion-consumer-results-v1.json','current-qualification-consumers-v1.json','full-test-payload-preservation-v1.json','new-discovery-questions-v1.json','new-source-followups-v1.json','current-donor-consumption-v1.json']
advisory=dict(schema='Theory425AnalyticAdvisory-v1',status='SEALED-ADVISORY-FRESH-INDEPENDENT-MATH-AND-RUNTIME-REVIEW-REQUIRED',baseline='34321fbae9f68d615ee8d5b54e7eccd189ba6a63',opening_scope=pin('campaign-code/theory425/root/execution-scope-v1.json'),installed_role=pin('campaign-code/theory425/root/opening/role-analytic-v1.json'),records=pin(D/'proposed-records-v1.json'),derivations=pin(D/'derivations-v1.md'),consumer_views={n:pin(D/n)for n in views},coverage=coverage,source_reads=[pin(D/'source-read-receipts-v1.json')],mechanism_adapters=pin(D/'mechanism-adapters-v1.json'),candidate_contracts=pin(D/'callable-candidate-v1.json'),conditioned_halo=pin(D/'conditioned-halo-surprise-v1.json'),prospective_questions=pin(D/'prospective-questions-v1.json'),query_manifest=pin(D/'discovery-query-manifest-v1.json'),prospective_feedback=pin(D/'discovery-feedback-v1.json'),trajectory_handoff=pin(D/'trajectory-handoff-v1.json'),effort=pin(D/'effort-v1.json'),public_checks=pin(D/'public-checks-v1.json'),validation=pin(D/'reference-validation-v1.json'),strongest_results=[M[k]['new_receiver_local_result']for k in ['physical','quantum','period','mellin','witt','af','npt','bits']],remaining='Original unrestricted physical flow and12 clocks; unbounded entropy generator formula/infinite ancilla/sharp complete MLSI; full cable trace/state/clock; original24/134 marking/global Prym/K3/Work2/Chow; full Witt/Nygaard/solid; selected Fox-H and global observer interfaces remain. Local obstructions have exact branch/state guards.',root_handoff='Own25 tests and all mandatory consumer views are complete. All currently available root/geometry/integral peers are joined; root remains sole authority. Review or later changes require append-only versions, never overwriting this seal.',automatic_promotions=0,root_adjudicated=False,native_composable=False,formal=False,full_parent_closures=0)
save('advisory-v1.json',advisory)
files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name!='seal-v1.json'];save('seal-v1.json',dict(schema='Theory425AnalyticSeal-v1',status='SEALED-APPEND-ONLY',files=files,bytes=sum(p['bytes']for p in files),file_count=len(files),advisory=pin(D/'advisory-v1.json'),coverage=pin(D/'coverage-v1.json'),validation=pin(D/'reference-validation-v1.json'),automatic_promotions=0,root_adjudicated=False))
print('SEALED',len(files),'files',sum(p['bytes']for p in files),'bytes',pin(D/'seal-v1.json')['sha256'])
