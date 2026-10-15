"""Actual fixed finite-machine adaptive loop, lifted by all seven OAI recorder rows."""
from pathlib import Path
from itertools import product
from fractions import Fraction
import json,hashlib,argparse,copy
D=Path(__file__).parent;source=Path('../openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex');body=source.read_text();assert 'Finite recording table' in body
ALPH=['_','L','0','1','C','x0','x1','A0','A1','B0','B1'];STATES=['start','seek','A','B'];HALT={'halt','error'}
TABLE={(s,a):('error',a,0)for s in STATES for a in ALPH}
TABLE.update({('start','L'):('seek','L',1),('seek','0'):('seek','x0',1),('seek','1'):('A','x1',1),('seek','C'):('A','C',1),('A','C'):('A','C',1),('B','C'):('B','C',1)})
for b in ['0','1']:TABLE['A',b]=('B','A'+b,1);TABLE['B',b]=('halt','B'+b,0)
def initial(bits,cap):
 if type(cap)is not int or not 1<=cap<=32:raise ValueError('cap genuine integer1..32')
 if type(bits)is not list or not cap+2<=len(bits)<=64 or any(type(b)is not int or b not in[0,1]for b in bits):raise ValueError('finite actualbinaryprefix cap+2..64 genuinebits')
 w={0:'L'};bitpos={}
 for j,b in enumerate(bits):pos=j+1+(j>=cap);w[pos]=str(b);bitpos[pos]=j
 w[cap+1]='C';return w,bitpos

def execute(bits,cap,budget=1000000,checkpoint=None):
 if type(budget)is not int or not 1<=budget<=1000000:raise ValueError('budget genuine integer1..1000000')
 w,bitpos=initial(bits,cap);s='start';head=0;records=[];cost=0;r0=5;validation=0
 if checkpoint is not None:
  if type(checkpoint)is not dict or set(checkpoint)!={'state','head','work','history','source_steps','recorder_steps'}:raise ValueError('checkpoint exactschema')
  for j,rec in enumerate(checkpoint['history']):
   if s in HALT or rec!=[s,w.get(head,'_')]:raise ValueError('unreachable checkpoint history')
   s,wr,mv=TABLE[s,w.get(head,'_')];w[head]=wr;head+=mv;cost+=2*(r0+j-head)+4;records.append(rec);validation+=1
  expected={'state':s,'head':head,'work':[[i,v]for i,v in sorted(w.items())if v!='_'],'history':records,'source_steps':len(records),'recorder_steps':cost}
  if expected!=checkpoint:raise ValueError('checkpoint is not exact reachable configuration')
 hist={r0+j:tuple(v)for j,v in enumerate(records)};hist[r0+len(records)]='P';marks={};control=('S',s);spent=0;counts=[0]*7
 def sym(i):return(w.get(i,'_'),hist.get(i,'E'),marks.get(i,0))
 def apply(rule,new,write,move):
  nonlocal head,control,spent
  old=control;read=sym(head);wc,wl,wm=write;t,k=new
  if t=='A':back=(('S',k[0]),(k[1],wl,0))
  elif t=='R':back=(('A',k)if wm else('R',k),(wc,wl,0))
  elif t=='F':back=(('R',wl),(wc,'P',0))
  elif t=='L':back=(('F',k)if wl=='P'else('L',k),(wc,'E'if wl=='P'else wl,0))
  else:back=(('L',k),(wc,wl,1))
  assert back==(old,read)
  w[head]=wc;hist[head]=wl;marks[head]=wm;control=new;head+=move;spent+=1;counts[rule-1]+=1
 while control[1]not in HALT:
  s=control[1];read=sym(head);qn,wr,mv=TABLE[s,read[0]];rec=(s,read[0]);hp=head+mv;expected=2*(r0+len(records)-hp)+4
  if spent+expected>budget:break
  before=spent;apply(1,('A',rec),(wr,read[1],0),mv);read=sym(head);apply(2,('R',rec),(read[0],read[1],1),1)
  while sym(head)[1]!='P':apply(3,('R',rec),sym(head),1)
  read=sym(head);apply(4,('F',qn),(read[0],rec,0),1);read=sym(head);apply(5,('L',qn),(read[0],'P',0),-1)
  while sym(head)[2]==0:apply(6,('L',qn),sym(head),-1)
  read=sym(head);apply(7,('S',qn),(read[0],read[1],0),0);assert spent-before==expected and head==hp;records.append(list(rec))
 cp={'state':control[1],'head':head,'work':[[i,v]for i,v in sorted(w.items())if v!='_'],'history':records,'source_steps':len(records),'recorder_steps':cost+spent}
 out={'status':'PASS'if control[1]=='halt'else'REJECT'if control[1]=='error'else'BUDGET_EXHAUSTED','checkpoint':cp,'actual_recorder_steps':spent,'validation_source_steps':validation,'rule_counts':counts,'automatic_promotions':0,'native_composable':False}
 if out['status']=='PASS':
  aa=[(bitpos[i],int(v[1]))for i,v in w.items()if v in['A0','A1']];bb=[(bitpos[i],int(v[1]))for i,v in w.items()if v in['B0','B1']];assert len(aa)==len(bb)==1;out['allocated']=[aa[0],bb[0]]
 return out
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--request');a=ap.parse_args()
 if a.request:
  z=json.load(open(a.request))
  try:r=execute(z['bits'],z['cap'],z.get('budget',1000000),z.get('checkpoint'));print(json.dumps(r,indent=2))
  except(ValueError,KeyError,TypeError)as e:print(json.dumps({'status':'REJECT','reason':str(e)}));raise SystemExit(2)
 else:
  cases=[];counts={};conditional={}
  for cap in [1,2,3,4]:
   for bits in product([0,1],repeat=cap+2):
    r=execute(list(bits),cap);tau=next((j+1 for j in range(cap)if bits[j]),cap);assert r['allocated']==[(tau,bits[tau]),(tau+1,bits[tau+1])]
    key=(cap,tau,bits[:tau]);conditional.setdefault(key,Counter()if False else{});z=tuple(v for _,v in r['allocated']);conditional[key][z]=conditional[key].get(z,0)+1
   cases.append({'cap':cap,'all_input_prefixes':2**(cap+2),'all_source_branches_checked':True})
  assert all(len(c)==4 and len(set(c.values()))==1 for c in conditional.values())
  bits=[0]*10+[1,0];full=execute(bits,10);part=execute(bits,10,50);res=execute(bits,10,1000000,part['checkpoint']);assert res['checkpoint']==full['checkpoint'];assert all(full['rule_counts'])
  bad=copy.deepcopy(part['checkpoint']);bad['head']+=1
  try:execute(bits,10,1000,bad)
  except ValueError:rejected=True
  else:rejected=False
  assert rejected
  out={'schema':'Theory417ActualAdaptiveSourceRecorder-v1','status':'PASS','automatic_promotions':0,'table':[[s,a,*v]for(s,a),v in sorted(TABLE.items())],'fixed_table_independent_of_cap':True,'source':{'path':str(source),'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'lines':[145,285]},'program':'Read sourcebits untilfirst1 ormarkedcap, thenassignnexttwo unreadbits toA andB. Everycomparison,branch,andloop is literalfinite-machine state/tape transition.','cases':cases,'conditional_stopping_histories':len(conditional),'conditional_joint_counts_equal':True,'actual_seven_rule_counts':full['rule_counts'],'source_steps':full['checkpoint']['source_steps'],'recorder_steps':full['checkpoint']['recorder_steps'],'segmented_resume_equals_uninterrupted':True,'tampered_checkpoint_rejected':True,'law_guard':'iid fair stream is an external initialized probability-law premise; finite deterministicmachineexecution supplies conditionalallocationsemantics,not thatlaw oraphysicalclock.','history_guard':'Recorderhistory retained ineach sourcecheckpoint; callerstate isreconstructed beforecontinuation.','remaining':'General nativeatlas AST/branch/loop lowering and actualphysical source/clock remain; this is a new fixedtable sourceprogram, not the old binarymultiplicationtable oranarbitrarydispatcher.'}
  (D/'adaptive-source-recorder-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS fixedadaptiveTM andliteral7rulerecorder',len(conditional),flush=True)
