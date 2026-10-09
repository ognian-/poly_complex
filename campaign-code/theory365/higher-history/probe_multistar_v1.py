"""Prospective new3-star native probes; numerical LP only proposes certificates."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
sys.path.insert(0,str(Path.cwd()/'apoly'))
sys.path.insert(0,str(Path.cwd()/'campaign-code/theory361/work2-frontier'))
import theory348_integral as n,theory349_integral as p,theory359_work2 as w,work2_probe as P
OUT=Path(__file__).resolve().parent
bs=[w.star(i) for i in range(3)]
internal=set(a for i in range(3) for j in range(i+1,3) for a in set(bs[i])&set(bs[j]))
leaves=[sorted(set(b)-internal) for b in bs]
print('internal',internal,'leaves',leaves,flush=True)
rows=[]
for aa in [(1,1,1),(4,1,1),(8,1,1),(2,3,7),(1,2,1),(1,5,5)]:
 base=n.add(*[({a:b[a]*Q(m,6) for a in ls},1)for m,b,ls in zip(aa,bs,leaves)])
 row=P.solve(base,'three-uniform-'+str(aa),Q(1,100));row['amplitudes']=aa
 vals=[]
 for k in range(1,4):
  for S in combinations(range(3),k):
   c=n.add(*[(bs[i],1) for i in S]);phase=n.evaluate(base,c);weight=sum(abs(v) for v in c.values());vals.append((str(phase/Q(weight)),list(S),weight))
 row['cut_guesses']=vals;rows.append(row);print(aa,row['exact_upper'],row['modular_lower'],row['dual_l1'],flush=True)
 (OUT/'multistar-prospective-probes-v1.json').write_text(json.dumps(rows,indent=2)+'\n')
