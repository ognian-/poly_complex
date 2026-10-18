from pathlib import Path
import importlib.util,json,hashlib,copy
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
p=ROOT/'campaign-code/theory433/root/projector_service_v1.py';s=importlib.util.spec_from_file_location('proj433',p);M=importlib.util.module_from_spec(s);s.loader.exec_module(M)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def episode(req,budget=1):
 before=hashlib.sha256(canon(dict(request=req,checker_budget=budget))).hexdigest()
 if type(budget)is not int or budget!=1:return dict(status='REFUSED',checker_calls=0,reason='exact onechecker budget',state=before)
 if type(req)is not dict or set(req)!={'receiver','factors','goal','coefficient_ring'}or req['receiver']!=M.RECEIVER or req['coefficient_ring']!='Q':return dict(status='REFUSED',checker_calls=0,reason='typed receiver/coefficient/schema guard',state=before)
 try:result=M.execute(req)
 except(ValueError,TypeError,KeyError)as e:return dict(status='REFUSED',checker_calls=1,reason=str(e),state=before)
 return dict(status=result['status'],checker_calls=1,state_before=before,state_after=hashlib.sha256(canon(result)).hexdigest(),actions=[dict(action='construct-actual-rational-deck-projector',request=req,result=result)],output=result,automatic_promotions=0)
base=json.loads((ROOT/'campaign-code/theory433/root/requests/projector-positive.json').read_text())
cases=[('positive',base,1,'PASS'),('changed',dict(base,factors=['rational-9','rational-11']),1,'PASS'),('useful-CM15-partial',dict(base,factors=['rational-9'],goal='primitive-CM15-H1'),1,'PARTIAL'),('oldmark',dict(base,receiver='original98-ribbon'),1,'REFUSED'),('integral',dict(base,coefficient_ring='Z'),1,'REFUSED'),('DGR-whole-lineage',dict(base,receiver='actual-DGR-GU'),1,'REFUSED'),('boolean-budget',base,True,'REFUSED'),('extra-promotion',dict(base,promote=True),1,'REFUSED'),('temporal432-Pham',json.loads((ROOT/'campaign-code/theory432/trajectory/requests/positive-v1.json').read_text()),1,'REFUSED')]
rows=[]
for name,req,b,want in cases:
 out=episode(req,b);assert out['status']==want
 (D/(name+'-output-v1.json')).write_text(json.dumps(out,indent=2)+'\n');rows.append(dict(name=name,status=want,checker_calls=out['checker_calls'],output=pin(D/(name+'-output-v1.json'))))
# Equal budget actual direct symbolic baseline for each positive/partial.
for _,req,b,want in cases[:3]:assert episode(req,b)['output']==M.execute(req)
x=dict(schema='Theory433TrajectoryEvaluation-v1',status='PASS',rows=rows,positive=2,useful_partial=1,hostile=6,equal_checker_budget=dict(typed=1,symbolic_direct=1,actual_outputs_equal=True,learned_gain_claimed=False),holdouts=dict(temporal='Frozen432Pham input refused beforechecker',whole_lineage='DGR refused beforechecker; no positive generalization claim'),family_count=1,effective_independent_training_samples=0,training=False,reinforcement_learning_readiness=False,leakage_audit='All C49projector variants and companion character/graph receipts are one mathematical family; exactIDs and outcomes are not training features.',recurring_lane='Improved typed environment and symbolic baseline; no justified new ML training. Candidate trajectory export awaits rootadjudication.',dependencies=[pin(p),pin(ROOT/'campaign-code/theory433/root/projector-service-inputs-v1.json'),pin(ROOT/'theory432-search-current-v2.json'),pin(ROOT/'atlas-deltas/theory368/grammar-manifest.json'),pin(ROOT/'theory368-coordinate-delta.json'),pin(ROOT/'benchmark-clients/manifest-v31.json')],automatic_promotions=0,native_composable=False,reopening='Actual higher-tensor CM15 producer, original98 geometric marking, or independent heldout positive comparison.')
(D/'evaluation-v1.json').write_text(json.dumps(x,indent=2)+'\n');print('PASS',len(rows))
