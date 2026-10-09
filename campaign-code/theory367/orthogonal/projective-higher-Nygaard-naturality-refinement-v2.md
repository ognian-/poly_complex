# Retained semilinear coordinates for the geometric finite cuts

Append-only refinement of `projective-higher-Nygaard-proof-v1.md`, prompted
by the fresh independent review. All exponents and finite Z_p arithmetic
remain unchanged. This makes the actual nontrivial residue-field twist
explicit and qualifies the geometric naturality statement.

For a perfect residue field k, W=W(k) has Witt Frobenius sigma. The
source action on sigma_*^s W is `a.x=sigma^s(a)x`. The map
`phi_s:sigma_*^s W→W`, `x→sigma^(-s)(x)`, is W-linear. In the
projective i-sector the original map is
`p^(s(r-i-1)) V^s=p^(s(r-i)) sigma^(-s)` when i<r.
After phi_s it is the claimed scalar p^a, a=s(r-i).

For two surviving indices with r'>=r and s'>=s, put
`a'=s'(r'-i)`. The target component of the cone reduction is identity;
the source component BEFORE coordinate identification is
`p^(a'-a) sigma^(s-s'):sigma_*^s' W→sigma_*^s W`.
It is W-linear for these twisted actions. Composition with
`p^a sigma^(-s)` equals `p^a' sigma^(-s')`, proving the actual
chain square. Conjugating by phi_s and phi_s' gives the scalar source
multiplier p^(a'-a) in the arithmetic packet. Composition of two
reductions retains both the exponent and the Frobenius twist.
Identity sectors at or above r are contractible; their coordinate
maps are retained before passing to zero cohomology.

For a torsion sector W/p^A the two adjacent cone cohomology modules
are cyclic W-modules of length min(A,a), since sigma is an
automorphism. Their finite cardinality p^min(A,a) is asserted only
in the Z_p arithmetic specialization k=F_p, not for the actual
algebraically closed residue field of C. Thus the literal integer
kernel/cokernel checker is an arithmetic port, and the geometric
finite-cut statement retains its separate perfect-field scalar data.

No current source proof, old receipt or source snapshot is rewritten.
The main promotion of geometric naturality must cite this refinement
together with the original proof and precise source assumptions.
Automatic promotions remain zero.
