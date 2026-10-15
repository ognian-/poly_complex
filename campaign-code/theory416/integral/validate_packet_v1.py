from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).parent
def load(p):
 p=Path(p);return json.loads(gzip.decompress(p.read_bytes())if str(p).endswith('.gz')else p.read_bytes())
op=load('campaign-code/theory416/root/opening/integral-history-portfolio-v1.json');ob=op['literal_binding_obligations'];ci=op['complete_inputs'];r=load(D/'proposed-records-v1.json')['records'];assert sorted(x['ordinal']for x in r)==op['ordinal_list'];assert all(not x['full_parent_closed']and not x['full_original_predicate_closed']and x['automatic_promotions']==0 for x in r)
lit=load(D/'literal-facet-handoff-v1.json.gz')['rows'];assert sorted(x['current_array_index']for x in lit)==sorted(ob['mandatory_literal_binding_indices']);bind=load(ci['complete_binding_handoff']['path'])['rows'];routing=load(ci['complete_receiver_routing']['path'])['rows'];
for x in lit:
 i=x['current_array_index'];b=bind[i];assert x['binding_index']==b['binding_index'];assert x['all_context_indices']==b['all_context_indices'];assert x['changed_producer_ordinals']==routing[i]['current_changed_producer_test_ordinals'];assert x['original_completion_test']==b.get('original_completion_test');assert not x['full_parent_closed']
peerords={n for a in ob['peer_only_owned_bindings']for n in a['current_producer_test_ordinals']};cons=set(op['ordinal_list'])|peerords
src=load(D/'source-consumer-passes-v1.json')['rows'];originalsrc=load(ci['source_consumer_probes']['path'])['rows'];key=lambda s:(s['source_kind'],str(s['source_id']),s['consumer_test_ordinal']);assert {key(s)for s in src}=={key(s)for s in originalsrc if s['consumer_test_ordinal']in cons};assert all(s['current_source_guard_comparison']and not s['source_theorem_automatically_applied']for s in src)
dis=load(D/'discovery-consumer-probes-v1.json.gz')['rows'];need={(s['discovery_id'],s['consumer_test_ordinal'])for s in op['complete_current_discovery_consumers']};actual={(s['discovery_id'],s['consumer_test_ordinal'])for s in dis};assert need<=actual;assert len(dis)==len(actual)
cache={};mismatches=[];checked=set()
def check(x):
 if isinstance(x,dict):
  if 'path'in x and'sha256'in x and'bytes'in x:
   p=x['path'];key=(p,x['sha256'])
   if key not in checked:
    checked.add(key)
    if p not in cache:
     b=Path(p).read_bytes();cache[p]=(len(b),hashlib.sha256(b).hexdigest())
    if cache[p]!=(x['bytes'],x['sha256']):mismatches.append(dict(path=p,expected=x['sha256'],actual=cache[p][1]))
  for y in x.values():check(y)
 elif isinstance(x,list):
  for y in x:check(y)
for p in D.iterdir():
 if p.name.endswith(('.json','.json.gz'))and p.name!='packet-validation-v1.json':check(load(p))
result=dict(schema='Theory416IntegralPacketValidation-v1',status='PASS'if not mismatches else'PASS-COVERAGE-WITH-PEER-PIN-REFRESH-NEEDED',record_count=len(r),literal_count=len(lit),source_consumer_count=len(src),discovery_consumer_count=len(dis),mandatory_discovery_count=len(need),unique_pinned_versions_checked=len(checked),pin_mismatches=mismatches,root_scoped_record_join_pending=True,automatic_promotions=0)
(D/'packet-validation-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
