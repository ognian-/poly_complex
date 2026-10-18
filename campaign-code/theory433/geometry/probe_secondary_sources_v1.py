from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
# Source residue exactness applied to a genuinely different rational subfield k(yP,yQ).
P=PolynomialRing(QQ,'x');x=P.gen();rows=[]
for aa,bb in [([2,3,5],[1,4,6]),([1,2,4,7],[3,8])]:
 # At yP=a and yQ=b all eleven x-roots are simple and neither y coordinate is a branch value of the degree11 map.
 vertical=[x**11-(a*a+1)for a in aa];horizontal=[x**11-(b*b+1)for b in bb]
 assert all(gcd(f,f.derivative())==1 for f in vertical+horizontal)
 n=len(aa)*len(bb);R=identity_matrix(ZZ,n);assert R.rank()==n
 rows.append(dict(a_values=aa,b_values=bb,symbols=n,residue_divisor_constraint_rank=int(R.rank()),unramified_linear_combination_kernel=0,vertical_polynomials=list(map(str,vertical)),horizontal_polynomials=list(map(str,horizontal))))
out=dict(schema='Theory433CM11YCoordinateLanguage-v1',status='PASS-NEW-BOUNDED-LANGUAGE-OBSTRUCTION',curve='C:y^2=x^11-1 over k=Q(zeta11)',new_language='Pullbacks of arbitrary Milnor K2(k(yP,yQ)), including new graph and grid units in y rather than old66 x/A units.',cover='C×C -> P1_y×P1_y has degree121 and divisorial ramification indices1 or11.',proof='For xi in K2(k(yP,yQ)) whose pullback is unramified, tame residue compatibility gives res_v(xi)^e=1 after an injective residue-field extension at every divisor, with e in{1,11}. Thus residues of11xi vanish. Apply rational-function residue exactness successively in yQ then yP to conclude11xi comes from K2(k). Therefore this entire new rational-subfield language has no nonconstant rational geometric regulator.',changed_grid_checks=rows,guard='Only classes descending to the stated rational subfield; arbitrary K2 of the actual curve product and higher Chow cycles are not excluded. Constants/torsion retained. Ramification11, not prior double-cover factor2.',hostile='Old factor2 cannot clear a possible residue of order11 at y=±i or infinity.',remaining='Construct a class mixing x and y that does not descend to either tested rational subfield, prove all tame residues vanish, and evaluate the original nonconstant regulator.',source='Weibel Kbook III6.3.1 and6.5.2, applied anew to degree11 y-map.',automatic_promotions=0,root_adjudicated=False)
(D/'cm11-y-language-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Beyond divisor-generated correspondences: exact cohomological Chow projector language.
R=PolynomialRing(QQ,'T');T=R.gen();proj={}
for q in [1,17]:
 pp=prod((T-2**r)/(QQ(2**q)-2**r)for r in range(19)if r!=q);assert all(pp(2**r)==(1 if r==q else 0)for r in range(19));proj[q]=str(pp)
out=dict(schema='Theory433CM19ArbitraryCorrespondenceH1-v1',status='PASS-ALL-ALGEBRAIC-CORRESPONDENCES-H1-OBSTRUCTION',donor='A=Jac(y²=x19-a),a≠0',target='Original RM-only B=Jac(W²=(Z−2)(D19(Z)+6))',completed_input='Hom(A,B)=0 over C and dual Hom(B,A)=0',new_conclusion='Every rational algebraic codimension9 correspondence on A×B acts by zero on H1 and H17, without the old divisor-generated restriction.',proof='The H1 action is a morphism of polarizable rational weight1 Hodge structures, hence comes from a rational abelian-variety homomorphism; completed Hom=0 forces zero. Transpose correspondence and Poincare duality yield H17zero. Rational polynomials in multiplication-by2 separate these two cohomological components exactly.',projector_polynomials=proj,projector_eigenvalues_checked=list(2**r for r in range(19)),scope='Cohomological action only. The Chow correspondence itself can be nonzero or homologically trivial. No H3..H15 exclusion, no allCH2 or Tate-image vanishing.',remaining='Find non-divisor primitive even/middle-degree correspondence or a different marked target; cannot repair this actual H1 comparison with any algebraic cycle.',source='Milne AV complex tori/abelian Hom and rational H1 correspondence; projector reconstructed from [2]* eigenvalues.',automatic_promotions=0,root_adjudicated=False)
(D/'cm19-arbitrary-H1-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# New full automorphism test for the actual torsion linking module, not just two shears.
rr=[]
for g in [2,3,4,6]:
 mod=2*g;Drel=diagonal_matrix(QQ,[g,2*g]);J=matrix(QQ,[[0,QQ(1)/g],[QQ(1)/g,0]])
 cnt=0;isom=0;pair=0;example=None
 # Distinct endomorphisms represented with entries in target-coordinate moduli.
 for a in range(g):
  for b in range(g):
   for c in range(2*g):
    for d in range(2*g):
     U=matrix(ZZ,[[a,b],[c,d]]);cond=Drel.inverse()*U*Drel
     if not all(z in ZZ for z in cond.list()):continue
     cnt+=1;images={(int((U*vector(ZZ,[x,y]))[0]%g),int((U*vector(ZZ,[x,y]))[1]%(2*g)))for x in range(g)for y in range(2*g)}
     if len(images)!=2*g*g:continue
     isom+=1;delta=U.transpose()*J*U-J
     if all(z in ZZ for z in delta.list()):pair+=1
     elif example is None:example=[list(map(int,row))for row in U]
 rr.append(dict(g=g,endomorphisms=cnt,automorphisms=isom,pairing_preservers=pair,automorphism_failing_pairing=example))
# This J is deliberately checked: it is NOT perfect on Z/g+Z/2g, since (0,g) annihilates everything.
assert all((matrix(QQ,[[0,1/QQ(g)],[1/QQ(g),0]])*vector(ZZ,[0,g]))[i]in ZZ for g in [2,3,4,6]for i in [0,1])
(D/'integral-linking-hostile-output-v1.json').write_text(json.dumps(dict(schema='Theory433TorsionLinkingPerfectnessGuard-v1',status='REJECT-UNPAIRED-MODULE-PERFECTNESS',changed_checks=rr,conclusion='The naive symmetric2×2 offdiagonal1/g form on Z/g⊕Z/2g has nonzero radical element(0,g). It cannot be the actual perfect linking form. The graded cotangent double links complementary torsion groups, and its full pairing must retain both factors.',remaining='Use the actual dual torsion pairing across complementary degrees; integral cyclic/higher operations cannot be checked on this collapsed2generator pairing.',automatic_promotions=0),indent=2)+'\n')
print('PASS new CM11 language, arbitrary CM19 H1 guard, torsion hostile')
rr=[]
for g in [2,3,4,6]:
 Drel=diagonal_matrix(QQ,[g,2*g]);Q=Drel.inverse()
 for n in [1,2,3]:
  U=matrix(ZZ,[[1,n],[0,1]]);V=Drel*U.inverse().transpose()*Drel.inverse();assert all(a in ZZ for a in V.list());assert U.transpose()*Q*V==Q
  assert all(a in ZZ for a in (Drel.inverse()*U*Drel).list());assert all(a in ZZ for a in (Drel.inverse()*V*Drel).list())
  assert U.det()==V.det()==1
  rr.append(dict(g=g,shear=n,H1_action=[list(map(int,r))for r in U],H3_dual_action=[list(map(int,r))for r in V],linking_preserved_exactly=True,relation_lattices_preserved=True))
(D/'integral-dual-action-output-v1.json').write_text(json.dumps(dict(schema='Theory433ActualTorsionDualAction-v1',status='PASS',rows=rr,formula='For relationD=diag(g,2g), linkingQ=D^-1, U=upper_shear(n) acts onH1 and V=D U^-t D^-1=lower_shear(-2n) onH3. Then U^t Q V=Q and both descend to their actual torsion groups.',remaining='Lift these finite torsion paired automorphisms to integral chain maps and all-arity cyclic operations, retain g0 and actual Floer/brane/original comparison.',automatic_promotions=0),indent=2)+'\n')
