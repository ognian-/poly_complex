# Coefficiented Beck--Chevalley and Fubini

Status: established at Work 2155.

## 1. A finite discrete theorem

Let `f:X->Y` and `g:Y'->Y` be maps of finite sets, let
`X'=Y' times_Y X`, and put a finite chain complex `A_x` at each `x`.  Degree
by degree there is a canonical coordinate-preserving chain isomorphism

`g^* f_! A  ~=  f'_! g'^* A`,

because both sides at `y'` are the direct sum of exactly the complexes
`A_x` with `f(x)=g(y')`.  This is coefficiented Beck--Chevalley for the
declared finite-discrete left-Kan model.  It is an isomorphism, not merely an
equality of ranks.

For composable finite maps `X->Y->Z`, the analogous rebracketing of finite
direct sums gives a chain isomorphism

`(h f)_! A ~= h_! f_! A`.

This is the coefficiented Fubini cell.  Its coherence is the bijection of
addressed summands; no summand is merged or silently copied.

## 2. Exact laboratory and hostile square

Take `X={a,b,c}`, with `a,b` over `0` and `c` over `1`, and let `u,v` map to
`0` while `w` maps to `1`.  Put a rank-two one-term complex at `a`, a
rank-one one-term complex at `c`, and the complex `Q --id--> Q` at `b`.
Both base-change routes have addressed chain ranks
`(3,1)` at each of `u,v` and `(1,0)` at `w`, with the same block differential.

Delete the pair `(v,b)` from the pullback.  The square still commutes, but it
is not cartesian.  At `v` the upper route has chain ranks `(2,0)` while the
base-changed lower route has `(3,1)`.  The comparison is not an isomorphism.

## 3. Derived guard

Finite direct sums are exact in this module laboratory.  A later use of
tensor pullback, infinite products, sheafification, or derived Kan extension
must prove its own hypotheses.  In particular the exact integer sequence
`0 -> Z --2--> Z -> Z/2 -> 0` ceases to be exact after naive tensoring with
`Z/2`; the campaign does not infer a derived coefficient theorem from the
finite-discrete calculation.
