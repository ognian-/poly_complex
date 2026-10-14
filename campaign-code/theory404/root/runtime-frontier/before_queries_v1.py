from pathlib import Path
import json,subprocess,hashlib
D=Path(__file__).parent
queries=['Theory294 Theory296 octic quartic annihilator reconstruction','conic Poincare eight sections sixteen signed products','original Pham Gauss Manin period marking','semiregularity nonzero kernel Picard twists','Cayley Menger Work2 cubical cup products','Cantor Haar exhausting AF conditional expectations']
rows=[]
for i,q in enumerate(queries,1):
 cmd=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config','theory403-search-current-v1.json','query',q,'--reviewed-only','--limit','4']
 p=subprocess.run(cmd,capture_output=True,text=True);assert p.returncode==0,p.stderr
 f=D/f'before-{i}-v1.json';f.write_text(p.stdout);j=json.loads(p.stdout)['result']['reviewed_frontier'];rows.append(dict(query=q,command=cmd,output=dict(path=str(f),bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()),top_ids=[r['id']for r in j['matches']],eligible=j['eligible_records'],native_execution=False))
(D/'before-probes-v1.json').write_text(json.dumps(dict(schema='Theory404PrepublicationRetrieval-v1',automatic_promotions=0,rows=rows,boundary='Written lexical retrieval before Theory404 publication; allguardedoldresults are retained. No native action or mathematical admission.'),indent=2)+'\n');print('PASS six frozen beforequeries')
