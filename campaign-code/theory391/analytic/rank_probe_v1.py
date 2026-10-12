import json,pathlib,subprocess,hashlib
P=pathlib.Path(__file__).parent
policy={'schema':'Theory391FrozenCheapRanker-v1','ranker':'score1 if request has exactly the declared shared stream graph, else0; ties lexical','candidates':['shared-Gamma-only-service'],'fit_data':[],'training':False,'checker_budget':1,'no_genuine_route_competition':True,'automatic_promotions':0}
p=P/'trajectory-policy-frozen-v1.json';p.write_text(json.dumps(policy,indent=2)+'\n');digest=hashlib.sha256(p.read_bytes()).hexdigest();rows=[]
for i in range(6):
 inp=P/f'law-contract-{i}-input-v1.json';req=json.load(open(inp));scores={'shared-Gamma-only-service':int(req['streams']=={'X':['A','B'],'Y':['A','C']})};ranked=sorted(scores,key=lambda k:(-scores[k],k));symbolic=sorted(scores);outputs={}
 for arm,ordering in [('ranked',ranked),('symbolic',symbolic)]:
  assert ordering[0]=='shared-Gamma-only-service'
  q=subprocess.run(['./campaign-code/theory361/run-python.sh',str(P/'joint_gamma_v1.py'),str(inp)],capture_output=True,text=True);outputs[arm]={'chosen':ordering[0],'score':scores[ordering[0]],'checker_calls':1,'exit_code':q.returncode,'output':json.loads(q.stdout)}
 assert outputs['ranked']['output']==outputs['symbolic']['output'];rows.append({'case':i,'family':'shared-numerator-three-Gamma','arms':outputs})
(P/'trajectory-probe-v2.json').write_text(json.dumps({'schema':'Theory391ActualRankedSymbolicComparison-v2','frozen_policy':{'path':str(p),'sha256':digest,'bytes':p.stat().st_size},'cases':rows,'equal_budget_per_arm_per_case':1,'actual_calls_each_arm':6,'effective_families':1,'learned_model':None,'learned_arm':'abstained; no supplied trained model','temporal_holdout':'All391 probes held out from fitting; no fit performed','whole_lineage_holdout':'Entire shared-Gamma family held out; no training data','useful_partial':'Marginal native numeric receipt retained independently of failed physical-cast claims','hostile_abstention':'Checker rejects4invalid requests per arm','genuine_route_competition':False,'ranking_gain_claimed':False,'readiness':False,'automatic_promotions':0},indent=2)+'\n')
