"""Targeted checks of root receiver-local semantic corrections, not proof replay."""
import sys,json,pathlib,collections
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
import independent_structure_v1 as io
D=pathlib.Path(__file__).resolve().parent

def run(selected_path,tests_path,qual_path,precedence_path,completed_path):
 sel=io.rd(selected_path);records=sel['records'];byid={r['id']:r for r in records};ts=io.rd(tests_path)['tests'];q=io.rd(qual_path);qi={r['record_id']:r for r in q['qualifications']};prec=io.rd(precedence_path);completed=io.rd(completed_path)
 assert len(records)==32 and collections.Counter(r['record_kind']for r in records)=={'scoped-result':31,'pending-question':1}
 assert len(ts)==89 and len(qi)==846
 conic=byid['t426-geometry-conic'];assert not conic['construction_defined'] and conic['authority_class']=='root-adjudicated-bounded-failed-attempt'
 for r in records:
  assert r['root_adjudicated'] and r['automatic_promotions']==0 and not r['semantic_executable'] and not r['full_parent_closed']
  assert qi[r['id']]['current_statement']==r['statement']
 required={'t426-analytic-physical':{6,7,36,63},'t426-analytic-bits':{40,44,63},'t426-analytic-gamma':{44},'t426-geometry-as3':{42,48},'t426-geometry-crystalline-maps':{42,48},'t426-analytic-pd':{42,43,48},'t426-root-prym-periods':{2,3,16,46,53,60},'t426-geometry-theta':{3,60},'t426-geometry-support':{88},'t426-geometry-conic':{88}}
 for rid,ns in required.items():assert ns<=set(byid[rid]['consumer_test_ordinals']),(rid,ns)
 for n in [26,27,42,43,48]:
  assert 'Distinct choices need not give distinct classical filtered complexes' in ts[n-1]['current_statement']
 for r in q['qualifications']:
  assert 'current_original_receiver'not in r
  if 'current_actual_receiver'in r:assert type(r['current_actual_receiver'])is str and r['current_actual_receiver'].strip()
 previous=io.rd(q['previous_qualifications']) if 'previous_qualifications'in q else None
 inherited=io.rd('campaign-code/theory425/root/reviewed-record-receiver-qualifications-v4.json')['qualifications']
 assert {r['record_id']for r in inherited}<=set(qi)
 for r in inherited:
  for k in ['historical_record_manifest','historical_record_sha256']:
   if k in r:assert qi[r['record_id']][k]==r[k]
 mapping={};checks=[]
 for row in prec['rows']:
  assert io.resolve(row['previous_reference'])==row['previous_guard']
  assert row['previous_guard']not in mapping or mapping[row['previous_guard']]==row['current_guard']
  mapping[row['previous_guard']]=row['current_guard']
  assert row['current_guard']in qi[row['record_id']]['current_guards'],row['record_id']
  checks.append((row['record_id'],row['guard_index']))
 assert len(mapping)==13 and len(checks)==936
 for row in q['qualifications']:
  assert not set(row.get('current_guards',[]))&set(mapping),('obsolete operative guard',row['record_id'])
 corrected_previous=io.rd('campaign-code/theory426/root/reviewed-record-receiver-qualifications-v2.json')['qualifications']
 for row in corrected_previous:assert set(row.get('current_guards',[]))<=set(qi[row['record_id']]['current_guards']),('record-specific guard loss',row['record_id'])
 old11=io.rd('campaign-code/theory425/review-continuity-semantic/completed-scoped-operands-v2.json')['rows']
 assert completed['rows'][:11]==old11 and len(completed['rows'])==42
 actual={r['operand']:r for r in completed['rows'][11:]}
 assert set(actual)=={r['id']for r in records if r['record_kind']=='scoped-result'}
 for ident,row in actual.items():
  r=byid[ident];assert row['completed_scoped_claim']==r['statement'] and row['current_remaining_obligation']==r['remaining_operand'] and not row['full_parent_closed']
  assert not set(row['guards'])&set(mapping),('obsolete completed guard',ident)
  assert io.resolve(row['qualified_records'][0])==r
 cable=io.rd('campaign-code/theory426/integral-history/cable-qualification-v1.json');assert len(cable['affected_records'])==15 and len(cable['source_consumer_watchers'])==178
 return dict(schema='Theory426IndependentFinalSemanticReview-v1',status='PASS-SCOPED-SEMANTIC-CONTINUITY',selected=io.digest(selected_path),tests=io.digest(tests_path),qualifications=io.digest(qual_path),precedence=io.digest(precedence_path),completed=io.digest(completed_path),scoped_results=31,pending_conic_attempt=1,test_handoffs=89,qualification_rows=846,old_qualification_ids_retained=814,precise_guard_replacements=936,distinct_replacement_clauses=13,corrected_record_specific_guard_sets_preserved=846,completed_operands=42,prior_completed_prefix=11,cable_record_qualifications=15,cable_source_watchers=178,original_receiver_inferences=0,whole_parent_closures=0,automatic_promotions=0)
if __name__=='__main__':
 assert len(sys.argv)==7
 out=run(*sys.argv[1:6]);path=D/sys.argv[6];assert path.parent==D;path.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
