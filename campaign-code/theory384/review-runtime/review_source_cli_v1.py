from pathlib import Path
import contextlib,hashlib,io,json,sqlite3,subprocess,sys,tempfile,time
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import corpus_card_search as c
import september_intake as i

def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(name,d):
 p=HERE/name;assert not p.exists();p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n');return pin(p)
def guard(label,fun):
 try:fun()
 except (ValueError,TypeError,KeyError,OSError) as e:return dict(case=label,rejected=True,exception=type(e).__name__,reason=str(e))
 raise AssertionError(label)
refs=[pin(p) for p in ['apoly/corpus_card_search.py','apoly/theory357_literature.py','apoly/september_intake.py']]
plan=dict(schema='Theory384IndependentSourceCLICaseFreeze-v1',implementation=refs,authority='Prospective before independent execution; advisory source retrieval only',real_cases=['Nygaard two libraries','2610.00335 exact October card lookup','unknown token empty result','blank question','limit 17','unknown library'],isolated_guards=['wrong metadata digest for each of five metadata pins','changed issued source bytes','changed card anchor','out-of-census paper','wrapper metadata failure propagation','wrapper source-pin failure propagation'],automatic_promotions=0)
write('source-cli/case-freeze-v1.json',plan)
rows=[]
for name,args,expected in [('positive',['Nygaard','--limit','2'],0),('changed',['2610.00335','--limit','3','--library','literature/october-2026-high-value'],0),('empty-result',['xqzunknownliteral981733','--limit','1'],0),('empty-question',[' ','--limit','2'],2),('limit-overflow',['Nygaard','--limit','17'],2),('unknown-library',['Nygaard','--library','elsewhere'],2)]:
 cmd=[sys.executable,'apoly/corpus_card_search.py',*args];start=time.monotonic();r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=60);assert r.returncode==expected,(name,r.stderr)
 out=json.loads(r.stdout) if r.stdout else None
 if expected==0:
  assert out['automatic_promotions']==out['native_checker_calls']==0 and not out['composable'] and not out['source_claims_verified'] and not out['no_path_claimed']
  for lib in out['libraries']:
   for role in ['mechanisms','paper_leads']:
    assert len(lib[role]['matches'])<=int(args[2])
    assert all(x['automatic_promotions']==0 and x['composable'] is False for x in lib[role]['matches'])
  if name=='changed':assert all(x['paper_id'].split('v')[0]=='2610.00335' for x in out['libraries'][0]['mechanisms']['matches'])
  if name=='empty-result':assert not any(v[k]['matches'] for v in out['libraries'] for k in ['mechanisms','paper_leads'])
 rows.append(dict(case=name,command=cmd,exit_code=r.returncode,elapsed_seconds=time.monotonic()-start,stdout=write('source-cli/'+name+'-stdout-v1.json',out) if out is not None else None,stderr=r.stderr,pass_=True))
controls=[]
for val in [True,1.5,'2',None,0,17]:controls.append(guard('direct limit '+repr(val),lambda val=val:c.query('Nygaard',limit=val)))
for val in ['', ' '*3, 'x'*1001,None,True]:controls.append(guard('direct question '+repr(val)[:30],lambda val=val:c.query(val)))
for val in [(),('elsewhere',),('literature/september-2026','elsewhere')]:controls.append(guard('direct library '+repr(val),lambda val=val:c.query('Nygaard',libraries=val)))
root=ROOT/'literature/october-2026-high-value';man=i.load_shard_manifests(root);cen,assign=i.load_assignments(root)
with sqlite3.connect((root/'search.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True) as db:meta={k:json.loads(v) for k,v in db.execute('SELECT key,value FROM index_meta')}
i._check_index_metadata(meta,man,cen,root)
for key in ['shard_manifest_digest','inventory_sha256','effective_inventory_sha256','assignments_manifest_sha256','code_sha256']:
 bad=dict(meta);bad[key]='0'*64;controls.append(guard('metadata '+key,lambda bad=bad:i._check_index_metadata(bad,man,cen,root)))
with tempfile.TemporaryDirectory(prefix='t384-source-review-') as td:
 p=Path(td)/'source.txt';p.write_text('original bytes\n');ref=dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest());i._verify_reference_pins([ref],{})
 p.write_text('changed bytes\n');controls.append(guard('actual isolated source-byte mutation',lambda:i._verify_reference_pins([ref],{})))
 link=Path(td)/'link.txt';link.symlink_to(p);controls.append(guard('isolated source symlink',lambda:i._verify_reference_pins([dict(ref,path=str(link))],{})))
# Real issued card, mutate only the in-memory copy. Never change indexed evidence.
card=c.literature.card_query('Nygaard',root=root,limit=1)['matches'][0]
bad=json.loads(json.dumps(card));bad['anchors'][0]['sha256']='0'*64
controls.append(guard('indexed card anchor differs',lambda:i.verify_issued_source_pins([bad],assign)))
controls.append(guard('paper outside census',lambda:i.verify_issued_paper_pins([{'paper_id':'not-in-census'}],assign)))
for target in ['_check_index_metadata','verify_issued_source_pins']:
 with patch.object(i,target,side_effect=ValueError('isolated '+target+' failure')):
  controls.append(guard('wrapper propagation '+target,lambda:c.query('Nygaard',limit=1,libraries=('literature/october-2026-high-value',))))
assert all(pin(x['path'])==x for x in refs)
write('source-cli/review-v1.json',dict(schema='Theory384IndependentCorpusCardReview-v1',status='PASS-WITH-SCOPED-RETRIEVAL-AUTHORITY',implementation=refs,case_freeze=pin(HERE/'source-cli/case-freeze-v1.json'),actual_cli_calls=rows,isolated_controls=controls,source_and_index_mutations=False,full_owner_replayed=False,mathematical_credit=0,protected_effort_credit=0,automatic_promotions=0,operational_boundary='Current direct two-corpus card and paper lexical retrieval; source-file and metadata hashes checked. No native owner, original-slot or reviewed-atlas arm, no theorem proof, no construction, no promotion. The card arm treats an arXiv ID exactly; paper-lead arm remains lexical. Empty results make no mathematical no-path claim.',limitations=['CLI argparse failures are conventional stderr usage text, not the wrapper JSON rejection envelope.','Returned source cards are source assertions even after file-byte verification.','No filesystem syscall monitor or full corpus integrity audit claimed.','Temporary mutation tests exercise actual inherited guard functions and mocked propagation separately; real source corpus and indexes remain read-only.']))
print(json.dumps({'status':'PASS','cli_calls':len(rows),'isolated_controls':len(controls)}))
