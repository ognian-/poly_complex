from sage.all import *
from pathlib import Path
import json,sys
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/'geometry'))
from cubic_inverse_v1 import forward
b=list(map(QQ,['1/2','2/3','-1/3','1/3','0','2/3','1/2','-1/3']))
U=matrix(QQ,[[1,2,0,0],[0,1,1,0],[0,0,1,-2],[0,0,0,1]])
M=U*forward(b)
requests={
'cubic-inverse':dict(receiver='original-four-quadrics',coefficient_basis=[[str(x)for x in row]for row in M]),
'octic-period':dict(schema='Theory424OcticPeriodRequest-v1',receiver='actual-octic-positive-rho-tail-cycle',rho='2/7',k=2,cells=16,orientation=-1),
'c49-cycle':dict(schema='Theory424C49MarkedCycleRequest-v1',receiver='actual-C49-geometric-basis-v2',left=[[2,7],[9,-3]],right=[[4,5],[40,2]],deck=[1,1,2])}
for key,value in requests.items():
 (D/'requests'/f'{key}-valid-v1.json').write_text(json.dumps(dict(schema='Theory424CheckedServiceRequest-v1',service=key,parameters=value),indent=2)+'\n')
(D/'request-origins-v1.json').write_text(json.dumps(dict(schema='Theory424ChangedRequestOrigins-v1',cubic_parameters=list(map(str,b)),cubic_row_operation=[[str(x)for x in row]for row in U],changed_requests=True,automatic_promotions=0),indent=2)+'\n')
