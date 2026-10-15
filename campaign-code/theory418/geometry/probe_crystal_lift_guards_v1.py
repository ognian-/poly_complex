from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;old=json.load(open('campaign-code/theory417/geometry/hyperelliptic-BT1-output-v1.json'));rows=[]
for g in [2,3]:
 J=block_matrix([[zero_matrix(ZZ,g),identity_matrix(ZZ,g)],[-identity_matrix(ZZ,g),zero_matrix(ZZ,g)]]);F=matrix(ZZ,2*g)
 if g==2:
  for i,j,a in [(3,0,3),(0,1,3),(1,2,-1),(2,3,1)]:F[i,j]=a
 else:
  for i,j,a in [(2,0,-3),(3,1,-3),(1,2,3),(5,3,-1),(0,4,1),(4,5,1)]:F[i,j]=a
 V=3*F.change_ring(QQ).inverse();assert all(x in ZZ for x in V.list());V=V.change_ring(ZZ)
 assert F.transpose()*J*F==3*J and F*V==V*F==3*identity_matrix(ZZ,2*g) and F**(2*g)==-(3**g)*identity_matrix(ZZ,2*g)
 prev=next(x for x in old['receivers']if x['genus']==g);assert F.change_ring(GF(3))==matrix(GF(3),prev['F']) and V.change_ring(GF(3))==matrix(GF(3),prev['V'])
 G=identity_matrix(ZZ,2*g);G[0,g]=3;assert G.transpose()*J*G==J;Fg=G*F*G.inverse();assert Fg!=F and Fg.change_ring(GF(3))==F.change_ring(GF(3)) and Fg**(2*g)==F**(2*g)
 rows.append(dict(genus=g,F_model=[list(map(int,r))for r in F],V_model=[list(map(int,r))for r in V],symplectic_gauge=[list(map(int,r))for r in G],different_lift_same_BT1_and_return=[list(map(int,r))for r in Fg],scope='An integral polarized normal-form candidate with the actualmod3matrix and scalarreturn. OriginalCech-to-integral unitgauge is uncomputed: these matrices are not claimed as actual coefficientwise Frobenius.'))
 if g==3:
  Fq=matrix(GF(3),prev['quotient_F']);Vq=matrix(GF(3),prev['quotient_V']);Fd=Vq.transpose();Vd=Fq.transpose();assert Fd*Vd==Vd*Fd==0
  rows[-1]['actual_Cartier_dual_quotient_module']=dict(F=[list(map(int,r))for r in Fd],V=[list(map(int,r))for r in Vd],evaluation_pairing='Identity3 between saved original quotientbasis and its linear dual; <Fx,y>=<x,Vdual y>,<Vx,y>=<x,Fdual y>.',embedded_in_target=False)
out=dict(schema='Theory418CrystalLiftGuards-v1',status='PASS',rows=rows,automatic_promotions=0,remaining='Compute actual integral Cech/crystalline unitgauge and targetbasis/coefficientwise geometric map; finitelevel ambiguity persists even after actual scalarreturn and polarization. Original95/solidendpoints are separate.')
(D/'crystal-lift-guards-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS A5/J7 polarized lift ambiguity and actualkernel Cartierdual')
