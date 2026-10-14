import subprocess,json,pathlib,hashlib,datetime
D=pathlib.Path(__file__).parent
qs=['noncommutative AF conditional expectations strong continuity Gamma entropy','period Gauss Manin Haar hypergeometric branch Fisher','Thorin perpetuity Mellin physical recorder whole law','Witt perfection derived tensor Heisenberg cover spin structure']
rows=[]
for i,q in enumerate(qs):
 c=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','query',q,'--reviewed-only','--limit','5'];p=subprocess.run(c,capture_output=True,text=True);f=D/f'search-{i+1}-v1.json';f.write_text(p.stdout);rows.append(dict(query=q,command=c,exit_code=p.returncode,output=str(f),sha256=hashlib.sha256(f.read_bytes()).hexdigest()))
(D/'prospective-search-freeze-v1.json').write_text(json.dumps(dict(schema='Theory404AnalyticProspectiveSearch-v1',created=datetime.datetime.now(datetime.timezone.utc).isoformat(),automatic_promotions=0,constructor_selected=False,rows=rows),indent=2)+'\n')
print([(r['query'],r['exit_code']) for r in rows])
