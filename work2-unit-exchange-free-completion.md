# Minimal relative completion of the Work2 unit--exchange boundaries

Status: universal free extension constructed, source-native extension rejected,
at Work 2074.

Work 2073 proves that no admitted source generator fills the fourteen exact
boundaries.  There is nevertheless a precise minimal *relative* extension.
Introduce the guarded schema

\[
\operatorname{UX}(a,s):
\bigl[(a;s\Rightarrow s;a);a^{-1}\bigr]
\Longrightarrow
\bigl[a;(s;a^{-1}\Rightarrow s)\bigr],
\tag{W2.74.1}
\]

only when the birth address is fresh, the exchange 2-cell and inverse-unit
2-cell are already admitted, and their four oriented faces paste literally.
One parametric schema matches all fourteen boundaries; its fourteen
occurrence-addressed instances remain distinct.  If stellar intersection is
part of the constructor type, the schema splits into the three clauses
`0,1,2` with instance multiplicities `6,4,4`.

Let `B` be the free abelian group on the fourteen boundary tokens.  Before
extension the relative complex has

\[
C_3=0,\qquad C_2=B.
\]

Adjoining one addressed `UX` instance per boundary gives

\[
C_3\cong\mathbb Z^{14}
\xrightarrow{d_3=I_{14}}
C_2\cong\mathbb Z^{14}.
\tag{W2.74.2}
\]

It kills exactly the designated relative obstruction module.  Adding merely
one cell per intersection *stratum* kills only three chosen boundary tokens
and leaves rank eleven, showing that compression of the schema does not
compress its instances.

This extension has the expected universal property: any typed target that
already interprets the old registry and supplies one filler for every named
boundary receives a unique extension on the new generators.  Its authority
is `formal-free-relative-completion`.  It is not retroactively a Work2 source
theorem, and it does not decide whether a later geometric construction will
realize the schema natively.

Evidence: [relative completion certificate](evidence/Work2-unit-exchange-free-completion-v1.json).
