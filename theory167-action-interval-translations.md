# Bounded interval translation monoid

Claim 167.13.  Let (I_e={0,ldots,e}) and let (u,d) be the partial unit
translations.  The generated monoid consists of zero and exactly one map for
each ordered pair of nonempty intervals of equal length: the
order-preserving translation from the first interval onto the second.  Hence

\[
 |T_e|=1+\sum_{q=1}^{e+1}q^2 .
\]

For a word (w), let (m) and (M) be the minimum and maximum of its prefix
displacements and let (t) be its final displacement.  Its domain is

\[
 [-m,e-M]\cap\mathbb Z,
\]

and on that interval it is translation by (t).  Conversely, for source
interval ([a,a+L-1]) and target interval ([b,b+L-1]), a nearest-neighbour
word can visit the required prefix extrema (-a) and (e-a-L+1) and end at
(b-a); it realizes the desired map.  There are (e+2-L) intervals of
length (L), so summing their ordered pairs yields the formula.

Independent generator closure agrees with this normal form for capacities
(1,ldots,5), with sizes (6,15,31,56,92).  Unlike the named occurrence
monoid, this monoid has already forgotten which copy of a repeated prime was
changed.

> **Freeze evidence, not ontology.**
