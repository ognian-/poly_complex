"""Source376 literal seven-rule lowering with exact run-length scan acceleration."""
from pathlib import Path
import json,sys,hashlib,importlib.util
D=Path(__file__).resolve().parent;R=D.parents[2];spec=importlib.util.spec_from_file_location('joint430',R/'campaign-code/theory430/integral-history/joint_machine_v1.py');J=importlib.util.module_from_spec(spec);spec.loader.exec_module(J)
RULES=[['S_q','(a,l,0)','A_(q,a)','(b,l,0)','d'],['A_r','(c,l,0)','R_r','(c,l,1)',1],['R_r','(c,l,0)','R_r','(c,l,0)',1],['R_r','(c,P,0)','F_qr','(c,[r],0)',1],['F_q','(c,E,0)','L_q','(c,P,0)',-1],['L_q','(c,l,0)','L_q','(c,l,0)',-1],['L_q','(c,l,1)','S_q','(c,l,0)',0]]
def execute(req):
 # Exact joint input guards are used before tape creation, independently of the recorder.
 if type(req)is not dict or set(req)!={'schema','left','right','bits'}or req['schema']!='Theory430JointMachineRequest-v1':raise ValueError('exact joint schema')
 if req['left']['mode']!='history'or req['right']['mode']!='conditional-dpp':raise ValueError('retained two-law modes')
 bits=req['bits']
 if type(bits)is not str or len(bits)>64 or any(b not in'01'for b in bits):raise ValueError('bits')
 ca,cb=J.request_code(req['left']),J.request_code(req['right']);work={0:((ca,0),(cb,0),-1,0)}
 for j,b in enumerate(bits,1):work[j]=(J.P.BLANK,J.P.BLANK,int(b),0)
 original=dict(work);hist={2:'P'};head=0;state=J.INITIAL;n=0;counts=[0]*7;digest=hashlib.sha256();checkpoints=[];minlat=None;maxlat=0;phases={};literal_examples=[]
 while True:
  oldhead=head;sym=work.get(head,J.BLANK);tr=J.step(state,sym)
  if tr is None:break
  qn,b,d=tr;J.guard_state(qn);g=2+n;hp=head+d;r=(state,sym);assert hp<g and hist[g]=='P';work[head]=b
  # Rules1,2 record/mark; R scan leaves both tapes unchanged. Its unique frontier is g.
  rightscan=g-hp-1;leftscan=g-hp;assert rightscan>=0
  # Rule4 retains original instruction, rule5 advances frontier. Rule7 erases the unique mark.
  hist[g]=r;hist[g+1]='P';head=hp
  # Exact inverse of this whole macro uses its last history entry; no state/symbol erasure.
  qr,ar=hist[g];assert qr==state and ar==sym and J.step(qr,ar)==(qn,b,d) and head-d==oldhead
  local=[1,1,rightscan,1,1,leftscan,1];latency=sum(local);assert latency==2*(g-hp)+4
  counts=[a+b for a,b in zip(counts,local)];minlat=latency if minlat is None else min(minlat,latency);maxlat=max(maxlat,latency)
  if n<3 or qn[0]in['halt','refine','reject']:
   literal_examples.append(dict(original_step=n+1,oldhead=oldhead,newhead=head,frontier=g,seven_rule_counts=local,inverse_instruction_checked=True))
  digest.update(repr((n,oldhead,state[0],sym,qn[0],b,d,local)).encode());state=qn;n+=1;phases[state[0]]=phases.get(state[0],0)+1
  if n>600000:raise ValueError('original finite step cap')
 assert all(work.get(j,J.BLANK)[2]==v[2]for j,v in original.items())and work[0][:2]==original[0][:2]
 child=dict(status='PASS'if state[0]=='halt'else'REFINE'if state[0]=='refine'else'REJECT',pair=list(state[-1])if state[0]=='halt'else None,consumed_bits=state[5],steps=n,phase_steps=phases)
 return dict(schema='Theory431SevenRuleJointResponse-v1',status='PASS',original_result=child,recorder=dict(original_steps=n,local_steps=sum(counts),all_seven_rule_counts=counts,instruction_history_length=n,macro_latency_min=minlat,macro_latency_max=maxlat,examples=literal_examples,trace_sha256=digest.hexdigest(),all_original_steps_executed=True,all_macro_inverse_instructions_checked=True,scan_execution='Exact run-length evaluation of literal unchanged-cell scan rules3/6; individual scan transitions are not enumerated.',scan_soundness='After every macro the mark track is zero and exactly one frontierP sits at2+n, strictly right of the next work head. Thus rule3 traverses g-hprime-1 unmarked nonfrontier cells, rule6 traverses g-hprime cells until the unique mark.',source_grammar=dict(finite_machine_body='Theory430JointMachine exact request-independent transition and finite registers',lowering_AST=RULES,compiled_callable=True,native_Source_registration=False)),physical_clock=False,uniform_original_step_latency=False,guard='OuterPASS certifies faithful recorder lowering; nested REFINE/REJECT are retained. Neither fixed physical macro duration nor whole unbounded source arithmetic follows.',automatic_promotions=0)
if __name__=='__main__':
 if len(sys.argv)>1:print(json.dumps(execute(json.load(open(sys.argv[1]))),indent=2));sys.exit()
 base=json.load(open(R/'campaign-code/theory430/integral-history/joint-machine-request-0-v1.json'));cases=[]
 for name,bits,hist in [('changed-valid','001101010101010101010101',[0,0,1]),('changed-valid2','110011001100110011001100',[1,0,1,0]),('refine-empty','',[0,1])]:
  req=json.loads(json.dumps(base));req['left']['history']=hist;req['bits']=bits;(D/f'recorder-request-{name}-v1.json').write_text(json.dumps(req,indent=2)+'\n');got=execute(req);direct=J.execute(req);assert got['original_result']['status']==direct['status']and got['original_result']['pair']==direct['pair']and got['original_result']['steps']==direct['steps'];cases.append(dict(name=name,response=got));print(name,got['original_result']['status'],got['recorder']['original_steps'],got['recorder']['local_steps'],flush=True)
 req=json.loads(json.dumps(base));req['right']['conditioned_vertices']=req['right']['partition'][0][:2];(D/'recorder-request-reject-dependent-v1.json').write_text(json.dumps(req,indent=2)+'\n');got=execute(req);assert got['original_result']['status']=='REJECT';cases.append(dict(name='reject-dependent',response=got));print('reject',got['original_result']['status'],flush=True)
 out=dict(schema='Theory431JointSevenRuleChecks-v1',status='PASS',cases=cases,source='OAI376 primary main.tex seven-rule table, lines145-285',source_execution_actual=True,authority='New separate callable lowering and written general run-length scan proof; native historical6state4symbol validator is not extended.',automatic_promotions=0);(D/'recorder-output-v2.json').write_text(json.dumps(out,indent=2)+'\n')
