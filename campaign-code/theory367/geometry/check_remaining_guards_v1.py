"""New exact guard probes for the current remaining operands, not old trust replay."""
from pathlib import Path
from fractions import Fraction as Q
from datetime import datetime, timezone
from hashlib import sha256
import json

ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent
cases=[]

# The new source's two-sided filtered-complement premise is essential.
# phi=diag(1,q), F^1=span(1,1), slope projectors are unfiltered.
for q in [2,3,7,81]:
    phiF=(Q(1),Q(q))
    pF=(Q(1),Q(0))
    assert pF[0] != pF[1]
    assert phiF[0] != phiF[1]
    cases.append(dict(id="filtered-CM-projector-q"+str(q),
        F1_generator=[1,1],Frobenius_diagonal=[1,q],
        projector_image=[1,0],projector_preserves_F1=False))

# Full81 Reynolds projection, on its permutation module: exact Q idempotence
# does not make 1/81 an allowed 3-local or integral coefficient.
n=81
r=[Q(1,n)]*n
assert sum(r)==1
assert all(sum(r[j]*r[k] for j in range(n))==r[k] for k in range(n))
assert any(x.denominator%3==0 for x in r)
cases.append(dict(id="full81-integral-Reynolds-guard",group_order=n,
    exact_rational_idempotence=True,one_basis_vector_denominators=[81]*81,
    integral=False,three_local=False))

# The current nonsplit order-nine boundary summand cannot be repaired
# by declaring a homomorphic order-three section.
order3=[x for x in range(9) if 3*x%9==0]
assert order3==[0,3,6]
assert all(x%3==0 for x in order3)
cases.append(dict(id="actual-Z9-section-guard",order_three_elements=order3,
    their_mod3_images=[x%3 for x in order3],homomorphic_section_exists=False,
    note="Uses inherited actual Z9+Z3^4 as input; does not compute new boundary chains."))

# Degree-nine rational projector normalization cannot be used at prime three.
assert Q(1,9).denominator%3==0
cases.append(dict(id="degree9-Chow-normalization",coefficient="1/9",
    allowed_Q=True,allowed_Z_invert3=True,allowed_Z_local3=False,
    primitive_integral_inverse_claimed=False))

# Actual proper CM7 projection supplies rank6 H1, no physical other-carrier map.
cases.append(dict(id="CM7-marking-type",supplied_carrier_rank=6,
    requested_compact_Fermat_rank=10,requested_affine_Fermat_rank=84,
    same_carrier_map=False,reason="No actual arrow/correspondence to the requested receiver is supplied."))
assert 6!=10 and 6!=84

# A genus-three curve is not a log-CY carrier: deg K=4.
assert 2*3-2==4
cases.append(dict(id="CM7-logCY-guard",genus=3,canonical_degree=4,
    logCY_hypothesis_supplied=False,independent_base_valuations_claimed=False))

# Positivity of the actual integral cubic4 parity does not lift its special fibre.
cases.append(dict(id="Hermitian-char2-lift-guard",actual_receiver_characteristic=2,
    flat_cycle_lift_to_char0_supplied=False,
    numerical_lattice_result_is_Chow_generation=False,
    intersection_degree_parity_is_Chow_mod2_equality=False))

def pin(p):
    raw=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),sha256=sha256(raw).hexdigest(),bytes=len(raw))
out=dict(schema="Theory367RemainingOperandExactGuards-v1",status="PASS",
    completed_utc=datetime.now(timezone.utc).isoformat(),automatic_promotions=0,
    authority="exact arithmetic countercontrols and explicit receiver typing; missing arrows remain missing",
    cases=cases,inputs=[pin(Path(__file__)),pin(OWN/"sources/CM-filtered-projectors-1-149.tex")],
    nonclaims=["native GL10/84 maps","integral deck saturation","Chow generation",
               "affine filtered inverse","standing target correspondences","general logCY multi-Rees"])
with (OWN/"remaining-operand-guard-receipt-v1.json").open("x") as f:
    json.dump(out,f,sort_keys=True,indent=2);f.write("\n")
print(json.dumps(dict(status="PASS",cases=len(cases))))
