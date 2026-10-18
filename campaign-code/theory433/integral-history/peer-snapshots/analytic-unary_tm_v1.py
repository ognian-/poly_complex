"""A literal one-head finite-table arithmetic primitive for actual Gamma products."""
from pathlib import Path
import json,copy,importlib.util,sys,hashlib
from fractions import Fraction as F
from service_common_v1 import run,pin
ALPHABET=['$','1','#','X','Y','_'];HALT=['halt','reject']
STATES=['seek_a','seek_sep','seek_b','append','return_second','return_first','restore_b','rewind_a']+HALT
TABLE={}
def add(q,read,nq,write,move):TABLE[(q,read)]=(nq,write,move)
add('seek_a','$','seek_a','$',1);add('seek_a','X','seek_a','X',1);add('seek_a','1','seek_sep','X',1);add('seek_a','#','halt','#',0)
for x in ['1','X']:add('seek_sep',x,'seek_sep',x,1)
add('seek_sep','#','seek_b','#',1);add('seek_b','Y','seek_b','Y',1);add('seek_b','1','append','Y',1);add('seek_b','#','restore_b','#',-1)
for x in ['1','Y','#']:add('append',x,'append',x,1)
add('append','_','return_second','1',-1);add('return_second','1','return_second','1',-1);add('return_second','#','return_first','#',-1)
for x in ['1','Y']:add('return_first',x,'return_first',x,-1)
add('return_first','#','seek_b','#',1)
for x in ['1','Y']:add('restore_b',x,'restore_b','1',-1)
add('restore_b','#','rewind_a','#',-1)
for x in ['1','X']:add('rewind_a',x,'rewind_a',x,-1)
add('rewind_a','$','seek_a','$',1)
for q in STATES:
 if q not in HALT:
  for x in ALPHABET:TABLE.setdefault((q,x),('reject',x,0))
def table_rows():return [dict(state=q,read=x,next_state=nq,write=y,move=d)for(q,x),(nq,y,d)in sorted(TABLE.items())]
def initial(a,b):
 return dict(state='seek_a',head=0,tape={i:c for i,c in enumerate('$'+'1'*a+'#'+'1'*b+'#')})
def step(st):
 if st['state']in HALT:return None
 s=copy.deepcopy(st);x=s['tape'].get(s['head'],'_');nq,y,d=TABLE[(s['state'],x)];s['tape'][s['head']]=y;s['head']+=d;s['state']=nq;return s
def multiply(a,b,keep_trace=True):
 if type(a)is not int or type(b)is not int or not 0<=a<=24 or not 0<=b<=24:raise ValueError('public unary operand bound0..24')
 s=initial(a,b);hist=[];count=0
 while s['state']not in HALT:
  new=step(s)
  if keep_trace:hist.append(dict(index=count,state_before=s,state_after=new))
  s=new;count+=1
  if count>10**6:raise ValueError('step cap')
 out=''.join(s['tape'].get(i,'_')for i in range(a+b+3,max(s['tape'],default=0)+1)).rstrip('_')
 assert s['state']=='halt' and out=='1'*(a*b)
 return dict(result=len(out),steps=count,final_state=s,trace=hist)
def gamma_operands():
 sp=importlib.util.spec_from_file_location('erlang432','campaign-code/theory432/analytic/erlang_machine_v1.py');g=importlib.util.module_from_spec(sp);sp.loader.exec_module(g)
 req=json.load(open('campaign-code/theory432/analytic/bits-request-v1.json'));req.update(shapes=[2,3],grid_bits=4)
 s=g.initial(req);ops=[]
 while len(ops)<8:
  new=g.step(s)
  if new is None:break
  if s['phase']=='exp-step':
   t,x=F(s['term']),F(s['x']);n=s['n']+1
   for name,a,b in [('term-numerator-times-x-numerator',t.numerator,x.numerator),('term-denominator-times-x-denominator',t.denominator,x.denominator),('denominator-times-next-index',t.denominator*x.denominator,n)]:
    if 1<a<=24 and 1<b<=24:ops.append(dict(operation=name,a=a,b=b,actual_before=s,actual_after=new))
  s=new
 return req,ops
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','operation_index'}or z['schema']!='Theory433UnaryGammaRequest-v1'or z['receiver']!='actual-Gamma-exp-step-unary-multiplication':raise ValueError('actual Gamma product receiver required')
 j=z['operation_index'];req,ops=gamma_operands()
 if type(j)is not int or not 0<=j<len(ops):raise ValueError('actual selected operation index required')
 op=ops[j];result=multiply(op['a'],op['b'],False)
 return dict(schema='Theory433UnaryGammaOutput-v1',status='PASS',request=z,actual_operation=op,finite_machine={'states':STATES,'alphabet':ALPHABET,'blank':'_','halting':HALT,'initial_state':'seek_a','initial_head':0,'table':table_rows()},result=result,law_registers_unchanged=req,proof='Outer marking loop consumes exactly a first-operand marks. Each inner loop consumes exactly b second-operand marks, appending one output1 per mark, then restores all Y to1. No transition contains arithmetic on encoded operands. Product count a*b is only the external validator.',remaining='Unary multiplication is a literal finite-table component. Whole rational recurrence, signed/reduced encodings, noninteger Gamma/Thorin, efficient bit complexity, native Source registration and physical iid clock remain.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
