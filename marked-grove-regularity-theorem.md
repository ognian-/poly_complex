# Marked-grove regularity and stability theorem

Status: universal frontier plus a complete theorem on the frozen corpus.
Date: 2026-09-06.

## Universal statement

For every generalized fixed-partition marked network whose grove support is
a matroid \(M\),

\[
\boxed{
 M\text{ regular}
 \Longleftrightarrow M\text{ HPP}
 \Longleftrightarrow M\text{ WHPP}
 \Longleftrightarrow M\text{ has no }F_7,F_7^*\text{ minor}.}
\tag{GR.1}
\]

The new input is Work 1537's universal proof that \(M\) is binary.  The
remaining arrows are matched transfers of the regular-matroid excluded-minor
theorem and the binary HPP/WHPP theorems.  Equation (GR.1) characterizes the
frontier; it does not prove all marked-grove matroids regular.

## Complete frozen-corpus disposition

The 48 prospective panels divide exactly in half.  Twenty-four supports are
regular matroids, so their unit basis polynomials have HPP.  The other 24
fail basis exchange, so the stable-support theorem excludes every stable
weighting with that support: they do not even define WHPP matroids.

The smallest frozen negative is `G18`, with eight graph edges and eight
degree-four monomials.  Besides its exchange obstruction, its unit
polynomial has the direct exact Rayleigh certificate

\[
 \Delta_{0,2}(-1,-1,-1,-1,-1,-1,-1,-1)=-3.
\tag{GR.2}
\]

Thus the corpus result is not an artefact of using regularity as the first
test.  It identifies two genuinely different failure layers:

\[
 \text{grove support}\longrightarrow
 \boxed{\text{basis exchange?}}\longrightarrow
 \boxed{F_7/F_7^*\text{ minor?}}\longrightarrow
 \text{regular/HPP/WHPP}.
\]

The next universal problem is sharply posed: realize or exclude \(F_7\) and
\(F_7^*\) as minors.  The positive prospective evidence justifies pursuing
that problem, but does not decide it.

> **Freeze evidence, not ontology.**
