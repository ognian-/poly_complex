"""Read-only published433 operand map; no research receipts or authority changes."""
import json,sys,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'campaign-code/theory433/publication-engineering'))
from materialize_successor_v1 import materialize_tests

def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def lane(r):
 i=r['id']
 if 'exact-ID' in i or 'trajectory' in i:return 'source-trajectory'
 if i.startswith('t433-integral'):return 'integral-group-original'
 if i.startswith('t433-analytic'):return 'analysis'
 return 'geometry'
def main():
 scopepath='planning/after-theory433/scope-v2.json';scope=json.loads((ROOT/scopepath).read_text())
 portfolio=scope['current_execution_test_portfolio'];assert pin(portfolio['path'])==portfolio
 tests=materialize_tests(json.loads((ROOT/portfolio['path']).read_text()))
 rp='atlas-deltas/theory433/reviewed-records-v1.json';records=json.loads((ROOT/rp).read_text())['records']
 rows=[]
 for t in tests:
  rs=[r for r in records if t['ordinal'] in r['consumer_test_ordinals']]
  assert rs
  lanes=sorted({lane(r) for r in rs});assert len(lanes)==1,(t['ordinal'],lanes)
  rows.append(dict(ordinal=t['ordinal'],proposed_execution_lane=lanes[0],published_records=[r['id'] for r in rs],published_evidence=list({p['path']:p for r in rs for p in r['evidence']}.values()),actual_receiver=t.get('actual_receiver'),current_statement=t.get('current_statement'),remaining_operand=t.get('remaining_operand'),next_exact_test=t.get('next_exact_test'),all_uncompleted_facets_retained=True,exact_current_portfolio=portfolio,exact_current_occurrence='/test_occurrences/'+str(t['ordinal']-1)))
 out=dict(schema='Theory434PublishedOperandPlanningMap-v1',authority='Read-only planning map from in-house published433; zero actual434 passes or new conclusions.',automatic_promotions=0,scope=pin(scopepath),portfolio=portfolio,records=pin(rp),mandatory_successor_addenda=scope['mandatory_successor_addenda'],lane_ordinals={l:[r['ordinal'] for r in rows if r['proposed_execution_lane']==l] for l in sorted({r['proposed_execution_lane'] for r in rows})},tests=rows)
 assert [r['ordinal'] for r in rows]==list(range(1,90))
 (OWN/'current-operands-v1.json').write_text(json.dumps(out,indent=2)+'\n')
 print(json.dumps(dict(tests=len(rows),lane_ordinals=out['lane_ordinals'],bytes=(OWN/'current-operands-v1.json').stat().st_size),indent=2))
if __name__=='__main__':main()
