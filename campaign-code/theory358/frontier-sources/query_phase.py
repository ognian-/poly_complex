from pathlib import Path
import json,hashlib,datetime,sys
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT/'apoly'))
from theory357_live_search_current import AtlasObjectBoundSearch
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
q=ROOT/'campaign-code/theory358/root/phase-question-before-source.json';x=json.loads(q.read_text())
backend=AtlasObjectBoundSearch();source=backend.source
receipts=[]
for query in x['source_queries']:
 result=source.query(query,limit=4)
 receipts.append({'query':query,'result':result,'queried_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
q2=ROOT/'campaign-code/theory358/questions/phase-coamoeba-query-before-source.json';x2=json.loads(q2.read_text())
for query in x2['queries']:
 receipts.append({'query':query,'result':source.query(query,limit=4),'queried_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
packet={'schema':'Theory358PhaseActualProspectiveQueries-v1','question_pins':[{'path':str(p.relative_to(ROOT)),'sha256':sha(p)} for p in[q,q2]],'blind_pin':{'path':'campaign-code/theory358/blind/sentinel-packet.json','sha256':sha(ROOT/'campaign-code/theory358/blind/sentinel-packet.json')},'backend':'theory357_live_search_current.AtlasObjectBoundSearch.source.query','automatic_promotions':0,'native_checker_calls':0,'queries':receipts}
p=ROOT/'campaign-code/theory358/frontier-sources/rootphase-source-results.json';p.write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n');print(p)
