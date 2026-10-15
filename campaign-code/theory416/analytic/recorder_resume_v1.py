"""Reachability-checked resumption at exact seven-rule recorder checkpoints."""
from pathlib import Path
import importlib.util,json,sys,copy
sp=importlib.util.spec_from_file_location('source415','campaign-code/theory415/integral-history/binary_multiplication_recorder_v1.py');source=importlib.util.module_from_spec(sp);sp.loader.exec_module(source)
def initial(a,b):
 aa=bin(a)[2:][::-1];bb=bin(b)[2:][::-1];N=len(aa)+len(bb)+1;w={0:'L',N+1:'R'}
 for j in range(N):w[j+1]=f'{aa[j]if j<len(aa)else 0}{bb[j]if j<len(bb)else 2}00'
 return N,w
def encode(d,blank):return [[i,v]for i,v in sorted(d.items())if v!=blank]
def validate_checkpoint(c,a,b):
 if type(c)is not dict or set(c)!={'source_steps','recorder_steps','state','head','work','history'}:raise ValueError('checkpoint exact schema')
 n=c['source_steps']
 if type(n)is not int or not 0<=n<=10000 or type(c['history'])is not list or len(c['history'])!=n:raise ValueError('checkpoint bounded history')
 N,w=initial(a,b);state='start';h=0;cost=0
 for j,rec in enumerate(c['history']):
  if rec!=[state,w.get(h,'_')]:raise ValueError('checkpoint history fails actual source transition')
  nxt=source.transition(state,w.get(h,'_'))
  if nxt is None:raise ValueError('history continues after halt')
  state,wr,mv=nxt;w[h]=wr;h+=mv;cost+=2*(2+j-h)+4
 if c['state']!=state or c['head']!=h or c['recorder_steps']!=cost or c['work']!=encode(w,'_'):raise ValueError('checkpoint reachable configuration mismatch')
 return N,w,state,h,cost

def execute(z):
 if type(z)is not dict or set(z)!={'schema','left','right','additional_recorder_budget','checkpoint'}or z['schema']!='Theory416RecorderResumeRequest-v1':raise ValueError('request exact schema')
 a,b,budget=z['left'],z['right'],z['additional_recorder_budget']
 if any(type(v)is not int or not 0<=v<=255 for v in [a,b])or type(budget)is not int or not 1<=budget<=20000000:raise ValueError('bounded integer operands/budget')
 c=z['checkpoint'];validation=0
 if c is None:N,w=initial(a,b);state='start';head=0;cost=0;ns=0;hist={2:'P'};records=[]
 else:
  N,w,state,head,cost=validate_checkpoint(c,a,b);ns=c['source_steps'];validation=ns;records=copy.deepcopy(c['history']);hist={2+j:tuple(rec)for j,rec in enumerate(records)};hist[2+ns]='P'
 control=('S',state);mark={};spent=0;counts=[0]*7
 def sym(h):return (w.get(h,'_'),hist.get(h,'E'),mark.get(h,0))
 def apply(rule,new,write,move):
  nonlocal control,head,spent
  old=control;read=sym(head);wc,wl,wm=write;t,k=new
  if t=='A':inverse=(('S',k[0]),(k[1],wl,0))
  elif t=='R':inverse=(('A',k)if wm==1 else('R',k),(wc,wl,0))
  elif t=='F':inverse=(('R',wl),(wc,'P',0))
  elif t=='L':inverse=(('F',k)if wl=='P'else('L',k),(wc,'E'if wl=='P'else wl,0))
  elif t=='S':inverse=(('L',k),(wc,wl,1))
  assert inverse==(old,read)
  w[head]=wc;hist[head]=wl;mark[head]=wm;head+=move;control=new;spent+=1;counts[rule-1]+=1
 while control!=('S','halt'):
  state=control[1];read=sym(head);qn,wr,mv=source.transition(state,read[0]);hp=head+mv;front=2+ns;step=2*(front-hp)+4
  if spent+step>budget:break
  rec=(state,read[0]);start=spent
  apply(1,('A',rec),(wr,read[1],0),mv);read=sym(head);apply(2,('R',rec),(read[0],read[1],1),1)
  while sym(head)[1]!='P':read=sym(head);apply(3,('R',rec),read,1)
  read=sym(head);apply(4,('F',qn),(read[0],rec,0),1);read=sym(head);apply(5,('L',qn),(read[0],'P',0),-1)
  while sym(head)[2]==0:read=sym(head);apply(6,('L',qn),read,-1)
  read=sym(head);apply(7,('S',qn),(read[0],read[1],0),0)
  assert spent-start==step and head==hp and all(v==0 for v in mark.values())
  records.append(list(rec));ns+=1
 checkpoint={'source_steps':ns,'recorder_steps':cost+spent,'state':control[1],'head':head,'work':encode(w,'_'),'history':records}
 validate_checkpoint(checkpoint,a,b)
 out={'schema':'Theory416RecorderResumeOutput-v1','status':'PASS'if control==('S','halt')else 'BUDGET_EXHAUSTED','left':a,'right':b,'additional_recorder_steps':spent,'validation_source_steps':validation,'rule_counts':counts,'checkpoint':checkpoint,'continuation_accepted':c is not None,'all_literal_inverse_rows_checked':True,'native_composable':False,'automatic_promotions':0}
 if out['status']=='PASS':out['value']=sum(int(w[j+1][2])*2**j for j in range(N))
 return out
if __name__=='__main__':
 if len(sys.argv)>1:
  try:print(json.dumps(execute(__import__('strict_request_v1').read(sys.argv[1])),indent=2))
  except(ValueError,TypeError,KeyError)as e:print(json.dumps({'status':'REJECT','reason':str(e)}));sys.exit(2)
 else:
  rows=[]
  for a,b in [(37,19),(83,47),(255,129)]:
   c=None;pieces=[]
   while True:
    z={'schema':'Theory416RecorderResumeRequest-v1','left':a,'right':b,'additional_recorder_budget':30000,'checkpoint':c};r=execute(z);pieces.append({'status':r['status'],'steps':r['additional_recorder_steps'],'validation':r['validation_source_steps']});c=r['checkpoint']
    if r['status']=='PASS':break
    assert len(pieces)<100
   assert r['value']==a*b
   whole=execute(dict(z,checkpoint=None,additional_recorder_budget=20000000));assert whole['checkpoint']==c and whole['value']==r['value']
   tamper=copy.deepcopy(c);tamper['work'][1][1]='0000'
   try:execute(dict(z,checkpoint=tamper))
   except ValueError:hostile=True
   else:hostile=False
   assert hostile
   rows.append({'left':a,'right':b,'value':r['value'],'pieces':pieces,'same_complete_checkpoint_as_uninterrupted':True,'tampered_work_rejected':True,'source_steps':c['source_steps'],'recorder_steps':c['recorder_steps']})
  Path(__file__).with_name('recorder-resume-output-v1.json').write_text(json.dumps({'schema':'Theory416RecorderResumeChecks-v1','status':'PASS','checks':rows,'guard':'Input checkpoint must reconstruct from actual input and full source history, with exact total cost. Arbitrary caller tape, missing history, or product-only certificate rejected. Validation source work is separately reported.','remaining':'Host orchestration is still not a native grammar loop or physical clock.','automatic_promotions':0},indent=2)+'\n');print('PASS checked continuation with actual seven-rule execution and hostile checkpoint')
