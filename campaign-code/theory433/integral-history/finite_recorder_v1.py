"""Literal source376 seven-rule recorder on actual finite Gamma product tables."""
from pathlib import Path
import json,sys,hashlib,importlib.util,copy
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'campaign-code/theory433/analytic'));spec=importlib.util.spec_from_file_location('unary433',D/'peer-snapshots/analytic-unary_tm_v1.py');U=importlib.util.module_from_spec(spec);spec.loader.exec_module(U)
Q=U.STATES;Sigma=U.ALPHABET;records=sorted(U.TABLE);rid={r:i for i,r in enumerate(records)};hist=['E','P']+list(range(len(records)));table={};kind={};incoming={};inverse={}
def add(q,s,nq,t,d,k):
 key=(q,s);assert key not in table;table[key]=(nq,t,d);kind[key]=k
 if nq in incoming:assert incoming[nq]==d
 incoming[nq]=d;ik=(nq,t);assert ik not in inverse,(q,s,nq,t)
 inverse[ik]=(q,s,d)
for r in records:
 q,a=r;j=rid[r];qn,b,d=U.TABLE[r]
 for l in hist:
  if l!='P':add(('S',q),(a,l,0),('A',j),(b,l,0),d,1)
 for c in Sigma:
  for l in hist:
   if l!='P':
    add(('A',j),(c,l,0),('R',j),(c,l,1),1,2)
    add(('R',j),(c,l,0),('R',j),(c,l,0),1,3)
  add(('R',j),(c,'P',0),('F',qn),(c,j,0),1,4)
for q in Q:
 for c in Sigma:
  add(('F',q),(c,'E',0),('L',q),(c,'P',0),-1,5)
  for l in hist:
   if l!='P':
    add(('L',q),(c,l,0),('L',q),(c,l,0),-1,6)
    add(('L',q),(c,l,1),('S',q),(c,l,0),0,7)
assert len(table)==len(inverse)
def execute(j):
 req,ops=U.gamma_operands()
 if type(j)is not int or not 0<=j<len(ops):raise ValueError('actual Gamma operation_index required')
 op=ops[j];base=U.initial(op['a'],op['b']);tape={i:(a,'E',0)for i,a in base['tape'].items()};tape[2]=(tape.get(2,('_','E',0))[0],'P',0)
 # Opaque law registers are a finite binary tape block to the left of the work region.
 law=json.dumps(req,sort_keys=True).encode();bits=''.join(format(x,'08b')for x in law)
 for i,b in enumerate(bits):tape[-i-2]=('X'if b=='0'else'Y','E',0)
 initial=copy.deepcopy(tape);control=('S',base['state']);head=0;n=0;micro=0;counts=[0]*7;trace=[];checkpoint=[];dig=hashlib.sha256()
 while base['state']not in U.HALT:
  new=U.step(base);expected=2*(2+n-new['head'])+4;local=0
  while True:
   oldhead=head;oldq=control;read=tape.get(head,('_','E',0));key=(control,read)
   if key not in table:raise ValueError('undefined recorder local transition')
   nq,write,d=table[key];tape[head]=write;head+=d;control=nq;local+=1;micro+=1;counts[kind[key]-1]+=1
   iq,ir,idd=inverse[(control,write)];assert iq==oldq and ir==read and idd==d and head-idd==oldhead
   trace.append((oldhead,oldq,read,control,write,d));dig.update(repr(trace[-1]).encode())
   if control[0]=='S':break
  assert local==expected and control==('S',new['state'])and head==new['head']
  assert all(tape.get(i,('_','E',0))[0]==c for i,c in new['tape'].items())
  assert all(m==0 for _,_,m in tape.values());assert tape[3+n][1]=='P'
  checkpoint.append(dict(base_index=n,next_head=head,local_steps=local,formula=expected));base=new;n+=1
  if micro>2000000:raise ValueError('bounded recorder budget')
 assert all(tape[-i-2][0]==('X'if b=='0'else'Y')for i,b in enumerate(bits))
 finalq,finalhead=control,head
 for oldhead,oldq,read,nq,write,d in reversed(trace):
  assert control==nq and head==oldhead+d and tape[oldhead]==write
  iq,ir,idd=inverse[(control,tape[oldhead])];head-=idd;control=iq;tape[head]=ir
 # Normalize written blank cells before comparison; all complete symbols restored.
 keys=set(initial)|set(tape);assert all(initial.get(i,('_','E',0))==tape.get(i,('_','E',0))for i in keys)
 assert control==('S','seek_a')and head==0
 result=U.multiply(op['a'],op['b'],False);assert result['steps']==n
 return dict(operation_index=j,actual_operation=op,product=result['result'],base_steps=n,recorder_microsteps=micro,seven_rule_counts=counts,checkpoint_latency=checkpoint,trace_sha256=dig.hexdigest(),every_microstep_executed_and_reversed=True,law_register_binary_block_unchanged=True,first_unread_indices=[len(x)for x in req['prefixes']],original_arithmetic_before_after_retained=True,physical_clock=False,native_composition=False,source_guard='A literal finite-table arithmetic component on retained Gamma operands; it does not lower the whole rational recurrence or execute the opaque original DPP laws.')
if __name__=='__main__':
 rows=[execute(i)for i in[0,1,3]]
 for bad in[True,-1,999]:
  try:execute(bad);raise AssertionError('hostile accepted')
  except ValueError:pass
 out=dict(schema='Theory433FiniteAlphabetRecorder-v1',status='PASS',finite_original_states=len(Q),finite_work_alphabet=len(Sigma),finite_instruction_records=len(records),finite_complete_alphabet=len(Sigma)*len(hist)*2,literal_recorder_table_size=len(table),all_allowed_local_inverse_checks=len(inverse),incoming_displacement_guards=True,rows=rows,hostile_bad_operation_index_rejected=True,source='OAI376 finite recording table lemma, literal seven rules; every initialized microstep now executed and reversed.',cost='sum_(n=0)^(N-1) [2(r0+n-h_(n+1))+4], r0=2. Head movement is retained; N^2+7N applies only to the earlier zero-head macro stream.',remaining='Whole rational Gamma/Beta recurrence, signed/reduced encoding, native Source grammar registration, a physical iid unread-source clock and original joint-law execution remain.',automatic_promotions=0)
 (D/'finite-recorder-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS finite recorder',len(table),'local inverses',[(r['product'],r['base_steps'],r['recorder_microsteps'])for r in rows])
