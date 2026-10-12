"""Current qualified retrieval over the exact 755-record predecessor library."""
from runtime_common_v1 import *
import copy

def main():
 cfg=read('theory385-search-current-v1.json');qpath='campaign-code/theory386/root/reviewed-record-receiver-qualifications-v2.json';qs=read(qpath)['qualifications']
 cfg['entrypoint']='apoly/current_atlas_search_qualified.py';spec=cfg['reviewed_frontier'];spec['entrypoint']='apoly/reviewed_frontier_qualified.py';spec['current_receiver_qualifications']=pin(qpath);spec['required_qualification_record_ids']=[q['record_id'] for q in qs];spec['operator_dependencies'] += [pin(p) for p in ['apoly/current_atlas_search_qualified.py','apoly/reviewed_frontier_qualified.py']]
 cp=write('qualified-prepublication-search-config-v2.json',cfg);checks=[]
 base=[sys.executable,'apoly/current_atlas_search_qualified.py','--config',cp['path']]
 for q in qs:
  ident=q['record_id'];rc,out,proc=invoke('search-v2-'+ident,base+['query',ident,'--reviewed-only','--limit','1'],120)
  assert rc==0,(ident,rc,out);result=out['result']['reviewed_frontier'];r=result['matches'][0]['record']
  assert r['id']==ident and r['statement']==q['current_statement'] and r['guards']==q['current_guards'] and r['current_receiver_qualification']==q
  assert 'historical_statement' in r and 'historical_guards' in r and result['library_records']==755
  assert r['remaining_operand']==q['retained_residual'] and 'historical_remaining_operand' in r
  if 'current_local_status' in q:
   assert r['current_local_status']==r['status']=='completed-local-test' and r['original_completion_tests_pending'] is False
   assert r['broader_original_parents_pending'] is True and r['full_parent_closed'] is False
   assert len(r['completed_local_bindings'])==8 and r['historical_record_kind']=='pending-question'
  assert result['native_checker_calls']==result['Source_instances']==result['automatic_promotions']==0
  checks.append(dict(test='current-qualified-query-'+ident,status='PASS',process=proc))
 rc,out,proc=invoke('legacy-reviewed-v2-rejects',[sys.executable,'apoly/current_atlas_search.py','--config',cp['path'],'query',qs[0]['record_id'],'--reviewed-only','--limit','1'],120)
 assert rc==2 and out['status']=='rejected';checks.append(dict(test='legacy-reviewed-owner-rejects-current-entrypoint',status='PASS',process=proc))
 sys.path.insert(0,str(ROOT/'apoly'));from reviewed_frontier_qualified import QualifiedReviewedFrontier as Owner
 owner=Owner(cfg);info=owner.info();assert info['records']==755
 assert info['locally_completed_historical_question_ids']==['370-frontier-certified-Gamma-normalization-DAG']
 r=owner.query(qs[0]['record_id'],1);r['matches'][0]['record']['statement']='CLIENT MUTATION';r['matches'][0]['record']['current_receiver_qualification']['current_guards'].append('CLIENT MUTATION')
 assert owner.query(qs[0]['record_id'],1)['matches'][0]['record']['statement']==qs[0]['current_statement'];owner.verify();checks.append(dict(test='returned-record-and-qualification-metadata-detached',status='PASS'))
 old=owner._qualifications[qs[0]['record_id']]['current_statement'];owner._qualifications[qs[0]['record_id']]['current_statement']='INTERNAL MUTATION'
 try:owner.query(qs[0]['record_id'],1)
 except ValueError:pass
 else:raise AssertionError('internal policy mutation accepted')
 owner._qualifications[qs[0]['record_id']]['current_statement']=old
 try:owner.verify()
 except ValueError:pass
 else:raise AssertionError('poison was reversible')
 checks.append(dict(test='internal-current-policy-mutation-permanently-rejected',status='PASS'));owner.close()
 for name,mutator in [('missing-required-ID',lambda c:c['reviewed_frontier']['required_qualification_record_ids'].pop()),('stale-qualification-pin',lambda c:c['reviewed_frontier']['current_receiver_qualifications'].update(sha256='0'*64))]:
  bad=copy.deepcopy(cfg);mutator(bad)
  try:Owner(bad)
  except ValueError as e:checks.append(dict(test=name,status='PASS',reason=str(e)))
  else:raise AssertionError(name)
 for name,mutator in [('empty-completed-bindings',lambda q:q['qualifications'][-1].update(completed_local_bindings=[])),('duplicate-completed-binding',lambda q:q['qualifications'][-1]['completed_local_bindings'].append(copy.deepcopy(q['qualifications'][-1]['completed_local_bindings'][0]))),('wrong-completed-facet',lambda q:q['qualifications'][-1]['completed_local_bindings'][0].update(facet_id='unrelated-facet')),('empty-current-residual',lambda q:q['qualifications'][0].update(retained_residual=''))]:
  badq=read(qpath);mutator(badq);badcfg=copy.deepcopy(cfg);badcfg['reviewed_frontier']['current_receiver_qualifications']=write('boundary/search-v2-'+name+'.json',badq)
  try:Owner(badcfg)
  except ValueError as e:checks.append(dict(test=name,status='PASS',reason=str(e),scope='Expected rejection of isolated malformed policy copy; no admitted shared document changed'))
  else:raise AssertionError(name)
 # Exact native backend inputs are unchanged; no blanket replay is warranted.
 b=read('theory386-baseline.json');native=[]
 for p in ['apoly/checked_source_service.py','apoly/policy_bound_search.py','apoly/theory368_search.py']:
  historical=subprocess.check_output(['git','show',b['repository_commit']+':'+p],cwd=ROOT);assert historical==(ROOT/p).read_bytes();native.append(pin(p))
 assert cfg['runtime_revision']['native_rules']==427 and cfg['runtime_revision']['native_interfaces']==439
 write('search-boundary-v2.json',dict(schema='Theory386IndependentCurrentSearchReview-v1',status='PASS',configuration=cp,scope='Prepublication actual 755 immutable predecessor records and four root-admitted current qualifications. New 803-record published library deferred to postpublication/manual review.',checks=checks,actual_public_invocations=5,native_backend_unchanged=native,native_rules=427,native_interfaces=439,new_rules=0,new_interfaces=0,automatic_promotions=0))
 print(json.dumps(dict(status='PASS',checks=len(checks),reviewed_records=755)))
if __name__=='__main__':main()
