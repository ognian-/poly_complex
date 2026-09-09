# Exceptional `P1` coefficient recovery

Status: established at Work 2154.

## 1. Orbit-coefficient carrier

The bare subdivision comma nerve is the `V` complex

`Q^2 -> Q^3`,

with its two edges meeting at the subdivision object.  Its homology is only
`H0=Q`.  Enrich it by the orbit-attachment coefficient complex

`C_2=Q[z] --0--> C_1=Q[e] --d--> C_0=Q[L,R]`,

where `d(e)=L-R`.  The generator `z` records the oriented compact closure of
the one-dimensional exceptional orbit; `e` and `L-R` record its attaching
circle and endpoint relation.  This carrier has `H0=Q`, `H2=Q`.

There is an explicit strong deformation retract to the usual cellular chain
model `H_*(P1)=Q` in degrees zero and two.  Let

- `p0(L)=p0(R)=1`, `i0(1)=L`;
- `p2=i2=id`, and degree-one projection/inclusion zero;
- `h0(L)=0`, `h0(R)=-e`, with all other `h` zero.

Then `p i=id` and `id-i p=d h+h d`.  The claim is therefore a chain-homotopy
recovery of the standard `P1` cellular observer, not a claim that the comma
category is homeomorphic to `P1`.

## 2. Comparison with the bare nerve

Write the bare `V` vertices as `(c,l,r)` and its oriented edges as `(cl,cr)`.
The chain comparison `q:C->V` is

`q0(L)=l`, `q0(R)=r`, `q1(e)=cl-cr`, and `q2(z)=0`.

It commutes with the boundary.  On homology it is an isomorphism in degree
zero and annihilates the coefficiented degree-two generator.  Thus the exact
piece lost by the bare incidence fibre is visible without changing the
previous negative result.

## 3. Consequence

For this exceptional-ray laboratory, orbit-closure coefficients plus their
attachment map recover the rational cellular homology of the geometric
exceptional fibre.  Constant coefficients on the contractible comma nerve do
not.  Homology recovery alone does not recover the scheme, its line bundles,
intersection pairing, or stack structure; those remain separate observers.

