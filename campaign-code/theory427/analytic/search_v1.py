from pathlib import Path
import json,hashlib,subprocess,datetime,concurrent.futures,sys
D=Path(__file__).resolve().parent
Q={
 'period':'selected octic Euler cohomology Gauss Manin differential exact derivative certificate positive hypergeometric continuation Haar operator',
 'entropy':'quantum relative entropy maximal logarithm generator domain bounded density hyperfinite ancilla BKM Dirichlet form',
 'physical':'initialized endpoint stationary forced stream B C fourth order analytic shooting radial boundary original twelve',
 'selected':'Gamma Thorin selected normalizer Gamma CDF exponential Laplace derivatives integer shape certified denominator',
 'witt':'divided power operation gamma3 classical filtered de Rham equal complexes automorphism retain choice',
 'npt':'full NPT quantum logarithmic Sobolev quotient stationarity BKM gradient eigenvalue boundary certificate',
 'bits':'GEM stick breaking expected random bit cost Gamma quantile dyadic precision anti concentration finite entropy',
 'af':'Haar detail quantum Lip seminorm original Dirichlet spectral energy noncommuting AF conditional expectation',
 'surprise':'integer Gamma survival selection Laplace derivative complete monotonicity hypergeometric Markov spectral intertwining'
}
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,d):
 assert not p.exists();p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
if sys.argv[1:]==['freeze']:
 save(D/'prospective-questions-v1.json',dict(schema='Theory427AnalyticProspectiveQuestions-v1',questions=Q,opening_role=pin('planning/after-theory426/scope-v1.json'),contract=pin('campaign-code/theory427/root/prospective-contract-v1.json'),frozen_before_constructor_choice=True,time=datetime.datetime.now(datetime.timezone.utc).isoformat(),automatic_promotions=0,mathematical_execution_started=False))
elif sys.argv[1:]==['run']:
 assert (D/'prospective-questions-v1.json').exists()
 def run(k,q,kind):
  cmd=['python3','-B','apoly/reviewed_frontier_qualified_426.py','--config','theory426-search-current-v1.json','query',q,'--limit','4'] if kind=='atlas' else ['python3','-B','apoly/corpus_card_search.py',q,'--library','literature/october-2026-high-value','--limit','4']
  r=subprocess.run(cmd,capture_output=True,text=True);out=D/f'query-{k}-{kind}-v1.json';err=D/f'query-{k}-{kind}-stderr-v1.txt';out.write_text(r.stdout);err.write_text(r.stderr);return dict(question=k,kind=kind,command=cmd,returncode=r.returncode,output=pin(out),stderr=pin(err))
 with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex:rows=list(ex.map(lambda x:run(*x),[(k,q,kind)for k,q in Q.items()for kind in ['atlas','corpus']]))
 save(D/'discovery-query-manifest-v1.json',dict(schema='Theory427AnalyticQueryManifest-v1',questions=pin(D/'prospective-questions-v1.json'),configuration=pin('theory426-search-current-v1.json'),rows=rows,automatic_promotions=0))
 print([(x['question'],x['kind'],x['returncode'])for x in rows])
else:raise SystemExit('freeze or run required')
