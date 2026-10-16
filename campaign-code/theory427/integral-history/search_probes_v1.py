from pathlib import Path
import json,subprocess,datetime,hashlib,concurrent.futures
D=Path(__file__).resolve().parent; R=D.parents[2]
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p.relative_to(R)) if p.is_relative_to(R) else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
queries={
 'unit-cancellation':'PBW Moore module multiplication compatible discrete Morse next strand homotopy',
 'work2-wall':'parametric quadratic programming two parameter critical region exact active set KKT',
 'metric-choice':'equivariant complementary splitting cup pullback fourth cohomology arithmetic group obstruction',
 'boundary-normality':'rank three projective boundary Radon Nikodym cocycle noncommuting generators normal state',
 'cable-memory':'conditional expectation Stinespring variance graph cable Galerkin trial domain potential',
 'postnikov':'second Postnikov invariant three skeleton torus Whitehead exact sequence pi4 Hopf operation',
 'state-selector':'deck invariant integral cochain orbit conditional expectation noncommuting matrix algebra DPP',
 'surprise':'holonomy Whitehead quadratic functor mapping torus transgression groupoid categorical loop'}
qs=[]
for fam,q in queries.items():
 for mode in ['reviewed','corpus']:
  args=['python3','-B','apoly/reviewed_frontier_qualified.py','--config','theory426-search-current-v1.json','query',q,'--limit','4'] if mode=='reviewed' else ['python3','-B','apoly/corpus_card_search.py',q,'--limit','4']
  qs.append({'id':fam+'-'+mode,'question':q,'argv':args})
f={'schema':'Theory427IntegralHistoryProspectiveQuestions-v1','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'root_contract':pin(R/'campaign-code/theory427/root/prospective-contract-v1.json'),'role':pin(R/'campaign-code/theory427/opening/projection-v1/integral-history-view-v1.json'),'questions':qs,'visibility':'426 completed results, actual source mechanisms already admitted there, and prospective427 scope were visible. This is prospective new-construction selection, not literature-blind discovery.','automatic_promotions':0}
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
(D/'search-execution-v1.json').write_text(json.dumps({'schema':'Theory427IntegralSearchExecution-v1','queries':out,'automatic_promotions':0},indent=2)+'\n')
print([(x['id'],x['returncode']) for x in out])
