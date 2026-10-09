import pathlib,json,hashlib,subprocess,datetime
R=pathlib.Path(__file__).resolve().parents[3];O=pathlib.Path(__file__).parent;QO=O/'queries';QO.mkdir(exist_ok=True)
def pin(p):
 p=R/p;return dict(path=str(p.relative_to(R)),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size)
questions=[('deck-gluing','compact Fermat integral deck character eigenspace saturation discriminant gluing'),('primitive-cm7','primitive cyclotomic CM type genus three graph Poincare divisor rational Hodge tensor'),('joint-cone','elliptic cone vertex normal crossings affine cylinder chain lifting'),('hermitian-gluing','Hermitian cubic fourfold integral numerical lattice discriminant saturation'),('standing-target','octic cubic fourfold Kuga Satake exact target correspondence Clifford coefficients')]
freeze=dict(schema='Theory365GeometrySmallSourceFreeze-v1',authority='advisory source mechanism discovery before constructor choice',scope=pin(pathlib.Path('campaign-code/theory365/execution-scope-v1.json')),config=pin(pathlib.Path('search-current.json')),manual=pin(pathlib.Path('search-manual.md')),source_entrypoint=pin(pathlib.Path('apoly/september_intake.py')),blind_seal=pin(pathlib.Path('campaign-code/theory365/blind/freeze-manifest.json')),questions=[dict(id=i,query=q,full_context='complete-inherited-contexts-v1.json.gz')for i,q in questions],roots=['literature/september-2026','literature/october-2026-high-value'],limit=4,native_checker_calls=0,automatic_promotions=0,constructor_selected=False,source_text_selected=False)
f=O/'small-source-freeze-v1.json';assert not f.exists();f.write_text(json.dumps(freeze,indent=2)+'\n')
receipts=[]
for i,q in questions:
 for root in freeze['roots']:
  label=root.rsplit('/',1)[1];out=QO/(i+'-'+label+'.json');err=QO/(i+'-'+label+'.stderr')
  cmd=['python','apoly/september_intake.py','--root',root,'query',q,'--limit','4']
  p=subprocess.run(cmd,cwd=R,text=True,capture_output=True);out.write_text(p.stdout);err.write_text(p.stderr)
  row=dict(question_id=i,root=root,command=cmd,exit_code=p.returncode,raw=pin(out.relative_to(R)),stderr=pin(err.relative_to(R)))
  if p.returncode==0:
   d=json.loads(p.stdout);row['paper_ids']=[m['paper_id']for m in d['matches']];row['mechanism_ids']=[m['mechanism_id']for m in d['matches']];assert d['native_checker_calls']==0 and d['automatic_promotions']==0
  receipts.append(row)
(O/'small-source-receipt-v1.json').write_text(json.dumps(dict(schema='Theory365GeometrySmallSourceReceipt-v1',freeze=pin(f.relative_to(R)),requests=receipts,constructor_selected=False,automatic_promotions=0),indent=2)+'\n')
print(json.dumps([dict(question_id=r['question_id'],root=r['root'],exit_code=r['exit_code'],paper_ids=r.get('paper_ids'))for r in receipts],indent=2))
