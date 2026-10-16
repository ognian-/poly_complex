from pathlib import Path
import json,hashlib,subprocess,datetime,concurrent.futures
D=Path(__file__).parent
Q={
'physical':'Gaussian exp(r^2/2) stationary stream curl differential compatibility q3 q1 B ordinary differential equation',
'entropy':'finite entropy normal state quantum Markov semigroup early time absolute continuity entropy production de Bruijn conditional expectation',
'period':'octic superelliptic varying holomorphic period Gauss Manin transport Haar conditional expectation commutator endpoint',
'witt':'de Rham Witt logarithmic differential nilpotent p root depth Verschiebung restriction kernel divided power Nygaard',
'selected':'Gamma selection noninteger incomplete Gamma generalized gamma convolution Mellin Laplace Thorin law moments',
'af':'amenable boundary AF action normal invariant state tightness probability escaping finite sets',
'npt':'conditional entropy production quantum modified log Sobolev stationary coherent NPT offdiagonal perturbation',
'bits':'GEM stick breaking retained iid prefixes rejection sampling finite expected stopping time recorder',
'surprise':'operator convex entropy infinite dimensional semigroup monotone forms absolutely continuous entropy dissipation'
}
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,d):
 assert not p.exists();p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
save(D/'prospective-questions-v1.json',dict(schema='Theory425AnalyticProspectiveQuestions-v1',questions=Q,opening_role=pin('campaign-code/theory425/root/opening/role-analytic-v1.json'),opening_scope=pin('campaign-code/theory425/root/execution-scope-v1.json'),baseline='34321fbae9f68d615ee8d5b54e7eccd189ba6a63',frozen_before_constructor_choice=True,protected_implementation_target='at least45percent estimated substantive effort',time=datetime.datetime.now(datetime.timezone.utc).isoformat(),automatic_promotions=0))
def run(k,q,kind):
 cmd=['python3','-B','apoly/reviewed_frontier_qualified.py','--config','theory424-search-current-v1.json','query',q,'--limit','4'] if kind=='atlas' else ['python3','apoly/corpus_card_search.py',q,'--library','literature/october-2026-high-value','--limit','4']
 r=subprocess.run(cmd,capture_output=True,text=True);out=D/f'query-{k}-{kind}-v1.json';err=D/f'query-{k}-{kind}-stderr-v1.txt';out.write_text(r.stdout);err.write_text(r.stderr);return dict(question=k,kind=kind,command=cmd,returncode=r.returncode,output=pin(out),stderr=pin(err))
with concurrent.futures.ThreadPoolExecutor(max_workers=4)as ex:rows=list(ex.map(lambda x:run(*x),[(k,q,kind)for k,q in Q.items()for kind in ['atlas','corpus']]))
save(D/'discovery-query-manifest-v1.json',dict(schema='Theory425AnalyticQueryManifest-v1',questions=pin(D/'prospective-questions-v1.json'),configuration=pin('theory424-search-current-v1.json'),manual=pin('theory424-search-manual-v1.md'),rows=rows,automatic_promotions=0))
print([(x['question'],x['kind'],x['returncode'])for x in rows])
