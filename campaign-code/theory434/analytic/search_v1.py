from pathlib import Path
import json,datetime,hashlib,sys,subprocess,importlib.util
D=Path(__file__).parent;sys.path.insert(0,str(Path.cwd()))
Q={'physical':'actual rho r quadratic stream irrational Euler B forced C pressure compatibility','entropy':'KMS derivation noncentral entropy production closed logarithmic Orlicz domain actual PF81','observer':'three point Fisher quantile finite81 PF observer conditional score loss','cable':'metric graph endpoint memory Galerkin Carleman observer positive cone','finite':'finite alphabet Gamma rational interpreter condition number','period':'actual Euler octic Mellin Stokes correspondence period comparison','theta':'DGR six sections algebraic conversion invariant semicharacter Kummer global gluing','nygaard':'finite Nygaard categorical Frobenius support tower Robba coefficient maps'}
def save(n,x):(D/n).write_text(json.dumps(x,indent=2,default=str)+'\n')
save('prospective-questions-v1.json',dict(schema='Theory434AnalyticQuestions-v1',questions=Q,time=datetime.datetime.now(datetime.timezone.utc).isoformat(),frozen_before_constructors=True,automatic_promotions=0))
sp=importlib.util.spec_from_file_location('frontier','apoly/reviewed_frontier_qualified_433.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);b=m.QualifiedReviewedFrontier(json.load(open('theory433-search-current-v1.json')))
for k,q in Q.items():
 save('query-'+k+'-atlas-v1.json',b.query(q,limit=4))
 p=subprocess.run(['python3','-B','apoly/corpus_card_search.py',q,'--library','literature/october-2026-high-value','--limit','5'],capture_output=True,text=True);save('query-'+k+'-corpus-v1.json',dict(stdout=p.stdout,stderr=p.stderr,returncode=p.returncode));print(k,flush=True)
