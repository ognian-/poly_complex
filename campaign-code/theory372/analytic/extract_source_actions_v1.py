import gzip,json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
x=json.load(gzip.open(O/'full-assignment-resolved-v1.json.gz','rt'));cache={}
def resolve(r):
 p=ROOT/r['manifest']['path'];b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==r['manifest']['sha256']
 if p not in cache:cache[p]=json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
 z=cache[p]
 for k in r['json_pointer'].split('/')[1:]:
  k=k.replace('~1','/').replace('~0','~');z=z[int(k)] if isinstance(z,list) else z[k]
 cb=json.dumps(z,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode();assert hashlib.sha256(cb).hexdigest()==r['canonical_sha256'];return z
out=[]
for i,s in enumerate(x['source_actions']):
 a=s['literal_action']['full_root_retained_source_action']['action'];refs=s['literal_action']['selected_candidate_refs'];cards=[resolve(r) for r in refs];anchors=a.get('source_anchors',[])+[v for c in cards for v in c.get('anchors',[])];ranges=[]
 for t in anchors:
  p=(ROOT/t['path']).resolve();b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==t['sha256'];ls=b.decode().splitlines();ranges.append(dict(anchor=t,literal_text='\n'.join(ls[t['start_line']-1:t['end_line']]),source_file_bytes=len(b)))
 out.append(dict(local_ordinal=i,parent=s['commitment_id'],literal_action=a,full_selected_cards=cards,literal_primary_ranges=ranges))
(O/'source-actions-primary-extracts-v1.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
for r in out:
 print('ACTION',r['local_ordinal'],r['parent']);print([(c.get('paper_id'),c.get('mechanism_id'),c.get('guards')) for c in r['full_selected_cards']]);print([(v['anchor']['path'],v['anchor']['start_line'],v['anchor']['end_line']) for v in r['literal_primary_ranges']])
