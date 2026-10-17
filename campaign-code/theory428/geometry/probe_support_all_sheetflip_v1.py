from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];orb=json.load(open('campaign-code/theory422/geometry/catalog-orbit-class-producers-v1.json'))['new_class_rows'];get=lambda name:next(x for x in cat if x['id']==name);vec=lambda x:vector(QQ,list(map(QQ,x['NS_coordinates'])));H=vec(get('branch-0-sheet1'))+vec(get('branch-0-sheet-1'));rows=[]
for i,r in enumerate(cat):
 degree=1 if r['id'].startswith('branch') else 2;v=degree*H-vec(r);hits=[j for j,x in enumerate(orb)if vector(QQ,x['class_vector'])==v];old=[x['id']for x in cat if vec(x)==v]
 rows.append(dict(original_catalog_id=r['id'],original_ideal=r['ideal_generators'],new_ideal=[r['ideal_generators'][0],r['ideal_generators'][1].replace('V','(-V)')],coefficient_field=r['coefficient_field'],new_class_vector=list(map(str,v)),missing132_indices=hits,old_catalog_matches=old,multiplicity=1))
 assert len(hits)+len(old)<=1,(i,hits,old)
out=dict(schema='Theory428ActualOddConicCatalogJoin-v1',status='PASS',H_NS=list(map(str,H)),rows=rows,new_missing132_solved=sum(bool(r['missing132_indices'])for r in rows),new_outside_current_catalogue_and132=sum(not r['missing132_indices']and not r['old_catalog_matches']for r in rows),proof='Actual coverV→−V sends graphV=B tographV=−B; theirsum is thepullback of theplaneconic, class2H. H isindependently the sumof thetwoactualsheets overonebranchline. Thusoppositeclass=2H−C in theoriginalNSmarking. Compareexactvectorswiththeoriginal132 uniquelyirreducibleclasslist; uniqueirreduciblesupport thenidentifies theseactualequations.',automatic_promotions=0,root_adjudicated=False)
(D/'support-all-sheetflip-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualmissing132 solved',out['new_missing132_solved'],[(r['original_catalog_id'],r['missing132_indices'],r['old_catalog_matches'])for r in rows])
