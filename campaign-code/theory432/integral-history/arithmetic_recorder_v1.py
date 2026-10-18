"""Seven-rule source mechanism on exactGamma arithmetic states: infinitealphabet boundary explicit."""
from pathlib import Path
import json,copy,importlib.util,sys,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2];AP=R/'campaign-code/theory432/analytic';sys.path.insert(0,str(AP));spec=importlib.util.spec_from_file_location('gamma432',AP/'erlang_machine_v1.py');G=importlib.util.module_from_spec(spec);spec.loader.exec_module(G)

def execute(req):
 state=G.initial(req);original=copy.deepcopy(req);hist=[];counts=[0]*7;digest=hashlib.sha256();n=0
 retained_original_two_laws=json.load(open(R/'campaign-code/theory430/integral-history/joint-machine-request-0-v1.json'));opaque=copy.deepcopy(retained_original_two_laws)
 while True:
  new=G.step(state)
  if new is None:break
  assert state['law_registers']==new['law_registers']==original and retained_original_two_laws==opaque
  frontier=2+n;local=[1,1,frontier-1,1,1,frontier,1];assert sum(local)==2*n+8
  hist.append(copy.deepcopy(state));assert G.step(hist[-1])==new
  counts=[a+b for a,b in zip(counts,local)];digest.update(json.dumps([state,new,local],sort_keys=True).encode());state=new;n+=1
  if n>20000:raise ValueError('finitearithmeticstepcap')
 assert sum(counts)==n*n+7*n
 reverse=copy.deepcopy(state)
 for previous in reversed(hist):
  assert G.step(previous)==reverse
  reverse=previous
 assert reverse==G.initial(req)
 direct,_,result=G.execute(req)
 assert state==direct
 return dict(schema='Theory432GammaArithmeticRecorderResponse-v1',status='PASS',original_result=result,recorder=dict(arithmetic_steps=n,local_rule_steps=sum(counts),all_seven_rule_counts=counts,macro_latency_first=8 if n else 0,macro_latency_last=2*n+6 if n else 0,exact_cost_formula='N^2+7*N athead0,r0=2',all_recorded_macro_inverses_checked=True,source_seven_rule_counts_instantiated=True,microinstructions_individually_executed=False,compressed_scans_algebraically_counted=True,trace_sha256=digest.hexdigest(),source_prefixes_unchanged=True,opaque_original_joint_law_registers_unchanged=True),scope='ActualGamma/Beta arithmetic transition stream, nottheoriginalDPP/history transitionstream. Originaltwo-law registers are carriedopaquely; preservingthem isnotexecutingoridentifying theirlaws.',alphabet_boundary='Source376 inverse/scan argument extends verbatim to this arbitrarysetalphabet. Rationalregisterstates are not finitealphabet symbols, so this is notthefinite-table theorem or nativeSource registration.',physical_clock=False,native_composition=False,stationary_full_history_obstruction='Fornonhaltingcheckpoints n increasesbyn->n+1. Aninvariantcountablyadditive probabilityonfullretainedcheckpointstates wouldpush toashiftinvariantprobabilityonN,impossible. Thisdoesnotexclude stationaryobservablemarginals, haltingabsorbingstates, sigmafinitemeasures orforgetfulquotients.',automatic_promotions=0)
if __name__=='__main__':
 if len(sys.argv)>1:
  try:out=execute(json.load(open(sys.argv[1])))
  except Exception as e:out=dict(status='REJECT',reason=str(e),automatic_promotions=0)
  print(json.dumps(out,indent=2));raise SystemExit()
 base=json.load(open(AP/'bits-request-v1.json'));cases=[]
 for name,shapes,prefixes,grid in [('changed-valid',[1,4],base['prefixes'],5),('changed-valid2',[3,5],[b[::-1]for b in base['prefixes']],4),('refine-short',[2,3],[b[:8]for b in base['prefixes']],12)]:
  req=copy.deepcopy(base);req.update(shapes=shapes,prefixes=prefixes,grid_bits=grid);(D/f'arithmetic-recorder-{name}-request-v1.json').write_text(json.dumps(req,indent=2)+'\n');out=execute(req);cases.append(dict(name=name,response=out));print(name,out['original_result']['status'],out['recorder']['arithmetic_steps'],out['recorder']['local_rule_steps'],flush=True)
 assert any(x['response']['original_result']['status']=='PASS'for x in cases)and any(x['response']['original_result']['status']=='REFINE'for x in cases)
 bad=copy.deepcopy(base);bad['source_ids'][1]=bad['source_ids'][0]
 try:execute(bad);raise AssertionError('hostilenotrejected')
 except ValueError as e:hostile=str(e)
 out=dict(schema='Theory432ArithmeticRecorderChecks-v1',status='PASS',cases=cases,hostile_duplicate_sources=hostile,automatic_promotions=0);(D/'arithmetic-recorder-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
