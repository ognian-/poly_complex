# A Beck--Chevalley value square carries a nontrivial lift-fibre map

Status: exact finite base-change cell. Date: 2026-09-07.

Consider the reduction square for the quadratic algebra

\[
\begin{array}{ccc}
B_9=(\mathbb Z/9)[t]/(t^2-2)&\xrightarrow{\operatorname{Tr}_9}&\mathbb Z/9\\
\downarrow&&\downarrow\\
B_3=(\mathbb Z/3)[t]/(t^2-2)&\xrightarrow{\operatorname{Tr}_3}&\mathbb Z/3.
\end{array}                                                \tag{1841.1}
\]

The square commutes strictly on all 81 elements.  Above each point of `B_3`
are nine lifts in `B_9`; their traces occupy three lifts of the target trace
in `Z/9`, each with multiplicity three.  Thus trace induces a map of lift
fibres

\[
 \operatorname{Lift}_{B}(y)\longrightarrow
 \operatorname{Lift}_{A}(\operatorname{Tr}_3y)             \tag{1841.2}
\]

which is surjective but not injective.

The equality of the two boundary paths is the Beck--Chevalley value cell.
The nine-to-three map is its residual coefficient fibration.  Erasing it
would lose which coefficient lift changed without affecting trace.

This is an ordinary finite-ring base-change theorem.  It is a model for the
shape of a source-backed prismatic base-change cell, not a proof of that
theorem.

