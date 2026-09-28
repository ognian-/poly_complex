# Theory315 — saturated primitive ports and exact integral response

The fixed physical lattice is Z³ with positive form

    A = [[48,-16,16],[-16,20,-10],[16,-10,25]].

Theory314 required a coordinate of the port equal to+1 or-1 to construct
its fibre. The new constructor removes that restriction. For EVERY primitive
b in Z³, repeated extended-gcd column operations give U in GL3(Z) with
bU=(1,0,0). If w is its first column and B its last two, then

    {x in Z³ : bx=n} = n w + B Z².

Proof: U has determinant±1 and inverse integral, and the first coordinate
of U^-1 x is bx. This proves saturation, not merely rational kernel rank.
Gauss reduction of B is another unimodular column change. A basis with one
column doubled still lies in ker b but omits half the fibre; it is a hostile
control and cannot be substituted by a rank-only check.

Set v=A^-1 b^t/(b A^-1 b^t), alpha=1/(b A^-1 b^t), and p the least positive
integer for which pv is integral. Then bx=n implies

    x^t A x = alpha n² + (x-nv)^t A(x-nv).

Translation x->x+pv is a bijection between integer fibres n and n+p and
preserves the correction. Hence E_b(n)=alpha n²+c_b(n mod p). The correction
vanishes iff nv is integral, so iff p divides n. Any period of c must carry
0 to another zero, proving p is the minimal positive period.

The computation of every residue minimum is complete, not a box guess.
In kernel coordinates z with H=B^tAB, the continuous centre is given by
the last two coordinates of U^-1(nv). Rounding both coordinates supplies

    upper = tr(H)/4 + |H01|/2.

Since H is positive2-by2, lambda_min(H)>=det(H)/tr(H). All minimizers lie
within squared Euclidean distance upper/lower of the centre. Enumerating
the proved enclosing square therefore finds ALL minimizers in each residue
fibre; no nearest-state branch is discarded. Translation reconstructs every
integer boundary. The proof is for every primitive port; the finite machine
service separately declares its input-bit and enumeration budgets.

The five checked ports include (2,3,5),(2,4,3),(0,2,3),(-2,3,5),(0,0,-1).
The first two have no unit coordinate. Their exact periods, bases, enclosing
bounds and complete residue minima are in `theory315-metric-v4.json` (v1 is
the same mathematics before cache-isolation, v2 precedes consumer tuple rejection,
and v3 precedes the matching producer list-only guard). This is
an actual extension of the integral lattice receiver, not a new generic
integer-programming complexity theorem. The independent small-box tests
only check sample outputs; completeness comes from the bound above.

Operationally the producer consumes a literal coefficient Z, the named
physical lattice, a primitive covector and an integer boundary. The consumer
reconstructs the full derived family before evaluating its minimum. Altered
kernel bases, periods, coefficients or alleged precomputed packets are not
accepted on the strength of a label. Both stages are needed by the prospective
search question frozen before this proof.
