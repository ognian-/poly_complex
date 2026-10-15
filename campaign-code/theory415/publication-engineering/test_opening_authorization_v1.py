"""Targeted guards for the changed same-goal/actual-clean predecessor transition."""
from pathlib import Path
from tempfile import TemporaryDirectory
import copy,json
from prepare_baseline_advisory_v1 import proposal,R
D=Path(__file__).resolve().parent
COMMIT='2b853d8aef25d522f9d224df51fee018d18729b2'
def args():return [COMMIT,'campaign-code/theory415/root/goal-opening-v1.json','campaign-code/theory415/root/baseline-observation-v1.json','campaign-code/theory415/root/predecessor-current-pointer-v1.json','planning/after-theory414/scope-v1.json']
base=proposal(*args());assert base['baseline']['campaign_index']==2 and base['baseline']['same_active_enclosing_goal']
rows=[]
with TemporaryDirectory(prefix='authorization-test-',dir=D) as tmp:
 for label,field,value in [('completed-goal','status','complete'),('new-goal','createdAt',0),('different-objective','objective','different'),('different-thread','threadId','different')]:
  d=json.loads((R/args()[1]).read_bytes());d['goal'][field]=value
  p=Path(tmp)/(label+'.json');p.write_text(json.dumps(d));a=args();a[1]=str(p.relative_to(R))
  try:proposal(*a)
  except ValueError as e: rows.append(dict(control=label,rejected=True,reason=str(e)))
  else:raise AssertionError('Accepted '+label)
 for label,field,value in [('not-clean','clean_at_campaign_baseline_inspection',False),('different-remote','live_remote_head','0'*40)]:
  d=json.loads((R/args()[2]).read_bytes());d[field]=value;p=Path(tmp)/(label+'.json');p.write_text(json.dumps(d));a=args();a[2]=str(p.relative_to(R))
  try:proposal(*a)
  except ValueError as e:rows.append(dict(control=label,rejected=True,reason=str(e)))
  else:raise AssertionError('Accepted '+label)
print(json.dumps(dict(schema='Theory415OpeningAuthorizationTests-v1',status='PASS',same_active_goal_positive=True,hostile_controls=rows,mathematical_execution_credit=0,source_execution_credit=0,automatic_promotions=0),sort_keys=True,indent=2))
