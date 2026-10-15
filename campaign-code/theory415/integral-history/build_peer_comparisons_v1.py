from pathlib import Path
import json,hashlib,sys
D=Path(__file__).parent;sys.path.insert(0,str(D));from family_specs_v1 import FAMILIES
P=Path('campaign-code/theory415');specs={
'peer-cable':['analytic/cable-domain-output-v1.json','analytic/regular-modular-tail-output-v1.json'],
'peer-geometric':['geometry/CM15-Clifford-half-twist-output-v1.json','root/marking/ns-gluing-probe-v1.json','root/marking/ciani-quotients-output-v1.json','root/marking/v4-cover-homology-output-v1.json'],
'peer-nygaard':['geometry/C11-total-Nygaard-output-v1.json','geometry/CM11-named-seven-output-v1.json','analytic/witt-cartier-output-v1.json']}
rows=[]
for k,ps in specs.items():
 f=FAMILIES[k];pins=[]
 for p in ps:
  b=(P/p).read_bytes();json.loads(b);pins.append({'path':str(P/p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
 rows.append({'family':k,'consumer_ordinals':f['ordinals'],'actual_new_inputs':pins,'receiver_local_comparison':f['statement'],'coefficient_degree_domain_guard':f['guards'],'remaining_original_operand':f['remaining'],'next_receiver_probe':f['next_probe'],'peer_execution_credit':0,'automatic_promotions':0})
(D/'peer-receiver-comparisons-v1.json').write_text(json.dumps({'schema':'Theory415IntegralHistoryActualPeerComparisons-v1','rows':rows,'automatic_promotions':0},indent=2)+'\n');print('PASS',len(rows),'current peer mathematical comparisons')
