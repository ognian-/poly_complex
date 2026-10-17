from pathlib import Path
import json,hashlib,subprocess,datetime,concurrent.futures,sys
D=Path(__file__).resolve().parent
Q={
 'period':'Euler hypergeometric superelliptic cover cohomology pullback beta Haar martingale retained derivative covariance',
 'entropy':'nontracial reference relative density square root modular entropy Dirichlet form finite von Neumann ancilla logarithm domain',
 'physical':'initialized endpoint stationary forced stream B C fourth order analytic shooting radial boundary original twelve',
 'selected':'Gamma incomplete survival completely monotone fractional shape Stieltjes Laplace mixture derivative normalization',
 'witt':'inverse Cartier Frobenius twist imperfect field singular truncated polynomial coefficient semilinear Nygaard Witt',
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
 save(D/'prospective-questions-v1.json',dict(schema='Theory428AnalyticProspectiveQuestions-v1',questions=Q,opening_role=pin('planning/after-theory427/scope-v1.json'),contract=pin('campaign-code/theory428/root/campaign-plan-v1.md'),frozen_before_constructor_choice=True,time=datetime.datetime.now(datetime.timezone.utc).isoformat(),automatic_promotions=0,mathematical_execution_started=False))
elif sys.argv[1:]==['run']:
 assert (D/'prospective-questions-v1.json').exists()
 def run(k,q,kind):
  cmd=['python3','-B','apoly/reviewed_frontier_qualified_427.py','--config','theory427-search-current-v2.json','query',q,'--limit','4'] if kind=='atlas' else ['python3','-B','apoly/corpus_card_search.py',q,'--library','literature/october-2026-high-value','--limit','4']
  r=subprocess.run(cmd,capture_output=True,text=True);out=D/f'query-{k}-{kind}-v1.json';err=D/f'query-{k}-{kind}-stderr-v1.txt';out.write_text(r.stdout);err.write_text(r.stderr);return dict(question=k,kind=kind,command=cmd,returncode=r.returncode,output=pin(out),stderr=pin(err))
 with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex:rows=list(ex.map(lambda x:run(*x),[(k,q,kind)for k,q in Q.items()for kind in ['atlas','corpus']]))
 save(D/'discovery-query-manifest-v1.json',dict(schema='Theory428AnalyticQueryManifest-v1',questions=pin(D/'prospective-questions-v1.json'),configuration=pin('theory427-search-current-v2.json'),rows=rows,automatic_promotions=0))
 print([(x['question'],x['kind'],x['returncode'])for x in rows])
else:raise SystemExit('freeze or run required')
