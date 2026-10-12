from common_v1 import *
from donor_boundaries_v1 import BOUNDARIES
scope=read('campaign-code/theory390/execution-scope-v1.json')
pp=scope['complete_inputs']['portfolio'];portfolio=read(pp);tests={t['ordinal']:t for t in portfolio['tests']}
records=[];donors=[]
for lane,file,key in [('integral-history','per-test-results-v1.json','rows'),('analytic','proposed-records-v1.json','records'),('geometry','per-test-results-v1.json','records'),('root','per-test-results-v1.json','records')]:
 path='campaign-code/theory390/'+lane+'/'+file;D=read(path)
 analytical={r['ordinal']:r for r in read('campaign-code/theory390/analytic/test-results-v1.json')['tests']} if lane=='analytic' else {}
 for i,r in enumerate(D[key]):
  n=r.get('ordinal',r.get('test_ordinals',[None])[0]);t=tests[n]
  if lane=='analytic':extra=analytical[n];statement=r['statement'];residual=r['remaining_operand'];nexttest=extra['next_exact_test']
  elif lane=='integral-history':extra=r;statement=r['changed_result'];residual,nexttest=BOUNDARIES[n]
  else:extra=r;statement=r['statement'];residual,nexttest=BOUNDARIES.get(n,(r['remaining_operand'],r['next_exact_test']))
  if n==25:statement+=' H0=Z^3 is the finite integral model; actual2-adic lattice coefficients give H0=Z_2^3.'
  if n in BOUNDARIES:residual,nexttest=BOUNDARIES[n]
  parents=r.get('parents',t['missing_registered_producer']['registered_commitment_ids'])
  refs=[ptr(path,'/'+key+'/'+str(i))]
  if lane=='analytic':refs.append(ptr('campaign-code/theory390/analytic/test-results-v1.json','/tests/'+str(list(analytical).index(n))))
  evidence=r.get('evidence',[]);evidence=evidence if isinstance(evidence,list) else [evidence]
  guards=r.get('guards',[]);guards=[guards] if isinstance(guards,str) else guards
  guards=guards+[t['inherited_hostile_controls']]+([r['inherited_guards']] if 'inherited_guards'in r else [])
  rec=dict(id=r['id'],ordinal=n,test_ordinals=[n],lane=lane,title=r.get('title',r['id']),statement=statement,guards=guards,remaining_operand=residual,parents=parents,consumes_record_ids=t['consumes_record_ids'],source_action_ordinals=t['source_action_ordinals'],evidence=evidence,full_original_record_refs=refs,full_inherited_test_ref=dict(manifest=pp,json_pointer='/tests/'+str(n-1),full_record_preserved=True),authority_class=r.get('authority_class',r.get('authority','advisory')),native_composable=False,automatic_promotions=0,full_parent_closed=False,next_exact_test=nexttest)
  records.append(rec)
  donors.append(dict(id=rec['id'],ordinal=n,actual_scoped_statement=statement,exact_donor_guards=guards,manual_receiver_boundary=residual,new_producer_or_guard_change=statement,precise_next_probe=nexttest,derivation=pin('campaign-code/theory390/'+lane+('/primary-proofs-v1.md' if lane=='analytic' else '/integral-derivations-v1.md' if lane=='integral-history' else '/geometry-derivations-v1.md' if lane=='geometry' else '/root-derivations-v1.md')),whole_binding_completion_recommended=False,automatic_promotions=0))
records.sort(key=lambda x:x['ordinal']);donors.sort(key=lambda x:x['ordinal'])
assert [r['ordinal']for r in records]==list(range(1,69)) and len({r['id']for r in records})==68
expected={m['record_id']for m in portfolio['complete_consumption_mapping']}
assert {x for r in records for x in r['consumes_record_ids']}==expected and len(expected)==74
cat=save('candidate-catalogue-v1.json',dict(schema='Theory390ContinuityCandidateCatalogue-v1',records=records,counts=dict(records=68,consumed_inherited_clauses=74),authority='Advisory normalized per-test records with exact source pins, not root selected records or published atlas.',automatic_promotions=0))
save('reviewed-donor-guard-decisions-v1.json',dict(schema='Theory390ManualDonorBoundaryDecisions-v1',records=donors,root_geometry_qualification=pin('campaign-code/theory390/root/geometry-scale-adjudication-v1.md'),geometry_skeptical_review=pin('campaign-code/theory390/review-geometry-root/review-v1.json'),analytic_integral_independent_review_pending=True,authority='Manual scoped donor/receiver-boundary comparison; no original-binding completion and no automatic admission.',automatic_promotions=0))
registry=pin('campaign-code/theory390/root/proposed-service-registry-v1.json');S=read(registry)['services'];oldref=read('research-frontier-current.json')['checked_source_services'];old=read(oldref)['services']
assert len(S)==177 and len(old)==165 and S[:165]==old
save('candidate-freeze-v1.json',dict(schema='Theory390ContinuityCandidateFreeze-v1',utc=utc(),question_freeze=pin(OUT/'question-freeze-v1.json'),catalogue=cat,registry=registry,current_services=oldref,counts=dict(candidates=68,current_services=165,new_candidate_contracts=12),search_has_run=False,existing_prefix_exact=True,automatic_promotions=0))
print('Pinned68 candidate records,165 exact current contracts and12 proposed contracts after literal question freeze.')
