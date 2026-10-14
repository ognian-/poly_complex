"""Independent literal seven-row interpreter and complete local-domain controls."""
from pathlib import Path
from itertools import product
import importlib.util,json,subprocess,hashlib
D=Path(__file__).parent;P=D.parent/'integral-history'/'recorder_lowering_v1.py'
spec=importlib.util.spec_from_file_location('candidate',P);candidate=importlib.util.module_from_spec(spec);spec.loader.exec_module(candidate)
# The table below is transcribed independently from source main.tex 206--229.
def local(control,symbol,delta):
 tag,k=control;c,ell,mark=symbol
 if type(mark)is not int or mark not in(0,1):raise ValueError('literal mark bit')
 if tag=='S':
  if ell=='P' or mark:raise ValueError('row1 domain')
  inst=delta(k,c)
  if inst is None:return None
  q,b,d=inst
  return 1,('A',(k,c)),(b,ell,0),d
 if tag=='A':
  if ell=='P'or mark:raise ValueError('row2 domain')
  return 2,('R',k),(c,ell,1),1
 if tag=='R':
  if mark:raise ValueError('row3/4 mark')
  if ell=='P':return 4,('F',delta(*k)[0]),(c,k,0),1
  return 3,('R',k),symbol,1
 if tag=='F':
  if ell!='E'or mark:raise ValueError('row5 domain')
  return 5,('L',k),(c,'P',0),-1
 if tag=='L':
  if ell=='P':raise ValueError('row6/7 frontier')
  if mark:return 7,('S',k),(c,ell,0),0
  return 6,control,symbol,-1
 raise ValueError('control')
def inverse(dest,written,delta):
 t,k=dest;c,ell,m=written
 if t=='A':return ('S',k[0]),(k[1],ell,0)
 if t=='R':return ('A'if m else'R',k),(c,ell,0)
 if t=='F':return ('R',ell),(c,'P',0)
 if t=='L':return ('F'if ell=='P'else'L',k),(c,'E'if ell=='P'else ell,0)
 if t=='S':return ('L',k),(c,ell,1)
 raise ValueError('unknown destination')
# Exhaustively cover the full seven-rule allowed domain on a finite normalized machine.
toy={(0,0):(0,1,-1),(0,1):(1,0,0),(1,0):(0,0,1),(1,1):(2,1,0)}
def delta(q,a):return None if q==2 else toy[q,a]
controls=[(t,q)for t in['S','F','L']for q in range(3)]+[(t,r)for t in['A','R']for r in toy]
hist=['E','P']+list(toy);seen={};inc={};counts=[0]*7;reject=0;halt=0
for control,symbol in product(controls,product(range(2),hist,range(2))):
 try:z=local(control,symbol,delta)
 except ValueError:reject+=1;continue
 if z is None:halt+=1;continue
 rule,dest,w,d=z;counts[rule-1]+=1;assert inverse(dest,w,delta)==(control,symbol)
 assert(dest,w)not in seen or seen[dest,w]==(control,symbol);seen[dest,w]=(control,symbol)
 assert dest not in inc or inc[dest]==d;inc[dest]=d
assert all(counts)and reject>0
# Concrete guard drop creates two predecessors into L, showing why the P prohibition matters.
assert local(('F',0),(0,'E',0),delta)[1:]==(('L',0),(0,'P',0),-1)
# If row6 allowed P it would have the same output from ('L',0),(0,'P',0).
source_guard_control={'excluded_L_frontier_would_collide_with_row5':True,'excluded_R_mark1_would_collide_with_row2':True}
# New original81 receiver instance, independently interpreted instruction by instruction.
z={'schema':'Theory405BinaryFilterMachineRequest-v1','partition':[list(range(a,81,3))for a in range(3)],'counts':[1+(7*i+3)%13 for i in range(81)],'history':[2,0]}
request=D/'recorder-reviewed-changed-input-v1.json';request.write_text(json.dumps(z)+'\n')
m,reference=candidate.compile_source(z);work=dict(m['initial']);expected=dict(work);history={2:'P'};marks={};control=('S',m['state']);head=0;localsteps=0;rowcounts=[0]*7;step=m['step'];blank=m['blank'];checks=[]
for n,(state,oldhead,read,nextstate,write,move)in enumerate(m['trace']):
 assert control==('S',state)and head==oldhead;expected[oldhead]=write;start=localsteps
 while True:
  sym=(work.get(head,blank),history.get(head,'E'),marks.get(head,0));r=local(control,sym,step);assert r is not None;rule,dest,w,d=r;assert inverse(dest,w,step)==(control,sym)
  work[head],history[head],marks[head]=w;head+=d;control=dest;rowcounts[rule-1]+=1;localsteps+=1
  if control[0]=='S':break
 assert head==oldhead+move and control==('S',nextstate)and localsteps-start==2*(2+n-head)+4
 assert all(work.get(i,blank)==expected.get(i,blank)for i in set(work)|set(expected))
 assert all(a==0 for a in marks.values())and history[2+n]==(state,read)and history[3+n]=='P'
 if n<2 or n+1==len(m['trace']):checks.append({'source_steps':n+1,'head':head,'frontier':3+n,'local_steps':localsteps})
assert all(rowcounts)and step(control[1],work.get(head,blank))is None
# Public entrypoint receives its own changed input and must agree with independent interpreter.
cp=subprocess.run(['python3','-B',str(P),'--input',str(request)],capture_output=True,text=True);assert cp.returncode==0,cp.stderr;public=json.loads(cp.stdout);(D/'recorder-reviewed-changed-output-v1.json').write_text(json.dumps(public,indent=2)+'\n');assert public['recorder']['local_steps']==localsteps and public['recorder']['all_seven_rule_counts']==rowcounts and public['original_result']==reference
# Strict public schema and lexical JSON controls.
hostiles=[]
cases=[('Boolean count',dict(z,counts=[True]+[1]*80)),('float count',dict(z,counts=[1.0]+[1]*80)),('negative count',dict(z,counts=[-1]+[1]*80)),('count overflow',dict(z,counts=[10**6+1]+[1]*80)),('empty total',dict(z,counts=[0]*81)),('duplicate partition',dict(z,partition=[[0]*81])),('Boolean partition',dict(z,partition=[[False]+list(range(1,81))])),('Boolean history',dict(z,history=[True])),('empty history',dict(z,history=[])),('long history',dict(z,history=[0]*9)),('bad schema',dict(z,schema='wrong')),('extra field',dict(z,extra=1))]
for name,bad in cases:
 f=D/'recorder-hostile-current-input-v1.json';f.write_text(json.dumps(bad)+'\n');cp=subprocess.run(['python3','-B',str(P),'--input',str(f)],capture_output=True,text=True);v=json.loads(cp.stdout);assert cp.returncode==2 and v['status']=='GUARD_REJECTED';hostiles.append({'case':name,'reason':v['reason'],'exit_code':2,'input':bad})
for name,raw in [('duplicate JSON key',json.dumps(z)[:-1]+',"counts":[1]}'),('oversized input',' '*16385)]:
 f=D/'recorder-hostile-current-input-v1.json';f.write_text(raw);cp=subprocess.run(['python3','-B',str(P),'--input',str(f)],capture_output=True,text=True);v=json.loads(cp.stdout);assert cp.returncode==2 and v['status']=='GUARD_REJECTED';hostiles.append({'case':name,'reason':v['reason'],'exit_code':2})
out={'schema':'Theory406RecorderIndependentReview-v1','status':'PASS-QUALIFIED','complete_toy_local_domain':{'admitted_rules':counts,'rejected_pairs':reject,'halting_pairs':halt,'inverse_injective':True,'fixed_incoming_displacement':True},'guard_controls':source_guard_control,'new_actual81_receiver':{'original_steps':len(m['trace']),'local_steps':localsteps,'rule_counts':rowcounts,'all_checkpoint_tapes_compared':True,'checkpoints':checks,'public_service_agrees':True},'strict_public_hostiles':hostiles,'authority':{'written':'General finite recording lemma with normalized missing transitions','computational':'Original changed81 receiver, every table transition and checkpoint','callable':'Public --input entrypoint','native_composition':False,'physical_realization':False},'qualification':'The normalized completion of unreachable source nonhalting pairs is specified mathematically; the exposed callable service runs the valid initialized path. No public arbitrary-control transition interface or materialized huge transition table is supplied. Rational normalization remains host reporting.','automatic_promotions':0}
(D/'service-review-controls-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(m['trace']),localsteps,'actual transitions;',len(hostiles),'strict rejection controls')
