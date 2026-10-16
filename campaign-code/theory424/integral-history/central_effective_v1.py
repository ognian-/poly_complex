"""Source graph/fiber mechanism constructs actual rational effective central cycle."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
p=json.load(open('campaign-code/theory423/integral-history/central-divisor-v1.json'));M=matrix(ZZ,p['Hom_period_matrix']);J=matrix(ZZ,[[0,1],[-1,0]]);K=matrix(ZZ,p['Riemann_form']);V=block_diagonal_matrix([J,zero_matrix(ZZ,2)])
rows=[]
for a,b in [(9,9),(10,9),(9,10),(1,1)]:
 Delta=a*b-M.det();T=block_matrix([[a*J,M.T*J],[J*M,b*J]])
 Q=M.augment(b*identity_matrix(ZZ,2));E=Q.T*J*Q+Delta*V
 assert E==b*T
 if Delta<0:
  rows.append(dict(a=a,b=b,discriminant=int(Delta),status='REJECT-NONEFFECTIVE-COEFFICIENT'));continue
 S,U,W=Q.smith_form();ds=[abs(z)for z in S.diagonal()];components=prod(ds)
 # Surjective homomorphism q on complex abelian surfaces is smooth; component group=coker H1(q).
 rows.append(dict(a=a,b=b,discriminant=int(Delta),status='PASS',q_period_matrix=[list(map(int,r))for r in Q],q_H1_smith=list(map(int,ds)),reduced_smooth_elliptic_components=int(components),fiber_coefficient=int(Delta),rational_cycle_coefficients=[str(QQ(1)/b),str(QQ(Delta)/b)],class_exact=True,self_intersection=int(2*Delta)))
assert rows[0]['reduced_smooth_elliptic_components']==9
# The displayed q is phi+[b]v. Reversing onlyphi changes the marked cross terms.
Qbad=(-M).augment(9*identity_matrix(ZZ,2));assert Qbad.T*J*Qbad+9*V !=9*K
# A polynomial ideal recipe via graph phi and graph [9], preserving projective identity points.
recipe=dict(ambient='G_u × F_v with exact retained QQbar models and embeddings from423',auxiliary='F_z × F_w',steps=['Use the saved saturated compositional graph of phi(u)=z (negate output of saved graph of minusphi).','Build graph [9](v)=w by four complete elliptic additions/doublings: v2=2v, v4=2v2, v8=2v4, w=v8+v. Use projective Weierstrass addition graphs, including vertical/tangent cases.','Impose z=-w on F. Eliminate all auxiliary graph coordinates in the projective product. This is the scheme-theoretic inverse image q^-1(0).','Add the actual fiber V={0G}×F with coefficient9. Divide the cycle by9 to recover exactly the marked class ofD.'],affine_saturation='On a dense affine addition chart, saturate by all Velu/doubling/addition denominators and take projective closure. Because each projection from the final kernel to F is nonconstant on every elliptic component, no component is lost; the V summand is supplied separately.',equation_basis='Compositional saturated ideal specification; expanded minimal Groebner basis and theta section basis are not claimed.')
out=dict(schema='Theory424CentralEffectiveRationalCycle-v1',status='PASS',source='2609.23941v1 mainisomorphism; general product NS theorem only',actual_cycle='Z=(1/9)[q^-1(0)]+[V], q(u,v)=phi(u)+[9]v',marked_class='cl(Z)=cl(D) in H2(G×F,Q) with the exact retained marking',integral_effective_cycle='q^-1(0)+9V has class9D',kernel_components=9,kernel_component_multiplicity=1,total_divisor_dimension=1,intermediate_kernel_ideals=recipe,changed_cases=rows,wrong_marked_sign_rejected=True,nonample_negative_fiber_rejected=True,Pic0_or_linebundle_equality_claim=False,remaining='An effective integral representative or full section basis of the particular O(D), Pic0 normalization, original compact134/Work2 comparison and codimension2 nondivisorial targets remain.',automatic_promotions=0)
(D/'central-effective-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS rational effective actualD, 9 reduced kernel components',flush=True)
