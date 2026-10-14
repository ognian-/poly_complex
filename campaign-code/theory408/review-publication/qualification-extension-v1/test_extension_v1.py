"""Bounded detached build and hostile tests; writes only this advisory directory."""
from extend_qualifications_v1 import *
AD='campaign-code/theory408/root/residual-qualification-admission-v1.json'
outputs=build(AD);old=read(OLD_CFG);oldq=json.loads(checked(old['reviewed_frontier']['current_receiver_qualifications']));newq=json.loads(outputs[NEW_Q]);new=json.loads(outputs[NEW_CFG]);amendments=read(PACKET)['amendments']
need([q['record_id']for q in newq['qualifications']]==[q['record_id']for q in oldq['qualifications']],'All26 IDs and order retained')
changed={r['record_id']for r in amendments};untouched=0
for prior,current in zip(oldq['qualifications'],newq['qualifications']):
 if prior['record_id']not in changed:need(current==prior,'Unrelated qualification changed');untouched+=1;continue
 need(current['previous_current_projection']==prior,'Entire prior qualification not retained')
 need(current['current_statement']==prior['current_statement'],'Mathematical statement changed')
 need(current['current_guards'][:len(prior['current_guards'])]==prior['current_guards'],'Prior guard lost')
 need(current['evidence'][:len(prior['evidence'])]==prior['evidence'],'Prior evidence lost')
 need(current['native_execution']is False,'Native authority changed')
need(untouched==18,'Unexpected unaffected qualification count')
for key in('data','data_dependency','runtime_revision','native_composition_extension','current_written_atlas','current_written_grammar','current_written_coordinates','checked_source_services'):
 need(new[key]==old[key],'Unrelated configuration field changed '+key)
base=read(AD);cases=[]
def trial(name,mutate):
 d=copy.deepcopy(base);mutate(d);p=D/('hostile-'+name+'.json');p.write_bytes(encoded(d))
 try:build(str(p.relative_to(R)))
 except(ValueError,KeyError,TypeError)as e:cases.append(dict(name=name,status='rejected',reason=str(e)));return
 raise ValueError('Accepted hostile '+name)
trial('boolean-counter',lambda d:d.update(automatic_promotions=False))
trial('unadjudicated',lambda d:d.update(root_adjudicated=False))
trial('changed-independent-pin',lambda d:d['independent_review'].update(sha256='0'*64))
trial('dropped-consumer',lambda d:d['amendments'].pop())
trial('changed-residual',lambda d:d['amendments'][0].update(retained_residual='all Hodge problems solved'))
trial('native-cast',lambda d:d.update(authority_broadened=True))
trial('guard-loss',lambda d:d['amendments'][0]['current_guard_additions'].clear())
trial('wrong-consumer',lambda d:d['amendments'][0]['qualified_consumer_ref'].update(json_pointer='/records/0'))
fixture=D/'detached-qualifications-v2.json';fixture.write_bytes(outputs[NEW_Q]);cfg=copy.deepcopy(new);cfg['reviewed_frontier']['current_receiver_qualifications']=pin(fixture)
sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier
owner=QualifiedReviewedFrontier(cfg);answers=[]
for amendment in amendments:
 row=owner.query(amendment['record_id'],1)['matches'][0]['record'];prior=next(r for r in oldq['qualifications']if r['record_id']==amendment['record_id'])
 need(row['statement']==prior['current_statement'] and row['remaining_operand']==amendment['retained_residual'],'Current projection failed')
 need('historical_remaining_operand'in row and row['historical_remaining_operand']!=row['remaining_operand'],'Historical/current residual separation lost')
 need(set(amendment['current_guard_additions'])<=set(row['guards']),'Superseded next-test guard missing')
 answers.append(dict(record_id=row['id'],qualified=True,remaining_operand=row['remaining_operand'],old_remaining_operand=row['historical_remaining_operand'],native_ports=row['native_ports'],no_original_record_mutation=True))
need(len(owner.info()['current_qualified_record_ids'])==26,'Required qualification count');owner.close()
result=dict(schema='Theory408ResidualQualificationEngineeringReview-v1',status='PASS-ADVISORY',automatic_promotions=0,implementation=pin(__file__),extension=pin(D/'extend_qualifications_v1.py'),admission=pin(AD),independent_amendments=pin(PACKET),unchanged_qualification_rows=18,cumulative_projection_rows=8,current_qualified_records=26,checked_services_unchanged=237,hostile_cases=cases,detached_current_backend_answers=answers,root_paths_written=False,public_validation_performed=False,mathematics_changed=False,activation_performed=False,required_followup='Root installs and activates v2; actual public suite checks all8 current residuals, all26 qualifications,89 records,18 manual commands and16 service cases.')
(D/'engineering-review-v1.json').write_bytes(encoded(result));print(json.dumps(dict(status='PASS-ADVISORY',qualified_records=26,hostiles=len(cases),detached_queries=len(answers)),sort_keys=True))
