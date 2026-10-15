from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
G=matrix(QQ,json.load(open('campaign-code/theory417/integral/work2-nonuniform-metric-v1.json'))['dual_seam_metric']);J=matrix(QQ,[[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
def construct(G,J):
 if G!=G.T or any(G[:k,:k].det()<=0 for k in range(1,5)):raise ValueError('positive symmetric metric required')
 if J!=-J.T or J.det()==0:raise ValueError('nondegenerate alternating marking required')
 A=G.inverse()*J;B=-A*A;s=B.trace()/2;p=A.det();assert B*B-s*B+p==0
 rootp=AA(p).sqrt();den=(AA(s)+2*rootp).sqrt();S=(B.change_ring(AA)+rootp)/den;assert S*S==B
 I=-A.change_ring(AA)*S.inverse();H=G.change_ring(AA)*S;assert I*I==-identity_matrix(AA,4) and I.T*J*I==J and J*I==H and H==H.T
 perm=[0,2,1,3];Ic=I.matrix_from_rows_and_columns(perm,perm).change_ring(QQbar);ii=QQbar(-1).sqrt();Omega=(ii*identity_matrix(QQbar,2)-Ic[:2,:2])*Ic[2:,:2].inverse();assert Omega==Omega.T
 Im=matrix(AA,2,2,lambda i,j:Omega[i,j].imag());assert Im[0,0]>0 and Im.det()>0
 # Everyexactentry serialized by minimalpolynomial andisolating numerical interval, notroundedauthority.
 def enc(x):return {'minimal_polynomial':str(x.minpoly()),'approximation':str(x.n(80))}
 return dict(complex_structure=[[enc(x)for x in row]for row in I],compatible_metric=[[enc(x)for x in row]for row in H],Siegel_period=[[enc(x)for x in row]for row in Omega],metric_changed=(H!=G),all_Riemann_relations_exact=True,Im_positive=True,original_symplectic_eigenvalue_squares=[str(x)for x in (J.inverse()*G).charpoly().roots(QQbar,multiplicities=False)],offdiagonal_period_nonzero=(Omega[0,1]!=0))
rows=[construct(G,J),construct(G+matrix(QQ,4,4,lambda i,j:QQ(1)/70 if i==j==0 else 0),J)];assert all(x['metric_changed']for x in rows)
# changed orientation/permutation is tracked, never silently relabelled asoriginal.
wrong=matrix(QQ,G);wrong[0,0]=-1
try:construct(wrong,J);raise AssertionError('hostile accepted')
except ValueError:pass
out=dict(schema='Theory419Work2PolarRiemannReceiver-v1',status='PASS-EXACT-ALGEBRAIC',automatic_promotions=0,rows=rows,formula='A=G^-1 J; S=sqrt(-A²) positive; I=-A S^-1; H=GS=JI. Reorder(a1,a2,b1,b2), Omega=(iI-Iaa)Iba^-1.',guard='ActualretainedlatticeanddeclaredJ produce a newprincipallypolarizedcomplex2torus byRiemannrelations. HchangesGanisotropically; thisdoesnotrepairtheold scalarcompatibilityclaim or identifyoriginalunspecifiedE²/fullWork2cochains.',source='2609.21620v1 Williamson/symplecticeigenbasis mechanism; polarfunctionalcalculus islocaladapter reconstructedexactly.',hostile_negative_metric_rejected=True,remaining='Explicitcomparison withoriginalcomplexstructure, geometriccycles/134/367, equationsandperiodtranscendence/CM classification remain.')
(D/'metric-polar-receiver-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Work2 inducedmarkedpolarizedtorus, exactRiemannrelations, metricchange retained')
