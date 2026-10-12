from pathlib import Path
import json,gzip,hashlib,subprocess,datetime
D=Path(__file__).resolve().parent
qs=json.load(open(D/'before-construction-question-freeze-v1.json'))['questions'];out=[]
for q in qs:
 cmd=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','query',q['search_terms'],'--reviewed-only','--limit','6'];p=subprocess.run(cmd,capture_output=True,text=True)
 out.append(dict(question_id=q['id'],query=q['search_terms'],command=cmd,exit=p.returncode,stdout=p.stdout,stderr=p.stderr,executed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat()));print(q['id'],p.returncode,flush=True)
(D/'prospective-actual-searches-v1.json').write_text(json.dumps(out,indent=2))
old=json.load(gzip.open('campaign-code/theory382/integral-history/source-reread-v1.json.gz','rt'));rows=[]
for a in old:
 spans=[]
 for s in a['spans']:
  p=Path(s['path']);raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==s['sha256'];text='\n'.join(raw.decode().splitlines()[s['start_line']-1:s['end_line']]);spans.append({**s,'text':text,'fresh_read_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
 rows.append(dict(ordinal=a['ordinal'],commitment_id=a['commitment_id'],spans=spans,old_outcome_not_inherited=True))
(D/'source-reread-v1.json.gz').write_bytes(gzip.compress(json.dumps(rows,sort_keys=True).encode(),mtime=0))
print('literal action source reads',len(rows))
