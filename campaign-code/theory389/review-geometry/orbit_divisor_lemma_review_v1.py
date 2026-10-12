from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
rows=[]
for n,q in [(11,3),(15,17),(19,3),(9,2)]:
    K=CyclotomicField(n);z=K.gen();m=euler_phi(n)//2
    exponents=[(sign*pow(q,j,n))%n for j in range(m) for sign in [1,-1]]
    units=[a for a in range(n) if gcd(a,n)==1]
    assert sorted(exponents)==units
    total=sum(-(z**pow(q,j,n)+z**(-pow(q,j,n))) for j in range(m))
    assert total==-moebius(n)
    rows.append({'n':n,'q':q,'m':int(m),'orbit_exponents':exponents,'orbit_divisor_scalar':int(total),'mu':int(moebius(n)),'theta_divisibility_from_this_identity':int(m) if moebius(n) else None,'actual_geometric_instantiation_in_this_review':n==11})
K=CyclotomicField(15);z=K.gen();nonunit=sum(-(z**(3*2**j)+z**(-3*2**j)) for j in range(4));assert nonunit==2 and nonunit!=-moebius(15)
out={'schema':'Theory389RootOrbitDivisorLemmaIndependentReview-v1','reviewed_statement':'Let theta be an integral polarization class on A, gamma(theta)=theta, zeta an actual order-n endomorphism with Phi_n(zeta)=0 and Rosati zeta^dagger=zeta^-1, n>2. Let gcd(a,n)=1 and q generate (Z/n)^*/{±1}, gamma(zeta)=zeta^q. With m=phi(n)/2 and B=2theta-(1+zeta^a)^*theta, sum gamma^j B=-mu(n)theta in NS. For squarefree n, every gamma-invariant integral numerical curve functional has theta degree divisible by m.','guards':['Actual integral polarization, not just an unmarked rational form.','Primitive cyclotomic endomorphism receiver; no mixed eigenorder substitution.','a is a unit modulo n; q is transitive modulo sign.','Actual arithmetic action and polarization compatibility.','NS embeds into End^0 via rational inverse polarization; principal polarization is not needed.','Divisibility only for integral invariant numerical functionals; sharpness not asserted generically.'],'proof':'Under lambda_theta^-1 phi, pullback by 1+zeta^a maps to (1+zeta^-a)(1+zeta^a), so B maps to -(zeta^a+zeta^-a). The signed orbit exhausts units modn, giving -mu(n) times identity by the primitive cyclotomic Ramanujan sum. Injectivity on NS_Q and torsion-freeness of NS give integral NS equality. Apply invariant c to get m c(B)=-mu(n)c(theta); mu=±1 yields divisibility.','exact_cyclotomic_checks':rows,'hostiles':{'nonunit_a_n15_a3_scalar':int(nonunit),'squareful_n9_scalar':0,'squareful_implication':'m c(B)=0 only; no divisibility of c(theta) follows.'},'remaining_residual':'No generic sharpness, Chow descent, or actual CM15/CM19 special-fibre polarization/cyclotomic receiver comparison supplied. Those receivers remain uninstantiated planning questions. Rees C2 is only a shared integral norm/splitting mechanism, not a geometric identification.','authority':'independent-written-proof-and-exact-cyclotomic-checks','automatic_promotions':0,'root_adoption_required':True}
(P/'root-orbit-divisor-lemma-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS orbit lemma; nonunit and squareful hostiles retained')
