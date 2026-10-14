"""Independent reconstruction of the final continuity partitions and byte pins."""
from pathlib import Path
from hashlib import sha256
import json,gzip,sys
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D='campaign-code/theory402/';P=str(O.relative_to(R))+'/'
sys.path.insert(0,str(R/D/'closure-extension'))
from whole_binding_closure_v1 import validate_admission,validate_lifecycle,validate_residuals
cache={};checked=set()
def read(p):
 if isinstance(p,dict):check(p);p=p['path']
 if p not in cache:
  b=(R/p).read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return cache[p]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def check(v):
 if isinstance(v,dict):
  if {'path','bytes','sha256'}<=set(v):
   k=tuple(v[x]for x in('path','bytes','sha256'))
   if k not in checked:assert pin(v['path'])=={x:v[x]for x in('path','bytes','sha256')},v['path'];checked.add(k)
  if {'manifest','json_pointer'}<=set(v) and isinstance(v['manifest'],dict) and 'path'in v['manifest']:
   q=v['json_pointer'];assert isinstance(q,str)and(q==''or q.startswith('/'))
   z=read(v['manifest']['path'])
   for part in q[1:].split('/')if q else[]:z=z[int(part)]if isinstance(z,list)else z[part.replace('~1','/').replace('~0','~')]
  for x in v.values():check(x)
 elif isinstance(v,list):
  for x in v:check(x)
p=read(P+'advisory-packet-v1.json');s=read(D+'execution-scope-v1.json');check(p)
assert p['schema']=='Theory402ContinuityFinalAdvisory-v3'and p['status']=='PASS-ADVISORY'
B=read(s['complete_inputs']['current_coverage'])['rows'];C=read(p['complete_binding_supplement']);N=C['rows'];V=read(p['literal_variant_adjudications'])['rows'];oldlife=read(s['local_debt_lifecycle']);newlife=read(p['local_debt_lifecycle']);port=read(p['successor_test_portfolio']);res=read(p['residual_decisions'])
adm=validate_admission(dict(new_whole_binding_closures=p['new_whole_binding_closures'],new_exact_local_discharges=p['new_exact_local_discharges'],binding_completion_admission=p['binding_completion_admission']),p['root_selected'],s['operative_binding_view'],read,check)
closed=set()if adm is None else{(r['commitment_id'],r['facet_id'])for r in adm['completed_bindings']}
validate_lifecycle(oldlife['completed_bindings'],newlife['completed_bindings'],adm)
opening={(r['commitment_id'],r['facet_id'])for r in B};remaining=validate_residuals(res,opening,closed)
assert len(B)==len(N)==2259 and len(opening)==2259 and len({r['facet_id']for r in B})==550
for a,b in zip(B,N):
 for k in('binding_index','commitment_id','facet_id','all_context_indices','original_question','original_completion_test','original_parent_question','original_parent_completion_test'):assert a[k]==b[k],(a['binding_index'],k)
 assert b['facet_closed']==((b['commitment_id'],b['facet_id'])in closed)and not b['broader_parent_closed']and b['automatic_promotions']==0
assert C['active_contexts']==sum(len(r['all_context_indices'])for r in B)==5131
assert C['completed_input_contexts']==176 and C['completed_inputs']==125
active=sum(len(r['all_context_indices'])for r in B if(r['commitment_id'],r['facet_id'])in remaining)
closedctx=sum(len(r['all_context_indices'])for r in B if(r['commitment_id'],r['facet_id'])in closed)
assert active+closedctx==5131 and active+176+closedctx==5307
assert (len(remaining),len({f for _,f in remaining}),active,len(newlife['completed_bindings']),176+closedctx)==(2256,549,5125,128,182)
assert len(closed)==3 and {f for _,f in closed}=={'t367-literal329-sixparameter-unit-obstruction'}
expected={(r['facet_id'],json.dumps(r['original_question'],sort_keys=True)):r['original_question']for r in B}
actual={(r['facet_id'],json.dumps(r['literal_question'],sort_keys=True)):r['literal_question']for r in V}
assert expected==actual and len(V)==588
assert {r['facet_id']for r in V if r['complete_literal_question_answered']}=={f for _,f in closed}
assert read(p['current_parent_passes'])['parents']and len(read(p['current_parent_passes'])['parents'])==63
assert len(read(P+'literal-family-applicability-v1.json')['families'])==36
oldsrc=read(s['complete_inputs']['literal_and_supplemental_sources']);src=read(p['source_followups']);assert src['source_actions']==oldsrc['source_actions']and len(src['source_actions'])==46
assert src['additional_source_followups'][:38]==oldsrc['additional_source_followups']and len(src['additional_source_followups'])==40
assert {r['id']for r in src['additional_source_followups'][38:]}=={'2609.14957v1-conditional-fibre-law','dembele-honda-tate-2023-dieudonne-kernel'}
si=read(D+'continuity-opening/source-obligations-v1.json');sp=read(p['source_consumer_probes'])['rows'];assert {(r['kind'],r['source_id'],r['consumer_test_ordinal'])for r in si['consumer_pairs']}=={(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in sp[:247]}
assert len(sp)==255
DI=read(D+'continuity-opening/discovery-consumers-v1.json.gz');ds=read(p['new_discovery_handoff'])['questions'];ics=read(p['inherited_discovery_complete_consumers'])['rows'];orig={(r['discovery_id'],r['consumer_test_ordinal'])for r in DI['consumer_pairs']};cur={(r['id'],n)for r in ds for n in r['tests']};assert len(orig)==1357 and orig<=cur
assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in ics}==orig and len(ics)==1357
assert len(ds)==len({r['id']for r in ds})and len(ds)>260
assert len(port['tests'])==75 and port['successor_campaign']==403 and port['successor_opened']is False
routing=read(P+'literal-routing-repair-v1.json.gz')['rows'];covered={r['json_pointer']for t in port['tests']for r in t['complete_literal_binding_obligations']}|{r['json_pointer']for r in port['recurrent_search_and_trajectory_literal_obligations']};assert covered=={'/rows/'+str(i)for i,r in enumerate(routing)if(r['commitment_id'],r['facet_id'])in remaining}
assert len(port['recurrent_search_and_trajectory_literal_obligations'])==20
assert set(n for x in read(D+'review-analytic-root/late-af-nine-consumer-passes-v1.json')['rows']for n in[x['ordinal']])=={10,34,35,62,64,67,70,71,74}
for f in O.glob('*-v1.json*'):
 if f.name in('final-structural-validation-v1.json','seal-v1.json'):continue
 check(read(str(f.relative_to(R))))
assert all(f.stat().st_size<100_000_000 for f in O.rglob('*')if f.is_file())
out=dict(schema='Theory402ContinuityIndependentStructuralValidation-v1',status='PASS',opening_bindings=2259,pending_bindings=2256,pending_facets=549,completed_bindings=128,opening_active_contexts=5131,pending_contexts=5125,completed_contexts=182,historical_contexts=5307,literal_variants=588,exact_local_closures=3,broad_parent_closures=0,source_prefixes_exact=True,literal_sources=46,supplemental_sources=40,source_consumer_pairs=255,inherited_discovery_pairs=1357,current_discovery_groups=len(ds),current_discovery_pairs=len(cur),all_successor_pending_bindings_reachable=True,verified_pins=len(checked),individual_files_below100MB=True,mathematical_authority='Structural conservation plus separately pinned independent semantic/receiver reviews; this script does not prove mathematics.',automatic_promotions=0)
f=O/'final-structural-validation-v1.json';b=(json.dumps(out,sort_keys=True,indent=2)+'\n').encode();assert not f.exists()or f.read_bytes()==b;f.write_bytes(b);print(json.dumps(out,indent=2))
