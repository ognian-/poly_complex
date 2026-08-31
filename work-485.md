# Work 485 — actual Work2 twisted descent

Status: complete. Date: 2026-08-31.

## Outcome

Raw Work2 multiplicity is not merely suggestive transport data.  On every
actual edge \(e:s\to t\), define

\[
g_e=\frac{m(t)}{m(s)}\in\mathbb Q_{>0}^{\times}.
\]

Then the raw vertex assignment is an exact parallel section:

\[
m(t)-g_em(s)=0
\]

on all 508 edges.  By contrast, every ordinary defect \(m(t)-m(s)\) is
strictly positive.  Twisted descent repairs exactly the obstruction found in
Work 482; it does not relax the data post hoc.

## Canonical root gauge

For a component with center \(c\), set

\[
b_v=\frac{m(v)}{m(c)}.
\]

All multiplicities are nonzero, every component is a tree, and \(b_c=1\).
The normalized transport is

\[
b_t^{-1}g_eb_s=1
\]

on every edge, while the normalized section is constant:

\[
b_v^{-1}m(v)=m(c).
\]

Thus the actual twisted chain complex is diagonally gauge-isomorphic to the
ordinary forest complex and retains dimensions

\[
(C_0,C_1,H_0,H_1)=(900,508,392,0).
\]

There are 392 independent root releases, not one global scalar.

## Twisted nested fold

The gauge factors exactly through the discovered nested fold.  If \(q(v)\)
is the compatible-choice center and \(h(v)\) the final history center, then

\[
\frac{m(v)}{m(h(v))}
=
\frac{m(v)}{m(q(v))}
\frac{m(q(v))}{m(h(v))}.
\]

The additive potential factors in parallel:

\[
m(h)-m(v)=[m(q)-m(v)]+[m(h)-m(q)].
\]

Consequently both twisted releases commute in

~~~text
900 raw presentations -> 464 choice centers -> 392 history centers.
~~~

The exact root-frame digests are `63c75dca…` for the choice stage and
`0d280088…` for the full stage.  Choice and final transported-release
checksums are respectively `137169` and `124586`; these are audit checksums,
not sums identifying independent components.

## Transport is not measure

Summing raw multiplicity as a measure over components preserves `182604`.
Transported release instead selects the covariantly normalized center value.
The two coincide only on the 180 singleton components and differ on all 212
nontrivial components.  Both operations are valid, but they answer different
questions:

~~~text
measure pushforward   counts all raw occurrences;
transported release  identifies one parallel value in a local system.
~~~

The 157 residual generation-2 singletons have frame one and survive as 157
independent releases with total raw measure `18156`.

Only five ratios label 508 distinct decorated edges, so the ratio observer
does not reflect universal history.  No missing higher incidence or future
cycle relation is inferred from the present forest archive.

~~~text
report  Coh_poly/work485-work2-twisted-application/v1
digest  3f0bf543e100531a4beb905cb868919ec2f0a974c9164a9b8b40c5c0772e24ee
~~~

> **Freeze evidence, not ontology.**
