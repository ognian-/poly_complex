"""A failed direct source-to-Gysin adapter with its exact missing interface."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=D.parents[2];p=R/'campaign-code/theory432/integral-history/gysin_model_v2.py';s=p.read_text();ns={'__file__':str(p)};exec(s[:s.index('checks=0')],ns)
basis,deg,diff=[ns[k]for k in['basis','deg','diff']];G0=[a for a in basis if deg(a)==0];assert G0==[('t',0)] and diff(G0[0])is None
rows=[]
for coordinate in range(4):
 proposed_dx=('t',1<<coordinate);assert proposed_dx in basis and diff(proposed_dx)is None
 rows.append(dict(coordinate=coordinate,proposed_nonzero_dx_image=proposed_dx,required_image_dx='d(image x)=0',accepted=False,reason='Degreezero actual Gysin CDGA consists only of constants. A DGA map from polynomial deRham algebra sends every dx tozero; the desired nonzero compact1form assignment is impossible in this direct direction.'))
out=dict(schema='Theory433FilteredSourceGate-v1',status='PASS-BOUNDED-ADAPTER-OBSTRUCTION',source='2609.16196v1 Appendix Construction of Filtered Differential Complexes, PropositionConstruction2, lines859-893',actual_receiver='Actual259basis global Gysin CDGA for81point blowup',source_requires='A filtered sheaf DGA M over the smooth ambient Y with a literal filtered DGA morphism Omega_Y -> M, retaining O_Y action and oneform filtration shift.',attempt='Bind local coordinates dx_i to actual compact Gysin degree1generators and use source induced-Dmodule formula.',rows=rows,scope='This direct coordinate-to-cohomology assignment fails; no obstruction to a logarithmic Cech/sheaf deRham model, zigzags, derived comparisons or opposite variance is inferred.',missing_registered_producer='Global filtered Cech/log comparison on the actual compactification, including nonconstant degreezero functions, restrictions and the actual Omega action.',reopening='Supply that sheaf-level producer or change the receiver to a model with actual coordinate functions; then retest source right-Dmodule induction and filtered duality with its shifts.',automatic_promotions=0)
(D/'filtered-source-gate-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# The new complete radial fibre metric is not a Euclidean distance table.
d=matrix(QQ,[[0,1,2,1],[1,0,1,2],[2,1,0,1],[1,2,1,0]]);CM=matrix(QQ,5,5)
for i in range(4):
 CM[0,i+1]=CM[i+1,0]=1
 for j in range(4):CM[i+1,j+1]=d[i,j]**2
assert CM.det()<0
(D/'cayley-menger-radial-hostile-v1.json').write_text(json.dumps(dict(schema='Theory433RadialCayleyMengerHostile-v1',status='PASS',actual_receiver='Four oriented directions e1,e2,-e1,-e2 at fixedlogradius in the newS7xR fibre',distance_unit='pi/2',distance_matrix=[list(map(int,row))for row in d],Cayley_Menger_determinant=str(CM.det()),non_Euclidean_distance_table=True,consequence='The complete sewing metric retains radial data but is not an isometric EuclideanCayleyMenger realization. OriginalWork2/polarizedmetric comparison still needs an actualmap.',automatic_promotions=0),indent=2)+'\n');print('PASS filteredsourcegate and negative CayleyMenger',CM.det(),flush=True)
