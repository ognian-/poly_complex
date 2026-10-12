from pathlib import Path
import json,subprocess,datetime,gzip,hashlib
D=Path(__file__).resolve().parent
q=json.load(open(D/'before-construction-question-freeze-v1.json'))['questions'];rows=[]
for x in q:
 for tool,args in [('atlas',['apoly/current_atlas_search.py','query',x['id'].replace('-',' '),'--reviewed-only','--limit','5']),('corpus',['apoly/corpus_card_search.py',x['id'].replace('-',' '),'--limit','4'])]:
  cmd=['./campaign-code/theory361/run-python.sh']+args;p=subprocess.run(cmd,text=True,capture_output=True,timeout=90)
  rows.append(dict(question=x['id'],tool=tool,command=cmd,utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),exit=p.returncode,stdout=p.stdout,stderr=p.stderr));print(x['id'],tool,p.returncode,flush=True)
(D/'prospective-search-v1.json').write_text(json.dumps(rows,indent=2))
old=json.load(gzip.open('campaign-code/theory385/integral-history/source-exact-reads-v1.json.gz','rt'));out=[]
for a in old:
 spans=[]
 for s in a['spans']:
  p=Path(s['path']);b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==s['sha256'];spans.append({k:v for k,v in s.items()if k!='text'}|dict(text='\n'.join(b.decode().splitlines()[s['start_line']-1:s['end_line']])))
 out.append(dict(ordinal=a['ordinal'],commitment_id=a['commitment_id'],spans=spans))
(D/'source-exact-reads-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0))
print('searches',len(rows),'source actions',len(out))
