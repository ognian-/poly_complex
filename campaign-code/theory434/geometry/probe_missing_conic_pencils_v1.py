from sage.all import *
from pathlib import Path
from collections import defaultdict
import json,time
D=Path(__file__).parent;start=time.time();data=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'));cat=data['generators'];G=matrix(QQ,data['primitive_NS_Gram']);vs=[vector(QQ,r['NS_coordinates'])for r in cat];targets=json.load(open('campaign-code/theory422/geometry/catalog-orbit-class-producers-v1.json'))['new_class_rows'];solved={r['index']for r in json.load(open('campaign-code/theory429/geometry/support-rotation-output-v1.json'))['rows']};pairs=defaultdict(list)
for i in range(len(vs)):
 for j in range(i+1,len(vs)):
  F=vs[i]+vs[j]
  if F*G*F==0 and all(F*G*v>=0 for v in vs):pairs[tuple(F)].append([i,j])
rows=[]
for ri,r in enumerate(targets):
 if ri in solved:continue
 v=vector(QQ,r['class_vector']);hits=[]
 for k,w in enumerate(vs):
  if tuple(v+w)in pairs:hits.append(dict(known_component=k,known_fiber_pairs=pairs[tuple(v+w)]))
 H=vs[next(i for i,r in enumerate(cat)if r['id']=='branch-0-sheet1')]+vs[next(i for i,r in enumerate(cat)if r['id']=='branch-0-sheet-1')]
 rows.append(dict(missing132_index=ri,degree=str(v*G*H),pencil_hits=hits))
out=dict(schema='Theory434Missing120ActualPencilProducerSearch-v1',searched_targets=len(rows),actual_known_curves=len(cat),candidate_isotropic_known_pair_classes=len(pairs),targets_with_pencil_producer=sum(bool(r['pencil_hits'])for r in rows),rows=rows,guard='Pairclass nefness testedagainstknowncatalogonly; trueglobalnefnessandbasepointfreepencil requireproof beforeequations. A hit is a newexactlinear-equationproducer, notconicequationitself.',remaining='Build actualweightedsectionkernel forhits; ifnohit addnewknowncurves orhigherdegreepencils, retainall120targets.',automatic_promotions=0,seconds=time.time()-start)
(D/'missing120-pencil-search-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS searched',len(rows),'hits',out['targets_with_pencil_producer'],flush=True)
