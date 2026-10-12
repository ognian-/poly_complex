from pathlib import Path
import json,gzip,hashlib,datetime
D=Path(__file__).parent; prior=json.load(gzip.open('campaign-code/theory387/integral-history/source-exact-reads-v1.json.gz','rt'));out=[]
for row in prior:
 spans=[]
 for s in row['spans']:
  p=Path(s['path']);lines=p.read_text().splitlines();raw=p.read_bytes();spans.append({**s,'text':'\n'.join(lines[s['start_line']-1:s['end_line']]),'sha256':hashlib.sha256(raw).hexdigest(),'fresh_read_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
 out.append({'ordinal':row['ordinal'],'commitment_id':row['commitment_id'],'spans':spans})
(D/'source-exact-reads-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0))
for r in out:print(r['ordinal'],r['commitment_id'],[(s['path'],s['start_line'],s['end_line'])for s in r['spans']])
