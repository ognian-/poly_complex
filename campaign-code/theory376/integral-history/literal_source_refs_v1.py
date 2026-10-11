"""Resolve every literal pinned source reference before receiver adjudication."""
from pathlib import Path
import json,gzip,hashlib,datetime
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def refs(x):
 if isinstance(x,dict):
  if 'manifest'in x and 'json_pointer'in x:yield x
  for v in x.values():yield from refs(v)
 elif isinstance(x,list):
  for v in x:yield from refs(v)
def anchors(x):
 if isinstance(x,dict):
  if all(k in x for k in ('path','start_line','end_line')):yield x
  for v in x.values():yield from anchors(v)
 elif isinstance(x,list):
  for v in x:yield from anchors(v)
def pointed(x,p):
 for k in p.strip('/').split('/'):
  k=k.replace('~1','/').replace('~0','~');x=x[int(k)] if isinstance(x,list) else x[k]
 return x
actions=json.loads((OUT/'literal-source-actions-v1.json').read_bytes())['source_actions'];rows=[];cache={}
for a in actions:
 literal=a['literal_action'];native=literal.get('full_root_retained_source_action',{}).get('action',literal); selected=[]
 for r in native.get('source_refs',[]):
  name=r['manifest']['path'];p=ROOT/name
  if name not in cache:
   b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==r['manifest']['sha256'];cache[name]=json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
  obj=pointed(cache[name],r['json_pointer']);canonical=json.dumps(obj,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode();assert hashlib.sha256(canonical).hexdigest()==r['canonical_sha256']; selected.append(dict(exact_ref=r,actual_source_mechanism=obj))
 spans=[];seen=set()
 for anchor in anchors([native,selected]):
  key=(anchor['path'],anchor['start_line'],anchor['end_line'])
  if key in seen:continue
  seen.add(key);p=ROOT/anchor['path']
  if not p.is_file():spans.append(dict(anchor=anchor,status='unavailable-primary'));continue
  if p.suffix=='.pdf':spans.append(dict(anchor=anchor,status='PDF-anchor-not-text-premise; remains-debt',actual_pin=pin(p)));continue
  b=p.read_bytes();assert anchor.get('sha256') in (None,hashlib.sha256(b).hexdigest());lines=b.decode().splitlines();lo=anchor['start_line'];hi=anchor['end_line'];text='\n'.join(lines[lo-1:hi]);spans.append(dict(anchor=anchor,actual_pin=pin(p),span=text,span_sha256=hashlib.sha256(text.encode()).hexdigest(),actual_read_utc=datetime.datetime.now(datetime.timezone.utc).isoformat()))
 rows.append(dict(inventory_ordinal=a['inventory_ordinal'],commitment_id=a['commitment_id'],literal_native_source_action=native,resolved_original_source_refs=selected,actual_primary_spans=spans,original_action_closed=False,automatic_promotions=0))
p=OUT/'all22-resolved-original-source-primary-spans-v1.json.gz';assert not p.exists();p.write_bytes(gzip.compress((json.dumps(rows,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode(),mtime=0))
print(json.dumps(dict(actions=len(rows),spans=sum(len(r['actual_primary_spans']) for r in rows),source_refs=sum(len(r['resolved_original_source_refs']) for r in rows),pin=pin(p))))
