# Cellular local-system chains

Status: established at Work 2152.

## 1. Transport boundary

On an oriented edge `i -> j`, a coefficient vector based at `i` has boundary

`partial(e_ij v) = -v at i + T_ij(v) at j`.

For the oriented triangle `012`, base the face coefficient at `0` and set

`partial_2(v) = e_01(v) + e_12(T_01 v) - e_02(v)`.

Direct multiplication gives

`partial_1 partial_2(v) = (T_12 T_01 - T_02)v` at vertex `2`.

Consequently the cellular local-coefficient boundary squares to zero exactly
when the triangle transport is flat.  This is the first obstruction retained
by the coefficiented carrier: it is not repaired by changing signs or by
forgetting the transport.

## 2. Exact controls

Over `Q`, take `(T_01,T_12,T_02)=(2,3,6)`.  The resulting filled triangle has
homology ranks `(1,0,0)`.  Replacing `T_02` by `5` makes the curvature defect
equal to one and no chain complex exists.  The test separates a legitimate
nonconstant local system from a merely objectwise collection of modules.

If a finite isotropy group acts on every coefficient, all transport and
internal differentials must be equivariant.  A rank-two coordinate swap does
not commute with `diag(2,3)`, whereas scalar sign action commutes with the
rank-one flat example.  Isotropy is therefore stored as an action, not only
as its order.

## 3. Scoped proposition

For a finite simplicial complex with invertible edge transports over a field,
the transported incidence formula defines cellular chains precisely when
transport around every filled triangle is flat.  An equivariant coefficient
carrier additionally requires its isotropy actions to commute with every
structure map.  The statement concerns this explicit finite local-system
model; it does not assert descent for an arbitrary stack.

