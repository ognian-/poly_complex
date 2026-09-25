# Theory263 — comparison with prescribed legs survives transposition

Let X:A→B, H:B→C and Z:A→C be finite Set-valued profunctors in
the convention P:A×Bᵒᵖ→Set. Put P=H⊙X, formed by its actual coend.
Specify incoming pairs l_j:U_j→P, a_j:U_j→Z and outgoing pairs
r_k:Z→V_k, b_k:P→V_k, all natural transformations with named endpoints.
The problem is to construct α:P→Z satisfying

    α l_j = a_j,       r_k α = b_k,

optionally with componentwise bijectivity. An arbitrary constant map is
not an answer unless it satisfies these particular requirements.

## Exact pointwise constraint and transport theorem

For each p∈P(a,c), let A_p consist of those z∈Z(a,c) such that
z=a_j(u) whenever l_j(u)=p, and r_k(z)=b_k(p) for every k. Then
a natural α satisfies all prescribed diagrams iff α(p)∈A_p for every p.
This follows by evaluating each equality on its entire source. Conflicting
incoming values at the same p, or an empty intersection of outgoing fibres,
gives an exact obstruction before enumeration. This is not a numerical fit.

The prior constructed residual K=[H,Z] has
K(a,b)=Nat(H(b,-),Z(a,-)). Under the explicit natural bijection

    Nat(H⊙X,Z) ≅ Nat(X,[H,Z]),

α([b,x,h])=β(x)(h). Hence the constrained solution sets are bijective
provided β(x)=φ is restricted by

    φ_c(h) ∈ A_[b,x,h]   for every c and h∈H(b,c).

All coend representatives impose the same named condition because their
classes agree; β's naturality and the checked evaluation map ensure descent.
The two inverse transpose formulas from Theory262 restrict to mutually
inverse formulas on these constrained sets. If bijectivity is requested,
it must be checked on the untransposed α: bijectivity of β is not the
appropriate substitute. These statements prove completeness for exhaustive
finite enumeration, not for a search stopped by its budget.

## Native construction and controls

`apoly/theory263_comparison.py` constructs exact allowed sets, then enumerates
natural component functions directly or through the residual. Both routes
retain complete candidate traces and the actual goal map. The backward route
charges residual row-functions and candidate maps to one total cap. Coend,
constraint-scan and serialization work are not claimed equal by this metric.

The two-point example prescribes the swap. An unconstrained search accepts
the constant-zero map, which fails the requested diagram. Both constrained
routes construct the swap. A second example sends two incoming points to
one source point but demands different target values: no map can satisfy
it, although unconstrained maps exist. Additional controls retain outgoing
constraints, endpoint mismatch, a noninvertible allowed comparison, strict
bijection failure and an exhausted residual budget.

This is a reusable finite comparison constructor, independently derived
from the previous universal property. It neither proves derived equivalence
nor supplies missing geometric legs, classes or regulators. A supplied
diagram's consistency is distinct from constructing its intended objects.
