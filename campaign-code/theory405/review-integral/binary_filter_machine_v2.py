"""Reviewed integer-DAG transducer with literal OAI input initialization.
The input word occupies nonnegative cells; all negative cells start blank.
Two finite startup states install the left sentinel by machine transitions.
Rational output normalization and independent validation are host reporting.
"""
from pathlib import Path
import importlib.util,json,hashlib
from fractions import Fraction as F
D=Path(__file__).parent
p=Path('campaign-code/theory403/root-cantor/integer_filter_v1.py');sp=importlib.util.spec_from_file_location('receiver',p);receiver=importlib.util.module_from_spec(sp);sp.loader.exec_module(receiver)
def source_startup_step(phase,symbol,blank,left,first_destination_count):
 if phase=='startup-left':return(('startup-mark',0,()),symbol,-1)
 if phase=='startup-mark':
  if symbol!=blank:raise ValueError('source initialization requires a blank negative cell')
  return(('scan',0,tuple(0 for _ in range(first_destination_count))),left,1)
 raise ValueError('not a startup state')
def execute(z):
 # Validate on the exact current receiver, then independently compile the tape.
 if type(z)is not dict or set(z)!={'schema','partition','counts','history'} or z.get('schema')!='Theory405BinaryFilterMachineRequest-v1':raise ValueError('exact binary filter request schema')
 old=dict(z,schema='Theory403IntegerFilterRequest-v1');reference=receiver.execute(old)
 groups=z['partition'];history=z['history'];A,q,h=receiver.transition();counts=z['counts'];k=len(groups)
 # Immutable input 0:81, two alternating count banks, final next law, coarse counts, initial mass.
 bank0=list(range(81));bankA=list(range(81,162));bankB=list(range(162,243));nextbank=list(range(243,324));coarse=list(range(324,324+k));mass=324+k;N=mass+1
 stages=[]
 def diagmask(block):return [[int(i==j and i in groups[block])for j in range(81)]for i in range(81)]
 stages.append((bank0,bankA,diagmask(history[0]),'initial-observation'))
 source=bankA;target=bankB
 for lab in history[1:]:
  T=[[a if i in groups[lab]else 0 for a in row]for i,row in enumerate(A)];stages.append((source,target,T,'transition-observation'));source,target=target,source
 finalbank=source
 stages.append((finalbank,nextbank,A,'next-original-transition'))
 stages.append((nextbank,coarse,[[int(j in g)for j in range(81)]for g in groups],'coarse-next-counts'))
 stages.append((bank0,[mass],[[1]*81],'initial-total'))
 blank=tuple('_'for _ in range(N));left=tuple('L'for _ in range(N));tape={};extent=max(1,max(counts).bit_length())
 for b in range(extent):
  a=['_']*N
  for j,n in enumerate(counts):a[j]=str((n>>b)&1)
  tape[b]=tuple(a)
 digits={'_':0,'0':1,'1':2,'L':3}
 def encode_symbol(symbol):return sum(digits[ch]*4**i for i,ch in enumerate(symbol))
 input_symbols=[str(encode_symbol(tape[b])) for b in range(extent)]
 assert all(pos>=0 for pos in tape) and tape.get(-1,blank)==blank
 # A concrete mixed-radix finite control encoding: startup states 0,1;
 # each stage has its bounded carry states followed by one rewind state.
 offset=2;scan_offsets=[];rewind_codes=[];radices=[]
 for src,dst,T,label in stages:
  rs=[sum(row)+1 for row in T];radices.append(rs);scan_offsets.append(offset)
  size=1
  for r in rs:size*=r
  offset+=size;rewind_codes.append(offset);offset+=1
 halt_code=offset
 def encode_state(s):
  phase,stage,carry=s
  if phase=='startup-left':return 0
  if phase=='startup-mark':return 1
  if phase=='halt':return halt_code
  if phase=='rewind':return rewind_codes[stage]
  ans=scan_offsets[stage];mul=1
  for c,r in zip(carry,radices[stage]):
   assert 0<=c<r
   ans+=c*mul;mul*=r
  return ans
 initial_digest=hashlib.sha256(repr(sorted(tape.items())).encode()).hexdigest();state=('startup-left',0,());head=0;steps=0;tr=hashlib.sha256();carrymax=[0]*len(stages);passes=[];startup=[]
 def step(state,symbol):
  phase,stage,carry=state
  if phase.startswith('startup'):return source_startup_step(phase,symbol,blank,left,len(stages[0][1]))
  if phase=='halt':return None
  src,dst,T,label=stages[stage]
  if phase=='rewind':
   if symbol==left:
    j=stage+1
    if j==len(stages):return(('halt',stage,()),symbol,0)
    return(('scan',j,tuple(0 for _ in stages[j][1])),symbol,1)
   return(state,symbol,-1)
  bits=[1 if symbol[i]=='1'else 0 for i in src];a=list(symbol)
  # The entire operation here is a fixed table on finite alphabet × bounded carries.
  total=[carry[i]+sum(t*b for t,b in zip(row,bits))for i,row in enumerate(T)];ncarry=tuple(v//2 for v in total)
  assert all(0<=c<=sum(row)for c,row in zip(ncarry,T))
  carrymax[stage]=max(carrymax[stage],max(ncarry,default=0))
  empty=symbol==blank
  if empty and not any(total):return(('rewind',stage,()),symbol,-1)
  for i,v in zip(dst,total):a[i]=str(v%2)
  return(('scan',stage,ncarry),tuple(a),1)
 while True:
  sym=tape.get(head,blank);r=step(state,sym);tr.update(repr((state,head,sym,r)).encode())
  if r is None:break
  ns,write,move=r;assert move in[-1,0,1]
  assert 0<=encode_state(ns)<=halt_code and 0<=encode_symbol(write)<4**N
  if state[0].startswith('startup'):
   startup.append({'state':str(encode_state(state)),'head':head,'read':str(encode_symbol(sym)),'next_state':str(encode_state(ns)),'write':str(encode_symbol(write)),'move':move})
  tape[head]=write;head+=move;steps+=1
  if state[0]=='scan'and ns[0]=='rewind':passes.append({'stage':state[1],'steps_through':steps,'carry_bound':max(map(sum,stages[state[1]][2]),default=0)})
  state=ns
  assert steps<20000
 def readbank(bank):return[sum((1<<pos)for pos,sym in tape.items()if pos>=0 and sym[i]=='1')for i in bank]
 assert readbank(bank0)==counts
 v=readbank(finalbank);nxt=readbank(nextbank);co=readbank(coarse);m0=readbank([mass])[0];m=sum(v)
 assert v==reference['integer_counts'] and sum(nxt)==q*m and sum(co)==q*m and m0==sum(counts)
 assert [str(F(x,q*m))for x in co]==reference['next_coarse_law']
 return dict(schema='Theory405BinaryFilterMachineResponse-v2',status='PASS',integer_counts=v,next_counts=nxt,next_coarse_counts=co,initial_total=m0,history_probability=str(F(m,m0*q**(len(history)-1))),posterior=[str(F(x,m))for x in v],next_coarse_law=[str(F(x,q*m))for x in co],transition_denominator=q,original_step=str(h),execution={'single_head':True,'tracks':N,'steps':steps,'trace_sha256':tr.hexdigest(),'initial_tape_sha256':initial_digest,'host_tape_mutations_after_initialization':0,'immutable_inputs_preserved':True,'finite_control_carry_bounds':[max(map(sum,t[2]),default=0)for t in stages],'observed_max_carries':carrymax,'passes':passes,'source_initialization':{'head':0,'all_negative_cells_blank':True,'input_symbols':input_symbols,'alphabet_cardinality':str(4**N),'blank_code':'0','finite_state_count':str(halt_code+1),'initial_state_code':'0','state_encoding':'Two startup states, then stagewise mixed-radix bounded carries and one rewind state; final halt.','startup_transitions':startup},'host_reporting':{'reference_receiver_computation':True,'rational_normalization':True,'rational_gcd_on_tape':False}},authority='separately callable bounded source-FiniteMachine integer-DAG constructor with literal initial configuration; original seven-rule recorder admission absent',native_composable=False,automatic_promotions=0)
def main():
 import argparse,sys
 p=argparse.ArgumentParser();p.add_argument('--input');a=p.parse_args()
 if a.input:
  try:
   raw=Path(a.input).read_bytes()
   if len(raw)>16384:raise ValueError('input too large')
   def pairs(xs):
    out={}
    for k,v in xs:
     if k in out:raise ValueError('duplicate JSON key')
     out[k]=v
    return out
   print(json.dumps(execute(json.loads(raw,object_pairs_hook=pairs)),sort_keys=True));return 0
  except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps({'status':'GUARD_REJECTED','reason':str(e),'automatic_promotions':0}));return 2
 rows=[]
 for history,kind in[([0,1,2],'positive'),([2,1,0,2],'changed'),([0]*8,'eight-step')]:
  z={'schema':'Theory405BinaryFilterMachineRequest-v1','partition':[list(range(a,81,3))for a in range(3)],'counts':[1+i%7 for i in range(81)],'history':history};(D/('binary-filter-'+kind+'-input-v1.json')).write_text(json.dumps(z)+'\n');r=execute(z);rows.append({'kind':kind,'input':z,'result':r})
 hostile=[]
 for label,change in[('Boolean count',{'counts':[True]+[1]*80}),('duplicate partition',{'partition':[[0]*81]}),('zero initial mass',{'counts':[0]*81}),('too long history',{'history':[0]*9})]:
  zz=dict(z,**change)
  try:execute(zz);raise AssertionError('guard accepted')
  except ValueError as e:hostile.append({'case':label,'reason':str(e)})
 out={'schema':'Theory405FullRetainedFilterTapeCompilation-v1','cases':rows,'hostiles':hostile,'source_semantics':'OAI FiniteMachine with finite alphabet and finite state. Each fixed81-row integer matrix is compiled into a bounded-carry bit-column transducer; tape stores all unbounded integers. Whole count/filter histories, next law and original input mass share a single initialized tape.','invariant':'After b read columns, lower b destination bits plus2^b times carry equal the corresponding matrix applied to lower b source integers. At the first blank with zero carries the exact matrix product is complete. Rewind and immutable source tracks compose all stages.','resource':'Fixed81 and history<=8; each stage scans O(bit length) cells with bounded control. This supersedes unary cost for this particular linear count DAG, not arbitrary arithmetic. Finite alphabet/control is large and represented intensionally by exact transition function.','original_recorder_guard':'No alphabet encoding, original seven-rule derivation, physical forcing or initialized continuous event equivalence supplied. Source semantics are an explicit changed-language adapter.','automatic_promotions':0};(D/'binary-filter-machine-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',[(x['kind'],x['result']['execution']['steps'])for x in rows],len(hostile),'hostiles');return 0
if __name__=='__main__':raise SystemExit(main())
