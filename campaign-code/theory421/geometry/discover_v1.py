from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import json,subprocess,hashlib,datetime
D=Path(__file__).parent
Q=json.load(open(D/'prospective-questions-v1.json'))['questions']
def run(z):
 n,r=z;k,q=r['kind'],r['question'];cmd=['python','apoly/corpus_card_search.py',q,'--limit','4'] if k=='corpus' else ['python','apoly/current_atlas_search_417.py','--config','theory420-search-current-v1.json','query',q,'--reviewed-only','--limit','4'];o=D/f'query-{n:02}-v1.json';e=D/f'query-{n:02}-stderr-v1.txt'
 with o.open('w') as a,e.open('w') as b: c=subprocess.run(cmd,stdout=a,stderr=b)
 return dict(**r,command=cmd,utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),exit=c.returncode,output=str(o),sha256=hashlib.sha256(o.read_bytes()).hexdigest())
with ThreadPoolExecutor(max_workers=3) as x:rows=list(x.map(run,enumerate(Q,1)))
(D/'discovery-query-manifest-v1.json').write_text(json.dumps(dict(schema='Theory421GeometryQueries-v1',rows=rows,automatic_promotions=0),indent=2)+'\n')
print([(r['exit'],r['output']) for r in rows])
