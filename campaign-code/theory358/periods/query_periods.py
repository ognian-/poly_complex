from pathlib import Path
import sys,json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'))
from theory357_live_search_current import AtlasObjectBoundSearch
D=Path(__file__).resolve().parent
q=ROOT/'campaign-code/theory358/questions/pochhammer-periods-before-source.json'
question=json.loads(q.read_text())
backend=AtlasObjectBoundSearch();receipts=[]
for query in question['queries']:
    receipts.append({'query':query,'queried_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
                     'result':backend.source.query(query,limit=4)})
def pin(p):return {'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
out={'schema':'Theory358PochhammerActualQueryFreeze-v1','question':pin(q),
     'blind_packet':pin(ROOT/'campaign-code/theory358/blind/sentinel-packet.json'),
     'backend':'theory357_live_search_current.AtlasObjectBoundSearch.source.query',
     'primary_initial_read_before_backend_call':True,
     'ordering_note':'The frozen receiver question predates answers. Primary-source opening overlapped forcing verification; fresh current-backend calls precede period constructor/regularization adjudication.',
     'automatic_promotions':0,'native_checker_calls':0,'queries':receipts}
(D/'current-query-results.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('three actual prospective period queries frozen')
