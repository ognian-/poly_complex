from pathlib import Path
import json,subprocess,hashlib,datetime
D=Path(__file__).parent
qs=[('atlas','RDIC cable trace augmented nonclosable operator boundary representation'),('atlas','Gamma selected noninteger Mellin branch holomorphic positive Laplace'),('atlas','NPT full normalized gradient quantum entropy dissipation'),('corpus','trace boundary Sobolev graph energy operator closable extension'),('corpus','Gamma beta Mellin incomplete gamma stable variables products'),('corpus','quantum relative entropy Frechet logarithm conditional expectation'),('corpus','Witt vector nilpotent ideal Frobenius Verschiebung de Rham'),('corpus','period equation isogeny Gauss Manin Picard Fuchs marking')]
rows=[]
for i,(kind,q) in enumerate(qs,1):
 cmd=['python','apoly/corpus_card_search.py',q,'--limit','7'] if kind=='corpus' else ['python','apoly/current_atlas_search_417.py','query',q,'--reviewed-only','--limit','7']
 o=D/f'query-{i:02}-v1.json'; e=D/f'query-{i:02}-stderr-v1.txt'
 with o.open('w') as a,e.open('w') as b:r=subprocess.run(cmd,stdout=a,stderr=b)
 rows.append(dict(kind=kind,query=q,command=cmd,exit=r.returncode,path=str(o),sha256=hashlib.sha256(o.read_bytes()).hexdigest()));print(i,r.returncode,flush=True)
(D/'discovery-query-manifest-v1.json').write_text(json.dumps(dict(schema='Theory419AnalyticDiscoveryQueries-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=rows,automatic_promotions=0),indent=2)+'\n')
