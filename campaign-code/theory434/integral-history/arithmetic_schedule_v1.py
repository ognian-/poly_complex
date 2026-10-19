"""Literal finite unary addition plus retained multiplication on actual Gamma recurrence steps.
Fixed external register schedule is checked; no one-head full-interpreter claim.
"""
from pathlib import Path
from fractions import Fraction as Q
import json,sys,importlib.util,copy,math,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'campaign-code/theory433/analytic'))
s=importlib.util.spec_from_file_location('unary',R/'campaign-code/theory433/analytic/unary_tm_v1.py');U=importlib.util.module_from_spec(s);s.loader.exec_module(U)
ALPHABET=['$','1','#','X','Y','_'];HALT=['halt','reject'];STATES=['seek_a','append_a','return_a','seek_b','append_b','return_b']+HALT;TABLE={}
def add(q,x,nq,y,d):TABLE[q,x]=(nq,y,d)
add('seek_a','$','seek_a','$',1);add('seek_a','X','seek_a','X',1);add('seek_a','1','append_a','X',1);add('seek_a','#','seek_b','#',1)
for x in['1','X','Y','#']:add('append_a',x,'append_a',x,1)
add('append_a','_','return_a','1',-1)
for x in['1','X','Y','#']:add('return_a',x,'return_a',x,-1)
add('return_a','$','seek_a','$',1);add('seek_b','Y','seek_b','Y',1);add('seek_b','1','append_b','Y',1);add('seek_b','#','halt','#',0)
for x in['1','Y','#']:add('append_b',x,'append_b',x,1)
add('append_b','_','return_b','1',-1);add('return_b','1','return_b','1',-1);add('return_b','#','seek_b','#',-1)
# return_b must scan marked second operand back to first separator, then restart.
# Replace its separator transition with a separate rewind state, to distinguish output separator.
STATES.insert(-2,'rewind_b');TABLE['return_b','#']=('rewind_b','#',-1)
for x in['1','Y']:add('rewind_b',x,'rewind_b',x,-1)
add('rewind_b','#','seek_b','#',1)
for q in STATES:
 if q not in HALT:
  for x in ALPHABET:TABLE.setdefault((q,x),('reject',x,0))
def sum_unary(a,b):
 if type(a)is not int or type(b)is not int or not 0<=a<=512 or not 0<=b<=512:raise ValueError('unary addition operands0..512 required')
 tape={i:c for i,c in enumerate('$'+'1'*a+'#'+'1'*b+'#')};q='seek_a';h=0;n=0;hist=[]
 while q not in HALT:
  x=tape.get(h,'_');nq,y,d=TABLE[q,x];hist.append((q,h,x,nq,y,d));tape[h]=y;h+=d;q=nq;n+=1
  if n>3000000:raise ValueError('addition budget')
 assert q=='halt';result=''.join(tape.get(i,'_')for i in range(a+b+3,max(tape,default=0)+1)).rstrip('_');assert result=='1'*(a+b)
 for oq,oh,x,nq,y,d in reversed(hist):assert q==nq and h==oh+d and tape[oh]==y;tape[oh]=x;q=oq;h=oh
 assert q=='seek_a'and h==0
 return dict(result=len(result),steps=n,every_step_reversed_with_retained_history=True)
def primitive(op,a,b):
 if op=='*':
  if type(a)is not int or type(b)is not int or not 0<=a<=64 or not 0<=b<=64:raise ValueError('changed unary product operands0..64 required')
  st=U.initial(a,b);steps=0
  while st['state']not in U.HALT:
   st=U.step(st);steps+=1
   if steps>3000000:raise ValueError('changed unary product budget')
  output=''.join(st['tape'].get(i,'_')for i in range(a+b+3,max(st['tape'],default=0)+1)).rstrip('_');assert st['state']=='halt'and output=='1'*(a*b)
  return dict(op=op,a=a,b=b,result=len(output),literal_steps=steps,finite_table='433unarymultiplication-changed64bound')
 z=sum_unary(a,b);return dict(op=op,a=a,b=b,result=z['result'],literal_steps=z['steps'],finite_table='434unaryaddition',inverse_audited=z['every_step_reversed_with_retained_history'])
def evaluate(j):
 req,ops=U.gamma_operands()
 if type(j)is not int or not 0<=j<len(ops):raise ValueError('actual Gamma operation index required')
 o=ops[j];st=o['actual_before'];aft=o['actual_after'];t=Q(st['term']);x=Q(st['x']);ss=Q(st['series']);n=st['n']+1;trace=[]
 def m(a,b):z=primitive('*',a,b);trace.append(z);return z['result']
 def a(x,y):z=primitive('+',x,y);trace.append(z);return z['result']
 tn=m(t.numerator,x.numerator);td=m(m(t.denominator,x.denominator),n);sn=a(m(ss.numerator,td),m(tn,ss.denominator));sd=m(ss.denominator,td)
 assert Q(tn,td)==Q(aft['term'])and Q(sn,sd)==Q(aft['series'])
 # Source10095 fixed cycle is an arithmetic schedule, not an instruction-cost theorem.
 # Changed source domain: retain integer operand registers and0,1,2, allowing repeats/padding. Divisions remain positive integral.
 cycle=['+','*','-','/'];phase=0;scheduled=[]
 for z in trace:
  while cycle[phase%4]!=z['op']:
   op=cycle[phase%4];aa,bb=(1,0)if op in['+','-']else(1,1);v=aa+bb if op=='+'else aa*bb if op=='*'else aa-bb if op=='-'else aa//bb;assert op!='/'or aa%bb==0 and v>0;scheduled.append(dict(op=op,a=aa,b=bb,result=v,padding=True,literal_step_cost=None));phase+=1
  scheduled.append(dict(z,padding=False));phase+=1
 assert [z['op']for z in scheduled]==[cycle[i%4]for i in range(len(scheduled))]
 return dict(operation_index=j,actual_request=req,actual_before=st,actual_after=aft,unreduced_term=[tn,td],unreduced_series=[sn,sd],literal_primitive_trace=trace,total_literal_primitive_steps=sum(z['literal_steps']for z in trace),fixed_cycle_schedule=scheduled,source_schedule_move_count=len(scheduled),source_perfect_schedule_claim=False,total_onehead_cost=None,guard='Each addition/multiplication is executed on its finite table; external tape loading, rational register dispatch, cycle padding and law comparisons are host operations. Primitive step sum is an exact component cost, not full one-head cost. No division, gcd, input-loading or physical iid lowering follows.')
if __name__=='__main__':
 rows=[evaluate(j)for j in[0,3,7]]
 for a,b in[(0,0),(0,7),(7,0),(5,8)]:assert sum_unary(a,b)['result']==a+b
 for bad in[True,-1,999]:
  try:evaluate(bad);raise AssertionError('bad accepted')
  except ValueError:pass
 out=dict(schema='Theory434ActualGammaFiniteArithmeticSchedule-v1',status='PASS',rows=rows,addition_table=[dict(state=q,read=x,next_state=nq,write=y,move=d)for(q,x),(nq,y,d)in sorted(TABLE.items())],addition_states=STATES,alphabet=ALPHABET,changed_actual_exp_steps=True,hostile_bad_operations_rejected=True,hostile_source_unit_cost_substitution_rejected=True,native_composable=False,full_interpreter=False,physical_clock=False,automatic_promotions=0)
 (D/'arithmetic-schedule-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual Gamma exp-step arithmetic',[(r['operation_index'],r['unreduced_term'],r['unreduced_series'],r['total_literal_primitive_steps'],r['source_schedule_move_count'])for r in rows])
