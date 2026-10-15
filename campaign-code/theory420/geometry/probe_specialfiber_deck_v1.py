from sage.all import *
from pathlib import Path
from itertools import permutations
import json
D=Path(__file__).parent;rows=[]
for g in [2,3,5]:
 d=2*g+1;k=GF(3**({2:4,3:6,5:5}[g]),'a');a=k.gen();z=k.multiplicative_generator()**((k.order()-1)//d);points=[vector(k,[1,0])]+[vector(k,[z**i,1])for i in range(d)];ref=points[:3]
 def norm(v):return (k(1),k(0))if v[1]==0 else(v[0]/v[1],k(1))
 target=set(norm(v)for v in points);autos=[];o3=[]
 for images in permutations(points,3):
  eq=[]
  for p,q in zip(ref,images):eq.append([p[0]*q[1],p[1]*q[1],-p[0]*q[0],-p[1]*q[0]])
  A=matrix(k,eq);ker=A.right_kernel();
  if ker.dimension()!=1:continue
  M=matrix(k,2,2,ker.basis()[0]);
  if M.det()==0 or set(norm(M*v)for v in points)!=target:continue
  autos.append(M)
  if M!=M[0,0]*identity_matrix(k,2)and M**3==(M**3)[0,0]*identity_matrix(k,2):o3.append(M)
 row=dict(genus=g,field=str(k),reduced_automorphism_count=len(autos),reduced_order3_count=len(o3))
 if o3:
  M=o3[0];R=PolynomialRing(k,names=('X','Z'));X,Z=R.gens();ff=X**d*Z-Z**(d+1);fm=(M[0,0]*X+M[0,1]*Z)**d*(M[1,0]*X+M[1,1]*Z)-(M[1,0]*X+M[1,1]*Z)**(d+1);quo,rem=fm.quo_rem(ff);assert rem==0 and quo.degree()==0;kappa=k(quo)
  # Squaring a lift if needed gives an order3 lift even if chosen lift hasorder6.
  if kappa.is_square():rho=kappa.sqrt();liftfield=k
  else:liftfield=k.extension(PolynomialRing(k,'v').gen()**2-kappa,'b');rho=liftfield.gen()
  MM=M.change_ring(liftfield);mu=(MM**3)[0,0];cube_y=rho**3/mu**(g+1);assert cube_y in [1,-1]
  if cube_y==-1:rho=-rho
  assert rho**3/mu**(g+1)==1
  # Holomorphic differential action in actual original x^i dx/y basis.
  P=PolynomialRing(liftfield,'x');x=P.gen();C=matrix(liftfield,g)
  for i in range(g):
   f=MM.det()/rho*(MM[0,0]*x+MM[0,1])**i*(MM[1,0]*x+MM[1,1])**(g-1-i)
   C[:,i]=vector(liftfield,[f[j]for j in range(g)]).column()
  assert C**3==1
  row.update(order3_mobius=[list(map(str,r))for r in M],kappa=str(kappa),rho=str(rho),holomorphic_action=[list(map(str,r))for r in C],holomorphic_norm_rank=int((C*C+C+identity_matrix(liftfield,g)).rank()),lift_order3_verified=True,geometric_special_fiber=True,full_original_deRham_action_computed=False)
 rows.append(row);print(g,len(autos),len(o3),flush=True)
(D/'specialfiber-deck-output-v1.json').write_text(json.dumps(dict(schema='Theory420SpecialFiberDeck-v1',status='PASS',rows=rows,automatic_promotions=0,scope='Exact actual special-fiber branch automorphisms and curve lifts, distinctfromchar0CMendomorphismfields.',remaining='NonpolarizedJacobian endomorphisms or crystalline targetOactions and actualAS3comparison maps remain. Noorder3 curveautomorphism exists in these exactspecialfibers; via the canonicalpolarizedTorelli theorem this alsoexcludes an order3 principallypolarizedJacobianautomorphism.'),indent=2)+'\n')
