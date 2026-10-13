from pathlib import Path
import json
D=Path(__file__).parent
old=json.load(open('campaign-code/theory394/integral-history/new-generator-valued-stars-v1.json'));adj={i:set()for i in range(old['counts'][0])}
for a,b in old['edges']:adj[a].add(b);adj[b].add(a)
seen=set();components=[]
for v in adj:
 if v in seen:continue
 c={v};todo=[v];seen.add(v)
 while todo:
  for w in adj[todo.pop()]-seen:seen.add(w);c.add(w);todo.append(w)
 components.append(sorted(c))
assert len(components)==1
(D/'building-connectivity-correction-v1.json').write_text(json.dumps(dict(schema='Theory395BuildingConnectivityCorrection-v1',historical_base_components=components,ordinary_H0_rank=1,coefficient_H0_rank=3,correction='The successor instruction to join three connected components misread coefficient H0=Z^3. The base graph was connected. The next construction adds an actual adjacent star while preserving lattice coefficient data.',automatic_promotions=0),indent=2)+'\n')
s=Path('campaign-code/theory394/integral-history/new_building_v1.py').read_text()
s=s.replace("D=Path(__file__).parent","D=Path('campaign-code/theory395/integral-history')")
s=s.replace("centers=oldcenters+[canonical(gnew*B) for B in oldcenters]","oldcenters=oldcenters+[matrix.diagonal(ZZ,[4,2,1])];centers=oldcenters+[canonical(gnew*B) for B in oldcenters]")
s=s.replace("'campaign-code/theory391/integral-history/actual-three-valued-stars-v1.json'","'campaign-code/theory394/integral-history/new-generator-valued-stars-v1.json'")
s=s.replace("'Theory394NewGeneratorStarUnion-v1'","'Theory395AdjacentStarUnion-v1'")
s=s.replace("'new-generator-valued-stars-v1.json'","'adjacent-valued-stars-v1.json'")
s=s.replace("'campaign-code/theory394/integral-history/adjacent-valued-stars-v1.json'","'campaign-code/theory394/integral-history/new-generator-valued-stars-v1.json'")
s=s.replace("s0=d1.smith_form()[0];s1=T.smith_form()[0]","print('matrix sizes',d1.dimensions(),d2.dimensions(),flush=True);s0=matrix.diagonal(ZZ,d1.elementary_divisors());s1=matrix.diagonal(ZZ,T.elementary_divisors())")
s=s.replace("d1,d2=ds;assert d1*d2==0;K=d1.right_kernel_matrix();","d1,d2=ds;print('boundaries',d1.dimensions(),d2.dimensions(),flush=True);assert d1*d2==0;K=d1.right_kernel_matrix();")
exec(compile(s,'changed-adjacent-star','exec'))
