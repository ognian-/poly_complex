"""Bounded exact integer-control Euclidean transducer on the actual retained tape.
All arithmetic in step is a finite transition-table specification; register bounds
are uniform over the old request schema, not dependent on the answer. One selected
actual rational pair is normalized. Original81 posterior remains retained.
"""
from pathlib import Path
import importlib.util,hashlib,json
D=Path(__file__).parent
P=Path('campaign-code/theory407/integral-history/rational_pair_machine_v1.py')
spec=importlib.util.spec_from_file_location('base_rational',P);base=importlib.util.module_from_spec(spec);spec.loader.exec_module(base)
def execute(z):
 if type(z)is not dict or set(z)!={'schema','partition','counts','history','normalize_pair'} or z['schema']!='Theory408BoundedGCDMachineRequest-v1':raise ValueError('exact boundedGCD schema')
 pair=z['normalize_pair']
 if type(pair)is not int or not 0<=pair<=len(z['partition']):raise ValueError('pair0history or1..k nextcoarse; bool forbidden')
 zz={k:v for k,v in z.items()if k!='normalize_pair'};zz['schema']='Theory407RationalPairMachineRequest-v1';r=base.execute(zz);m=base._machine;N=r['execution']['tracks'];tracks=r['output_tape']['tracks'];q=r['transition_denominator'];M=81*10**6*q**8;B=M.bit_length()+1
 src=(tracks['history_numerator'],tracks['history_denominator'])if pair==0 else(tracks['next_coarse_numerators'][pair-1],tracks['next_coarse_denominator']);dst=(N,N+1)
 blank=m['blank']+('_','_');left=tuple('L'for _ in range(N))+('_','_')
 # State=(phase,base_state,b,n,d,u,v,g), finite phase/radix coding.
 def st(ph,b=0,n=0,d=0,u=0,v=0,g=0):return(ph,None,b,n,d,u,v,g)
 initial=('base',m['state'],0,0,0,0,0,0)
 def step(state,sym):
  ph,bs,b,n,d,u,v,g=state
  if ph=='base':
   t=m['step'](bs,sym[:N])
   if t is None:return(st('load'),sym,1)
   ns,wr,mv=t;return(('base',ns,0,0,0,0,0,0),wr+sym[N:],mv)
  if ph=='load':
   if sym==blank:
    if d<=0:raise ValueError('positive denominator required')
    return(st('euclid',b,n,d,n,d),sym,0)
   if b>=B:raise ValueError('uniform bit bound')
   n+=int(sym[src[0]]=='1')*(1<<b);d+=int(sym[src[1]]=='1')*(1<<b)
   if max(n,d)>M:raise ValueError('uniform register bound')
   return(st('load',b+1,n,d),sym,1)
  if ph=='euclid':
   if v:return(st('euclid',b,n,d,v,u%v),sym,0)
   assert u>0 and n%u==0 and d%u==0
   return(st('rewind',0,n//u,d//u,g=u),sym,-1)
  if ph=='rewind':
   if sym==left:return(st('write',0,n,d,g=g),sym,1)
   return(state,sym,-1)
  if ph=='write':
   if b>=B:return(st('halt',b,n,d,g=g),sym,0)
   a=list(sym);a[dst[0]]=str((n>>b)&1);a[dst[1]]=str((d>>b)&1)
   return(st('write',b+1,n,d,g=g),tuple(a),1)
  if ph=='halt':return None
  raise ValueError('unknown finite phase')
 phases=['base','load','euclid','rewind','write','halt'];basecount=int(r['execution']['source_initialization']['finite_state_count']);rad=(B+1)*(M+1)**5
 def encstate(state):
  ph,bs,b,n,d,u,v,g=state
  if ph=='base':return m['encode_state'](bs)
  out=b;mul=B+1
  for a in[n,d,u,v,g]:assert 0<=a<=M;out+=a*mul;mul*=M+1
  return basecount+(phases.index(ph)-1)*rad+out
 digits={'_':0,'0':1,'1':2,'L':3}
 def encsym(sym):return sum(digits[v]*4**i for i,v in enumerate(sym))
 tape={i:s+('_','_')for i,s in m['initial'].items()};saved=dict(tape);state=initial;head=0;trace=[]
 while True:
  sym=tape.get(head,blank);t=step(state,sym)
  if t is None:break
  ns,wr,mv=t;assert mv in[-1,0,1];encstate(ns);trace.append((state,head,sym,ns,wr,mv));tape[head]=wr;state=ns;head+=mv;assert len(trace)<20000
 def readtrack(j):return sum(1<<i for i,sym in tape.items()if i>=0 and sym[j]=='1')
 n,d=map(readtrack,dst);from math import gcd
 assert gcd(n,d)==1;old=[readtrack(j)for j in src];assert n*old[1]==d*old[0]
 globals()['_machine']={'step':step,'blank':blank,'initial':saved,'state':initial,'trace':trace,'encode_state':encstate,'encode_symbol':encsym}
 init=r['execution']['source_initialization'];init.update(alphabet_cardinality=str(4**(N+2)),finite_state_count=str(basecount+5*rad),input_symbols=[str(encsym(saved[i]))for i in sorted(saved)])
 r.update(schema='Theory408BoundedGCDMachineResponse-v1',canonical_selected_pair=[str(n),str(d)],selected_pair_source_tracks=src,canonical_output_tracks=dst,euclidean_gcd=str(state[-1]),uniform_integer_bound=str(M),uniform_bit_bound=B,actual_normalization_scope='one selected history or nextcoarse pair; other original81 pairs retained unchanged')
 r['execution'].update(steps=len(trace),tracks=N+2,host_tape_mutations_after_initialization=0,trace_sha256=hashlib.sha256(repr(trace).encode()).hexdigest(),host_reporting={'reference_receiver_computation':True,'gcd_on_actual_machine':True,'host_gcd_only_final_independent_check':True,'finite_control_registers_uniformly_bounded':True})
 r['authority']='Bounded finite-control Euclidean normalization with actual tape input/output; no general unbounded arithmetic compiler claimed'
 return r
