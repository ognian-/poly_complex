from pathlib import Path
import json,subprocess,time,datetime,hashlib,concurrent.futures
D=Path(__file__).parent;S=D/'search';S.mkdir(exist_ok=True)
queries={'central':'elliptic polarization pullback effective divisor graph multiplication theta','signed':'2609.19560 contracting homotopy integral matching','q8':'quaternion periodic resolution Euler four cell attaching','braid':'surface braid configuration diagonal intersection Gysin','boundary':'Bruhat Tits building boundary noncompact lattice projective kernel','surprise':'polarization positive semidefinite sum graph isogeny'}
qs=[]
for fam,q in queries.items():
 for mode in ['reviewed','corpus']:
  argv=['python3','-B','apoly/current_atlas_search_417.py','--config','theory423-search-current-v1.json','query',q,'--reviewed-only','--limit','4'] if mode=='reviewed' else ['python3','-B','apoly/corpus_card_search.py',q,'--limit','4']
  qs.append(dict(id=fam+'-'+mode,query=q,argv=argv))
f={'schema':'Theory424IntegralProspectiveSearch-v1','frozen_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'automatic_promotions':0,'queries':qs,'note':'Frozen before these retrievals; inherited mechanisms known and declared. Work2 active-set update is a necessary changed-input continuation, not claimed as discovered by this search.'}
(D/'search-freeze-v1.json').write_text(json.dumps(f,indent=2)+'\n')
def go(r):
 start=time.monotonic();p=subprocess.run(r['argv'],capture_output=True);out={k:r[k]for k in ['id','argv']};out.update(returncode=p.returncode,elapsed_seconds=time.monotonic()-start,completed_at=datetime.datetime.now(datetime.timezone.utc).isoformat())
 for label,b in [('stdout',p.stdout),('stderr',p.stderr)]:
  pth=S/(r['id']+'.'+label+('.json'if label=='stdout'else'.txt'));pth.write_bytes(b);out[label]=dict(path=str(pth),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
 return out
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:rs=list(ex.map(go,qs))
(D/'search-execution-v1.json').write_text(json.dumps({'receipts':rs,'automatic_promotions':0},indent=2)+'\n');print([(r['id'],r['returncode'])for r in rs])
