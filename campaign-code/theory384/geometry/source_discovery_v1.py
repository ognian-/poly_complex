import json,pathlib,subprocess,hashlib
P=pathlib.Path(__file__).parent;F=json.load(open(P/'before-search-v1.json'));rows=[]
for i,q in enumerate(F['tests']):
 cmd=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','query',q['experiment'],'--limit','3'];r=subprocess.run(cmd,capture_output=True,text=True);f=P/f'source-search-{i+1:02d}.json';f.write_text(r.stdout);rows.append(dict(id=q['id'],query=q['experiment'],returncode=r.returncode,output=str(f),sha256=hashlib.sha256(f.read_bytes()).hexdigest(),stderr=r.stderr));print(i,r.returncode,flush=True)
(P/'source-discovery-receipt-v1.json').write_text(json.dumps(rows,indent=2))
