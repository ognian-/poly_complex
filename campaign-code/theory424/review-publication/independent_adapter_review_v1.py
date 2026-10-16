#!/usr/bin/env python3
"""Fresh bounded actual-adapter reads and independent hostile fixtures."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,sys,gzip
R=Path(__file__).resolve().parents[3];H=Path(__file__).resolve().parent;D='campaign-code/theory424/'
sys.path[:0]=[str(R/(D+'publication-prep')),str(R/(D+'publication-engineering'))]
import publication_evidence_v2 as E
from current_frontier_fields_v1 import current_frontier_fields
from review_count_view_v2 import review_count_view
cache={};pins={}
def pin(p):
 if p not in pins:
  b=(R/p).read_bytes();pins[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 return pins[p]
def read(p):
 if isinstance(p,dict):assert pin(p['path'])=={k:p[k]for k in ('path','bytes','sha256')};p=p['path']
 if p not in cache:
  b=(R/p).read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return cache[p]
def resolve(ref):
 x=read(ref['manifest'])
 for k in ref['json_pointer'].split('/')[1:]:x=x[int(k)]if isinstance(x,list)else x[k.replace('~1','/').replace('~0','~')]
 return x
def fails(f):
 try:f()
 except (ValueError,KeyError,TypeError,AssertionError):return True
 return False
checks=[]
def check(name,ok):assert ok,name;checks.append(dict(control=name,status='PASS'))
m=read(D+'publication-engineering/operative-helper-map-v1.json')
check('all48-operative-helper-pins',len(m['helpers'])==48 and all(pin(row['current']['path'])==row['current']for row in m['helpers']))
a=E.load_adoption(read,pin)
rv=E.runtime_publication_view(read,pin,a)
check('actual-root-adopted-runtime-role-view',rv['automatic_promotions']==0)
from campaign_context_v2 import load_capture
capture=load_capture();native=E.native_publication_view(read,pin,a,capture)
check('actual-inherited-native-configuration-not-current-execution',native['view_is_execution_receipt']is False and native['old_native_engine_replayed']is False and native['new_native_rules']==native['new_native_interfaces']==0)
check('actual-service-contract-bridge',E.service_contract_bridge(read,pin,a,rv,a['roles']['root_contracts'])['exact_services_preserved']is True)
for name,mutate in [
 ('forged-native-admission',lambda z:z.update(native_composition_admission={})),
 ('changed-role-pin',lambda z:z['roles']['runtime'].update(sha256='0'*64)),
 ('wrong-owner',lambda z:z['role_owners'].update(runtime='root')),
 ('lost-runtime-review',lambda z:z['independent_runtime_review'].update(sha256='0'*64))]:
 z=deepcopy(a);mutate(z)
 check(name,fails(lambda:E.declared_native_additions(z,read,pin)if name=='forged-native-admission'else E.validate_evidence_roles(z,pin)if name in ('changed-role-pin','wrong-owner')else E.validate_independent_runtime_role_map(z,read,pin)))
review_path=D+'review-publication/independent-exact-binding-review-v1.json';review=read(review_path)
view,projection=review_count_view(review,pin(review_path),review['opening_operative_view'],review['selected_records'],read,pin)
check('actual-independent-zero-discharge-count-view',view['old_completed_inputs']==view['total_completed_inputs']==158 and projection['mathematical_authority_expansion']is False)
for key,value in [('new_whole_binding_closures',1),('old_completed_inputs',157),('broad_parent_closures',1),('completed_prefix_exactly_preserved',False)]:
 z=deepcopy(review);z[key]=value
 # Exact read role is intentionally replaced only in the fixture to exercise semantic rejection.
 check('review-hostile-'+key,fails(lambda:review_count_view(z,pin(review_path),review['opening_operative_view'],review['selected_records'],lambda p:z if p==review_path else read(p),pin)))
# Source identity checked from full local mirrored bytes, without modifying mirror.
alias=read(D+'review-continuity/exact-source-body-alias-audit-v1.json');source=read(alias['operative_source_preparation'])
for row in alias['rows']:
 body=row['exact_primary_body'];assert pin(body['path'])==body
 historical=resolve(row['historical_application']);current=resolve(row['current_source_read'])
 check('full-body-alias-'+row['alias'],historical['source_id']==row['canonical'] and historical['exact_source_body']['path']==current['path']==body['path'] and historical['exact_source_body']['sha256']==current['sha256']==body['sha256'] and source['aliases'][row['alias']]==row['canonical'])
 check('excerpt-digests-distinct-from-full-body',historical['exact_source_body']['body_sha256']!=current['body_sha256'] and current['body_sha256']!=body['sha256'])
body_pins=set();unavailable=[]
for app in alias['all_current_application_bodies']:
 resolve(app['application'])
 for body in app['bodies']:
  if body.get('local_body_unavailable'):
   resolve(body['actual_web_read_receipt']);unavailable.append(body['primary_url'])
  else:assert pin(body['path'])==body;body_pins.add(body['path'])
precedence=read(D+'review-continuity/completed-operand-precedence-v1.json');selected=read(review['selected_records'])['records']
check('completed-operand-all89-current-producer-pins',[resolve(r)for r in precedence['all89_completed_or_bounded_producers']]==selected)
for row in precedence['rows']:
 q=resolve(row['exact_reviewed_clause']);assert row['completed_or_qualified_clause']==q['statement'] and row['consumer_test_ordinals']==q['consumer_test_ordinals'] and row['whole_binding_closed']is False
 for n in row['consumer_test_ordinals']:assert row['completed_or_qualified_clause']in selected[n-1]['statement']
check('all-nine-completed-operand-qualifications-propagated',len(precedence['rows'])==9 and precedence['all_historical_original_predicates_retained']is True and precedence['applies_to_all_current_and_successor_consumers']is True)
# Independent pure source/discovery fixture exercises the new current_frontier_fields adapter.
def fixture():
 def ref(p):return dict(path=p,bytes=1,sha256='a'*64)
 docs={'selected':dict(root_adjudicated=True,automatic_promotions=0,records=[dict(ordinal=1,id='r1'),dict(ordinal=2,id='r2')]),
 'sources-old':dict(source_actions=[dict(source_action_ordinal=1)],additional_source_followups=[dict(id='old')]),
 'probes-old':dict(rows=[dict(source_kind='literal',source_id=1,consumer_test_ordinal=1),dict(source_kind='supplemental',source_id='old',consumer_test_ordinal=1)]),
 'discoveries-old':dict(questions=[dict(id='q',tests=[1])]),'old-backlog':{},'pointer':dict(complete_new_discovery_frontier=ref('old-backlog'))}
 docs['sources']=deepcopy(docs['sources-old']);docs['sources']['additional_source_followups'].append(dict(id='new'))
 docs['probes']=deepcopy(docs['probes-old']);docs['probes']['rows'].append(dict(source_kind='supplemental',source_id='new',consumer_test_ordinal=2))
 docs['discoveries']=dict(questions=[dict(id='q',tests=[1,2],mandatory_successor_consumers=True,declared_primary_next_questions_by_consumer={'1':'a','2':'b'})])
 docs['old-portfolio']={k:ref(v)for k,v in [('source_followups','sources-old'),('source_consumer_probes','probes-old'),('new_discovery_handoff','discoveries-old')]}
 docs['portfolio']=dict(root_adjudicated=True,automatic_promotions=0,tests=[dict(ordinal=1,consumes_record_ids=['r1']),dict(ordinal=2,consumes_record_ids=['r2'])],**{k:ref(v)for k,v in [('source_followups','sources'),('source_consumer_probes','probes'),('new_discovery_handoff','discoveries')]})
 c=dict(predecessor_root_inputs=dict(successor_portfolio=ref('old-portfolio')),predecessor_pointer=ref('pointer'))
 return docs,c,ref
for name,mutate in [
 ('valid',None),('dropped-original-source',lambda d:d['sources']['source_actions'].clear()),
 ('changed-supplemental-prefix',lambda d:d['sources']['additional_source_followups'][0].update(id='changed')),
 ('source-consumer-lost',lambda d:d['probes']['rows'].pop(0)),
 ('discovery-identity-lost',lambda d:d['discoveries']['questions'][0].update(id='new-q')),
 ('discovery-consumer-lost',lambda d:d['discoveries']['questions'][0].update(tests=[2],declared_primary_next_questions_by_consumer={'2':'b'})),
 ('producer-lost',lambda d:d['portfolio']['tests'][0].update(consumes_record_ids=[])),
 ('source-outside-tests',lambda d:d['probes']['rows'][0].update(consumer_test_ordinal=3)),
 ('duplicate-source-consumer',lambda d:d['probes']['rows'].append(deepcopy(d['probes']['rows'][0]))),
 ('duplicate-discovery-consumer',lambda d:d['discoveries']['questions'][0]['tests'].append(1))]:
 docs,c,ref=fixture()
 if mutate:mutate(docs)
 fn=lambda:current_frontier_fields(c,ref('portfolio'),ref('selected'),lambda p:docs[p],ref)
 check('frontier-'+name,not fails(fn)if name=='valid'else fails(fn))
report=dict(schema='Theory424IndependentPublicationAdapterReview-v1',status='PASS-ADVISORY',controls=checks,operative_helpers=pin(D+'publication-engineering/operative-helper-map-v1.json'),actual_adoption=pin(E.ADOPTION),reviewed_native_counts=native,full_body_pins_verified=len(body_pins),unavailable_body_receipts_only=sorted(set(unavailable)),source_alias_qualification='Exact complete file digest supports alias to literal source4; unequal excerpt digests are retained and are not complete-body identities.',new_source_identity_count=source['new_identity_count'],source_novelty_credit=0,completed_operand_qualification_count=9,full_public_execution_not_claimed=True,automatic_promotions=0,new_mathematical_authority=False,successor_engineering_guard='Future425-427 qualification/ledger outputs must remain strictly below100000000bytes; use new losslessly compact artifacts where necessary, preserve old bytes.')
out=H/'independent-adapter-review-v1.json';assert not out.exists();out.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='PASS-ADVISORY',controls=len(checks),body_pins=len(body_pins),path=str(out.relative_to(R)))))
