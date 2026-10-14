"""Uniform bounded simultaneous Euclidean normalization on original literal tape."""
from pathlib import Path
import importlib.util,json,hashlib,sys
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
P=Path('campaign-code/theory407/integral-history/rational_pair_machine_v1.py');sp=importlib.util.spec_from_file_location('base_allpairs',P);base=importlib.util.module_from_spec(sp);sp.loader.exec_module(base)
def execute(z):
 if type(z)is not dict or set(z)!={'schema','partition','counts','history'} or z.get('schema')!='Theory409AllPairMachineRequest-v1':raise ValueError('exact all-pair schema')
 r=base.execute(dict(z,schema='Theory407RationalPairMachineRequest-v1'));m=base._machine;N=r['execution']['tracks'];tracks=r['output_tape']['tracks'];src=[(tracks['history_numerator'],tracks['history_denominator'])]+[(j,tracks['posterior_denominator'])for j in tracks['posterior_numerators']]+[(j,tracks['next_coarse_denominator'])for j in tracks['next_coarse_numerators']];K=len(src);q=r['transition_denominator'];M=81*10**6*q**8;B=M.bit_length()+1;blank=m['blank']+('_',)*(2*K);left=('L',)*N+('_',)*(2*K);zero=(0,)*K
 def st(ph,b=0,n=zero,d=zero,u=zero,v=zero,g=zero):return(ph,None,b,n,d,u,v,g)
 initial=('base',m['state'],0,zero,zero,zero,zero,zero)
 def step(state,sym):
  ph,bs,b,n,d,u,v,g=state
  if ph=='base':
   tr=m['step'](bs,sym[:N])
   if tr is None:return(st('load'),sym,1)
   ns,wr,mv=tr;return(('base',ns,0,zero,zero,zero,zero,zero),wr+sym[N:],mv)
  if ph=='load':
   if sym==blank:
    if min(d)<=0:raise ValueError('positive denominators')
    return(st('euclid',b,n,d,n,d),sym,0)
   if b>=B:raise ValueError('uniform bit bound')
   nn=tuple(n[j]+int(sym[a]=='1')*(1<<b)for j,(a,c)in enumerate(src));dd=tuple(d[j]+int(sym[c]=='1')*(1<<b)for j,(a,c)in enumerate(src));assert max(nn+dd)<=M
   return(st('load',b+1,nn,dd),sym,1)
  if ph=='euclid':
   if any(v):return(st('euclid',b,n,d,tuple(vv if vv else uu for uu,vv in zip(u,v)),tuple(uu%vv if vv else 0 for uu,vv in zip(u,v))),sym,0)
   assert min(u)>0;return(st('rewind',0,tuple(a//g for a,g in zip(n,u)),tuple(a//g for a,g in zip(d,u)),g=u),sym,-1)
  if ph=='rewind':
   return(st('write',0,n,d,g=g),sym,1)if sym==left else(state,sym,-1)
  if ph=='write':
   if b>=B:return(st('halt',b,n,d,g=g),sym,0)
   a=list(sym)
   for j in range(K):a[N+2*j]=str((n[j]>>b)&1);a[N+2*j+1]=str((d[j]>>b)&1)
   return(st('write',b+1,n,d,g=g),tuple(a),1)
  if ph=='halt':return None
  raise ValueError('unknown finite phase')
 phases=['base','load','euclid','rewind','write','halt'];basecount=int(r['execution']['source_initialization']['finite_state_count']);rad=(B+1)*(M+1)**(5*K)
 def encstate(stt):
  ph,bs,b,*arrays=stt
  if ph=='base':return m['encode_state'](bs)
  ans=b;mul=B+1
  for array in arrays:
   for a in array:assert 0<=a<=M;ans+=a*mul;mul*=M+1
  return basecount+(phases.index(ph)-1)*rad+ans
 digits={'_':0,'0':1,'1':2,'L':3}
 def encsym(sym):return sum(digits[x]*4**i for i,x in enumerate(sym))
 tape={i:s+('_',)*(2*K)for i,s in m['initial'].items()};saved=dict(tape);state=initial;head=0;trace=[]
 while True:
  sym=tape.get(head,blank);tr=step(state,sym)
  if tr is None:break
  ns,wr,mv=tr;encstate(ns);trace.append((state,head,sym,ns,wr,mv));tape[head]=wr;state=ns;head+=mv;assert len(trace)<20000
 def read(j):return sum(1<<i for i,s in tape.items()if i>=0 and s[j]=='1')
 from math import gcd
 pairs=[]
 for j,(a,c)in enumerate(src):
  n,d=read(N+2*j),read(N+2*j+1);assert gcd(n,d)==1 and n*read(c)==d*read(a);pairs.append([str(n),str(d)])
 globals()['_machine']={'step':step,'blank':blank,'initial':saved,'state':initial,'trace':trace,'encode_state':encstate,'encode_symbol':encsym}
 init=r['execution']['source_initialization'];init.update(alphabet_cardinality=str(4**(N+2*K)),finite_state_count=str(basecount+5*rad),input_symbols=[str(encsym(saved[i]))for i in sorted(saved)])
 r.update(schema='Theory409AllPairMachineResponse-v1',canonical_pairs={'history':pairs[0],'posterior':pairs[1:82],'next_coarse':pairs[82:]},uniform_register_bound=str(M),uniform_bit_bound=B,actual_scope='all81 posterior and all next coarse pairs plus history; original81 integers retained')
 r['execution'].update(steps=len(trace),tracks=N+2*K,trace_sha256=hashlib.sha256(repr(trace).encode()).hexdigest(),host_tape_mutations_after_initialization=0,parallel_finite_euclidean_registers=K,host_gcd_only_independent_final_check=True)
 return r
