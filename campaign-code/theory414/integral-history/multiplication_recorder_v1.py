"""Fixed one-head unary multiplication table, with literal source recorder.
Public checked instances are bounded. The accompanying invariant proves all
finite unary operands. No random input or physical clock is supplied here.
"""
from pathlib import Path
import argparse,json,hashlib
ALPHABET='L1ABXY_'
STATES=['start','scanA','toB','scanB','append','backB','rewindB','restoreB','rewindA']
def transition(q,a):
 if q=='halt':return None
 if q not in STATES or a not in ALPHABET:raise ValueError('source state/alphabet')
 table={
  ('start','L'):('scanA','L',1),
  ('scanA','X'):('scanA','X',1),('scanA','1'):('toB','X',1),('scanA','A'):('halt','A',0),
  ('toB','1'):('toB','1',1),('toB','X'):('toB','X',1),('toB','A'):('scanB','A',1),
  ('scanB','Y'):('scanB','Y',1),('scanB','1'):('append','Y',1),('scanB','B'):('restoreB','B',-1),
  ('append','1'):('append','1',1),('append','Y'):('append','Y',1),('append','B'):('append','B',1),('append','_'):('backB','1',-1),
  ('backB','1'):('backB','1',-1),('backB','B'):('rewindB','B',-1),
  ('rewindB','1'):('rewindB','1',-1),('rewindB','Y'):('rewindB','Y',-1),('rewindB','A'):('scanB','A',1),
  ('restoreB','Y'):('restoreB','1',-1),('restoreB','1'):('restoreB','1',-1),('restoreB','A'):('rewindA','A',-1),
  ('rewindA','X'):('rewindA','X',-1),('rewindA','1'):('rewindA','1',-1),('rewindA','L'):('scanA','L',1)}
 return table.get((q,a),('halt',a,0))
def execute(z):
 if type(z)is not dict or set(z)!={'schema','left','right','recorder_step_budget'}or z['schema']!='Theory414MultiplicationRecorderRequest-v1':raise ValueError('exact request schema')
 a,b,budget=z['left'],z['right'],z['recorder_step_budget']
 if any(type(x)is not int or not 0<=x<=8 for x in [a,b]):raise ValueError('unary operands integers 0..8')
 if type(budget)is not int or not 1<=budget<=20000000:raise ValueError('recorder budget 1..20000000')
 work=dict(enumerate('L'+'1'*a+'A'+'1'*b+'B'));hist={2:'P'};mark={};control=('S','start');head=0;local=0;counts=[0]*7;trace=hashlib.sha256();macro=[];ns=0;cost=0
 def sym(h):return(work.get(h,'_'),hist.get(h,'E'),mark.get(h,0))
 def apply(rule,new,write,move):
  nonlocal head,control,local
  old=control;read=sym(head);wc,wl,wm=write;t,k=new
  if t=='A':inverse=(('S',k[0]),(k[1],wl,0))
  elif t=='R':inverse=(('A',k)if wm==1 else('R',k),(wc,wl,0))
  elif t=='F':inverse=(('R',wl),(wc,'P',0))
  elif t=='L':inverse=(('F',k)if wl=='P'else('L',k),(wc,'E'if wl=='P'else wl,0))
  elif t=='S':inverse=(('L',k),(wc,wl,1))
  assert inverse==(old,read)
  trace.update(repr((rule,head,old,read,new,write,move)).encode());work[head]=wc;hist[head]=wl;mark[head]=wm;head+=move;control=new;local+=1;counts[rule-1]+=1
 while control!=('S','halt'):
  state=control[1];read=sym(head);qn,wr,mv=transition(state,read[0]);hp=head+mv;front=2+ns;stepcost=2*(front-hp)+4
  if local+stepcost>budget:return {'status':'BUDGET_EXHAUSTED','source_steps':ns,'recorder_steps':local,'next_required_recorder_steps':stepcost,'automatic_promotions':0}
  rec=(state,read[0]);start=local;sourcehead=head
  apply(1,('A',rec),(wr,read[1],0),mv);read=sym(head);apply(2,('R',rec),(read[0],read[1],1),1)
  while sym(head)[1]!='P':read=sym(head);apply(3,('R',rec),read,1)
  read=sym(head);apply(4,('F',qn),(read[0],rec,0),1);read=sym(head);apply(5,('L',qn),(read[0],'P',0),-1)
  while sym(head)[2]==0:read=sym(head);apply(6,('L',qn),read,-1)
  read=sym(head);apply(7,('S',qn),(read[0],read[1],0),0)
  assert head==hp and local-start==stepcost and hist[front]==rec and hist[front+1]=='P' and all(v==0 for v in mark.values())
  macro.append({'source_step':ns,'control':state,'read':rec[1],'head':sourcehead,'next_head':hp,'next_control':qn,'written':wr,'recorder_cost':stepcost});ns+=1;cost+=stepcost
 end=a+b+2;value=0
 while work.get(end+1+value,'_')=='1':value+=1
 assert value==a*b and local==cost
 table=[{'state':q,'read':c,'next':transition(q,c)}for q in STATES for c in ALPHABET]
 return {'schema':'Theory414MultiplicationRecorderResponse-v1','status':'PASS','left':a,'right':b,'value':value,'source_steps':ns,'recorder_steps':local,'recorder_cost_formula':'sum_n [2*(2+n-next_head_n)+4]','rule_counts':counts,'source_macro_history':macro,'source_table_sha256':hashlib.sha256(json.dumps(table,sort_keys=True).encode()).hexdigest(),'source_state_count':len(STATES)+1,'source_alphabet':ALPHABET,'trace_sha256':trace.hexdigest(),'full_tape_after':''.join(work.get(i,'_')for i in range(end+value+2)),'all_literal_inverse_rows_checked':True,'source_table_independent_of_operands':True,'native_composable':False,'physical_clock_identified':False,'automatic_promotions':0}
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  def obj(items):
   z={}
   for k,v in items:
    if k in z:raise ValueError('duplicate key')
    z[k]=v
   return z
  raw=Path(a.input).read_bytes()
  if len(raw)>2048:raise ValueError('input byte budget')
  out=execute(json.loads(raw,object_pairs_hook=obj));print(json.dumps(out));return 0 if out['status']=='PASS'else 3
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps({'status':'GUARD_REJECTED','reason':str(e),'automatic_promotions':0}));return 2
if __name__=='__main__':raise SystemExit(main())
