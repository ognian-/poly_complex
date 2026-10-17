from pathlib import Path
import json,datetime,hashlib,sys,subprocess
D=Path(__file__).parent;sys.path.insert(0,str(Path.cwd()))
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x): (D/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
OLD_Q={'period':'Euler beta hypergeometric analytic continuation inverse period geometric correspondence Picard Fuchs equianharmonic C15','entropy':'nonfaithful density support leakage entropy production logarithmic divergence conditional expectation regularization','af':'finite element closed quadratic form semigroup energy residual error retained Schur memory initial data cable','gamma':'generalized gamma convolution alpha larger than one signed Hankel density derivative gamma mixture positivity','pd':'singular de Rham Witt nonroot coefficient differential crystalline Nygaard divided power comparison','physical':'stationary Navier Stokes weighted incompressible Euler pressure vorticity common-time interpolation','bits':'inverse gamma exact sampling unbounded quantile positive incomplete gamma series conditional fresh bits','surprise':'entropy asymmetric Bernoulli reset sharp modified log Sobolev product state NPT boundary classical minimizer'}
Q={'Nygaard-source-to-receiver':'horizontal divisor maximal minors vertical length actual finite root Witt weight1 Z81 coefficient detector solid','GGC-source-to-receiver':'Gamma Dirichlet mean mixture density alpha inverse sampler actual original81 score','entropy-source-to-receiver':'faithful conditional expectation relative entropy support kernel leakage original noncentral PF81'}
if not (D/'reverse-source-questions-v1.json').exists(): save('reverse-source-questions-v1.json',dict(schema='Theory431AnalyticProspectiveQuestions-v1',questions=Q,automatic_promotions=0,frozen_before_constructor_choice=True,time=datetime.datetime.now(datetime.timezone.utc).isoformat(),opening=pin('campaign-code/theory431/root/campaign-plan-v1.md')))
import importlib.util
sp=importlib.util.spec_from_file_location("frontier", "apoly/reviewed_frontier_qualified_428.py");mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);QualifiedReviewedFrontier=mod.QualifiedReviewedFrontier
cfg=json.load(open('theory430-search-current-v2.json'));backend=QualifiedReviewedFrontier(cfg)
rows=[]
for k,q in Q.items():
 out=backend.query(q,limit=4);save('query-'+k+'-atlas-v1.json',out)
 cmd=['python3','-B','apoly/corpus_card_search.py',q,'--library','literature/october-2026-high-value','--limit','5'];p=subprocess.run(cmd,capture_output=True,text=True)
 (D/('query-'+k+'-corpus-v1.json')).write_text(p.stdout);(D/('query-'+k+'-corpus-stderr-v1.txt')).write_text(p.stderr)
 rows.append(dict(question=k,atlas=pin(D/('query-'+k+'-atlas-v1.json')),corpus=pin(D/('query-'+k+'-corpus-v1.json')),returncode=p.returncode))
 print(k,flush=True)
save('reverse-source-query-manifest-v1.json',dict(configuration=pin('theory430-search-current-v2.json'),questions=pin(D/'reverse-source-questions-v1.json'),rows=rows,automatic_promotions=0))
