from pathlib import Path
import json,subprocess,hashlib,datetime
D=Path(__file__).parent
questions=[('corpus','Cech Atiyah logarithmic ramification conductor Ext finite normalization'),('corpus','abelian variety normal generation Castelnuovo Mumford regularity ideal theta invariant quotient'),('corpus','Kummer localization higher Chow divisor residue Bockstein exact cycle'),('corpus','compactified Jacobian cusp parabolic theta determinant basechange'),('corpus','hyperelliptic curve automorphism reduced branch set cyclic nineteen endomorphism'),('atlas','mixed P15 projective ideal normal generation polarization'),('atlas','same W finite flat normalization global conductor overlap Cech Ext'),('atlas','CM11 open Kummer Gysin compact localization mod8 Tate twist')]
rows=[]
for n,(kind,q) in enumerate(questions,1):
 cmd=['python','apoly/corpus_card_search.py',q,'--limit','5'] if kind=='corpus' else ['python','apoly/current_atlas_search_417.py','query',q,'--reviewed-only','--limit','6']
 out=D/f'query-{n:02d}-v1.json';err=D/f'query-{n:02d}-stderr-v1.txt'
 with out.open('w') as a,err.open('w') as b:r=subprocess.run(cmd,stdout=a,stderr=b)
 rows.append(dict(kind=kind,query=q,command=cmd,exit=r.returncode,output=str(out),sha256=hashlib.sha256(out.read_bytes()).hexdigest()))
 print(n,r.returncode,flush=True)
(D/'discovery-query-manifest-v1.json').write_text(json.dumps(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=rows,automatic_promotions=0),indent=2)+'\n')
