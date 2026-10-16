"""Test changedpositiveheadports against originalfullM81 cable-action requirement."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;p=json.load(open('campaign-code/theory423/analytic/positive-port-output-v1.json'));rows=[]
for r in p['rows']:
 Q=matrix(QQ,r['ucp_observable_rows']);assert Q.ncols()==81
 j=next(j for j in range(81)if any(0<a<1 for a in Q.column(j)));q=Q.column(j);defect=vector(QQ,[a-a*a for a in q]);assert all(a>=0 for a in defect)and defect!=0
 rows.append(dict(rank=r['rank'],original_matrix_unit=j,projection_Q_Ejj=list(map(str,q)),Kadison_projection_defect=list(map(str,defect)),projection_preserved=False,retained_UCP=True,full_M81_multiplicativity=False))
out=dict(schema='Theory423ChangedCPPortFullCableProbe-v1',status='PASS-SUPPLIED-CP-PORT-REJECTED-AS-FULL-M81-MODULE-QUOTIENT',automatic_promotions=0,root_adjudicated=False,receiver='Actualrank3/rank5positiveheadobservableports againstoriginal648verticalcablefullM81action.',rows=rows,proof='For theactualprojectionEjj, Q(Ejj²)−Q(Ejj)² hasexplicitpositive nonzeroentries. Thus the suppliedUCPport isnotmultiplicative andcannotserveasthealgebrarepresentationintertwinerneededbytheoldfullM81verticalquotient. ThisdoesnotinvalidateitscorrectrestrictedG,D²observableintertwining.',completed_input='Theory422 action-onlyminimality648 in the exactlinearverticalquotientcategory remainscompleted.',remaining='A Stinespring/instrument enlargement withactualcabletrace,domain,energyandclock, or a declaredrestrictedactioncompletion; no smallerfullM81quotient inferred.')
(D/'cable-cp-boundary-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS changedCPports nonmultiplicative onactualEjj',[(r['rank'],r['original_matrix_unit'])for r in rows])
