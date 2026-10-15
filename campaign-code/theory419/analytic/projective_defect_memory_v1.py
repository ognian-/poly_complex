from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;x=json.load(open('campaign-code/theory417/analytic/projective-forward-output-v1.json'));K=QuadraticField(2,'r',embedding=AA(2).sqrt());r=K.gen();G=matrix(AA,[[AA(K(v))for v in row]for row in x['G']]);R=identity_matrix(AA,7)-G.T*G;original=R;columns=[]
while R!=0:
 j=next(i for i in range(7)if R[i,i]>0);v=R.column(j)/R[j,j].sqrt();columns.append(v);R-=v.column()*v.row();assert all(R[i,i]>=0 for i in range(7))
C=matrix(AA,columns);assert C.nrows()==3 and C.T*C==original
rows=[]
for n in [1,2,3,5,8]:
 blocks=[G**n]+[C*G**j for j in range(n-1,-1,-1)];V=block_matrix([[A]for A in blocks]);assert V.T*V==identity_matrix(AA,7)
 rows.append(dict(steps=n,output_dimension=7+3*n,head_compression='G^n',isometry_exact=True,retained_defect_rank=(identity_matrix(AA,7)-(G**n).T*G**n).rank()))
out=dict(schema='Theory419ActualProjectiveDefectMemory-v1',status='PASS',receiver='Actual original seven-cylinder compression G for the fixed projective generator g',defect_factor=[[str(z)for z in row]for row in C.rows()],defect_rank=3,carrier='H7 directsum l2(N,C3)',isometry='V(h,d0,d1,...)=(Gh,Ch,d0,d1,...), with C*C=I-G*G',compression='P V^n|H7=G^n for all n>=0; the finite certificates telescope exactly.',checks=rows,minimal_one_step='Any isometric extension with this compression must add at least rank(I-G*G)=3 output dimensions. The construction attains this one-step defect dimension.',hostile='The finite retained compression remains nonunitary and mixed inverse words do not become multiplicative merely because V is isometric. A unitary extension needs past memory and the actual second generator must obey its own compatible relations.',remaining=['Actual minimal common unitary/source-group dilation including second/shear generator','Map from this explicit memory to original depth6 and geometric boundary representation','PF state, cable energy and one physical clock'],automatic_promotions=0,native_composable=False)
(D/'projective-defect-memory-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual3dim defect memory and5changed horizons')
