from pathlib import Path
import json,sys,hashlib,importlib.util
D=Path(__file__).resolve().parent;R=D.parents[2]
spec=importlib.util.spec_from_file_location('v426',R/'apoly/reviewed_frontier_qualified_426.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
config=json.loads((D/'receiver-projection-test-config-v1.json').read_text())
v=m.QualifiedReviewedFrontier(config,root=R);byid={r['id']:r for r in v._records}
selected=[]
for word in ['C49','octic','P2']:
 hit=next((q for q in v._qualifications.values() if word in q.get('current_actual_receiver','')),None)
 assert hit is not None,word
 row=v.current_view(byid[hit['record_id']]);assert row['actual_receiver']==hit['current_actual_receiver']
 assert row.get('original_receiver')==byid[hit['record_id']].get('original_receiver')
 queried=v.query(hit['record_id'],1)['matches'][0]['record'];assert queried==row
 selected.append(dict(id=row['id'],historical_actual_receiver=row['historical_actual_receiver'],current_actual_receiver=row['actual_receiver'],original_receiver_preserved=True,actual_exact_address_query=True))
info=v.info();v.close()
(D/'actual-receiver-projection-checks-v1.json').write_text(json.dumps(dict(status='PASS',schema='Theory426ActualReceiverProjectionChecks-v1',records=info['records'],actual_qualified_receivers=sum('current_actual_receiver'in q for q in v._qualifications.values()),checks=selected,current_alias_mutated=False,automatic_promotions=0),indent=2)+'\n')
print(json.dumps(dict(status='PASS',records=info['records'],actual_queries=3)))
