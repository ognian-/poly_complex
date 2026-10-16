"""Exact spectrum and comparison dimensions for the actual first octic boundary."""
from fractions import Fraction
from collections import Counter
from itertools import product
from pathlib import Path
import json

spectrum=Counter(Fraction(1,2)+sum((Fraction(j,8) for j in js),Fraction(0))
                 for js in product(range(1,8),repeat=4))
assert sum(spectrum.values())==2401
assert all(spectrum[x]==spectrum[5-x] for x in spectrum)
eigens=Counter();hodge=Counter();unit_hodge=Counter()
for lam,m in spectrum.items():
    k=int(lam*8);eigens[k%8]+=m
    # Source convention n-p < lambda <= n-p+1 with n=4.
    p=4-(k-1)//8;hodge[p]+=m
    if k%8==0:unit_hodge[p]+=m
assert dict(eigens)=={0:300,1:300,2:300,3:300,4:301,5:300,6:300,7:300}
local_nonunit_hodge={p:hodge[p]-unit_hodge[p] for p in range(5)}
assert local_nonunit_hodge=={0:0,1:325,2:1451,3:325,4:0}
# Independent finite Fourier count: convolution of four nonzero residues mod8.
distribution=Counter({0:1})
for _ in range(4):
    nxt=Counter()
    for a,m in distribution.items():
        for b in range(1,8):nxt[(a+b)%8]+=m
    distribution=nxt
assert all(eigens[r]==distribution[(r-4)%8] for r in range(8))
primitive_b4=((8-1)**6+(8-1))//8
b4=primitive_b4+1
nonunit=4*(2401-300)
assert (primitive_b4,b4,nonunit,b4-nonunit)==(14707,14708,8404,6304)
out=dict(schema='Theory423OcticBoundarySpectrum-v1',status='PASS',automatic_promotions=0,
 root_adjudicated=False,receiver='Native degree8fourfold at s2,t²ne4, transverse native smoothing',
 local_polynomial='a²-z⁸-(W⁸-U⁸-V⁸-tU⁴V⁴)',weights=['1/2','1/8','1/8','1/8','1/8'],
 spectral_convention='lambda in(0,5), eigenvalue exp(-2pii lambda); GrFp when4-p<lambda<=5-p',
 spectral_multiplicities={str(k):v for k,v in sorted(spectrum.items())},
 local_eigenvalue_exponent_multiplicities=dict(sorted(eigens.items())),
 local_hodge_graded_dimensions=dict(sorted(hodge.items())),
 local_unit_hodge_graded_dimensions=dict(sorted(unit_hodge.items())),
 four_point_global_nonunit_hodge={p:4*m for p,m in local_nonunit_hodge.items()},
 global_b4=b4,global_primitive_b4=primitive_b4,
 global_nonunit_dimension=nonunit,global_unit_generalized_dimension=b4-nonunit,
 local_unit_total=1200,local_monodromy_order=8,
 native_global_monodromy_bounds=dict(nonunit_semisimple=True,
    annihilating_polynomial='(T^8-I)*(T-I)',unit_nilpotence_bound=2,
    rank_T8_minus_I_upper=1200),
 selected_family_boundary=dict(D1_order_on_normalized_cover=2,
   native_s_minus_2_order=8,local_finite_monodromy_killed=True,
   global_unipotent_extension_not_determined=True),
 hostile_controls=['Local unit1200 does not determine the global6304 unitpart or rankN.',
   'Nonunit8404 is justified by exactvanishingsequence, not by adding arbitrary localMilnornumbers.',
   'Degree8fourfold is not CalabiYau; source BCOV/smoothfilling theorems are not imported.',
   'The transported rationalV1 lies in a T^8invariant sector on chosen cover, not automatically the nativeT invariant sector.',
   'Original24/Pham integral lattice and exactvanishing-map entries remain unresolved.'])
p=Path('campaign-code/theory423/root/octic-monodromy-output-v1.json');assert not p.exists()
p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',local_unit=300,global_nonunit=nonunit,
                     global_unit=b4-nonunit,nonunit_hodge=out['four_point_global_nonunit_hodge'])))
