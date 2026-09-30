# Theory331 — derived specialization becomes native cover and cup arithmetic

Retain Theory330's actual integral torus cap map B_gamma and full Laurent
cover complex. The exact coefficient map t1,t2->z; t3,t4->1 is realized by
the homomorphism of actual target tori to the circle. Composed with the cap
map, it is `(theta1,theta2)->theta1+theta2 mod Z`.

## An actual geometric receiver for the previously named Tor

The pullback of the circle's universal cover is parameterized explicitly by

`R_s times (R/Z)_t -> T2, (s,t) |-> (s-t,t) mod Z`.

Its lift coordinate is s, and z acts by (s,t)->(s+1,t). This is a connected
cylinder. Its ordinary H0,H1 are both Z with trivial deck action, and H2=0.
It is not a replacement of the original four-torus universal cover or an
unregistered Kummer geometric specialization. The new coefficient branch is
now supplied by an actual torus homomorphism and covering map.

Over S=Z[z^+-1], let a=z-1. The original specialized differential is
`d1=(a,a), d2=(-a,a)^T`. Change oriented chain basis to

`w=e1, v=e2-e1`, `P=[[1,-1],[0,1]]`, `P^-1=[[1,1],[0,1]]`.

P has determinant1; the degree-two generator is unchanged. In the new
basis d1=(a,0), d2=(0,a)^T. This is an explicit chain isomorphism, not a
rank comparison. It identifies the derived base change with

`K_S(a) tensor exterior(v)`, `d(v)=0`, `v²=0`.

The Koszul differential is a derivation, so this is also the supplied DGA
change of generators. Because a is a nonzero divisor,
`Tor_0^R(M,S)=S/(a)`, `Tor_1^R(M,S)=S/(a)*v`, higher Tor zero; its product
is exterior in the degree-one generator. This uses the original regular
Koszul resolution over R, not a finite sampled free resolution. The cylinder
independently realizes precisely these modules and their deck actions.

## Effective native fillers, not merely observer-zero gates

Every cycle in degree1 is `p(z)*v`, for a finite integral Laurent polynomial
p. Its homology coordinate is p(1). Exact Laurent division gives

`q(z)=(p(z)-p(1))/(z-1)`, `d2(q)=(p-p(1))*v`.

The quotient is again an integral Laurent polynomial, including negative
exponents: multiply by a large enough monomial, use integral factor division,
then invert that monomial. Therefore the cycle is a boundary **if and only
if** p(1)=0, and the service emits its native two-chain q in that case.
For p=z²-1, q=z+1. For p=1 no boundary exists, witnessed by augmentation.
This is an exact observer-to-native-filler theorem **in the retained full
receiver**, not permission to collapse Work2's general observer/free/native
distinction. Underived H0 alone would erase the class v and the question.

The bounded input has at most32 sorted terms, exponents in [-16,16] and
absolute coefficients at most1000. Emitted filler coefficients are partial
sums and can reach32000; they are checked against that proven output bound,
not erroneously reparsed through the input bound. Independent review found
and repaired this implementation defect and bool/integer literal lookalikes
before any service activation. The all-Laurent written theorem is unchanged.

## Original constructive geometric arithmetic is active

On the oriented actual domain torus, alpha=dtheta1 and beta=dtheta2 have
integral periods1. The oriented intersection of their dual coordinate
circles, or the direct fundamental-square integral, gives
`integral alpha cup beta=1`, `beta cup alpha=-alpha cup beta`.
With the actual GL2(Z) basis above, the dual basis is
`a'=alpha+beta, b'=beta`; its cup orientation is unchanged. Pullback to the
cylinder sends a' to ds (exact), b' to dt (period1), and the degree-two cup
class to zero. Thus an actual map transports a graded algebra law between
integer chain/cohomological ranks, with a kernel geometrically accounted for.
This is a native cup/intersection and law-transport client of Work2 and
object-per-dimension, not only a new label or relative-rank receipt.

All real differential-form assertions here compare to the integral
coordinate-period lattice on actual tori; rational periods alone are not
used to certify integral classes. No generic AW/transverse cap naturality,
finite proper-section five-chain triangulation, von Neumann dimension or
arbitrary nonabelian cover theorem is inferred. The scope is this supplied
integer deck map, coefficients, orientation and full chain complex.
`automatic_promotions=0`.
