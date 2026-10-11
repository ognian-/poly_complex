from pathlib import Path
import json,runpy,hashlib,datetime
R=Path(__file__).resolve().parents[3];O=R/'campaign-code/theory377/root'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
q='actual cubic329 proper Fano scheme special fibre reduced point all Grassmann charts Hensel obstruction ramified planes'
x=dict(schema='Theory377HistoricalReopening-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),question='Do the17 reduced singleton and3 unit GF7 chart ideals glue to one reduced plane? If yes, properness and Nakayama bound the generic Fano algebra by a quotient of Z_(7); check mod49 obstruction before inferring any characteristic-zero plane.',trigger=pin('campaign-code/theory377/geometry/cubic329-all20-projective-GF7-v1.json'),query=q,primary_source=dict(url='https://stacks.math.columbia.edu/tag/02OH',anchor='Lemma30.21.2',imported_claim='A proper morphism over a locally Noetherian base is finite near a finite fibre.',read_before_new_lift=True),timing='Root feedback after actual all20 computations; new generic inference and point gluing still candidates.',automatic_promotions=0)
(O/'cubic-reopening-question-v1.json').open('x').write(json.dumps(x,indent=2)+'\n')
a=runpy.run_path(str(R/'apoly/reviewed_frontier_search.py'));owner=a['ReviewedFrontier'](json.loads((R/'theory376-search-current-v1.json').read_bytes()),root=R)
try:
 before=owner.info();r=owner.query(q,limit=8);assert owner.info()==before
 (O/'cubic-reopening-written-proposal-v1.json').open('x').write(json.dumps(dict(question=pin('campaign-code/theory377/root/cubic-reopening-question-v1.json'),result=r,library=before,automatic_promotions=0),indent=2)+'\n')
 print([m['id'] for m in r['matches']])
finally:owner.close()
