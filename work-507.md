# Work 507 — EML deck and formal-action relative coherence

Status: complete. Date: 2026-08-31.

## One character space, two observers

Assign an additive period to every oriented edge.  The four face equations,
before or after relative collapse, are

\[
a=0,\qquad x=0,\qquad x-a=0,\qquad 2t=0.
\]

The source fold period `f` is unconstrained by closed words, but it is the
vertex-potential difference

\[
f=p(r)-p(u).
\]

It therefore gauges to zero.  After quotienting by vertex potentials,
relative collapse gives a bijection of character classes and

\[
\boxed{H^1(K;\mathbb Z)\cong\mathbb Z\langle z\rangle.}
\]

In a sampled integer box, there are 25 raw source cocycles (`f,z` free) and
five gauge classes (`z` free).  The connected carrier leaves one irrelevant
global additive constant.

For \(\mathbb Z/n\), exhaustive enumeration gives

\[
|H^1(K;\mathbb Z/n)|=n\gcd(2,n).
\]

The raw source has an additional factor of `n` from the exact fold period.
The `t=n/2` character exists for even `n`; in particular the mod-two torsion
character has no integer lift.

## EML deck reading

The guarded logarithm deck adapter takes

\[
(a,f,t,x,z)=(0,7,0,0,1).
\]

All faces have zero period and `f` normalizes away.  Continuation around `z`
changes a logarithm by \(2\pi i\), hence changes the logarithmic input of

\[
E(u,v)=e^u-\log v
\]

by `-1` unit of \(2\pi i\).  Ordinary exponentiation forgets every deck
class:

\[
e^{w+2\pi i n}=e^w.
\]

This is local branch transport, not a claim that a global logarithm exists.
The mod-two `t` character belongs to another coefficient group and is not
promoted to an integer logarithm deck.

## Formal-action reading

The separate formal-action adapter uses

\[
(a,f,t,x,z)=(0,-4,0,0,3)
\]

and retains the surviving loop as the Laurent monomial `q^3`.  Thus the two
adapters share a character space but use opposite observers:

~~~text
EML exponential observer   forgets every integer deck period
formal Laurent observer    retains the symbolic exponent
~~~

Specializing `q=1` would forget it, but that nonreflecting specialization is
not silently applied.

## The shell is a dependency, not a new period equation

In face order `R,A,X,T`, the 3-shell has coefficients

\[
(1,1,-1,0).
\]

Its abelianization is the identity

\[
(x-a)+a-x=0.
\]

Consequently, adding or removing the 3-cell does not change \(H^1\): both
have dimension one over \(\mathbb Q\).  It does change the relation module:

| carrier | \(\dim H_2\) |
|---|---:|
| faces only | 1 |
| supplied shell | 0 |

This gives a useful layer separation shared with Work 506.  EML/action
characters live on loop transport; the 3-cell records a dependency among
the equations that constrain those characters.

Twelve attacks retain the coefficient, gauge, observer, and dimensional
boundaries, including crossing-versus-kill relations, mod-two versus integer
decks, unchanged `H1` versus changed `H2`, and global-branch and observer
reflection errors.

~~~text
report  Coh_poly/work507-eml-action-relative-coherence/v1
digest  9e688c642866de97a70bf123c33e963609fb436e67a20c7d77f21bcdfe783b7a
~~~

> **Freeze evidence, not ontology.**
