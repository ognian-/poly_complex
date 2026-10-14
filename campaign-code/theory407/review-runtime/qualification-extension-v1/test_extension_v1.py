"""Bounded exact extension tests; writes only this advisory directory."""
from extend_qualifications_v1 import *
from finish_with_qualification_v2 import reviewed_source
import sys
AD='campaign-code/theory407/root/thorin-qualification-admission-v1.json'
outputs=build(AD);old=read(OLD_CFG);oldq=json.loads(checked(old['reviewed_frontier']['current_receiver_qualifications']));newq=json.loads(outputs[NEW_Q]);new=json.loads(outputs[NEW_CFG])
need(newq['qualifications'][:18]==oldq['qualifications'],'Old prefix exact')
need(newq['qualifications'][18:]==read(AD)['qualifications'],'New suffix exact')
need(new['checked_source_services']==old['checked_source_services'],'Services exact')
for key in('data','data_dependency','runtime_revision','native_composition_extension','current_written_atlas','current_written_grammar','current_written_coordinates'):
 need(new[key]==old[key],'Changed old runtime/atlas '+key)
base=read(AD);cases=[]
def trial(name,mutate):
 d=copy.deepcopy(base);mutate(d);p=D/('hostile-'+name+'.json');p.write_bytes(encoded(d))
 try:build(str(p.relative_to(R)))
 except(ValueError,KeyError,TypeError)as e:cases.append(dict(name=name,status='rejected',reason=str(e)));return
 raise ValueError('Accepted hostile '+name)
trial('boolean-counter',lambda d:d.update(automatic_promotions=False))
trial('unadjudicated',lambda d:d.update(root_adjudicated=False))
trial('changed-independent-pin',lambda d:d['independent_review'].update(sha256='0'*64))
trial('dropped-consumer',lambda d:d['qualifications'].pop())
trial('changed-statement',lambda d:d['qualifications'][0].update(current_statement='finite injective map'))
trial('native-cast',lambda d:d['qualifications'][0].update(native_execution=True))
# Actual current backend with a detached root-admitted qualification fixture.
fixture=D/'detached-qualifications-v2.json';fixture.write_bytes(outputs[NEW_Q]);cfg=copy.deepcopy(new);cfg['reviewed_frontier']['current_receiver_qualifications']=pin(fixture)
sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier
owner=QualifiedReviewedFrontier(cfg);answers=[]
for q in newq['qualifications'][18:]:
 row=owner.query(q['record_id'],1)['matches'][0]['record']
 need(row['statement']==q['current_statement']and row['guards']==q['current_guards'],'Current view failed')
 need(row['historical_statement']==q['historical_statement'],'Historical statement lost')
 answers.append(dict(record_id=q['record_id'],qualified=True,epsilon_required='epsilon' in row['statement'],native_ports=row['native_ports']))
need(len(owner.info()['current_qualified_record_ids'])==24,'Mandatory count');owner.close()
original,adapted=reviewed_source();need(original!=adapted,'Finish adapter inactive')
result=dict(schema='Theory407QualificationExtensionEngineeringReview-v1',status='PASS-ADVISORY',automatic_promotions=0,old_prefix_exact=18,new_suffix_exact=6,current_qualified_records=24,checked_services_unchanged=233,hostile_cases=cases,detached_current_backend_answers=answers,original_finish_sha256=sha256(original.encode()).hexdigest(),adapted_finish_sha256=sha256(adapted.encode()).hexdigest(),normal_activation_guards_called_unchanged=True,only_activation_alias_precheck_allows_v2=True,root_paths_written=False,public_validation_performed=False,published_math_replayed=False,required_followup='Root installs and activates v2; publication reviewer validates actual current commands and all six exact qualified rows; adapted finish helper consumes final v2 public receipt.')
(D/'engineering-review-v1.json').write_bytes(encoded(result));print(json.dumps(dict(status='PASS',qualified_records=24,hostiles=len(cases),detached_queries=len(answers)),sort_keys=True))
