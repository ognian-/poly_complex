from common_v1 import *
import sys,subprocess,datetime
# Read-only prospective retrieval is preparation; constructor/probe execution waits for root OPEN.
sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_qualified_428 import QualifiedReviewedFrontier
owner=QualifiedReviewedFrontier(read('theory432-search-current-v2.json'));rows=[]
try:
 for q in read(D/'search-freeze-v1.json')['questions']:
  k=q['id'];query=q['question'];write('search/'+k+'-reviewed.json',owner.query(query,4))
  p=subprocess.run([sys.executable,'-B','apoly/corpus_card_search.py',query,'--limit','4'],cwd=R,capture_output=True,text=True)
  (D/'search'/f'{k}-corpus.json').write_text(p.stdout);(D/'search'/f'{k}-corpus.stderr').write_text(p.stderr);assert p.returncode==0
  rows.append(dict(id=k,question=query,reviewed=pin(D/'search'/f'{k}-reviewed.json'),corpus=pin(D/'search'/f'{k}-corpus.json'),returncode=p.returncode));print(k,flush=True)
finally:owner.close()
write('search-execution-v1.json',dict(schema='Theory433IntegralSearch-v1',rows=rows,completed_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),automatic_promotions=0))
