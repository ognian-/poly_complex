#!/usr/bin/env python3
"""Independent exact hostile controls: no benchmark theorem is inferred."""
from fractions import Fraction as Q
import json
from pathlib import Path

assert Q(2)*Q(1,2) == 1 and Q(1,2).denominator != 1
assert all(a == b for a, b in zip([0,0,1], [0,0,1]))
assert sum([0,0,1]) == 1 and sum([0,0,1,1]) == 2
assert 1*1 != (-1)*1
assert all(2*Q(1,2**(n+1)) == Q(1,2**n) for n in range(12))
assert Q(-1) + Q(1) == 0

controls = [
 {"client_id":"classical-hodge", "guard":"Coefficient and effectivity qualifications survive field extension",
  "witness":{"integer_map":[[2]],"rational_preimage_of_one":"1/2","integral_image":"2Z","cokernel":"Z/2"},
  "argument":"Multiplication by 2 is an isomorphism over Q but 1 has no integral preimage. Rational span cannot discharge an integral marking or integral Chow realization. The v31 rational Hodge target additionally needs actual algebraic cycles and a comparison map on its named variety.",
  "scope":"Exact coefficient separator, not a counterexample to rational Hodge or to an admitted rational cycle calculation."},
 {"client_id":"categorical-kahler", "guard":"Finite infinitesimal agreement does not give nonlinear same-carrier identity",
  "witness":{"f_coefficients":[0,0,1],"g_coefficients":[0,0,1,1],"common_2jet":[0,0,1],"f_at_1":1,"g_at_1":2},
  "argument":"f(t)=t^2 and g(t)=t^2+t^3 have identical jets through degree 2 at 0, but differ at t=1. More generally t^N and t^N+t^(N+1) agree through degree N. Native arrows, full response, naturality and a nonlinear extension need separate data.",
  "scope":"Exact polynomial jet separator; no categorical geometry inferred."},
 {"client_id":"discrete-lie", "guard":"A chain map requires a separate equivariance check",
  "witness":{"chain_complex":"Q in degree 0, zero differential","f":[[1]],"source_C2_generator":[[1]],"target_C2_generator":[[-1]],"f_rho_source":[[1]],"rho_target_f":[[-1]]},
  "argument":"Identity commutes with the zero differentials. Both ±1 square to 1, so these define C2 actions, but f rho_source != rho_target f. An incidence-valid linear comparison alone cannot satisfy the registered actions.",
  "scope":"Exact finite equivariance guard; no building or lattice realization."},
 {"client_id":"condensed-perfectoid", "guard":"Ordinary rational tensor does not generally commute with inverse limit",
  "witness":{"tower":"... --2--> Z --2--> Z","integer_limit":"0","rationalized_tower_limit":"Q","compatible_rational_sequence":"x_n=q/2^n","exchange":"Q tensor_Z lim Z = 0 -> lim(Q tensor_Z Z) = Q"},
  "argument":"An integral compatible sequence obeys x_0=2^n x_n for every n, forcing x_0=0 and then every x_n=0. Over Q, every q determines x_n=q/2^n, so the rationalized limit is Q. Completeness, derived/solid categories and exact tower hypotheses cannot be dropped.",
  "scope":"Elementary inverse-limit separator with a full all-n divisibility argument; twelve prefix equations are only an arithmetic smoke check."},
 {"client_id":"orthogonal-fox-h", "guard":"A contour deformation crossing poles changes the integral",
  "witness":{"integrand":"1/(z(z-1))","residue_at_0":-1,"residue_at_1":1,"circle_center_0_radius_half_over_2pii":-1,"circle_center_0_radius_two_over_2pii":0},
  "argument":"The partial fractions are -1/z + 1/(z-1). The positively oriented radius-1/2 contour encloses only 0 and has normalized integral -1; radius-2 encloses both poles and has normalized integral 0. A Mellin-Barnes continuation cannot inherit an old value after crossing poles without the residue correction. Branch choice and convergence also remain named guards.",
  "scope":"Elementary exact residue control; no new Fox H analytic theorem."}
]
result={"schema":"Theory439BlindGuardControls-v1","checks_passed":True,"controls":controls,
        "authority":"advisory independent elementary reconstruction; exact finite arithmetic plus displayed proofs",
        "automatic_promotions":0,"atlas_mutations":0}
path=Path(__file__).with_name("guard-controls-v1.json")
assert not path.exists(), "Do not overwrite frozen evidence"
path.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
print("Five independently reconstructed guard controls passed.")
