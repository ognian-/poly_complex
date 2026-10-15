from pathlib import Path
import json,subprocess,hashlib,datetime
D=Path(__file__).parent
questions=[('corpus','global Ext Cech Atiyah connection semiregularity ramified module'),('corpus','finite quotient abelian variety projective invariant ring theta polarization'),('corpus','period equations reconstruction annihilator fake linear cycles'),('corpus','compactified Jacobian cusp parabolic theta determinant basechange'),('corpus','cyclic Jacobian real multiplication CM special parameter imaginary endomorphism'),('atlas','mixed abelian quotient projective invariant theta Picard Brauer'),('atlas','same W Ext ramification transition semiregularity'),('atlas','C11 Nygaard Bockstein original A5 one step crystal')]
rows=[]
for n,(kind,q) in enumerate(questions,1):
 cmd=['python','apoly/corpus_card_search.py',q,'--limit','5'] if kind=='corpus' else ['python','apoly/current_atlas_search_417.py','query',q,'--reviewed-only','--limit','6']
 out=D/f'query-{n:02d}-v1.json';err=D/f'query-{n:02d}-stderr-v1.txt'
 with out.open('w') as a,err.open('w') as b:r=subprocess.run(cmd,stdout=a,stderr=b)
 rows.append(dict(kind=kind,query=q,command=cmd,exit=r.returncode,output=str(out),sha256=hashlib.sha256(out.read_bytes()).hexdigest()))
 print(n,r.returncode,flush=True)
(D/'discovery-query-manifest-v1.json').write_text(json.dumps(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=rows,automatic_promotions=0),indent=2)+'\n')
