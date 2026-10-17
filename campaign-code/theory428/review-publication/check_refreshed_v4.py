"""Review only the v3-to-v4 publication refresh; no mathematical replay."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;B=R/'campaign-code/theory428/publication-engineering'
def pin(p):
 if not isinstance(p,Path):p=R/p
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_text())if type(p)is str else json.loads(p.read_text())
def checked(p):
 assert pin(p['path'])=={k:p[k]for k in ['path','bytes','sha256']},p
 return read(p['path'])
old=read(B/'root-inputs-v3/selected-records-input.json');new=read(B/'root-inputs-v4/selected-records-input.json')
services=read(B/'service-inputs-v2/candidate-service-contracts.json')['services'];serviceids={r['id']for r in services};linked={};changes=[]
assert [r['id']for r in old['records']]==[r['id']for r in new['records']]
for a,b in zip(old['records'],new['records']):
 keys={k for k in set(a)|set(b)if a.get(k)!=b.get(k)}
 assert keys<= {'callable_services'},(a['id'],keys)
 if keys:
  ids=b['callable_services'];assert ids and len(ids)==len(set(ids))and set(ids)<=serviceids
  linked[b['id']]=ids;changes.append(b['id'])
assert len(changes)==15 and {x for v in linked.values()for x in v}==serviceids and len(serviceids)==14
oldtests=read(B/'root-inputs-v3/current-test-decisions.json')['tests'];newtests=read(B/'root-inputs-v4/current-test-decisions.json')['tests'];assert len(newtests)==89
for a,b in zip(oldtests,newtests):
 for k in ['ordinal','current_statement','actual_receiver','remaining_operand','next_exact_test','current_guards','inherited_original_test_record','exact_original_question']:
  assert a[k]==b[k],(b['ordinal'],k)
oldcomp=read(B/'root-inputs-v3/completed-scoped-operands.json')['rows'];newcomp=read(B/'root-inputs-v4/completed-scoped-operands.json')['rows'];assert len(newcomp)==110 and oldcomp[:75]==newcomp[:75]
for a,b in zip(oldcomp[75:],newcomp[75:]):
 assert {k:v for k,v in a.items()if k!='qualified_records'}=={k:v for k,v in b.items()if k!='qualified_records'}
oldq=read(B/'root-inputs-v3/reviewed-record-receiver-qualifications.json')['qualifications'];newq=read(B/'root-inputs-v4/reviewed-record-receiver-qualifications.json')['qualifications'];assert len(newq)==914
for a,b in zip(oldq,newq):
 for k in ['record_id','current_statement','current_actual_receiver','current_guards','current_remaining_operand','current_next_exact_test','current_local_status','completed_local_bindings','prior_exact_qualification']:
  assert a.get(k)==b.get(k),(b['record_id'],k)
source=read(B/'source-inputs-v3/source-normalization-report.json');assert source['selected_records']==pin(B/'root-inputs-v4/selected-records-input.json')
sourceapp=checked(source['applications']);oldapp=read(B/'source-inputs-v2/source-application-updates.json');assert sourceapp['rows']==oldapp['rows'] and len(sourceapp['rows'])==26
byid={r['id']:r for r in new['records']}
for a in sourceapp['rows']:
 assert a['consumer_test_ordinals']==sorted({n for i in a['record_ids']for n in byid[i]['consumer_test_ordinals']})
 assert a['canonical_receiver_families']==sorted({byid[i]['canonical_family_id']for i in a['record_ids']})
 assert a['per_consumer_execution_credit']==0
qa=read(B/'final-inputs-v3/new-discovery-questions.json');qb=read(B/'final-inputs-v4/new-discovery-questions.json');assert qa['questions']==qb['questions'] and len(qb['questions'])==47
ad=checked(qb['question_normalization_admission']);assert ad['root_normalization_report']==pin(B/'root-inputs-v4/normalization-report.json')
assembly=read(B/'assembled-v4/assembly-report.json');assert pin(B/'assembled-v4/assembly-report.json')['sha256']=='f4fe17d388acb38ae0238e51a71bd5761eab102021796d6ce76f246430cc9893'
assert assembly['counts']==read(B/'assembled-v3/assembly-report.json')['counts']and not assembly['blockers']
candidate=checked(assembly['input_manifest']);assert candidate['root_selection']==source['selected_records'];assert candidate['extras']['discovery']==[pin(B/'final-inputs-v4/new-discovery-questions.json')];assert candidate['extras']['source']==[source['applications']]
assert candidate['current_reviewed_record_qualifications']==pin(B/'root-inputs-v4/reviewed-record-receiver-qualifications.json')and candidate['current_completed_scoped_operands']==pin(B/'root-inputs-v4/completed-scoped-operands.json')
for p in assembly['outputs'].values():
 assert pin(p['path'])==p
report=dict(schema='Theory428PublicationRefreshReview-v4',status='PASS-BOUNDED-ADVISORY',automatic_promotions=0,root_adjudicated=False,prior_review=pin(D/'advisory-review-v1.json'),implementation=pin(Path(__file__)),reviewed_stage={k:pin(B/v)for k,v in {'root':'root-inputs-v4/normalization-report.json','source':'source-inputs-v3/source-normalization-report.json','questions':'final-inputs-v4/new-discovery-questions.json','assembly':'assembled-v4/assembly-report.json'}.items()},only_record_changes=linked,all14_service_ids_bound=True,all89_test_semantics_and_original_references_unchanged=True,all110_completed_semantics_preserved=True,exact75_completed_prefix_preserved=True,all914_qualification_semantics_and_prior_links_preserved=True,all26_source_applications_exactly_unchanged=True,all47_question_rows_exactly_unchanged=True,all_assembly_output_pins_verified=True,assembly_counts=assembly['counts'],no_mathematical_differences=True,no_execution_replayed=True,effort=dict(additional_substantive_minutes_estimate=2,protected_paper_execution_minutes=0,uncertainty='50percent, uninstrumented'),pending=['Actual root publication/closure stages and public runtime/configuration smoke remain separate.'])
(D/'refresh-addendum-v1.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(pin(D/'refresh-addendum-v1.json')))
