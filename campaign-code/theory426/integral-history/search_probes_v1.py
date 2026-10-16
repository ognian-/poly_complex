from pathlib import Path
import json,subprocess,datetime,hashlib,concurrent.futures
D=Path(__file__).resolve().parent; R=D.parents[2]
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p.relative_to(R)) if p.is_relative_to(R) else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
queries={
 'unit-cancellation':'signed22 integral lower fillers unit edge cancellation contracting homotopy',
 'work2-wall':'Work2 original85 primary support transverse KKT phase next wall',
 'metric-choice':'complementary projectors retained splitting metric Cayley Menger Jacobian',
 'boundary-normality':'projective Haar boundary invariant normal state Radon Nikodym uniform integrability',
 'cable-memory':'Stinespring compression resolvent memory unbounded generator domain',
 'postnikov':'first Postnikov k invariant cellular chain extension Laurent cube',
 'state-selector':'randomized integral cochain selector period preserving translated orbit common state',
 'surprise':'integral cellular diagonal comparison torus quaternion four cell Euler obstruction'}
qs=[]
for fam,q in queries.items():
 for mode in ['reviewed','corpus']:
  args=['python3','-B','apoly/reviewed_frontier_qualified.py','--config','theory425-search-current-v3.json','query',q,'--limit','4'] if mode=='reviewed' else ['python3','-B','apoly/corpus_card_search.py',q,'--limit','4']
  qs.append({'id':fam+'-'+mode,'question':q,'argv':args})
f={'schema':'Theory426IntegralHistoryProspectiveQuestions-v1','utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'root_contract':pin(R/'campaign-code/theory426/root/prospective-contract-v2.json'),'role':pin(R/'campaign-code/theory426/opening/integral-history-view-v1.json'),'questions':qs,'visibility':'425 completed results, actual source mechanisms already admitted there, and prospective426 scope were visible. This is prospective new-construction selection, not literature-blind discovery.','automatic_promotions':0}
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
(D/'search-execution-v1.json').write_text(json.dumps({'schema':'Theory426IntegralSearchExecution-v1','queries':out,'automatic_promotions':0},indent=2)+'\n')
print([(x['id'],x['returncode']) for x in out])
