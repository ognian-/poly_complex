# Map-level comparison with Aoki's standard curves

This addendum supplies the explicit geometric comparison left pending in
`octic-linkage-nonvanishing-output-v1.json`. It does not rewrite that earlier
receipt. Source: Aoki, *Some new algebraic cycles on Fermat varieties*, J.Math.
Soc.Japan39(1987), pp385–396, Remark2.2 on printedp388 (PDFp4), and the
join/deletion statement Theorem1.4 on the same page. The pinned original scan
was read after PDF text extraction; the modern explicit convention is also
checked in arXiv:2609.27301v2, Definition3.8 (PDFp26). Aoki's Remark2.2 already
constructs the p=2 standard curves and proves their nonzero character parts.

Fix c⁴=−2, t=c²/√2, i²=−1, and η⁴=i. Define smooth degree8 genus9 curves

    C_c ⊂ P³_[a0:a1:a2:r]: a2²=c*a0*a1, a0⁴+a1⁴=i*r⁴,
    D_c ⊂ P³_[b0:b1:b2:s]: b2²=c*b0*b1, b0⁴+b1⁴=−t*s⁴.

They lie respectively in the signed Fermat surfaces

    a0⁸+a1⁸−a2⁸+r⁸=0,   b0⁸+b1⁸−b2⁸+s⁸=0.

The checked Shioda map restricted to their product is

    ([a:r],[b:s]) ↦ [s*a0:s*a1:s*a2:η*r*b0:η*r*b1:η*r*b2].    (1)

Its image satisfies the three equations defining Z_c: the two quadrics follow
immediately, while U_target=i*r⁴*s⁴ and V_target=−i*t*r⁴*s⁴, so U_target=t*V_target.
The map lands in X because η⁸=−1. The checker verifies all these polynomial
identities for each of the four c, including the changed valid c→i*c. Replacing
η⁴=i by1 leaves a nonzero target-F remainder and is rejected.

The generic degree is exactly4, not8. At a generic target point of Z_c choose
projective coordinates x with U_target≠0. Normalize r=s=1 in the source.
Every preimage is uniquely of the form

    a=λ*x_left, b=λ*x_right/η, λ⁴=i/U_target.

All four distinct roots λ satisfy both curve equations: the first quartic is
i, and the second is V_target/U_target=1/t=−t. Conversely equation(1) forces
this form. Hence the proper graph pushforward is4[Z_c]. The statement uses
generic degree and proper pushforward; it does not invoke an uncorrected
pullback-pushforward identity for a rational map.

Each curve is exactly an Aoki standard curve up to phases and a coordinate
permutation. For C_c use y0=a0,y1=a1,y2=ζ8*r,y3=η*a2. Its equations become

    y0⁴+y1⁴+i*y2⁴=0,  y3²=(η²*c)*y0*y1,

and (η²*c)⁴=2. A μ8 phase on y3 adjusts the chosen fourth root of2. For D_c
choose a μ8 phase β on s with β⁴=−i*t and use y2=β*s,y3=η*b2; the same equations
result. Thus Z_c is an explicit Shioda image of a product of two translated
Aoki standard curves. The curve smoothness, Hilbert polynomial8t−8, and all
map containments are checked exactly by `check_aoki_shioda_comparison_v1.py`.

This identifies the actual residual cycles geometrically with established
source constructions, beyond the character relation
2*(1,5,6,4)−(4,4)=(1,5,6,1,5,6). The paper's contribution should be phrased as
the explicit class and residual-Chow decomposition of S, with this prior
construction acknowledged. It is not a new proof that the octic character is
algebraic, and no original24 marking follows. Root adjudication remains pending;
`automatic_promotions=0`.
