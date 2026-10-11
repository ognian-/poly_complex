import json,gzip,hashlib,pathlib,datetime
P=pathlib.Path('campaign-code/theory377/analytic');p=json.loads((P/'full-input-v1.json').read_bytes() if (P/'full-input-v1.json').exists() else gzip.decompress((P/'full-input-v1.json.gz').read_bytes()))
def resolve(r):
 f=pathlib.Path(r.get('manifest',r)['path']);b=f.read_bytes();v=json.loads(gzip.decompress(b) if f.suffix=='.gz' else b)
 for s in r['json_pointer'].strip('/').split('/'):v=v[int(s)] if isinstance(v,list) else v[s.replace('~1','/').replace('~0','~')]
 return v
rows=[]
for s in p['source_actions']:
 a=s['literal_action']['full_root_retained_source_action']['action'];cs=[resolve(r) for r in a.get('source_refs',[])];anchors=a.get('source_anchors',[])
 for c in cs:anchors+=c.get('anchors',[])
 for r in anchors:
  f=pathlib.Path(r['path']);b=f.read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha256'];lines=b.decode().splitlines();text='\n'.join(f'{i+1}: {lines[i]}' for i in range(r['start_line']-1,r['end_line']))
  rows.append(dict(global_ordinal=s['inventory_ordinal'],primary=r,read_timestamp=datetime.datetime.now(datetime.timezone.utc).isoformat(),exact_span=text,read_only=True,new_source_certification=False))
(P/'primary-exposure-v1.json').write_text(json.dumps(rows,indent=2))
print('primary spans',len(rows),'distinct paths',len(set(r['primary']['path'] for r in rows)))
for r in rows:print(r['global_ordinal'],r['primary']['path'],r['primary']['start_line'],r['primary']['end_line'])
