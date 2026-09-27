# Theory285 — arbitrary word recovery by addressed inserted response

In the inherited regular representation of F2 retain
L=4-x-x^-1-y-y^-1, c>0, U=alpha*w, |alpha|=1, and the fixed matrix
frame of Delta=[[L²,cLU],[cU*L,L²+c²]]. Here w is ANY reduced word.
Define b(v)=tau(v^-1 Delta12), for individually addressed v in F2.

## Exact five-point theorem

Since Delta12=c L U, coefficient extraction in the group algebra gives

    b(w)=4c alpha;
    b(s w)=-c alpha, s in {x,x^-1,y,y^-1};
    b(v)=0 otherwise.                                      (1)

Left multiplication is injective, so the five addressed elements are distinct,
even when free cancellation shortens s w. Consequently the unique coefficient
of largest absolute value identifies w, and dividing it by4c recovers alpha.
This proves reconstruction for the declared monomial unitary family from the
COMPLETE inserted first-response family, not from five unlocated numbers.
The support can be arbitrarily distant and has to be found: this is not a
constant-query recovery algorithm. A supplied length bound m<=M restricts the
necessary insertion ball to radius M+1, which grows exponentially with M.

For a fixed finite insertion set S, choose |w|>max{|v|:v in S}+1. All b(v)
on S vanish. Thus alpha and -alpha remain indistinguishable in that finite
first-order observation window. A histogram of the five coefficients also
loses w completely. The fold must retain insertion addresses, not only ranks
or coefficient multiplicities. Ordinary off-diagonal first response is b(1),
so arbitrary words of length>=2 all have zero ordinary first response.

This complements, and does NOT replace, Theory284: its uninserted higher
moments resolve power couplings at a delayed order, whereas here the order is
one and the observation-space resolution grows. Moment order and insertion
radius are different resource axes. No arbitrary mixed-word analogue of the
old delay formula is claimed.

## Extension to a supplied non-monomial receiver

For any bounded U in N(F2), the complete addressed family determines cLU in
L²(N(F2),tau), by completeness of the group basis. Because the inherited L
is boundedly invertible, it determines U. Explicitly, writing
A=x+x^-1+y+y^-1 and using its inherited norm2sqrt(3)<4,

    U=(1/(4c)) sum_(j>=0) (A/4)^j (c L U).

The truncation after j=J has operator-norm error at most
||U|| (sqrt(3)/2)^(J+1): the omitted expression is (A/4)^(J+1)U.
This is an analytic uniqueness and supplied-inverse statement; reconstructing
infinitely many Fourier coefficients or a general bounded operator is not
implemented by the finite companion. The proof uses the already established
free adjacency norm and no finite-spectrum extrapolation.

## Search interpretation and authority

An observer collision can call for more insertion labels rather than only
more moment orders. A typed reflector may propose either refinement and
retain its cost. Matching unlabeled coefficient profiles is insufficient.
The finite companion checks (1), while the argument proves all words. This
does not reconstruct a group action from an unlabeled scalar spectrum, prove
rigidity, or manufacture a finite Fox-H spectral packet.
