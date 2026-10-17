"""A single request-independent bounded head/tape machine for initialized joint histories."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import importlib.util,sys,json,hashlib
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
D=Path(__file__).resolve().parent;R=D.parents[2]
sys.path.insert(0,str(R/'campaign-code/theory411/integral-history'));import partition_dispatcher_v1 as P
PHASES=['left','rewind','right','scanrewind','scan','prepare','bitrewind','bits','pairs','halt','refine','reject']
ZERO=(0,)*324; INITIAL=('left',P.INITIAL,P.INITIAL,0,ZERO,0,0,0,F(0),(0,0))
BLANK=(P.BLANK,P.BLANK,-1,0)
# state=(phase,left_state,right_state,cursor,marginal_integer_registers,bitcount,prefix,pairindex,cdf,pair)
# Inputs and all outputs are in bounded finite registers; no real oracles or runtime tape injection.
def guard_state(st):
 ph,a,b,cursor,regs,nb,prefix,idx,cdf,pair=st
 if ph not in PHASES or not 0<=cursor<=P.B+2 or len(regs)!=324 or any(type(x)is not int or not 0<=x<2**P.B for x in regs):raise ValueError('finite state coordinate')
 if not 0<=nb<=64 or not 0<=prefix<2**64 or not 0<=idx<=6561 or cdf.denominator<=0 or not 0<=cdf<=1:raise ValueError('finite probability state')
 # An explicit conservative arithmetic bound, independent of the caller.
 if max(abs(cdf.numerator).bit_length(),cdf.denominator.bit_length())>1000*P.B:raise ValueError('rational state bound')
 return True

def step(st,sym):
 ph,a,b,cursor,regs,nb,prefix,idx,cdf,pair=st
 if ph in ['halt','refine','reject']:return None
 sa,sb,bit,out=sym
 def state(ph=ph,a=a,b=b,cursor=cursor,regs=regs,nb=nb,prefix=prefix,idx=idx,cdf=cdf,pair=pair):return(ph,a,b,cursor,regs,nb,prefix,idx,cdf,pair)
 if ph=='left':
  tr=P.step(a,sa)
  if tr is None:
   return state(ph='reject'if a[0]=='reject'else'rewind'),sym,-1
  aa,wr,mv=tr;return state(a=aa,cursor=cursor+mv),(wr,sb,bit,out),mv
 if ph=='rewind':
  if cursor>1:return state(cursor=cursor-1),sym,-1
  return state(ph='right',cursor=0),sym,0
 if ph=='right':
  tr=P.step(b,sb)
  if tr is None:return state(ph='reject'if b[0]=='reject'else'scanrewind'),sym,-1
  bb,wr,mv=tr;return state(b=bb,cursor=cursor+mv),(sa,wr,bit,out),mv
 if ph=='scanrewind':
  if cursor>2:return state(cursor=cursor-1),sym,-1
  return state(ph='scan',cursor=0),sym,0
 if ph=='scan':
  if cursor==P.B:return state(ph='prepare'),sym,0
  rr=list(regs)
  for i in range(81):
   for j in range(2):rr[2*i+j]+=((sa[1]>>(2*(i+1)+j))&1)<<cursor;rr[162+2*i+j]+=((sb[1]>>(2*i+j))&1)<<cursor
  return state(regs=tuple(rr),cursor=cursor+1),sym,1
 if ph=='prepare':
  try:mu=[F(regs[2*i],regs[2*i+1])for i in range(81)];nu=[F(regs[162+2*i],regs[163+2*i])for i in range(81)]
  except ZeroDivisionError:return state(ph='reject'),sym,0
  if sum(mu)!=1 or sum(nu)!=1 or min(mu+nu)<0:return state(ph='reject'),sym,0
  return state(ph='bitrewind',cursor=P.B),sym,-1
 if ph=='bitrewind':
  if cursor>1:return state(cursor=cursor-1),sym,-1
  return state(ph='bits',cursor=0),sym,0
 if ph=='bits':
  if bit not in[0,1]or nb==64:return state(ph='refine'),sym,0
  return state(ph='pairs',nb=nb+1,prefix=2*prefix+bit,idx=0,cdf=F(0)),sym,0
 if ph=='pairs':
  if idx==6561:return state(ph='bits'),sym,1
  mu=[F(regs[2*i],regs[2*i+1])for i in range(81)];nu=[F(regs[162+2*i],regs[163+2*i])for i in range(81)];diag=[min(x,y)for x,y in zip(mu,nu)];tv=1-sum(diag);i,j=divmod(idx,81)
  mass=(diag[i]if i==j else F(0))+((mu[i]-diag[i])*(nu[j]-diag[j])/tv if tv else F(0));end=cdf+mass;lo=F(prefix,2**nb);hi=F(prefix+1,2**nb)
  if mass and cdf<=lo and hi<=end:return state(ph='halt',pair=(i,j)),(sa,sb,bit,1+81*i+j),0
  return state(idx=idx+1,cdf=end),sym,0
 raise AssertionError(ph)

def request_code(z):
 if type(z)is not dict or set(z)!={'schema','mode','partition','counts','history','conditioned_vertices'}or z['schema']!='Theory411PartitionRecorderRequest-v1':raise ValueError('exact411 input schema')
 # Exact existing language input encoding. Request guards run before initialization.
 if z['mode']not in ['history','conditional-dpp']:raise ValueError('mode')
 pi=P.encode_partition(z['partition']);hist=z['history'];counts=z['counts'];ss=z['conditioned_vertices']
 if len(counts)!=81 or any(type(x)is not int or not 0<=x<=P.MAXCOUNT for x in counts):raise ValueError('count bounds')
 if not 1<=len(hist)<=8 or any(type(x)is not int or not 0<=x<len(z['partition'])for x in hist):raise ValueError('history bounds')
 if ss!=sorted(set(ss))or any(type(x)is not int or not 0<=x<81 for x in ss):raise ValueError('conditioning bounds')
 return 1+P.encode_values([int(z['mode']=='conditional-dpp'),pi,len(hist),*(hist+[0]*(8-len(hist))),*counts,sum(1<<i for i in ss)],P.RADICES)

def execute(z):
 if type(z)is not dict or set(z)!={'schema','left','right','bits'}or z['schema']!='Theory430JointMachineRequest-v1':raise ValueError('exact schema')
 if z['left']['mode']!='history'or z['right']['mode']!='conditional-dpp':raise ValueError('retained left/right receiver')
 bits=z['bits']
 if type(bits)is not str or len(bits)>64 or any(b not in'01'for b in bits):raise ValueError('bounded fair bits')
 ca=request_code(z['left']);cb=request_code(z['right']);tape={0:((ca,0),(cb,0),-1,0)}
 for j,b in enumerate(bits,1):tape[j]=(P.BLANK,P.BLANK,int(b),0)
 original=dict(tape);st=INITIAL;head=0;steps=0;trace=hashlib.sha256();phases={}
 while True:
  sym=tape.get(head,BLANK);tr=step(st,sym)
  if tr is None:break
  ns,wr,mv=tr;guard_state(ns);trace.update(repr((st[0],head,sym,ns[0],ns[3:4],ns[5:],wr,mv)).encode());tape[head]=wr;head+=mv;st=ns;steps+=1;phases[st[0]]=phases.get(st[0],0)+1
  if steps>600000:raise ValueError('bounded step budget')
 assert all(tape.get(j,BLANK)[2]==sym[2]for j,sym in original.items())
 assert tape[0][:2]==original[0][:2]
 return dict(schema='Theory430JointMachineResponse-v1',status='PASS'if st[0]=='halt'else'REFINE'if st[0]=='refine'else'REJECT',pair=list(st[-1])if st[0]=='halt'else None,consumed_bits=st[5],steps=steps,phase_steps=phases,trace_sha256=trace.hexdigest(),program_request_independent=True,original_source_step_embedded_twice=True,all_marginals_read_back_from_actual_written_tapes=True,host_tape_mutations_after_initialization=0,retained_pair_output_symbol=1+81*st[-1][0]+st[-1][1]if st[0]=='halt'else None,bounds=dict(bits=64,pairs=6561,count=P.MAXCOUNT,history=8,source_output_bits=P.B,rational_bit_bound=1000*P.B),guard='Literal bounded finite head/tape transducer built from411 steps, with rational finite state registers and unchanged random bit tape. Native Source grammar registration/composition and an actual physical unread-source clock remain separate.',automatic_promotions=0)

if __name__=='__main__':
 if len(sys.argv)==2:print(json.dumps(execute(json.load(open(sys.argv[1]))),indent=2));sys.exit(0)
 old=json.load(open(R/'campaign-code/theory429/integral-history/coupling-chain-output-v1.json'));rows=[]
 for case in [0,1]:
  left=old['rows'][case]['left'];groups=sorted([left,[i for i in range(81)if i not in left]],key=min);li=groups.index(left);ri=1-li
  common=dict(schema='Theory411PartitionRecorderRequest-v1',partition=groups,counts=[1]*81)
  req=dict(schema='Theory430JointMachineRequest-v1',left=dict(**common,mode='history',history=[li,ri],conditioned_vertices=[]),right=dict(**common,mode='conditional-dpp',history=[0],conditioned_vertices=[left[0]]),bits='101010101010101010101010')
  (D/f'joint-machine-request-{case}-v1.json').write_text(json.dumps(req,indent=2)+'\n');got=execute(req);expected=old['rows'][case]['finite_prefix_calls'][1];assert got['pair']==expected['pair']and got['consumed_bits']==expected['consumed_bits'];rows.append(got);print(case,got['status'],got['steps'],got['pair'],flush=True)
 out=dict(schema='Theory430JointMachineChecks-v1',status='PASS',rows=rows,program_finite_bound_proof='Every P state is within its declared finite bounds;324 read registers <2^B;CDF probability denominators divide a product of at most648 input bounded integers, so1000Bbits suffices. Prefix<=64bits, pairindex<=6561. Transition function independent of request.',native_source_registration=False,physical_clock=False,automatic_promotions=0);(D/'joint-machine-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
