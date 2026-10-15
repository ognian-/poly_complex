from pathlib import Path
import json,hashlib,sys
D=Path(__file__).parent;sys.path.insert(0,str(D));from family_specs_v1 import FAMILIES
P=Path('campaign-code/theory414');specs={
'peer-cable':['analytic/cable-labels-output-v1.json'],
'peer-as3':['geometry/CM11-kernel-Dieudonne-output-v1.json','geometry/CM11-isogeny-differential-output-v1.json'],
'peer-witt':['analytic/positive-witt-output-v1.json','geometry/C11-actual-iterated-Nygaard-output-v1.json','geometry/C11-current-Cech-service-output-v1.json'],
'peer-geometric':['geometry/mixed-K3-quotient-output-v1.json','geometry/CM15-Kummer-target-output-v1.json','root/marking/tau-family-monodromy-output-v1.json','root/marking/tau-norm-functions-output-v1.json']}
rows=[]
for k,ps in specs.items():
 f=FAMILIES[k];pins=[]
 for p in ps:
  b=(P/p).read_bytes();json.loads(b);pins.append({'path':str(P/p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
 rows.append({'family':k,'consumer_ordinals':f['ordinals'],'actual_new_inputs':pins,'receiver_local_comparison':f['statement'],'coefficient_degree_domain_guard':f['guards'],'remaining_original_operand':f['remaining'],'next_receiver_probe':f['next_probe'],'peer_execution_credit':0,'automatic_promotions':0})
(D/'peer-receiver-comparisons-v1.json').write_text(json.dumps({'schema':'Theory414IntegralHistoryActualPeerComparisons-v1','rows':rows,'automatic_promotions':0},indent=2)+'\n');print('PASS',len(rows),'current peer mathematical comparisons')
