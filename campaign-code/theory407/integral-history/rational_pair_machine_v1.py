"""Generated changed source FiniteMachine: exact rational pair output tracks. See build_rational_machine_v1.py for changes against reviewed405. No gcd reduction is claimed."""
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
 if type(z)is not dict or set(z)!={'schema','partition','counts','history'} or z.get('schema')!='Theory407RationalPairMachineRequest-v1':raise ValueError('exact binary filter request schema')
 old=dict(z,schema='Theory403IntegerFilterRequest-v1');reference=receiver.execute(old)
 groups=z['partition'];history=z['history'];A,q,h=receiver.transition();counts=z['counts'];k=len(groups)
 # Immutable input 0:81, two alternating count banks, final next law, coarse counts, initial mass.
 bank0=list(range(81));bankA=list(range(81,162));bankB=list(range(162,243));nextbank=list(range(243,324));coarse=list(range(324,324+k));mass=324+k; postmass=mass+1; nextmass=mass+2; histden=mass+3;N=mass+4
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
 stages.append((finalbank,[postmass],[[1]*81],'posterior-denominator'))
 stages.append((coarse,[nextmass],[[1]*k],'next-law-denominator'))
 stages.append(([mass],[histden],[[q**(len(history)-1)]],'history-denominator'))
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
 globals()['_machine']={'step':step,'blank':blank,'initial':dict(tape),'state':state,'trace':[],'encode_state':encode_state,'encode_symbol':encode_symbol}
 while True:
  sym=tape.get(head,blank);r=step(state,sym);tr.update(repr((state,head,sym,r)).encode())
  if r is None:break
  ns,write,move=r;assert move in[-1,0,1]
  assert 0<=encode_state(ns)<=halt_code and 0<=encode_symbol(write)<4**N
  if state[0].startswith('startup'):
   startup.append({'state':str(encode_state(state)),'head':head,'read':str(encode_symbol(sym)),'next_state':str(encode_state(ns)),'write':str(encode_symbol(write)),'move':move})
  globals()['_machine']['trace'].append((state,head,sym,ns,write,move))
  tape[head]=write;head+=move;steps+=1
  if state[0]=='scan'and ns[0]=='rewind':passes.append({'stage':state[1],'steps_through':steps,'carry_bound':max(map(sum,stages[state[1]][2]),default=0)})
  state=ns
  assert steps<20000
 def readbank(bank):return[sum((1<<pos)for pos,sym in tape.items()if pos>=0 and sym[i]=='1')for i in bank]
 assert readbank(bank0)==counts
 v=readbank(finalbank);nxt=readbank(nextbank);co=readbank(coarse);m0=readbank([mass])[0];m=sum(v)
 assert v==reference['integer_counts'] and sum(nxt)==q*m and sum(co)==q*m and m0==sum(counts)
 assert [str(F(x,q*m))for x in co]==reference['next_coarse_law']
 pm,nm,hd=readbank([postmass,nextmass,histden]);assert pm==m and nm==q*m and hd==m0*q**(len(history)-1)
 rational_pairs={'posterior':[[str(vv),str(pm)]for vv in v], 'next_coarse_law':[[str(vv),str(nm)]for vv in co], 'history_probability':[str(pm),str(hd)]}
 assert sum(F(*map(int,z))for z in rational_pairs['posterior'])==1 and sum(F(*map(int,z))for z in rational_pairs['next_coarse_law'])==1
 output_tape={'tracks':{'posterior_numerators':finalbank,'posterior_denominator':postmass,'next_coarse_numerators':coarse,'next_coarse_denominator':nextmass,'history_numerator':postmass,'history_denominator':histden},'nonblank_columns':[[int(pos),''.join(sym)]for pos,sym in sorted(tape.items())if pos>=0 and sym!=blank]}
 return dict(schema='Theory407RationalPairMachineResponse-v1',status='PASS',rational_pairs=rational_pairs,output_tape=output_tape,integer_counts=v,next_counts=nxt,next_coarse_counts=co,initial_total=m0,history_probability=str(F(m,m0*q**(len(history)-1))),posterior=[str(F(x,m))for x in v],next_coarse_law=[str(F(x,q*m))for x in co],transition_denominator=q,original_step=str(h),execution={'single_head':True,'tracks':N,'steps':steps,'trace_sha256':tr.hexdigest(),'initial_tape_sha256':initial_digest,'host_tape_mutations_after_initialization':0,'immutable_inputs_preserved':True,'finite_control_carry_bounds':[max(map(sum,t[2]),default=0)for t in stages],'observed_max_carries':carrymax,'passes':passes,'source_initialization':{'head':0,'all_negative_cells_blank':True,'input_symbols':input_symbols,'alphabet_cardinality':str(4**N),'blank_code':'0','finite_state_count':str(halt_code+1),'initial_state_code':'0','state_encoding':'Two startup states, then stagewise mixed-radix bounded carries and one rewind state; final halt.','startup_transitions':startup},'host_reporting':{'reference_receiver_computation':True,'rational_normalization':False,'rational_gcd_on_tape':False,'canonical_reduction_for_display_only':True}},authority='separately callable finite machine producing exact positive-denominator rational pairs on retained tape; pairs need not be reduced',native_composable=False,automatic_promotions=0)
