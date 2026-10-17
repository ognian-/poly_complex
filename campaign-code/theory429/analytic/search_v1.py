from pathlib import Path
import json,datetime,hashlib,sys,subprocess
D=Path(__file__).parent;sys.path.insert(0,str(Path.cwd()))
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x): (D/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
Q={'period':'certified beta Euler period Taylor transport dyadic moments Gauss Jacobi continuation algebraic correspondence','entropy':'relative entropy form domain noncentral reference trace preserving fractional power renormalization','af':'signed graph incidence line graph balanced orthant cone supersymmetric degree zero cable semigroup','gamma':'Gamma Thorin selected density likelihood ratio score conditional Fisher incomplete gamma','pd':'truncated polynomial logarithmic de Rham Witt differential Teichmuller unit Verschiebung nonzero','physical':'stationary incompressible forced flow planar interpolation autonomous periodic orbit endpoint obstruction','bits':'exact random sampling bit complexity logarithm gamma beta inverse CDF algorithm','surprise':'hypergeometric beta martingale antithetic quadrature error period equation reconstruction rational certificate'}
if not (D/'prospective-questions-v1.json').exists(): save('prospective-questions-v1.json',dict(schema='Theory429AnalyticProspectiveQuestions-v1',questions=Q,automatic_promotions=0,frozen_before_constructor_choice=True,time=datetime.datetime.now(datetime.timezone.utc).isoformat(),opening=pin('campaign-code/theory429/root/campaign-plan-v1.md')))
import importlib.util
sp=importlib.util.spec_from_file_location("frontier", "apoly/reviewed_frontier_qualified_428.py");mod=importlib.util.module_from_spec(sp);sp.loader.exec_module(mod);QualifiedReviewedFrontier=mod.QualifiedReviewedFrontier
cfg=json.load(open('theory428-search-current-v1.json'));backend=QualifiedReviewedFrontier(cfg)
rows=[]
for k,q in Q.items():
 out=backend.query(q,limit=4);save('query-'+k+'-atlas-v1.json',out)
 cmd=['python3','-B','apoly/corpus_card_search.py',q,'--library','literature/october-2026-high-value','--limit','5'];p=subprocess.run(cmd,capture_output=True,text=True)
 (D/('query-'+k+'-corpus-v1.json')).write_text(p.stdout);(D/('query-'+k+'-corpus-stderr-v1.txt')).write_text(p.stderr)
 rows.append(dict(question=k,atlas=pin(D/('query-'+k+'-atlas-v1.json')),corpus=pin(D/('query-'+k+'-corpus-v1.json')),returncode=p.returncode))
 print(k,flush=True)
save('discovery-query-manifest-v1.json',dict(configuration=pin('theory428-search-current-v1.json'),questions=pin(D/'prospective-questions-v1.json'),rows=rows,automatic_promotions=0))
