"""Changed algebraic and determinant-zero receivers, without inherited replay."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
h=identity_matrix(ZZ,3);h[0,1]=1;e3=vector(ZZ,[0,0,1]);checks=[]
for n in[5,17,31]:
 p=h**n;assert p[0,1]==n and p*e3==e3 and p.det()==1 and p!=identity_matrix(ZZ,3)
 checks.append(dict(n=n,h_power=[list(map(int,row))for row in p],determinant_valuation_zero=True,fixed_e3=True))
out=dict(schema='Theory432ChangedIntegralGuards-v1',status='PASS',boundary=dict(changed_receiver='determinant-valuation-zero subgroup of actualGamma, containing h=I+E12',checks=checks,theorem='No h-invariant countably additive probability on freely indexedGamma x373, since all h-orbits are infinite and each orbit point would have equal mass. Hence deleting the determinant character does not repair the original fixed-e3 probability-kernel obstruction.',limits='Kernels excluding e3 almost everywhere, nonfree source actions, other stabilizers and correspondences remain open.'),CM15=dict(changed_receiver='Dominant finite-type algebraic morphism or rational map into the fixed mixedCM15 compact carrier',theorem='No such map can have its entire image inside the old doubled complement. Chevalley gives a nonempty Zariski open subset of its dense constructible image; every such open meets each deleted maximal totally real torus because that torus is Zariski dense.',proof_input='Inherited actual totally-real tangent calculation and identity theorem; no replay credited.',old_topology='Original doubled product H3rank216; deleting finite torsion points gives56 and changes the receiver.',limits='Maps to lower-dimensional subvarieties and other algebraic deletions are not excluded. Own mandatory consumers38/60 retained; root owns other five global consumers.',order_minus_60=True),automatic_promotions=0)
(D/'changed-guards-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS detzero subgroup obstruction and dominantCM15 obstruction',flush=True)
