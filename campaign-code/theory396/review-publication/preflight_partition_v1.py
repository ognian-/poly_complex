"""Fresh independent primary partition check before final root publication."""
from pathlib import Path
from hashlib import sha256
import gzip,json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
pins={}
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 if isinstance(p,dict):
  q=pin(p['path']);assert q==p
 else:q=pin(p)
 pins[q['path']]=q;b=(R/q['path']).read_bytes();return json.loads(gzip.decompress(b)if q['path'].endswith('.gz')else b)
s=read('campaign-code/theory396/execution-scope-v1.json');opening=read(s['operative_binding_view']);life=read(s['local_debt_lifecycle']);a=read('campaign-code/theory396/continuity-review/advisory-packet-v1.json');sup=read(a['complete_binding_supplement']);probes=read(a['current_binding_probes']);parents=read(a['current_parent_passes'])
completed={(r['commitment_id'],r['facet_id'])for r in life['completed_bindings']};historic=set(map(tuple,opening['all_historical_pairs']));operative=set(map(tuple,opening['operative_pairs']))
assert len(completed)==94 and len(operative)==2290 and operative==historic-completed
assert {r['commitment_id']for r in parents['parents']}=={c for c,f in historic}==set(s['carried_commitment_ids']) and len(s['carried_commitment_ids'])==63
for packet in [sup,probes]:
 rows=packet['rows'];pairs=[(r['commitment_id'],r['facet_id'])for r in rows];assert len(pairs)==len(set(pairs))==2290 and set(pairs)==operative
 assert all(r['automatic_promotions']==0 and not r['independent_experiment_per_binding']for r in rows)
assert len({r['facet_id']for r in sup['rows']})==556
assert len(set(n for r in sup['rows']for n in r['all_context_indices']))==5213
assert all(not r['broader_parent_closed']and not r['facet_closed']for r in sup['rows'])
assert all(not r['whole_binding_closed']for r in probes['rows'])
assert sum(len(r['literal_subclause_probes'])for r in probes['rows'])==3311
out=dict(schema='Theory396IndependentPrimaryPartitionPreflight-v1',status='PASS-PARTITION-ONLY',automatic_promotions=0,parents=63,facets=556,operative_bindings=2290,completed_inputs=94,active_contexts=5213,historical_contexts=5307,literal_subclause_probes=3311,new_whole_binding_closures=0,independent_binding_experiment_claims=0,inputs=list(pins.values()),implementation=pin(__file__),authority='Fresh independent structural conservation check of the sealed primary continuity v1, while final current guard qualifications are pending. Does not admit mathematical clauses or replace the required final root partition review.')
(D/'partition-preflight-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS 2290 operative, 94 completed, 63 parents, 3311 clauses')
