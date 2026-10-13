from pathlib import Path
from itertools import product
import random,subprocess,json
D=Path(__file__).parent;rng=random.Random(39654);rows=[]
for i in range(80):
 n=rng.randrange(1,11);cs=[]
 for j in range(rng.randrange(0,12)):
  p=q=0
  for k in range(n):
   a=rng.randrange(4)
   if a==1:p|=1<<k
   if a==2:q|=1<<k
  lo=rng.randrange(-q.bit_count()-1,p.bit_count()+2);hi=rng.randrange(lo,p.bit_count()+3);cs.append((p,q,lo,hi))
 count=sum(all(lo<=(p&b).bit_count()-(q&b).bit_count()<=hi for p,q,lo,hi in cs)for b in range(1<<n));inp=str(n)+' '+str(len(cs))+'\n'+'\n'.join(' '.join(map(str,c))for c in cs)+'\n';p=subprocess.run([str(D/'block-counter')],input=inp,text=True,capture_output=True,check=True);got=int(p.stdout.split()[0]);assert got==count;rows.append(dict(n=n,constraints=cs,exact_brute_count=count,block_count=got))
(D/'block-counter-validation-v1.json').write_text(json.dumps(dict(schema='Theory396BlockCounterIndependentSmallValidation-v1',seed=39654,count=80,rows=rows,automatic_promotions=0),indent=2)+'\n')
