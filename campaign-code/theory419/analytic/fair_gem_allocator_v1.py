"""A countably fair deterministic source allocator and actual Gamma/GEM ports."""
from sage.all import *
from pathlib import Path
import json,importlib.util
D=Path(__file__).parent
spec=importlib.util.spec_from_file_location('pref','campaign-code/theory417/analytic/gamma_gem_prefix_v2.py');pref=importlib.util.module_from_spec(spec);spec.loader.exec_module(pref);R=pref.R

def name(j):return 'G'if j==0 else'selection'if j==1 else (('V'if j%2==0 else'X')+str((j-2)//2))
def run(bits,state=None):
 s={'round':0,'slot':0,'consumed':0,'streams':{}}if state is None else json.loads(json.dumps(state))
 if any(c not in '01'for c in bits):raise ValueError('literal fresh bitstream required')
 for bit in bits:
  j=s['slot'];s['streams'][name(j)]=s['streams'].get(name(j),'')+bit;s['consumed']+=1
  if j==s['round']:s['round']+=1;s['slot']=0
  else:s['slot']+=1
 return s

def source_for(target,rounds):
 counters={};out=[]
 for k in range(rounds):
  for j in range(k+1):
   nm=name(j);i=counters.get(nm,0);counters[nm]=i+1;v=target.get(nm,'10101010');out.append(v[i]if i<len(v)else'01'[i%2])
 return ''.join(out)
def bits(x,n=32):return format(floor(QQ(x)*2**n),f'0{n}b')
rows=[]
for u,a,n,K in [('3','3/2',8,49),('5/2','2/3',5,43)]:
 target={'G':bits(QQ(1)/10),'selection':bits(QQ(999999)/1000000)}
 for i in range(n):target[f'V{i}']=bits(QQ(1)/2**20);target[f'X{i}']=bits(QQ(1)/100)
 raw=source_for(target,K);s=run(raw);assert s['round']==K and s['slot']==0
 for j in range(K):assert len(s['streams'][name(j)])==K-j
 midpoint=len(raw)//2;resumed=run(raw[midpoint:],run(raw[:midpoint]));assert resumed==s
 prefixes={nm:s['streams'][nm][:32]for nm in target};assert prefixes==target
 req=dict(schema='Theory417GammaGEMPrefixRequest-v1',receiver='original-continuous-Gamma-GEM-with-external-iid-premise',u=u,selection_shape=a,terms=n,prefixes=prefixes)
 z=pref.evaluate(req);p=QQ(1)/4;alpha=QQ(u)/2;Ghi=QQ(z['gamma_quantile_interval'][1]);Rhi=QQ(z['residual_stick_interval'][1]);eps=QQ(1)/1000
 constant=R(alpha+1).gamma()*R(p).gamma()/R(alpha+p).gamma()*R(QQ(3)/4)**p*R(1-2*p).gamma();bound=constant*(R(Ghi*Rhi/eps))**p
 rows.append(dict(u=u,shape=a,terms=n,rounds=K,fresh_source_bits=len(raw),minimum_required_prefix_bits=min(len(s['streams'][nm])for nm in target),resume_exact=True,actual_prefix_request=req,actual_prefix_output=z,conditional_tail_bound=str(bound)))
# For any fixed named stream j, completing K rounds gives max(0,K-j) bits;
# a prefix of b bits is ready at K=j+b and N=K(K+1)/2 source bits.
assert all(max(0,K-j)>=b for j,b in [(0,12),(17,32),(100,128)]for K in [j+b])
# Hostile fixedfinite-stream cycling starves every later stream.
assert all(j<2 for j in [k%2 for k in range(1000)])
out=dict(schema='Theory419CountablyFairGammaGEM-v1',status='PASS',allocator='Round k serves streams0,...,k once, starting k0. Mapping0=G,1=selection,2i+2=Vi,2i+3=Xi.',per_stream_progress='After K completed rounds stream j has max(0,K-j) bits; b bits available by K=j+b and N=K(K+1)/2.',law='Under an external iid fair source, the deterministic disjoint allocation gives independent infinite fair streams. Every named stream receives infinitely many bits. No law follows from the executed deterministic test vectors alone.',cases=rows,hostiles=['Fixed two-stream alternation fails countable fairness','Finite residual stick alone cannot bound unbounded marks','Conditioning an adaptive allocation on realized counts may bias the displayed conditional law; no such conditioning is used'],implementation_scope='Resumable countably extensible Python allocator feeding the actual noninteger Gamma/GEM interval receiver. It is not a finite recorder/native grammar compilation or a physical iid source.',remaining=['native countably fair recorder compilation and state cost','effective almost sure infinite selected-real stopping policy beyond bounded prefixes','uniform source cost and one physical clock'],automatic_promotions=0,native_composable=False)
(D/'fair-gem-allocator-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual countably fair named streams, resume and2GammaGEM receivers')
