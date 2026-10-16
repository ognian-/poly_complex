# Integral octic monodromy away from two

Receiver-local proof candidate; independent review is pending. Keep the actual
Theory424 family `F_s=g_s(x,y)-z^8-g_14(U,V)+W^8`, its parameter base change
`rho^8=(s^2-4)/4`, and `N=T^8-I`. The finite homogeneous action `h` of order8
is a different operator. Put `R=Z[1/2]` throughout this argument.

The eight thickness-one nodes, their `K2,4` graph, puncture sections and
parameter-natural join map are the reviewed Theory424 inputs. This extends
their coefficient argument; it does not recompute their rational rank.

## Curve image and punctures

On compact curve homology the simultaneous nonseparating node circles span
the primitive vanishing lattice `D`, rank3. One way to see primitivity is to
cut the smooth oriented surface along all node circles: the only relations
are the oriented boundaries of its components. The resulting connected graph
incidence lattice is primitive, and transverse graph paths supply integral
dual cycles. In the retained graph cycle coordinates the monodromy pairing
is `Q=2(I_3+J_3)`, determinant32 and Smith factors2,2,8. Thus
`im(N_compact) tensor R = D tensor R` is primitive.

Write `P:H1(M_s,Z)->H1(C_s,Z)` for filling the eight punctures. Its kernel is
free of rank7. The actual node twists act trivially near those sections.
Their intersection functionals factor through `P`; the joint functional map
has rank3. The Picard–Lefschetz sum therefore has rank at most3 on the affine
curve, while its compact projection has rank3. Consequently `P` is injective
on `im(N_affine)`, and its image is exactly `im(N_compact)`. After extending
coefficients to R, this is a copy of the primitive lattice D. The exact
sequence

    0 -> ker(P) tensor R -> H1(M_s,R)/im(N_affine)
      -> H1(C_s,R)/D -> 0

has free end terms, so the middle term is free. Hence the affine image is
primitive over R as well. This retains the peripheral coordinates rather
than declaring individual affine and compact node classes equal.

## Tensor, finite invariants and projective primitive cohomology

Massey's natural Sebastiani–Thom construction works with integral coefficients.
The Milnor factors here have free reduced homology concentrated in their
middle degree, so the integral Kunneth Tor terms vanish. The actual homogeneous
join map displayed in Theory424 is continuous in s and commutes with the
finite scalar action; it supplies the additional parameter compatibility.
Thus the integral tensor comparison, and its R extension, are comparisons of
the local systems. They carry N to `N_affine tensor id` on the first factor.
The fixed tensor factor is free, so this map has primitive image over R.

For a finite group of order8, averaging is an idempotent over R. Applying it
to `0->ker(N)->M->im(N)->0` shows
`im(N|M^h)=(im N)^h`. Applying it also to the free quotient sequence shows
that `M^h/(im N)^h` is free: it is a direct summand of the free R module
`M/im N`. Thus primitivity survives the actual invariant operation.

Transfer for the actual degree8 cover `M_F->P5 minus X_s` is integral over R.
The divisor Gysin sequence then identifies its H5 with primitive H4 of X_s,
with the customary Tate twist. No rational-only step remains: the cover
degree is a unit, H5(P5,R)=0, and exactness gives the kernel of the Gysin map
`H4(X_s,R)->H6(P5,R)`. The ambient class `h^2` maps to8 times the generator,
so it splits off over R. All comparisons commute with parameter transport.

Therefore **`im(T^8-I)` is primitive of rank900 in `H4(X_s,Z[1/2])`.**
The rank uses the existing geometric minus character and the target
character multiplicity300. Smooth hypersurface integral middle cohomology is
free here (integral Lefschetz gives H3=0, followed by universal coefficients).
It follows that every nonzero integral Smith factor of `T^8-I` is a power
of2, and its reduction has rank900 over every odd prime field. This does not
determine any individual power of2 or its rank in characteristic2.

## Literal target lattice and hostile prime

The changed exact computation constructs the minus-character lattice inside
the actual Fermat target `A7 tensor A7 tensor A7 tensor A7`. In the full
permutation module on `(Z/8)^4`, every minus-eigenvector has coefficients

    f(i,j,k,l)=(-1)^i x(j-i,k-i,l-i).

The four augmentation conditions give256 integer equations on512 orbit
coordinates. Their exact kernel has rank300. The constraint Smith factors
are1 and2; its rank is212 over Q and at each tested odd prime3,5,7,11,13,
but211 over F2. This is a literal coefficient computation, not a claim about
fourfold mod2 monodromy. The general odd-prime statement above is proved by
localization, not inferred from the finite list of tests. Fixed transport of
the binary target from14 to0 supplies its Fermat module identification; a
named original Pham basis is still required for coordinates.

## Source use and bounds

The fresh corpus query returned2609.35467, whose tame correspondence proof
uses unit denominators, exact invariants and integral retracts while retaining
torsion. Only that portable mechanism is used here. Its hyperkahler theorem,
motivic decomposition and characteristic-p conclusions are not imported into
this octic receiver. The arithmetic example2609.23093 similarly motivates
tracking the graph pairing but has thickness2; the actual octic nodes have
thickness1. The integral Sebastiani–Thom source is
[Massey, math/9908101](https://arxiv.org/abs/math/9908101), including its
integral-coefficient tensor/Tor statement; parameter compatibility is supplied
by our literal family join, not by conflating parameter and Milnor monodromy.

Still open: the full integral Smith form, original24/Pham marking, native T
coordinates, and placing the transported selected algebraic class in that
marking. Original294 cycle comparison and effective class reconstruction are
separate obligations. No Hodge algebraicity conclusion follows from this
localized monodromy result.
