from pathlib import Path
import json,hashlib,subprocess,datetime,concurrent.futures,sys
D=Path(__file__).resolve().parent
Q={
 'period':'actual octic hypergeometric period differential equation endpoint asymptotic Gauss Manin rank two connection',
 'entropy':'quantum relative entropy conditional expectation increasing finite dimensional ancillary algebra logarithm generator domain de Bruijn',
 'physical':'stationary forced weighted Navier Stokes quadratic stream variable leading coefficient differential compatibility',
 'selected':'positive incomplete Gamma selection general real parameters certified Laplace derivative Mellin residues',
 'witt':'singular de Rham Witt Verschiebung d logarithm divided power filtration Frobenius Nygaard comparison',
 'npt':'conditional modified logarithmic Sobolev quantum relative entropy BKM Hessian full gradient descent NPT',
 'bits':'Gamma GEM stick breaking expected stopping cost anti concentration tail retained random bits',
 'af':'amenable AF algebra action invariant state nonamenable group quantitative approximate invariance spectral norm',
 'surprise':'Gamma incomplete Mellin beta distribution hypergeometric meromorphic poles cancellation information geometry'
}
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,d):
 assert not p.exists();p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
if sys.argv[1:]==['freeze']:
 save(D/'prospective-questions-v1.json',dict(schema='Theory426AnalyticProspectiveQuestions-v1',questions=Q,opening_role=pin('campaign-code/theory426/opening/analytic-view-v1.json'),contract=pin('campaign-code/theory426/root/prospective-contract-v2.json'),frozen_before_constructor_choice=True,time=datetime.datetime.now(datetime.timezone.utc).isoformat(),automatic_promotions=0,mathematical_execution_started=False))
elif sys.argv[1:]==['run']:
 assert (D/'prospective-questions-v1.json').exists()
 def run(k,q,kind):
  cmd=['python3','-B','apoly/reviewed_frontier_qualified.py','--config','theory425-search-current-v3.json','query',q,'--limit','4'] if kind=='atlas' else ['python3','-B','apoly/corpus_card_search.py',q,'--library','literature/october-2026-high-value','--limit','4']
  r=subprocess.run(cmd,capture_output=True,text=True);out=D/f'query-{k}-{kind}-v1.json';err=D/f'query-{k}-{kind}-stderr-v1.txt';out.write_text(r.stdout);err.write_text(r.stderr);return dict(question=k,kind=kind,command=cmd,returncode=r.returncode,output=pin(out),stderr=pin(err))
 with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex:rows=list(ex.map(lambda x:run(*x),[(k,q,kind)for k,q in Q.items()for kind in ['atlas','corpus']]))
 save(D/'discovery-query-manifest-v1.json',dict(schema='Theory426AnalyticQueryManifest-v1',questions=pin(D/'prospective-questions-v1.json'),configuration=pin('theory425-search-current-v3.json'),rows=rows,automatic_promotions=0))
 print([(x['question'],x['kind'],x['returncode'])for x in rows])
else:raise SystemExit('freeze or run required')
