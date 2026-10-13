"""Brute-force actual 61-variable restrictions against the inherited counter."""
from pathlib import Path
import random,subprocess,json,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2]
source=R/'campaign-code/theory396/integral-history/block_counter_v1.cpp'
input_path=R/'campaign-code/theory396/integral-history/count-all-input-v1.txt'
lines=input_path.read_text().splitlines();N,K=map(int,lines[0].split());cs=[tuple(map(int,l.split()))for l in lines[1:]]
assert (N,K)==(61,200) and len(cs)==200
assert all(p&n==0 and p|n<2**N for p,n,l,h in cs)
assert all((p.bit_count()-n.bit_count()-h,p.bit_count()-n.bit_count()-l)==(l,h)for p,n,l,h in cs)
exe=D/'counter-review-bin'
subprocess.run(['g++','-std=c++20','-O2',str(source),'-o',str(exe)],check=True)
rng=random.Random(398);rows=[]
try:
 for k in range(16):
  free=sorted(rng.sample(range(N),11));base=0 if k%2==0 else ((1<<N)-1)^sum(1<<i for i in free)
  brute=0
  for bits in range(1<<len(free)):
   x=base|sum(((bits>>j)&1)<<i for j,i in enumerate(free))
   brute+=all(l<=(x&p).bit_count()-(x&n).bit_count()<=h for p,n,l,h in cs)
  fixed=[(1<<i,0,(base>>i)&1,(base>>i)&1)for i in range(N)if i not in free]
  data=f'{N} {len(cs)+len(fixed)}\n'+'\n'.join(' '.join(map(str,c))for c in cs+fixed)+'\n'
  proc=subprocess.run([str(exe)],input=data,text=True,capture_output=True,check=True,timeout=30)
  result=int(proc.stdout.split()[0]);assert result==brute and brute>0
  rows.append(dict(free_variables=free,fixed_complement=bool(k%2),brute_count=brute,counter_count=result))
finally:exe.unlink(missing_ok=True)
out=dict(schema='Theory398CounterRestrictedIndependentReview-v1',full_constraints=200,variables=61,all_constraints_individually_complement_invariant=True,actual_restrictions=rows,algorithm_review='Propagation bounds exact; disconnected factors use disjoint variables; memo key records every effective constraint after free-variable factorization; 61 bits keep all counts below uint64 capacity.',limits='These are independent complete 11-variable slice enumerations. The full count consumes the two completed author enumerations; reverse tie-breaking is not a separately designed algorithm.',automatic_promotions=0)
(D/'counter-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS 16 actual restrictions, each 2048 exhaustive assignments, and literal complement symmetry')
