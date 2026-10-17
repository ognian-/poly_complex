# Theory430: full plane-pairing inverse and finite geometric Haar coordinates

Candidate proof and exact constructor, awaiting independent review. Theory429
already proves rank 344 (primitive rank 343) and G^2=64G. The new contribution
is the full marked-pairing inverse, its explicit equations/denominator bound,
and the geometric interpretation of a finite Haar decomposition.

For |s|,|t|<1 take the smooth two-parameter octic

 x0^8+x1^8+s*x0^4*x1^4+x3^8+x4^8+t*x3^4*x4^4-x2^8-x5^8=0.

Order roots r_a of r^8+s*r^4+1 and q_b of q^8+t*q^4+1 by continuation from
exp(pi*i/8)*exp(pi*i*a/4) at zero, and put eta_c=exp(pi*i/8)*exp(pi*i*c/4).
The discriminants occur at parameters +/-2, outside the chosen disks.
For a,b,c in 0,...,7 the ideal

    (x0-r_a*x1, x3-q_b*x4, x2-eta_c*x5)

defines a reduced prime saturated projective plane of dimension 2, degree 1
and multiplicity 1. Substitution gives the three defining root equations
times x1^8,x4^8,-x5^8, proving containment. Its homogeneous coordinate ring
is the polynomial ring in x1,x4,x5 over the chosen root field.

The source-derived intersection formula, independently checked in Theory429,
gives G=(J512-(J8-8I8) tensor^3)/8. Let E8=J8/8 be averaging on the
eight labels. Then

    G=64(P_const+(I-E8) tensor^3)=64P,   P^2=P.

For a rational class in the declared span of these planes let q be its 512
marked pairings. The admission condition is Pq=q. Define w=q/64 and output
the signed rational cycle sum w_abc*[plane_abc]. Then Gw=q. The restriction
of the cup form to the span is nondegenerate: split off h^2, and apply
positive definiteness of the Hodge–Riemann form to primitive real (2,2)
classes in dimension four. Consequently equal pairings identify the
cohomology class within this span. The construction is therefore an actual
inverse from this module's marked class to polynomial ideals and rational
coefficients. Marks alone cannot specify an arbitrary class of H4(X).

Its degree is sum(q)/64, and its ambient h^2 coefficient is sum(q)/512,
because (h^2)^2=8 and each plane has degree 1. It is primitive exactly when
sum(q)=0. The canonical coefficients have common denominator at most 64
times the input denominator. This is an upper bound for this representation,
not the optimal denominator or integral saturation index. Coefficients may
be negative; effectivity and rational equivalence in Chow are not asserted.
The actual36 old cycle inputs were compared, with the difference in ker(G).

Use the unnormalized eight-leaf binary Haar rows: one constant row, one
half-versus-half row, two quarter contrasts and four two-leaf contrasts.
Their determinant has absolute value 128. The seven detail rows are
orthogonal and span ker(E8). Their triple tensors give 343 mutually
orthogonal primitive directions for the actual geometric cup matrix, with
diagonal values 64 times the product of the three row norms. This follows
from G=64P and is checked exactly. It provides an explicit finite geometric
average/detail decomposition and a fast tensor evaluation of the inverse.
The label tree is a retained choice. It is not canonical under arbitrary
root monodromy, and its basis is not an integral unimodular basis. Neither
the infinite Cantor operator, RDIC boundary commutation, nor a certified
geometric period-operator comparison follows from this finite cup statement.

The public candidate checks exact canonical rational input, the named
receiver, the parameter domain and Pq=q. Changed input and hostile outside-
span/receiver/domain/Boolean/noncanonical-rational cases are recorded.
Original24/Pham marking, selected integral lattices, coefficient optimality,
and the four other constant CM classes remain separate obligations. The
geometry lane has proved those four characters lie outside this 343-space;
their separate degree-128 surface producers need their own marked-class
comparison. No broader Hodge claim or literature novelty is inferred.
