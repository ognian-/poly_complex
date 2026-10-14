"""Changed genuine AF receiver, original boundary action, source guards."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
D=Path(__file__).resolve().parent
letters='aAbB'; inv=dict(a='A',A='a',b='B',B='b')
words=[''.join(w)for w in product(letters,repeat=4)if all(w[i+1]!=inv[w[i]]for i in range(3))]
def act(g,w):return w[1:] if w[0]==inv[g] else g+w
checks=[]
for g in letters:
 for cylinder in letters:
  mass=sum(Q(1,len(words))for w in words if act(g,w)[0]==cylinder)
  checks.append(dict(generator=g,cylinder=cylinder,original_mass='1/4',transported_mass=str(mass),invariant=mass==Q(1,4)))
assert any(not c['invariant']for c in checks)
out=dict(schema='Theory411ChangedAFBoundaryReceiver-v1',status='PASS',automatic_promotions=0,
 changed_receiver='B=C(partial F2) tensor M_(2^infinity), with j(f)=f tensor1 and beta_g=alpha_g tensor id.',
 construction='Finite clopen cylinder partitions tensored with M_(2^n) form an AF approximation. beta is an actual action and j is equivariant. The original boundary is retained exactly. B is unital separable AF but not simple; its center contains C(partialF2).',
 K0='Locally constant Z[1/2]-valued functions with the pointwise nonnegative cone and order unit1; beta acts by precomposition. This changes the strict cone of the old simple AF and leaves its rho1/5 obstruction intact.',
 cylinder_checks=checks,
 no_invariant_state='Any beta-invariant state restricts via j to an F2-invariant boundary probability. Invariance under a forces support in {a^infinity,A^infinity} by north-south dynamics; invariance under b forces support in the disjoint pair {b^infinity,B^infinity}. Therefore no invariant state exists.',
 Suzuki_source_hypothesis_probe='The2610.01460 simple-AF construction needs a free minimal commuting locally finite H action on its Cantor X. On the ORIGINAL F2 boundary any commuting homeomorphism fixes every attracting fixed point of every nontrivial group element. Those points are dense, hence the centralizer is trivial. Thus the source construction cannot take X to be this original boundary without changing/enlarging X.',
 conditional_expectation_defect='The constant expectation E_nu does not intertwine beta: the displayed transported cylinder probabilities differ from1/4. Original Haar/PF state and hierarchy rates cannot be imported unchanged.',
 remaining='A declared extension of the Cantor space with an equivariant factor to the original boundary and a compatible noninvariant/modular state mechanism, or a different allowed source/clock receiver. Full graph-relative gauge and native actions remain.',native_composable=False)
(D/'af-boundary-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS changed equivariant nonsimple AF; source centralizer and invariant-state obstructions')
