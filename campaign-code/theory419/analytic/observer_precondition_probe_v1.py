from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=RealBallField(240)
x=json.load(open('campaign-code/theory412/analytic/thorin-k2-output-v1.json'));J=matrix(R,[[R(z)for z in row]for row in x['jacobian']]);A=J.inverse();N=QQ(16623);H=QQ(640);r=1/(32*N*H);threshold=r/2
rows=[]
for scales in [[1,2,3,4],[4,1,2,3]]:
 sig=[QQ(k)/10**14 for k in scales]
 rowabs=[sum(abs(A[i,j])*sig[j]for j in range(4))for i in range(4)]
 rowstd=[sum(A[i,j]**2*sig[j]**2 for j in range(4)).sqrt()for i in range(4)]
 rows.append(dict(scales=scales,six_sigma_box_row_bounds=[str(6*z)for z in rowabs],six_preconditioned_standard_deviations=[str(6*z)for z in rowstd],threshold=str(threshold),box_succeeds=all((6*z).upper()<=threshold for z in rowabs),gaussian_event_succeeds=all((6*z).upper()<=threshold for z in rowstd)))
print(json.dumps(rows,indent=2))
(D/'observer-precondition-probe-output-v1.json').write_text(json.dumps(dict(schema='Theory419ObserverPreconditionProbe-v1',rows=rows,automatic_promotions=0),indent=2)+'\n')
