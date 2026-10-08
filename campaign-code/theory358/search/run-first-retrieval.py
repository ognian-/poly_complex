from pathlib import Path
import json,sys,hashlib,time
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
from theory357_mechanisms import ReviewedMechanismService
from theory357_literature import federate
from mechanism_discovery import digest
q=json.loads((D/'questions-before-proposals.json').read_text())['questions']
st=json.loads((D/'states-before-proposals.json').read_text())['states']
service=ReviewedMechanismService();results=[]
for question,state in zip(q,st):
 pinned=service.pin_question(state)
 strict=service.run(pinned,round_id=state['id']+'-baseline-strict',limit=3,index_limit=64)
 abductive=service.run(pinned,round_id=state['id']+'-baseline-abductive',allow_missing=True,limit=3,index_limit=64)
 source=federate(question['first_lexical_query'],limit=3)
 results.append({'commitment_id':question['commitment_id'],'state_id':state['id'],'state_digest':digest(state),'baseline_strict':strict,'baseline_abductive':abductive,'lexical_query':question['first_lexical_query'],'source_retrieval':source})
 print(question['commitment_id'],'strict',len(strict['portfolio']),'abductive',len(abductive['portfolio']),flush=True)
(D/'first-retrieval-and-baseline.json').write_text(json.dumps({'schema':'Theory358ProspectiveSearchFirstRound-v1','blind_packet_ref':{'path':'campaign-code/theory358/blind/sentinel-packet.json','sha256':hashlib.sha256((ROOT/'campaign-code/theory358/blind/sentinel-packet.json').read_bytes()).hexdigest()},'rounds':results,'constructor_selected_after_this_round':True,'no_first_origin_credit':'inherited357nativepayloads/previoussuggestions known; newlyauthored358contracts will be in-sample targetadaptation','automatic_promotions':0},sort_keys=True,indent=2)+'\n')
