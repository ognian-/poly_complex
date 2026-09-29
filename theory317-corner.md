# Theory317 — a balanced noncentral corner correspondence

Let M=M3(C), with tau=Tr/3, p=E11 and q=E22+E33. Write
R=pMq (rows of length2), C=qMp (columns), and N=qMq=M2(C).
There is an actual balanced composition

    R tensor_N C -> pMp=C p,       r tensor c |-> rc.     (1)

For r_i=E_(1,i), c_j=E_(j,1), i,j in{2,3}, the balancing relation is

    delta_(i,a) r_b tensor c_j - delta_(b,j) r_i tensor c_a=0.

These relations kill the two off-diagonal tensors and identify the two
diagonal tensors. Thus the four-dimensional unbalanced tensor has a
three-dimensional relation space; its balanced quotient is one-dimensional,
and(1) is an isomorphism, not merely a rank match. It sends either diagonal
class to p. The inverse may use either diagonal class; their equality is
supplied by balancing, not by a lossy identification.

## Retaining octonionic multiplication, without inventing a product on pM

Let O_C be the complexified rational octonion algebra with the actual fixed
Theory315 tensor. Coefficients and octonion factors commute across the
ordinary complex tensor. The map

 (O_C tensor R) tensor_N (O_C tensor C) -> O_C tensor pMp,
 (a tensor r) tensor (b tensor c) |-> ab tensor rc        (2)

is well-defined by associativity of the coefficient matrices; no octonion
associativity is used. After(1), its source is O_C tensor_C O_C, dimension64,
and(2) is exactly the ordinary multiplication tensor of rank8 and kernel56.
Now extend on the right from pMp to pM. The resulting right-M module map has
source trace dimension64/3, target8/3 and kernel56/3. These are dimensions of
actual copies of pM, using dim_M(pM)=tau(p)=1/3. They are not products of the
trace ranks of R and C under unspecified traces.

Nested addressed products retain the octonionic associator: for composable
coefficient matrices r,s,t,

 ((a tensor r)(b tensor s))(c tensor t)
   -(a tensor r)((b tensor s)(c tensor t))
       =[a,b,c] tensor rst.                            (3)

Consequently matrix-path associativity does not erase the nonassociative
operation on the octonion factors. Choosing a nonzero coefficient path and
the inherited nonzero basis associator gives a literal nonzero witness.
The balanced multiplication is an operation between specified different
modules. It does NOT supply (O_C tensor pM) tensor_M (O_C tensor pM): that
would still need a left-M action and a compatible balancing structure on
the second factor. No associative category with octonionic composition is
asserted; equation(3) is retained as its explicit higher defect.

## Local frames and their loss

For S in GL2(C), r->rS and c->S^-1 c leave rc unchanged. The intermediate
N-coordinate must simultaneously be conjugated by S^-1(-)S; these are
coefficient-aware frame changes, not independently N-linear maps for a fixed
untransformed action. Their composition closes in the indicated order.
For unitary S the standard Hilbert metrics are also preserved. General S
requires transporting the metrics; scalar trace dimensions alone miss this.

This is a finite native correspondence reopening of the noncentral RDIC
lane. Its coefficients lie in a genuine noncentral corner of M, but no II1
factor, new subfactor standard invariant, or infinite-group spectrum follows
from this finite-dimensional pilot. The general balancing argument works
for a rank-one p and finite positive-rank q in a full matrix algebra.
