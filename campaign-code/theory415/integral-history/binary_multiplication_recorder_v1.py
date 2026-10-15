"""Finite-table binary multiplication and literal seven-rule recorder.
The input is a finite four-track word. The table is independent of operand lengths.
"""
from pathlib import Path
from itertools import product
import argparse,json,hashlib
ALPHABET=['L','R','_']+[''.join(map(str,z))for z in product([0,1],[0,1,2],[0,1],[0,1])]
STATES=['start','find','retadd','retshift','retfind','add0','add1','shift0','shift1']
def transition(q,a):
 if q=='halt':return None
 if q not in STATES or a not in ALPHABET:raise ValueError('source state/alphabet')
 if q=='start' and a=='L':return('find',a,1)
 if q in ['retadd','retshift','retfind']:
  if a=='L':return({'retadd':'add0','retshift':'shift0','retfind':'find'}[q],a,1)
  return(q,a,-1)
 if len(a)==4:
  d,b,c,p=map(int,a)
  if q=='find':
   if b==2:return('halt',a,0)
   if p:return(q,a,1)
   return('retadd' if b else 'retshift',f'{d}{b}{c}1',-1)
  if q.startswith('add'):
   z=d+c+int(q[-1]);return('add'+str(z//2),f'{d}{b}{z%2}{p}',1)
  if q.startswith('shift'):return('shift'+str(d),f'{q[-1]}{b}{c}{p}',1)
 if a=='R' and q=='add0':return('retshift',a,-1)
 if a=='R' and q=='shift0':return('retfind',a,-1)
 # Totalization is the source convention. Valid encoded operands never use it.
 return('halt',a,0)
def execute(z):
 if type(z)is not dict or set(z)!={'schema','left','right','recorder_step_budget'}or z['schema']!='Theory415BinaryMultiplicationRecorderRequest-v1':raise ValueError('exact request schema')
 a,b,budget=z['left'],z['right'],z['recorder_step_budget']
 if any(type(x)is not int or not 0<=x<=65535 for x in[a,b]):raise ValueError('binary operands integers 0..65535')
 if type(budget)is not int or not 1<=budget<=20000000:raise ValueError('recorder budget 1..20000000')
 aa=bin(a)[2:][::-1];bb=bin(b)[2:][::-1];N=len(aa)+len(bb)+1;work={0:'L',N+1:'R'}
 for j in range(N):work[j+1]=f'{aa[j] if j<len(aa) else 0}{bb[j] if j<len(bb) else 2}{0}{0}'
 hist={2:'P'};mark={};control=('S','start');head=0;local=0;counts=[0]*7;trace=hashlib.sha256();macro=[];ns=0;cost=0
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
  if local+stepcost>budget:return {'schema':'Theory415BinaryMultiplicationRecorderResponse-v1','status':'BUDGET_EXHAUSTED','source_steps':ns,'recorder_steps':local,'next_required_recorder_steps':stepcost,'partial_source_configuration':{'state':state,'head':head,'work_tape':[[i,work[i]]for i in sorted(work)if work[i]!='_']},'continuation_accepted':False,'automatic_promotions':0}
  rec=(state,read[0]);start=local;sourcehead=head
  apply(1,('A',rec),(wr,read[1],0),mv);read=sym(head);apply(2,('R',rec),(read[0],read[1],1),1)
  while sym(head)[1]!='P':read=sym(head);apply(3,('R',rec),read,1)
  read=sym(head);apply(4,('F',qn),(read[0],rec,0),1);read=sym(head);apply(5,('L',qn),(read[0],'P',0),-1)
  while sym(head)[2]==0:read=sym(head);apply(6,('L',qn),read,-1)
  read=sym(head);apply(7,('S',qn),(read[0],read[1],0),0)
  assert head==hp and local-start==stepcost and hist[front]==rec and hist[front+1]=='P'and all(v==0 for v in mark.values())
  macro.append({'source_step':ns,'control':state,'read':rec[1],'head':sourcehead,'next_head':hp,'next_control':qn,'written':wr,'recorder_cost':stepcost});ns+=1;cost+=stepcost
 value=sum(int(work[j+1][2])*2**j for j in range(N));assert value==a*b and local==cost
 table=[{'state':q,'read':c,'next':transition(q,c)}for q in STATES for c in ALPHABET]
 return {'schema':'Theory415BinaryMultiplicationRecorderResponse-v1','status':'PASS','left':a,'right':b,'value':value,'source_steps':ns,'recorder_steps':local,'rule_counts':counts,'source_macro_history':macro,'source_table_sha256':hashlib.sha256(json.dumps(table,sort_keys=True).encode()).hexdigest(),'source_state_count':len(STATES)+1,'source_alphabet_size':len(ALPHABET),'trace_sha256':trace.hexdigest(),'full_tape_after':[work[i]for i in range(N+2)],'all_literal_inverse_rows_checked':True,'source_table_independent_of_operands':True,'native_composable':False,'physical_clock_identified':False,'automatic_promotions':0}
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
 try:
  def obj(items):
   z={}
   for k,v in items:
    if k in z:raise ValueError('duplicate key')
    z[k]=v
   return z
  raw=Path(args.input).read_bytes()
  if len(raw)>2048:raise ValueError('input byte budget')
  out=execute(json.loads(raw,object_pairs_hook=obj));print(json.dumps(out));return 0 if out['status']=='PASS'else 3
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps({'status':'GUARD_REJECTED','reason':str(e),'automatic_promotions':0}));return 2
if __name__=='__main__':raise SystemExit(main())
