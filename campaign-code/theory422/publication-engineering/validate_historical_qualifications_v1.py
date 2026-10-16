"""Check the exact prospective historical projection without root writes."""
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
import copy,json,sys
R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
D='campaign-code/theory422/';E=D+'publication-engineering/'
sys.path.insert(0,str(R/E));sys.path.insert(0,str(R/D/'publication-prep'))
from assemble_authorized_inputs_v6 import validate_cumulative_qualification,canonical
@lru_cache(None)
def read(p):return json.loads((R/p).read_bytes())
@lru_cache(None)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def check(r):assert pin(r['path'])=={k:r[k] for k in ('path','bytes','sha256')}
proposal_path=E+'historical-qualification-admission-proposal-v1.json';q=read(proposal_path)
check(q['current_selection']);check(q['current_producer_precedence']);check(q['previous_qualifications'])
old={r['record_id']:r for r in read(q['previous_qualifications']['path'])['qualifications']}
rows=read(q['current_selection']['path'])['records'];current={r['id']:r for r in rows}
assert set(q['mapped_prior_record_ids'])|set(q['untouched_prior_record_ids'])==set(old)
assert not(set(q['mapped_prior_record_ids'])&set(q['untouched_prior_record_ids']))
assert len({r['record_id'] for r in q['qualifications']})==len(q['qualifications'])
virtual=[]
for item in q['qualifications']:
 if item['record_id'] in old:
  adopted=copy.deepcopy(item)
  projection=adopted['current_receiver_projection']
  assert projection['root_admission_required'] is True
  projection.update(root_admission_required=False,root_adjudicated=True)
  assert validate_cumulative_qualification(old[item['record_id']],adopted,read,check)
  row=current[projection['record_id']]
  assert all(g in adopted['current_guards'] for g in row['guards'])
  virtual.append(adopted)
 else:
  row=current[item['record_id']]
  assert item['historical_record_sha256']==sha256(canonical(row)).hexdigest()
  for target,source in [('current_actual_receiver','actual_receiver'),('current_statement','statement'),('current_remaining_operand','remaining_operand'),('current_next_exact_test','next_exact_test'),('current_guards','guards'),('evidence','evidence')]:assert item[target]==row[source]
rejections=[]
first=virtual[0];prior=old[first['record_id']]
for name,mutate in [
 ('prior-guard-loss',lambda x:x['current_guards'].pop(0)),
 ('old-statement-rewrite',lambda x:x.update(current_statement='Changed old evidence')),
 ('wrong-current-residual',lambda x:x.update(current_remaining_operand='Missing all24 odd forms')),
 ('false-native-authority',lambda x:x.update(native_execution=True)),
 ('wrong-ancestry-terminal',lambda x:x['current_receiver_projection']['ancestor_chain'].pop()),
 ('unadmitted-projection',lambda x:x['current_receiver_projection'].update(root_adjudicated=False))]:
 bad=copy.deepcopy(first);mutate(bad)
 try:validate_cumulative_qualification(prior,bad,read,check)
 except (ValueError,AssertionError):rejections.append(name)
 else:raise AssertionError('Hostile projection accepted: '+name)
report=dict(schema='Theory422HistoricalQualificationProposalValidation-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,proposal=pin(proposal_path),selected_records=q['current_selection'],current_producer_precedence=q['current_producer_precedence'],prior_count=len(old),cumulative_updates=len(virtual),untouched_prior=len(q['untouched_prior_record_ids']),new_current_records=len(current),expected_final_count=len(old)+len(current),all_prior_objects_guards_and_evidence_preserved=True,exact_current_fields_and_guards_preserved=True,virtual_root_adoption_only=True,root_must_explicitly_adopt_projections=True,hostile_rejections=rejections,mathematical_execution_credit=0,source_execution_credit=0,authoritative_paths_written=[])
target=R/E/'historical-qualification-validation-v1.json';raw=(json.dumps(report,sort_keys=True,indent=2)+'\n').encode();assert not target.exists() or target.read_bytes()==raw
target.write_bytes(raw);print(json.dumps(report,indent=2))
