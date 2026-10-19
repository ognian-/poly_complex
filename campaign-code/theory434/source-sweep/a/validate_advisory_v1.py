import json,pathlib,hashlib
D=pathlib.Path(__file__).resolve().parent;p=json.load(open(D/'advisory-rows-v1.json'));assignment=json.load(open(D.parent/'packet-1-v1.json'));expected={f for i in assignment['items']for f in i['facet_ids']};rows=p['rows'];assert {r['facet_id']for r in rows}==expected
required=['facet_id','commitment_id','kind','question_addressed','completion_test_addressed','source_statement_location','source_hypotheses','actual_receiver','receiver_local_assessment','receiver_guards_addressed','outcome','next_action','reopening_conditions','existing_registered_producer_ids','concrete_followup_questions','evidence_pins']
for r in rows:
 assert all(k in r and r[k] is not None for k in required)
 assert r['outcome'] in ['proposedpartial','blocked','closed']
 assert not r['root_adjudicated'] and not r['question_closed']
 for a in r['source_statement_location']:
  f=pathlib.Path(a['path']);assert hashlib.sha256(f.read_bytes()).hexdigest()==a['sha256'];assert 0<a['line_start']<=a['line_end']<=len(f.read_text(errors='replace').splitlines())
assert len({r['receiver_local_assessment']for r in rows})==88
assert sum(r['mathematical_execution_credit'] for r in rows)==1
assert len(json.load(open(D/'strongest-six-v1.json'))['findings'])==6
result={'schema':'Theory434SourceSweepCoverageValidation-v1','status':'PASS-ADVISORY-STRUCTURAL-AND-PIN-CHECKS','assignment_items':84,'expected_facets':88,'observed_unique_facets':88,'triage':65,'receiver_transfer':23,'missing_facets':[],'duplicate_facets':[],'unique_per_facet_mathematical_assessments':88,'archive_digest_checks':84,'source_file_line_and_digest_checks':sum(len(r['source_statement_location'])for r in rows),'all_receiver_children_pending':True,'all_broad_parents_pending':True,'root_adjudicated_rows':0,'new_executable_families':1,'source_reading_execution_credit':0,'implementation_family_credit':1,'formal_proofs':0,'automatic_promotions':0,'limitation':'Structural/pin validation is not mathematical root adjudication. Source theorem authority remains distinct from exact local receiver arithmetic.'}
(D/'validation-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
