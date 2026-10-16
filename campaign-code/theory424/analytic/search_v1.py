import json,subprocess,concurrent.futures,datetime,hashlib
from pathlib import Path
D=Path(__file__).parent
Q={'physical':'radial Gaussian stream curl cubic stationary lower coefficients integrating factor','quantum':'conditional entropy semigroup finite entropy continuity de Bruijn BKM Stinespring instrument','period':'octic Fermat superelliptic periods beta hypergeometric regular singular Haar quadrature','witt':'de Rham Witt logarithmic differential pth powers square zero Teichmuller kernel','af':'amenable boundary action free group Cantor AF algebra invariant trace'}
(D/'prospective-questions-v1.json').write_text(json.dumps({'questions':Q,'receiver':'Theory423 full25 analytic successor tests','preconstruction':True,'automatic_promotions':0},indent=2)+'\n')
def run(k,q):
 rows=[]
 for kind,cmd in [('atlas',['python','-B','apoly/current_atlas_search_417.py','--config','theory423-search-current-v1.json','query',q,'--reviewed-only','--limit','4']),('corpus',['python','-B','apoly/corpus_card_search.py',q,'--limit','4'])]:
  p=D/f'query-{k}-{kind}-v1.json';start=datetime.datetime.now(datetime.timezone.utc).isoformat();r=subprocess.run(cmd,capture_output=True);p.write_bytes(r.stdout);(D/f'query-{k}-{kind}-stderr-v1.txt').write_bytes(r.stderr);rows.append(dict(id=k,kind=kind,command=cmd,started_utc=start,finished_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),returncode=r.returncode,path=str(p),sha256=hashlib.sha256(r.stdout).hexdigest()))
 return rows
with concurrent.futures.ThreadPoolExecutor(max_workers=5)as e:rows=sum(e.map(lambda z:run(*z),Q.items()),[])
(D/'discovery-query-manifest-v1.json').write_text(json.dumps(rows,indent=2)+'\n');print([(r['id'],r['kind'],r['returncode'])for r in rows])
