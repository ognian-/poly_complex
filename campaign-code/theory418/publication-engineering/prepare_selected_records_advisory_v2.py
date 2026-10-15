"""Append reviewed late receiver results without changing primary packet bytes."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];E=Path(__file__).parent;D='campaign-code/theory418/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def uniq(xs):
 out=[]
 for x in xs:
  if x not in out:out.append(x)
 return out
def save(n,x):
 p=E/n;b=(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(p)
s=read(D+'publication-engineering/selected-records-advisory-v1.json');p=read(D+'publication-engineering/current-producer-precedence-advisory-v1.json');latepath=D+'root/late-marking-qualification-v1.json';late=read(latepath);lr=pin(D+'review-late-runtime/advisory-review-v1.json');validation=pin(D+'root/marking/ns-boundary-series-validation-v2.json')
assert late['consumer_test_ordinals']==[43,83,84,88,89] and late['primary_record_ordinal']==89
extra=uniq(late['evidence']+[pin(latepath),lr,validation,pin(late['standalone_constructor']['implementation']['path'])]);by={r['ordinal']:r for r in s['records']}
for n in late['consumer_test_ordinals']:
 r=by[n];r['evidence']=uniq(r['evidence']+extra);r['source_action_ordinals']=uniq(r['source_action_ordinals']+['fonollosa-2609.33491-Kummer-valuation-marking']);r['statement'] += ' '+('Current NS marking-cover result: 'if n==89 else 'Separate current NS marking-cover donor input: ')+late['statement']
 r['guards']=uniq(r['guards']+[late['current_receiver'],late['remaining_boundary'],'The standalone NS boundary constructor is not among the 283 registered checked services and is not native. Exact formal error orders do not certify analytic continuation or complex embeddings. The v1 zero/infinity independent review and v2 root execution have distinct evidence; additional branch implementations require their own review.'])
 if n==89:
  r['remaining_operand']=late['remaining_boundary'];r['next_exact_test']=late['remaining_boundary'];r['actual_receiver']=late['current_receiver'];r['title']='NS144 nonabelian Kummer tower, normalized boundaries and central double cover'
 else:
  r['remaining_operand'] += ' Separate NS donor boundary: '+late['remaining_boundary'];r['next_exact_test'] += ' Separate NS donor test: '+late['remaining_boundary']
 r['late_qualified_input']=pin(latepath);r['standalone_constructor_candidate']=late['standalone_constructor']
 s['literal_wording_updates'].append(dict(ordinal=n,field='late_receiver_input',current=late['statement'],remaining_boundary=late['remaining_boundary'],qualification=pin(latepath)))
s.update(schema='Theory418SelectedRecordsAdvisory-v2',previous_advisory=pin(D+'publication-engineering/selected-records-advisory-v1.json'),late_NS_addendum_pending=False,late_NS_qualification=pin(latepath),standalone_NS_registry_admission=False,registered_checked_services=283,current_entrypoint_rule_union=436,current_entrypoint_interface_union=443,fresh_independent_reviews=uniq(s['fresh_independent_reviews']+[lr]),future_branch_extension='A separately reviewed standalone implementation may be appended without a new source or discovery identity; current draft does not anticipate its outputs.')
s.pop('late_NS_adoption_instruction',None)
for q in p['qualifications']:
 if q['id'].startswith('t418-current-record-'):
  r=by[q['consumer_test_ordinals'][0]];q.update(qualification=r['statement'],completed_input=r['statement'],remaining_boundary=r['remaining_operand'],evidence=r['evidence'])
p['qualifications'].append(dict(id='t418-current-ns-kummer-tower-boundaries',consumer_test_ordinals=late['consumer_test_ordinals'],qualification=late['statement'],completed_input=late['statement'],remaining_boundary=late['remaining_boundary'],evidence=extra,full_parent_closed=False,root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0))
sp=save('selected-records-advisory-v2.json',s);p.update(schema='Theory418ProducerPrecedenceAdvisory-v2',selected_records=sp,previous_advisory=pin(D+'publication-engineering/current-producer-precedence-advisory-v1.json'),late_NS_addendum_pending=False,late_NS_qualification=pin(latepath));pp=save('current-producer-precedence-advisory-v2.json',p)
for r in s['records']:
 assert r['root_adjudicated'] is False and not r['full_parent_closed'] and r['automatic_promotions']==0
 for e in r['evidence']:assert pin(e['path'])==e,e
save('selected-records-advisory-validation-v2.json',dict(schema='Theory418SelectedRecordsAdvisoryValidation-v2',status='PASS-ADVISORY',selected=sp,precedence=pp,records=89,late_NS_consumers=late['consumer_test_ordinals'],all_evidence_pins_current=True,whole_binding_closures=0,registered_services=283,native_union=[436,443],root_adjudicated=False,automatic_promotions=0))
print(json.dumps(dict(selected=sp,precedence=pp)))
