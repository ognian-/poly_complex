# Minimal guarded repair of the Work2 registry

Status: established at Work 2163.

## 1. Partial repairs

For a subset `S` of the fourteen addressed unit--exchange boundaries, adjoin
one guarded generator `UX_i` for each `i in S` and give it boundary
`partial UX_i=beta_i`.  On the linear obstruction carrier this is the
coordinate inclusion

`Z^S -> Z^14`.

Its residual `H2` has rank `14-|S|`.  The partial repairs form a Boolean
lattice under inclusion, so an unresolved address is never hidden by adding
a filler somewhere else in the same intersection or path-shape class.

## 2. Scoped minimality theorem

Consider registry extensions whose new addressed 3-generators form a finite
free module `F` and whose boundaries land in the frozen free obstruction
module `B=Z^14`.  If the extension kills every rationalized addressed
obstruction, then

`partial tensor Q:F tensor Q -> B tensor Q`

is surjective.  Hence `rank(F)>=14`.  The identity attachment with fourteen
generators attains the bound.  It is therefore generator-minimal in this
finite free addressed-linear class.

This does **not** prove that fourteen is minimal among enriched geometric,
nonlinear, equivariant, or dependent constructors.  One parametric syntax
schema still describes all instances; schema count and attachment rank are
different invariants.

## 3. Universal property and provenance

The full repair is the relative free extension of the frozen registry: for
any typed target interpreting the old constructors, a choice of one filler
for every named `beta_i` determines a unique extension.  Calling the repaired
generators native means native to the **new** registry.  It does not turn them
into historical Work2 generators, and the quotient provenance module
`Z^14[3]` is retained.

