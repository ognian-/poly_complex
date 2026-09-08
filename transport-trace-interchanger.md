# Finite trace is natural, with a factorial vertical holonomy kernel

Status: general finite interchanger theorem established at Work 2110.

Let `p:X->S`, and let bijections `U_X` and `U_S` form a transport square

\[
 pU_X=U_Sp.                                               \tag{TI.1}
\]

Write `P_p` for the incidence matrix of fibrewise sum and write the same
letters `U` for permutation matrices.  Then

\[
 \boxed{P_pU_X=U_SP_p}                                   \tag{TI.2}
\]

if and only if (TI.1) holds.  At witness level, `U_X` restricts to the
bijection

\[
 p^{-1}(s)\xrightarrow{\sim}p^{-1}(U_Ss).                \tag{TI.3}
\]

Thus trace is a natural transformation of residual local systems, and
Beck--Chevalley is its pullback instance.  The converse in (TI.2) follows by
testing delta weights, so operator naturality does not hide a failed set map.

Trace does have a precisely determined observer kernel.  The vertical
automorphisms satisfy `pU_X=p`, and form

\[
 \operatorname{Aut}_p(X)
 \cong\prod_{s\in S}\mathfrak S_{|p^{-1}(s)|}.            \tag{TI.4}
\]

Every element of (TI.4) reindexes summands inside fibres and is invisible
to their totals.

The frozen four-point example makes this geometric.  Direct triangle
transport swaps both pairs inside the fibres of `p=(0,0,1,1)`, while staged
transport is the identity.  The weight vectors differ, the triangle
curvature moves all four witnesses, yet both fibre traces equal `(3,12)`.
The holonomy displacement metric of Work 2098 detects exactly what scalar
trace loses.

This gives a reusable principle:

\[
 \boxed{\text{totalization naturality}
 \neq\text{conservativity};\quad
 \text{retain the isotropy of the totalizer}.}            \tag{TI.5}
\]

The BGP two-shift is a parallel phenomenon in a different carrier: `K0`
forgets it just as finite trace forgets vertical witness permutations.

Evidence: [interchanger certificate](evidence/Transport-trace-interchanger-v1.json).

