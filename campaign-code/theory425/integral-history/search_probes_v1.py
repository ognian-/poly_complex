from pathlib import Path
import json,subprocess,time,datetime,hashlib,concurrent.futures,importlib.util
D=Path(__file__).parent; S=D/'search';S.mkdir(exist_ok=True)
def pin(p):
 b=Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
spec=importlib.util.spec_from_file_location('opening425','campaign-code/theory425/opening-engineering/materialize_tests_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
role=json.loads(Path('campaign-code/theory425/root/opening/role-integral-history-v1.json').read_text());ts=m.materialize_role(role)
(D/'materialized-test-inputs-v1.json.gz').write_bytes(__import__('gzip').compress(json.dumps({'tests':ts},sort_keys=True).encode(),mtime=0))
queries={'work2':'Work2 primary radius multiplier degeneracy exact KKT active set','signed':'integral contracting homotopy weak contraction invertible edge Smith Hermite','q8':'quaternion periodic resolution Euler four cell attaching equivariant projector','cable':'Stinespring dilation Dirichlet form generator intertwining dynamic boundary cable','boundary':'Bruhat Tits projective boundary amenability invariant probability proximal action','history':'Gamma GEM beta stick breaking filtration measurable prefix observer clock','surprise':'integral chain contraction discrete Morse polynomial skew Koszul resolution'}
qs=[]
for fam,q in queries.items():
 for mode in ['reviewed','corpus']:
  argv=['python3','-B','apoly/reviewed_frontier_qualified.py','--config','theory424-search-current-v1.json','query',q,'--limit','4'] if mode=='reviewed' else ['python3','-B','apoly/corpus_card_search.py',q,'--limit','4']
  qs.append(dict(id=fam+'-'+mode,query=q,argv=argv))
f={'schema':'Theory425IntegralProspectiveSearch-v1','frozen_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'opening':pin('campaign-code/theory425/root/opening/role-integral-history-v1.json'),'materialized_tests':pin(D/'materialized-test-inputs-v1.json.gz'),'queries':qs,'automatic_promotions':0,'note':'Frozen before new retrieval and constructor choice. Completed424 inputs and planned attacks declared to root before opening. No old proof replay credit.'}
(D/'search-freeze-v1.json').write_text(json.dumps(f,indent=2)+'\n')
def go(r):
 st=time.monotonic();p=subprocess.run(r['argv'],capture_output=True);out={k:r[k]for k in ['id','argv']};out.update(returncode=p.returncode,elapsed_seconds=time.monotonic()-st)
 for label,b in [('stdout',p.stdout),('stderr',p.stderr)]:
  path=S/(r['id']+'.'+label+('.json'if label=='stdout'else'.txt'));path.write_bytes(b);out[label]=pin(path)
 return out
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex:rs=list(ex.map(go,qs))
(D/'search-execution-v1.json').write_text(json.dumps({'receipts':rs,'automatic_promotions':0},indent=2)+'\n');print('materialized',len(ts),[(r['id'],r['returncode'])for r in rs])
