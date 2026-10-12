# Append-only qualification of the Theory386 physical ruled chart

The sealed primary proof's rectangle
`-1/64 < Re(z) < 7/64`, `|Im(z)| < q/4`
contains the actual coded horizontal range after `z=x/8`, namely
`[1/64,3/32]` for `x in [1/8,3/4]`. It does not contain the image of the
entire physical unit square: `x=1` gives `z=1/8 > 7/64`.

The written unit-square construction is repaired by choosing the larger
local base rectangle

    U' = { -1/64 < Re(z) < 9/64, |Im(z)| < q/4 }.

The inherited actual surface is `S=P(O_E directsum L)` with
`E=C/(Z+tau Z)`, `Im(tau)=q>0`, and the degree-one theta line bundle whose
universal-frame transition factors are `g_1(z)=1` and
`g_tau(z)=exp(-pi*i*tau-2*pi*i*z)`. These are recorded in
`campaign-code/theory377/geometry/ruled-third-jet-proof-v1.md`.
Two points of U' cannot differ by a nonzero lattice vector: imaginary
differences have magnitude strictly less than q/2, forcing the tau
coefficient to vanish; real differences have magnitude strictly less than
10/64, forcing the remaining integer coefficient to vanish. This argument
does not require tau to be purely imaginary. The universal line frame
therefore descends to a genuine local holomorphic frame on U'.

For `0<=x,y<=1`, `(z,w)=(x/8,y)` lies in the finite fibre chart over U'. Its
real tangent plane is spanned by `(1/8,0)` and `(0,1)` and intersects its
imaginary multiple only at zero, so this is a totally real embedding.
The polynomial chart `C(z,w)=(z,w+z^2)` and inverse have no additional pole
or logarithm branch condition. Their ordinary jets through order three
and the determinant-one affine conjugation from the primary packet remain
valid. Each branch is restricted to its declared local source/target
neighborhood in this chart.

This is a local correction to the chart choice. It supplies no global
automorphism or globally invariant holomorphic volume form on S, and the
discrete history remains an additional component of the transported law.
The sealed primary proof and its coded-rectangle route receipts are
preserved unchanged. Authority: independently reconstructed local
geometric argument, pending root adjudication; automatic promotions zero.
