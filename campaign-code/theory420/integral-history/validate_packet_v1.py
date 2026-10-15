from pathlib import Path
import json,gzip,hashlib,datetime,subprocess
D=Path(__file__).parent
cache={};objects={};digests={};errors=[];refs=0;ptrs=0

def raw(p):
 p=str(Path(p).resolve())
 if p not in cache:cache[p]=Path(p).read_bytes()
 return cache[p]
def load(p):
 p=str(Path(p).resolve())
 if p not in objects:
  b=raw(p);objects[p]=json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
 return objects[p]
def pin(p):
 b=Path(p).read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def walk(x,loc):
 global refs,ptrs
 if isinstance(x,dict):
  if 'path' in x and 'sha256' in x:
   refs+=1
   try:
    b=raw(x['path']);key=str(Path(x['path']).resolve())
    if key not in digests:digests[key]=hashlib.sha256(b).hexdigest()
    assert digests[key]==x['sha256'],'hash mismatch'
    if 'bytes' in x:assert len(b)==x['bytes'],'size mismatch'
   except Exception as e:errors.append([loc,x['path'],str(e)])
  if 'json_pointer' in x and 'manifest' in x:
   ptrs+=1
   try:
    z=load(x['manifest']['path']);p=x['json_pointer'];assert p=='' or p.startswith('/')
    for part in p.split('/')[1:]:
     part=part.replace('~1','/').replace('~0','~');z=z[int(part)] if isinstance(z,list) else z[part]
   except Exception as e:errors.append([loc,x['manifest']['path'],str(e)])
  for k,v in x.items():walk(v,loc+'/'+k)
 elif isinstance(x,list):
  for i,v in enumerate(x):walk(v,loc+'/'+str(i))
packet=load(D/'advisory-v1.json')
files=[D/'advisory-v1.json',D/'current-producer-comparisons-v1.json',D/'family-receiver-passes-v1.json',D/'source-selection-pins-v1.json',D/'as3-source-addendum-v1.json',D/'polar-source-addendum-v1.json']
files += [Path(v['path']) for v in packet.values() if isinstance(v,dict) and 'path' in v and str(v['path']).endswith(('.json','.gz'))]
files += [Path(r['artifact']['path']) for r in load(D/'check-receipts-v1.json')['rows']]
for p in dict.fromkeys(files):walk(load(p),str(p))
opening=load('campaign-code/theory420/root/opening/integral-history-portfolio-v1.json')
records=load(D/'proposed-records-v1.json')['records'];lits=load(D/'literal-facet-handoff-v1.json.gz')['rows']
assert sorted(r['ordinal'] for r in records)==opening['ordinal_list']
assert [r['current_array_index'] for r in lits]==opening['literal_binding_obligations']['mandatory_literal_binding_indices']
peerrows=[r for r in lits if r['role']=='historical-owned-peer-only'];assert len(peerrows)==35
assert all(r['receiver_local_comparisons'] and not r['pending_peer_pins'] for r in peerrows)
prod=load(D/'current-producer-comparisons-v1.json')['rows']
assert all(not r['root_adjudicated'] for r in prod)
assert any(r['record']['manifest']['path'].endswith('geometry/proposed-records-v2.json') for r in prod)
assert any(r['record']['manifest']['path'].endswith('root/proposed-records-v2.json') for r in prod)
res=subprocess.run(['python3',str(D/'fair_recorder_v1.py'),str(D/'fair-recorder-changed-request-v1.json')],capture_output=True,text=True)
z=json.loads(res.stdout);assert res.returncode==0 and z['status']=='PASS'
(D/'fair-recorder-public-invocation-v1.json').write_text(res.stdout)
result={'schema':'Theory420IntegralPacketValidation-v1','status':'PASS' if not errors else 'FAIL','checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'json_files_walked':len(set(files)),'manifest_occurrences_checked':refs,'unique_file_bytes_checked':len(cache),'json_pointers_resolved':ptrs,'assigned_records':len(records),'literal_rows':len(lits),'peer_only_rows_joined':len(peerrows),'latest_root_version':2,'latest_geometry_version':2,'latest_analytic_version':1,'public_changed_request':pin(D/'fair-recorder-public-invocation-v1.json'),'running_signed22_process':False,'signed22_scope':'resource-bounded incomplete construction; no homology claim','errors':errors,'root_adjudicated':False,'automatic_promotions':0}
(D/'packet-validation-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['public_changed_request']}));assert not errors
