# Actual CM7 triple Rees family and its singular comparison boundary

Root receiver-local reconstruction, following the frozen question and actual
two-corpus queries in this directory. The new carrier is the actual
Theory365 curve C: y²=x⁷−1, rather than a generic log-CY triple. The selected
primary2609.22737v1, KV-affineCY.tex875–944, retains lc-klt log-CY-Fano,
divisorial-place, rational-rank and integral/special hypotheses. Its existence
theorem is not used here. In fact deg(K_C)=4; no effective boundary D can
make this smooth projective genus-three curve log-CY. The new construction
is direct algebra, and its three scaled valuations are dependent.

Let A=Q[x,y]/(y²−x⁷+1), the affine complement of the rational point infinity
of C. At infinity ord∞(x)=−2 and ord∞(y)=−7. Every element has a unique
normal form f(x)+yg(x). The pole degrees of the monomials x^a and x^a y are
2a and2a+7: they are distinct, so their leading poles cannot cancel.
The increasing pole filtration F_d consists exactly of the monomials of
weight at most d. It is induced by the actual valuation ord∞, not by an
arbitrary assignment of tropical weights.

For α=(1,2,3) take the three scaled filtrations F^(i)_d=F_floor(d/α_i).
Their intersection is spanned by the normal monomials whose α_i-weight is
at most d_i for all i. In A[t1,t2,t3] their nonnegative multi-Rees algebra is

    R=⊕_(d≥0) (∩_i F^(i)_(d_i)) t1^d1 t2^d2 t3^d3.

Put τ=t1 t2² t3³, X=xτ² and Y=yτ⁷. Each allowed normal monomial factors
uniquely as a base monomial times X^a Y^b, b=0 or1. Consequently

    R = Q[t1,t2,t3,X,Y]/(Y²−X⁷+τ¹⁴).

This is an actual finite generating set and relation: independence of the
normal monomials in A proves injectivity as well as surjectivity. The
relation is monic in Y. Thus R is a free module with basis X^aY^b,
a≥0,b∈{0,1}, over Q[t1,t2,t3], and is flat over the whole three-dimensional
base. Localizing all t_i identifies the family with C minus infinity,
using x=X/τ²,y=Y/τ⁷. The three parameters do not raise the valuation rank;
this is an explicit dependent three-filtration family.

An actual proper compactification is

    Cbar=Proj Q[t1,t2,t3][X,Y,Z]/(Y²−X⁷+τ¹⁴ Z¹⁴),
    weights(X,Y,Z)=(2,7,1).

It is a closed subscheme of the proper weighted projective plane over the
base. Its homogeneous pieces are finite free over the base, with basis
X^aY^bZ^c of the indicated degree and b≤1. Localization and taking the
degree-zero direct summand preserve flatness, so Cbar is flat. On Z≠0
it is exactly the displayed Rees family. At Z=0 both X and Y are nonzero;
their weights have gcd1, so the ambient quotient is free there and the
curve has one smooth rational infinity section. All generic fibers after
the displayed invertible scaling are the original smooth C.

At the central origin the entire curve is Y²=X⁷. This polynomial is
irreducible over Q and remains so over its algebraic closure: X⁷ is not
a square in the rational function field, and the polynomial is primitive
and monic. Its normalization is the actual P1 map

    [a:b] ↦ [a²:a⁷:b].

The affine cusp has ring Q[a²,a⁷]⊂Q[a], whose three missing nonnegative
semigroup exponents are1,3,5. Its delta invariant is3. There is one
unibranch cusp and the infinity point is smooth. Over C the normalization
map is a continuous bijection from compact P1 to the Hausdorff underlying
central curve, hence a homeomorphism. Its H1 is zero, whereas a generic
smooth fiber has H1 dimension6. Flatness of the scheme does not give an
unchanged middle Hodge receiver. Vanishing cycles, a marked limiting mixed
Hodge structure and semistable replacement remain actual new obligations.

Over K7=Q(ζ7), the automorphism Φ(X,Y,Z)=(ζ7X,Y,Z) acts on the entire
family and preserves the infinity section. Its graph is an actual proper
flat family of cycles, isomorphic to Cbar; the graph multiplication law
and Φ⁷=id persist at the central fiber. On the central normalization its
action is a↦ζ7⁴a, since2·4=1 mod7 and7·4=0 mod7. Thus these are genuine
specialized graph cycles. The smooth π1 graph compiler cannot simply be
evaluated in the category of smooth Chow motives at this singular fiber:
its topological middle realization is zero. This is a concrete obstruction
to discarding degeneration guards.

The relative graph incidence is also an explicit proper complex definable
incidence after a chosen embedding K7→C. In the relative product its ideal
is the two curve equations together with the graph equalities in weighted
charts, or the saturated graph homogeneous ideal. No definable-Chow
existence theorem is required to recover already displayed equations.
Algebraization does not give effective representatives for another target.
The literal graph source/target degree and the original CM7 action are
retained; no329/octic/Kuga–Satake comparison is supplied.

This new family advances the actual multi-Rees, CM and definable-incidence
facets jointly. Generic independent log-CY valuation triples, the original
retained compiler family's actual native comparison and marked limiting
middle cycles remain pending. Automatic promotions remain zero. The finite
checks corroborate the relation and weight arithmetic; the flatness,
properness, irreducibility and topology arguments above have written
authority and are not claims of Lean verification.
