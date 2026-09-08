# R03 closes on an equivariant logarithmic factorization groupoid

Status: guarded analytic-chart construction and sharp scalar-descent
criterion at Work 2136.

Let a finite group `G` permute a finite orbit of nonzero holomorphic
functions `z_g` on a simply connected open set where branches `ell_g` of
their logarithms have been chosen.  The orbit norm and its lifted logarithm
are

\[
 N_G(z)=\prod_{g\in G}z_g,
 \qquad L=\sum_{g\in G}\ell_g,
 \qquad e^L=N_G(z).                                                \tag{2136.1}
\]

A deck change `n in Z^G` sends `ell_g` to `ell_g+2 pi i n_g` and sends
`L` by the codiagonal `sum n_g`.  The kernel

\[
 K_G=\ker(\mathbb Z^G\xrightarrow\Sigma\mathbb Z)                 \tag{2136.2}
\]

acts on factorizations of a fixed total branch.  The cyclic permutation
action normalizes `K_G`, so the native receiver is the equivariant action
groupoid (or its sheaf category), not the coarse integer total.

## Fold result

`R03::fold` is admitted on the following guarded carrier:

\[
 (z_g,\ell_g,n_g,\ K_G\text{-arrows},\ G\text{-permutation},
   N_G,L,d\log N_G).                                               \tag{2136.3}
\]

The fold is conservative as this packet: factor branches and kernel arrows
remain in the observer fibre.  It is deliberately not promoted as a
conservative scalar codiagonal.

## Descent result

For any branch decoration `J`, descent to the coarse total-log chart exists
exactly when the `K_G` action on `J` is trivial.  Without that invariance,
`J` still descends effectively as an equivariant local system on the action
groupoid.  In the exact three-factor witness, `sum n_i` is invariant whereas
`n_0-n_1` changes under kernel translation.

The differential identity

\[
 d\log N_G(z)=\sum_g d\log z_g                                   \tag{2136.4}
\]

is deck-independent and therefore descends even when value/jet decorations
do not.  This separates invariant logarithmic response from branch-addressed
higher data.

## Verdict on the old frontier

The previous R03 obstruction is resolved as a **guarded groupoid/sheaf
instance and an iff scalar-descent criterion**.  It is not a global theorem
over branch loci, zeros/poles, arbitrary analytic spaces, or every
prospective logarithmic-transfer schema.

## Boundary

The open set must avoid zeros and admit the chosen local logarithms.  At
toric boundary divisors one should replace ordinary logarithms with
logarithmic geometry/residue data; that extension is not made here.

> **Freeze evidence, not ontology.**  The old negative codiagonal witness is
> preserved as the proof that the new groupoid coordinate is necessary.

