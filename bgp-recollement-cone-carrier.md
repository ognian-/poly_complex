# BGP support recollement cone carrier

Status: established at Work 2164.

## 1. Support and complement

Let `i:(1->2)->(1->2->3)` include the supported path and let `j:{3}->Q`
name its complement.  In the finite diagram category over a field,
restriction `i^*` has pointwise Kan adjoints `i_!=Lan_i` and `i_*=Ran_i`.
For `F=(V1->V2)`,

`i_!F=(V1->V2--id->V2)`,  `i_*F=(V1->V2->0)`.

Both adjunction units restrict to the identity on the support.  This is the
six-functor/recollement-shaped carrier used here; no abstract recollement for
arbitrary quivers is inferred.

## 2. The outside incidence as a derived cone

For an ambient representation `X=(V1->V2--h->V3)`, the counit

`epsilon:i_!i^*X -> X`

is identity at vertices `1,2` and is exactly `h` at vertex `3`.  Its
objectwise mapping cone forms the distinguished finite triangle

`i_!i^*X -> X -> Cone(epsilon) ->`.

The support components of the cone are contractible.  At the complement its
two-term complex is `V2 --h--> V3`, with

`H1=ker h`,  `H0=coker h`.

Thus the old kernel/cokernel residual is the homology of a native derived
comparison object.  It vanishes exactly when `h` is an isomorphism, which is
exactly when left-Kan reconstruction succeeds.

## 3. Orientation and BGP boundary

For `dim V2=2`, `dim V3=1`, and `h=(1,1)`, the complement cone has one
degree-one class and no degree-zero class.  Reversing the outside arrow swaps
the zero-extension/Kan side and requires the dual comparison; it is not the
same oriented carrier.

The supported shifted BGP relation still embeds through the fully faithful
zero extension.  The cone records why it does not become an unconditional
ambient sink reflection when `2->3` is present.

