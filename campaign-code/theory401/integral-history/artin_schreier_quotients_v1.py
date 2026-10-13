from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;P=PolynomialRing(GF(3),['y','v']);y,v=P.gens();rel=v**3-v-y**4+y**2;rows=[]
for a in range(3):
 c=GF(3)(a+1);z=y**3-y;r=v+y*y-c*y;w=z+c;identity=w*w-r**3+r-c*c;assert identity==-rel
 # Generator A^a B sends (y,v) to(y+1,v+y+a).
 assert r(y+1,v+y+GF(3)(a))==r and z(y+1,v+y+GF(3)(a))==z
 points=1+sum(1 for x in GF(3)for b in GF(3)if b*b==x**3-x+c*c)
 chars=[[rr,ss]for rr in[1,2]for ss in range(3)if(rr*a+ss)%3==0]
 rows.append({'a':a,'c':int(c),'invariant_x':str(r),'invariant_y':str(w),'elliptic_equation':f'w^2=r^3-r+{int(c*c)}','F3_points':points,'Frobenius_trace':4-points,'subgroup_generator':f'A^{a} B','two_H1_characters':chars,'polynomial_identity':'w^2-r^3+r-c^2 = -(v^3-v-y^4+y^2)'})
assert len({tuple(q)for r in rows for q in r['two_H1_characters']})==6
out={'schema':'Theory401ActualASDegree3EllipticQuotients-v1','curve':'C:v^3-v=y^4-y^2 overF3','three_actual_quotient_maps':rows,'degree_and_smoothness':'Each invariant function field is the quotient by the actual order3 subgroup<A^aB>. The original y satisfies y^3-y=w-c with derivative-1, so the extension is separable degree3. The elliptic cubic has derivative-1 and its unique infinity, hence is smooth genus1.','actual_geometric_H1_comparison':'The three pullbacks q_a^*:H1(E_a,Q_ell)->H1(C,Q_ell), ell!=3, occupy the three disjoint pairs of actual deck characters. Their direct sum is an isomorphism because all six multiplicity-one characters occur exactly once. Push-pull q_a,*q_a^*=3 and cross terms vanish on H1 by the distinct deck-character supports.','integral_prime_to3_qualification':'For ell!=3,1/3 is integral inZ_ell; the orthogonal projectors(1/3)q_a^*q_a,* give a direct-sum decomposition into actual geometric rank2 submodules. This retains3-primary isogeny debt and does not print symplectic Tate bases of the elliptic factors.','Jacobian_isogeny':'The actual quotient homomorphisms give Jac(C) isogenous overF3 to E0 x E1^2, E0:w^2=r^3-r and E1:w^2=r^3-r+1. Rational Tate comparison follows from these maps and the six-character argument, not only from matching zeta polynomials.','guards':['These are characteristic3 algebraic correspondences; no characteristic-zero rational Hodge cycle follows.','The3-primary kernel and integral polarization saturation are not computed.','Primitive elliptic Tate bases, explicit intersection/cup matrices and comparison to the original complex open remain pending.'],'automatic_promotions':0}
(D/'artin-schreier-elliptic-quotients-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('DONEthree actual degree3ellipticquotients and prime-to3H1splitting',flush=True)
