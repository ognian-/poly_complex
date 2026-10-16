from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=QQbar;E=EllipticCurve(K,[-1,0]);x3=(1+K(3).sqrt()*2/3).sqrt();P3=E(x3,(x3**3-x3).sqrt());P3.set_order(3);phi=E.isogeny(P3);F=phi.codomain();x4=1+K(2).sqrt();P=E(x4,-(x4**3-x4).sqrt());Q=E(-P[0],K.zeta(4)*P[1]);assert 2*P==E(1,0)and 4*P==E(0)and 4*Q==E(0)
R=-phi(P);S=phi(Q);assert 4*R==F(0)and 4*S==F(0)and 2*R!=2*S
old=json.load(open('campaign-code/theory420/integral-history/central-quotient-torsion-v1.json'))
def encode(T):
 if T==F(0):return dict(infinity=True)
 return dict(infinity=False,coordinates=[dict(minpoly=str(a.minpoly()),embedding=str(a.n(100)))for a in T.xy()])
pts=[]
for r in old['kernel_rows']:
 a,b,c,d=map(QQ,r['period_coordinates']);U=int(4*a)*R+int(4*b)*S;V=int(4*c)*R+int(4*d)*S;assert r['order']*U==F(0)and r['order']*V==F(0);pts.append((U,V));r['algebraic_points']=[encode(U),encode(V)]
assert len(set((str(U),str(V))for U,V in pts))==8
for U,V in pts:
 for X,Y in pts:assert any(U+X==A and V+Y==B for A,B in pts)
# Marking hostile: swapping real/imaginary normalized generator changes this kernel.
swap=[]
for row in old['kernel_rows']:
 a,b,c,d=map(QQ,row['period_coordinates']);swap.append((int(4*a)*S+int(4*b)*R,int(4*c)*S+int(4*d)*R))
changed=any(not any(U==A and V==B for A,B in pts)for U,V in swap)
out=dict(schema='Theory421CentralMarkedFourTorsion-v1',status='PASS',automatic_promotions=0,curve='E:y²=x³−x; F=E/<real3torsion>, normalized Velu map',generators=dict(P='(1+sqrt2,−sqrt((1+sqrt2)^3−(1+sqrt2)))',Q='(-x(P),i*y(P))',R='−phi(P)',S='phi(Q)',period_labels=['1/4','3i/4']),marked_kernel=old['kernel_rows'],kernel_order=8,kernel_structure=[2,4],polarization_type=[1,9],normalized_differential=True,proof='On Ei with positive real period omega and dx/(2y), negative-y P lies on positive path from infinity to(1,0); 2P=(1,0) fixes Abel(P)=omega/4. Pullback under i-automorphism multiplies differential by i, so Abel(Q)=i*omega/4. Normalized Velu has derivative1 and quotient lattice(omega/3)Z+i*omega Z. Dividing by omega/3 gives phi(P)=3/4, phi(Q)=3i/4. Hence R=−phi(P) marks1/4. Exact group arithmetic then constructs every retained S^-1Z4/Z4 point.',hostile_swap_changes_kernel=changed,remaining='Marked kernel root selection is complete for this new central(1,2,2) CM receiver. Explicit invariant surface/projective quotient equations, original E²/Work2/V/K/L period/cochain comparison and fullthreecenterbundle remain.')
(D/'central-marked-four-torsion-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual8 marked algebraic kernel, swapchanges',changed)
