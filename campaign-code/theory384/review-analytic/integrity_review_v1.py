from pathlib import Path
import json,gzip,hashlib
P=Path(__file__).resolve().parent;ROOT=P.parents[2];A=P.parent/'analytic'
def load(p):
 p=Path(p);return json.load(gzip.open(p,'rt'))if p.suffix=='.gz'else json.loads(p.read_text())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
seen={};checks=[]
def walk(x):
 if isinstance(x,dict):
  if {'path','sha256','bytes'}<=x.keys():
   p=ROOT/x['path'];key=(str(p),x['sha256'])
   if key not in seen:
    b=p.read_bytes();ok=len(b)==x['bytes']and hashlib.sha256(b).hexdigest()==x['sha256'];assert ok,(str(p),x)
    seen[key]=True;checks.append(dict(path=x['path'],sha256=x['sha256'],pass_check=True))
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for f in ['complete-seal-v1.json','primary-seal-v1.json','callable-contracts-v2.json']:walk(load(A/f))
src=load(A/'source-exposure-v1.json');spans=[]
for r in src['primary']:
 s=r;ref=s['pin'];b=(ROOT/ref['path']).read_bytes();assert hashlib.sha256(b).hexdigest()==ref['sha256'];actual='\n'.join(b.decode().splitlines()[s['start_line']-1:s['end_line']]);assert actual.strip()==s['literal_excerpt'].strip();spans.append(dict(path=ref['path'],start=s['start_line'],end=s['end_line'],exact_excerpt_match=True))
for a in src['literal_actions']:
 for s in a['fresh_literal_source_spans']:
  b=(ROOT/s['path']).read_bytes();assert hashlib.sha256(b).hexdigest()==s['sha256'];actual='\n'.join(b.decode().splitlines()[s['start_line']-1:s['end_line']]);assert actual.strip()==s['literal_excerpt'].strip();spans.append(dict(path=s['path'],start=s['start_line'],end=s['end_line'],inventory_ordinal=a['inventory_ordinal'],exact_excerpt_match=True))
x=load(A/'assigned-payload-v1.json.gz');rows=load(A/'actual-binding-probes-v1.json.gz');current=load(ROOT/'campaign-code/theory383/root/complete-receiver-coverage-v2.json')['rows'];cm={(r['commitment_id'],r['facet_id']):r for r in current}
owned={(r['commitment_id'],r['facet_id'])for r in x['incidences']};got={(r['commitment_id'],r['facet_id'])for r in rows};assert len(rows)==len(got)==len(owned)==953 and owned==got
for r in rows:
 key=(r['commitment_id'],r['facet_id']);assert r['current_root_qualified_receiver']==cm[key];assert r['literal_current_root_residual']==cm[key].get('current_residual');assert r['full_historical_context_refs'];assert not r['independent_experiment_per_binding']
G=load(A/'actual-guard-probe-groups-v1.json');F=load(A/'actual-facet-probes-v1.json');S=load(A/'actual-source-action-probes-v1.json');PP=load(A/'actual-parent-probes-v1.json');assert len(G)==44 and len(F)==258 and len(S)==12 and len(PP)==17
assert {r['inventory_ordinal']for r in S}==set(x['assignment']['owned_source_action_indices']);assert len(x['completed_inputs'])==17
out=dict(status='PASS',sealed_files_verified=checks,literal_primary_source_spans_verified=spans,coverage=dict(bindings=953,facets=258,parents=17,application_families=44,literal_source_actions=12,completed_inputs=17,current_predecessor='Theory383 complete-receiver-coverage-v2',every_literal_current_residual_equal=True,all_bindings_unique=True),automatic_promotions=0)
(P/'integrity-and-coverage-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks),'pins',len(spans),'spans',len(rows),'bindings')
