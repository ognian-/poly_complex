"""Exact integrality obstruction after applying actual C49 order-four symmetry."""
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
import json,importlib.util
D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('periods',D/'c49_period_coordinates_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
old,periods=m.dependencies();rows=[]
for j in range(3):
 c=[Q(0)]*3+[Q(2,3)-int(i==j)for i in range(3)]
 assert sum(c[3:])==1
 # Complex Fourier coefficients in the Q-basis 1,zeta with zeta^2=-1-zeta.
 fourier=lambda b:(b[0]-b[2],b[1]-b[2])
 ej=[Q(int(i==j))for i in range(3)]
 assert fourier(c[3:])==tuple(-x for x in fourier(ej))
 assert any((2*x).denominator!=1 for x in c)
 rejected=False
 try: m.forward([[a.numerator,a.denominator]for a in c],old,periods)
 except ValueError:rejected=True
 assert rejected
 rows.append(dict(cycle='phi(B'+str(j)+')',unique_possible_coefficients_in_old_rational_span=[str(a)for a in c],not_in_saturated_old_lattice=True))
out=dict(schema='Theory426PhiOldSpanObstruction-v1',status='PASS',receiver='Actual integral H1(C49), saturated old six span',
 geometric_input='phi(v,w,h,s,p)=(-v,-w,i*h,s,p); phi^*omega_A=omega_A and phi^*omega_B=-omega_B; elliptic quotient action is translation and hence H1 identity.',
 rows=rows,conclusion='Each actual phi(Bj) is outside the old six-dimensional rational span; adjoining any one raises rank to at least7.',
 reasoning='The injective six-span observer forces b_i=2/3-delta_ij and a_i=0. Integral ambient classes in that rational span are in the known saturation, whose coefficients are half-integral. Thirds contradict saturation.',
 guards=['Only two named periods and E0 pushforward are used with the independently certified saturation.','No coordinates for phi(Bj) in integral98 are supplied.','No independence of all three added cycles, full144 action, original marking or algebraic cycle is asserted.'],automatic_promotions=0)
(D/'phi-old-span-obstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',old_span_not_invariant=True,rank_lower_bound=7)))
