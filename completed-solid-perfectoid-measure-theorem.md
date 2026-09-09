# Completed Solid Measure Comparison Theorem

Let \(S=\mathbb Z_2\) as a profinite set.  Its free solid abelian group is

\[
M=\mathbb Z[S]^\blacksquare
  =\varprojlim_n\mathbb Z[\mathbb Z/2^n].
\]

The explicit surjective tower gives

\[
\Lambda=R\!\varprojlim_m M/2^m
 \cong\varprojlim_{m,n}(\mathbb Z/2^m)[\mathbb Z/2^n]
 =\mathbb Z_2[[\mathbb Z_2]].
\]

Closure of solid abelian groups under cofibers and limits makes
\(\underline\Lambda\) an honest solid \(\mathbb Z_2\)-module.  Its condensed
sections on a finite extremally disconnected set \(T\) are \(\Lambda^T\).
The compatible unbounded-support measure belongs to this object, while the
ordinary finite-support module remains proper.

For a perfectoid space in the sourced Anschütz--Mann setup with a chosen
\(\mathbb Z_2\)-algebra structure, define

\[
\Lambda_X=\mathcal O_X^+widehat\otimes^L_{\mathbb Z_2}\Lambda.
\]

This is an object of the completed-solid category and therefore satisfies the
cited \(v\)-hyperdescent theorem.  The derived tensor is essential: the cone
\(\Lambda\xrightarrow2\Lambda\) retains its mod-two
\(\operatorname{Tor}_1=\Lambda/2\) class.  No flatness, finite support, or
general equivalence of condensed and perfectoid objects is inferred.

Evidence: [theorem certificate](evidence/Completed-solid-perfectoid-measure-theorem-v1.json).

