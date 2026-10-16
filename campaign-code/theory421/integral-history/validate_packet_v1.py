from pathlib import Path
import json,gzip,hashlib,datetime
D=Path(__file__).parent;cache={};objects={};digests={};errors=[];refs=0;ptrs=0
def raw(p):
 p=str(Path(p).resolve())
 if p not in cache:cache[p]=Path(p).read_bytes()
 return cache[p]
def load(p):
 p=str(Path(p).resolve())
 if p not in objects:
  b=raw(p);objects[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return objects[p]
def walk(x,loc):
 global refs,ptrs
 if isinstance(x,dict):
  if 'path'in x and 'sha256'in x:
   refs+=1
   try:
    b=raw(x['path']);key=str(Path(x['path']).resolve())
    if key not in digests:digests[key]=hashlib.sha256(b).hexdigest()
    assert digests[key]==x['sha256'],'hash mismatch'
    if 'bytes'in x:assert len(b)==x['bytes'],'size mismatch'
   except Exception as e:errors.append([loc,x['path'],str(e)])
  if 'json_pointer'in x and 'manifest'in x:
   ptrs+=1
   try:
    z=load(x['manifest']['path']);p=x['json_pointer'];assert p==''or p.startswith('/')
    for part in p.split('/')[1:]:
     part=part.replace('~1','/').replace('~0','~');z=z[int(part)]if isinstance(z,list)else z[part]
   except Exception as e:errors.append([loc,x['manifest']['path'],str(e)])
  for k,v in x.items():walk(v,loc+'/'+k)
 elif isinstance(x,list):
  for i,v in enumerate(x):walk(v,loc+'/'+str(i))
p=load(D/'advisory-v1.json');files=[D/'advisory-v1.json',D/'current-producer-comparisons-v1.json',D/'family-receiver-passes-v2.json']+[Path(v['path'])for v in p.values()if isinstance(v,dict)and'path'in v and str(v['path']).endswith(('.json','.gz'))];files +=[Path(r['artifact']['path'])for r in load(D/'check-receipts-v1.json')['rows']]
for f in dict.fromkeys(files):walk(load(f),str(f))
op=load('campaign-code/theory421/root/opening/integral-history-portfolio-v1.json');records=load(D/'proposed-records-v2.json')['records'];lits=load(D/'literal-facet-handoff-v1.json.gz')['rows'];assert sorted(r['ordinal']for r in records)==op['ordinal_list'];assert[r['current_array_index']for r in lits]==op['literal_binding_obligations']['mandatory_literal_binding_indices'];peer=[r for r in lits if r['role']=='historical-owned-peer-only'];assert len(peer)==35;assert all(r['receiver_local_comparisons']and not r['pending_peer_pins']for r in peer)
blind=load(D/'accepted-blind-lead-consumers-v1.json')['rows'];assert sorted(r['consumer_test_ordinal']for r in blind)==[4,16,73,83];assert all(not r['full_original_predicate_closed']for r in blind)
qs=load(D/'new-discovery-candidates-v1.json')['questions'];assert any(q['id']=='t421-q8-order-eight-orientation-beyond-C4-restrictions'for q in qs)
assert all(r['returncode']==0 for r in load(D/'search-execution-v1.json')['receipts'])
report=dict(schema='Theory421IntegralPacketValidation-v1',status='PASS'if not errors else'FAIL',checked_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),json_files_walked=len(set(files)),manifest_occurrences_checked=refs,unique_file_bytes_checked=len(cache),json_pointers_resolved=ptrs,assigned_records=len(records),literal_rows=len(lits),peer_only_rows_joined=len(peer),accepted_blind_consumers=4,new_discoveries=len(qs),actual_bounded_searches=18,errors=errors,root_adjudicated=False,automatic_promotions=0)
(D/'packet-validation-v1.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report));assert not errors
