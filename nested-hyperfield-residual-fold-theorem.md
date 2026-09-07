# Nested hyperfield residual-fold theorem

Status: promoted finite/general relational theorem at Work 1789.

For subgroups `G <= H <= J <= F*`, quotient coarsenings form a tower

\[
 F/G\xrightarrow{\pi}F/H\xrightarrow{\rho}F/J.           \tag{NF.1}
\]

The direct coarse hypersum is recovered from an intermediate level only
after ranging over every lift of both inputs:

\[
 x\boxplus_Jy
 =\bigcup_{\rho(a)=x,\rho(b)=y}
     \rho(a\boxplus_Hb).                                  \tag{NF.2}
\]

The equation follows by expanding both sides to source representatives.  It
is associative across longer subgroup towers, because existential
quantification over nested fibres composes.

The exact finite panel

\[
 \mathbf F_{13}
 \longrightarrow
 \mathbf F_{13}/(\mathbf F_{13}^{*})^2
 \longrightarrow
 \mathbf F_{13}/\mathbf F_{13}^{*}=\mathbb K             \tag{NF.3}
\]

checks direct, middle, and fine transfer on all four Krasner input pairs.
Choosing one middle lift can give a strict subset of the direct coarse sum;
union over the full lift fibre repairs it.

This is a genuine nested-fold law.  A staged quotient is lossless for the
coarse relational observer precisely when its intermediate lift fibre is
retained.  A selector is not a section of relational descent.

