# Work 484 — higher flatness, torsion, and typed adapters

Status: complete. Date: 2026-08-31.

## Two-cells impose relations, not automatic triviality

Let a transport system on the one-skeleton give a representation of the
free fundamental group.  A two-cell with attaching word \(r\) is flat exactly
when

\[
\operatorname{Hol}(r)=1.
\]

Flatness on all two-cells therefore makes the representation factor through

\[
\pi_1(X)=\pi_1(X^{(1)})/\langle\!\langle r_1,\ldots,r_k\rangle\!\rangle.
\]

It is globally gauge-trivial only if the resulting representation of
\(\pi_1(X)\) is trivial.  A filled disk kills its boundary generator.  A
torus cell kills only the commutator, so arbitrary nonidentity scalar units
on its two generators remain flat.

This gives object-per-dimension a sharp, typed role:

~~~text
0-cells  fiber objects or local values
1-cells  invertible transports and comparison paths
2-cells  attaching-word flatness relations
3-cells  coherences among admitted 2-cell relations
~~~

Dimension records the level of relation; decoration still records its
meaning.

## The torsion counterexample

Use the standard one-cell presentation of \(\mathbb{RP}^2\): one vertex, one
loop \(a\), and one two-cell attached by \(a^2\).  Then

\[
\pi_1(\mathbb{RP}^2)=\mathbb Z/2.
\]

Over \(\mathbb Q\), the ordinary cellular differentials are

\[
C_2\xrightarrow{2}C_1\xrightarrow{0}C_0,
\]

so \((H_2,H_1,H_0)=(0,0,1)\): reduced rational homology vanishes.

Now use the sign local system \(a\mapsto-1\).  It is flat because
\((-1)^2=1\), but its monodromy is nontrivial.  Fox evaluation gives

\[
C_2\xrightarrow{1+a=0}C_1
\xrightarrow{a-1=-2}C_0,
\]

hence twisted homology

\[
(H_2,H_1,H_0)=(1,0,0).
\]

There is no nonzero rational parallel section.  Thus

\[
\boxed{\text{ordinary rational acyclicity does not kill twisted monodromy.}}
\]

In characteristic two the sign becomes trivial, so even this detection is
coefficient-dependent.  The earlier choice theorem remains valid on its
ordinary chain complex; extending it to local systems requires the separate
holonomy hypotheses of Work 483.

## Five typed adapters

| lineage | literal transport port | required boundary |
|---|---|---|
| formal action | additive cochain and \(a\mapsto q^a\) | logarithmic converse needs domains/branches |
| EML | integer deck torsor; branch shift changes `E` by \(-2\pi i n\) | exponentiation forgets all deck shifts |
| ETP | invertible proof comparisons; higher proof cells impose loop relations | directed noninvertible repair is not a local system |
| factorization | unit gauge, valuation lattice, and root permutations | product/valuation shadows forget gauges and monodromy |
| Work2 | \(m(t)/m(s)\in\mathbb Q_{>0}^{\times}\) | ratio shadows do not reflect universal histories |

The action adapter is exact under a declared homomorphism from the additive
coefficient group into units.  A branch loop with integer monodromy one is
nontrivial for `log` but invisible after exponentiation.  A two-state proof
swap squares to identity and supplies a cheap conditional ETP torsion panel.
Factor rescaling

\[
(u,v)\mapsto(\epsilon u,\epsilon^{-1}v)
\]

preserves the product, while prime valuations are additive.  Root
permutations add a separate factorization monodromy port.

These are real relations, but their coefficient objects, admission rules,
and failures of reflection remain distinct.  No single transport ontology is
promoted.

~~~text
report  Coh_poly/work484-higher-twisted-adapters/v1
digest  cf6a17ba635cb8d3a051b693d35adf23a8cbec59cf3f2f1461a146bcc7645de6
~~~

> **Freeze evidence, not ontology.**
