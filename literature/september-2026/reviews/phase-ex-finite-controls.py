"""PhaseEX finite controls only; not full analytic/lattice certification."""
import itertools
import json
from fractions import Fraction as F

p, n, s = 2, 3, 1
C = (1 - F(1,p**s)) / (1 - F(p)**(s-n))
D = (1 - F(1,p**n)) / (1 - F(p)**(s-n))
partial = (1 - F(1,p**n)) * sum(F(p)**((s-n)*k) for k in range(2))
carry = []
for count in range(1,8):
    target = F(1,2**count)
    paths = [v for v in itertools.product((-1,0,1),repeat=count)
             if sum(F(e,2**(i+1)) for i,e in enumerate(v)) == target]
    carry.append({"n":count,"rational_occurrence_count":len(paths),"expected":count})
modular = [e for e in (-1,0,1) if (F(e,2)-F(1,2)).denominator == 1]
assert C == F(2,3) and D == F(7,6) and partial == F(35,32) > 1
assert all(row["rational_occurrence_count"] == row["expected"] for row in carry)
assert modular == [-1,1]
print(json.dumps({
 "schema":"SeptemberFiniteControl-v1","phase":"PhaseEX",
 "p_n_s":[p,n,s],"radial_fourier_C":str(C),"ball_average_D":str(D),
 "two_shell_lower_bound":str(partial),
 "coefficient_one_domination_fails_for_ball_boundary":partial>1,
 "rational_carry_counts":carry,"order_two_modular_occurrences":modular,
 "scope":"Finite rational arithmetic and signed-digit enumeration; no full Fourier identity, Riesz theorem, exhaustive Voronoi enumeration or native adapter.",
 "automatic_promotions":0,"native_checker_calls":0
},indent=2))

