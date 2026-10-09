"""Fresh bounded dual-index intake before any new mathematical constructor selection."""
import pathlib,json,hashlib,subprocess,datetime
OUT=pathlib.Path(__file__).resolve().parent

def pin(p):
 p=pathlib.Path(p);return dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size)
questions=[('ordered-history','free group faithful Magnus ordered words finite prefix completion'),('integral-exterior','integral exterior algebra Schreyer syzygy coefficient signs resolution'),('cellular-expansion','elementary cellular expansion composite cell cylinder realization homotopy'),('global-routing','incompressible box transport separated cylinders simultaneous routing force'),('multistar-radius','convex marginal minimax l infinity dual cycle multistar'),('polynomial-fibre','positive exponential polynomial fibre high school identities unital')]
freeze=dict(schema='Theory365HigherHistorySmallSourceFreeze-v1',authority='advisory source discovery before constructor choice',scope=pin('campaign-code/theory365/execution-scope-v1.json'),config=pin('search-current.json'),manual=pin('search-manual.md'),source_entrypoint=pin('apoly/september_intake.py'),blind_seal=pin('campaign-code/theory365/blind/freeze-manifest.json'),questions=[dict(id=i,query=q,full_context='complete-inherited-contexts-v1.json.gz') for i,q in questions],roots=['literature/september-2026','literature/october-2026-high-value'],limit=4,native_checker_calls=0,automatic_promotions=0,constructor_selected=False,source_text_selected=False)
(OUT/'small-source-freeze-v1.json').write_text(json.dumps(freeze,indent=2)+'\n')
(OUT/'queries').mkdir(exist_ok=True)
rows=[]
for i,q in questions:
 for root in freeze['roots']:
  cmd=['python','apoly/september_intake.py','--root',root,'query',q,'--limit','4']
  r=subprocess.run(cmd,capture_output=True,text=True);p=OUT/'queries'/f'{i}-{pathlib.Path(root).name}.json';p.write_text(r.stdout or r.stderr)
  rows.append(dict(id=i,root=root,command=cmd,returncode=r.returncode,query=pin(p),utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),native_checker_calls=0,automatic_promotions=0))
  (OUT/'small-source-receipt-v1.json').write_text(json.dumps(dict(schema='Theory365HigherHistorySmallSourceReceipt-v1',freeze=pin(OUT/'small-source-freeze-v1.json'),rows=rows),indent=2)+'\n')
  print(i,root,r.returncode,flush=True)
  if r.returncode:raise RuntimeError(r.stderr)
