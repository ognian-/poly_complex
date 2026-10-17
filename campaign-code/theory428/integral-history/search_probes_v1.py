from pathlib import Path
import json,subprocess,datetime,hashlib,concurrent.futures
D=Path(__file__).resolve().parent; R=D.parents[2]
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p.relative_to(R)) if p.is_relative_to(R) else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
queries={
 'unit-cancellation':'PBW Moore module multiplication compatible discrete Morse next strand homotopy',
 'work2-wall':'parametric quadratic programming degenerate dual active set exact critical region Jacobian metric',
 'metric-choice':'affine punctured torus finite group residue cohomology extension tether cocycle',
 'boundary-normality':'rank three projective boundary Radon Nikodym cocycle noncommuting generators normal state',
 'cable-memory':'energy adapted graph cable Dirichlet Green function finite element resolvent Schur complement',
 'postnikov':'Postnikov k invariant Sq2 twisted Laurent coefficients cellular three skeleton',
 'state-selector':'equivariant moving puncture profile orbit stabilizer determinantal point process',
 'surprise':'nonabelian parallel transport affine torus curvature higher holonomy Chen iterated integral'}
qs=[]
for fam,q in queries.items():
 for mode in ['reviewed','corpus']:
  args=['python3','-B','apoly/reviewed_frontier_qualified_427.py','--config','theory427-search-current-v2.json','query',q,'--limit','4'] if mode=='reviewed' else ['python3','-B','apoly/corpus_card_search.py',q,'--limit','4']
  qs.append({'id':fam+'-'+mode,'question':q,'argv':args})
f={'schema':'Theory428IntegralHistoryProspectiveQuestions-v1','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'root_contract':pin(R/'campaign-code/theory428/root/campaign-plan-v1.md'),'role':pin(R/'campaign-code/theory428/opening-engineering/projection-v2/integral-history-view-v1.json'),'questions':qs,'visibility':'427 completed results, actual source mechanisms already admitted there, and prospective428 scope were visible. This is prospective new-construction selection, not literature-blind discovery.','automatic_promotions':0}
p=D/'search-freeze-v1.json'
if p.exists():raise RuntimeError('immutable freeze exists')
p.write_text(json.dumps(f,indent=2)+'\n')
S=D/'search';S.mkdir(exist_ok=True)
def go(q):
 p=subprocess.run(q['argv'],cwd=R,capture_output=True);r={'id':q['id'],'returncode':p.returncode}
 for k,b in [('stdout',p.stdout),('stderr',p.stderr)]:
  a=S/(q['id']+'.'+k+('.json' if k=='stdout' else '.txt'));a.write_bytes(b);r[k]=pin(a)
 return r
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:out=list(ex.map(go,qs))
(D/'search-execution-v1.json').write_text(json.dumps({'schema':'Theory428IntegralSearchExecution-v1','queries':out,'automatic_promotions':0},indent=2)+'\n')
print([(x['id'],x['returncode']) for x in out])
