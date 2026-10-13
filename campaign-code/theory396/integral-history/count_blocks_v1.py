from pathlib import Path
import json,subprocess,time
D=Path(__file__).parent;x=json.load(open('campaign-code/theory395/integral-history/three-wall-fan-v1.json'));r=next(r for r in x['rows']if r['parameters']==['1/2']*3);out=[]
for key in['01','all']:
 z=r['counts'][key];n=z['free_count'];cs=z['constraints'];adj=[set()for _ in range(n)]
 for p,q,lo,hi in cs:
  ids=[i for i in range(n)if(p|q)>>i&1]
  for i in ids:adj[i].update(ids)
 seen=set();blocks=[]
 for i in range(n):
  if i in seen:continue
  todo=[i];comp={i};seen.add(i)
  while todo:
   for j in adj[todo.pop()]-seen:seen.add(j);comp.add(j);todo.append(j)
  blocks.append(sorted(comp))
 print(key,[len(b)for b in blocks],flush=True)
 out.append(dict(subgroup=key,blocks=blocks,constraints=cs,free_addresses=z['free_addresses'],count=None))
(D/'central-count-blocks-v1.json').write_text(json.dumps(dict(schema='Theory396CentralBooleanCountingBlocks-v1',rows=out,automatic_promotions=0),indent=2)+'\n')
