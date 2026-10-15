from pathlib import Path
import json,subprocess,hashlib,datetime
D=Path(__file__).parent
Q=[('corpus','minimal syzygies abelian varieties projective normal regularity'),('corpus','normalization pushforward Cech Atiyah class matrix factorization'),('corpus','hyperelliptic p adic Frobenius precision crystalline reduction'),('corpus','compactified Jacobian normalization parabolic boundary gluing nodal cuspidal'),('corpus','Kummer localization Bockstein Gysin higher Chow zero pole'),('corpus','cubic fourfold Hilbert scheme scroll unobstructed deformation'),('corpus','abelian CM correspondence Hodge class surface nonproduct'),('atlas','mixed P15 saturated ideal cubics syzygies'),('atlas','same W global Cech Ext nonfree stalks')]
rows=[]
for n,(kind,q) in enumerate(Q,1):
 cmd=['python','apoly/corpus_card_search.py',q,'--limit','5'] if kind=='corpus' else ['python','apoly/policy_bound_search_417.py','run','--directory','../poly_complex-theory420-blind-policy-view-v1','--','query',q,'--reviewed-only','--limit','5']
 o=D/f'query-{n:02d}-v1.json';e=D/f'query-{n:02d}-stderr-v1.txt'
 with o.open('w') as a,e.open('w') as b:r=subprocess.run(cmd,stdout=a,stderr=b)
 rows.append(dict(kind=kind,question=q,utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),command=cmd,exit=r.returncode,output=str(o),sha256=hashlib.sha256(o.read_bytes()).hexdigest()));print(n,r.returncode,flush=True)
(D/'discovery-query-manifest-v1.json').write_text(json.dumps(dict(schema='Theory420GeometryQueries-v1',rows=rows,automatic_promotions=0),indent=2)+'\n')
