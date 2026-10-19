# Exact nonplane class of the actual degree128 octic surface

Receiver-local proof for root adjudication, baseline `5bf84d767`.
`automatic_promotions=0`. The exact companion is
`prove_octic_linkage_v1.py`; its output is
`octic-linkage-nonvanishing-output-v1.json`. This computes the class of the
actual inherited saturated surface, not merely its possible character support.

Work over C, with s=√2, and set

    F=x0^8+x1^8−x2^8+x3^8+x4^8−x5^8,
    A=x0x1, B=x3x4, U=x0^4+x1^4, V=x3^4+x4^4, C=x2^4,
    Q1=A*x5²−B*x2²,
    Q2=s*A²*U−C*V,
    Q3=2*A^4−V²+2*B^4.

Let X=(F=0) and let S be the scheme defined by
I=(Q1,Q2,Q3):(x0x1x2x3x4x5)^∞. The checker verifies equality with the sixteen
generators pinned in Theory433, not just equality of degree. It also verifies
I is radical and its Hilbert polynomial is 64t²−512t+1184. Thus S is reduced
and has degree128. X is smooth because its six partial derivatives vanish
simultaneously only at the affine origin. No claim about the old original24
marking is used.

The result, in the Griffiths-residue convention of Villaflor's Theorem1.1, is

    [S] = 16h² + Res(Q_S Ω/F³),

    Q_S = −2048√2 (x0^4−x1^4)(x3^4−x4^4)x2*x5
                     *(x2^4*x5^4−2*x0²*x1²*x3²*x4²),

where Ω=Σ(-1)^i x_i dx0∧...∧omit dxi∧...∧dx5 and h is the hyperplane class.
Residue notation here includes its (2,2) component; on these Fermat character
lines this is the corresponding Griffiths (2,2) class. In particular the
coefficient of the character (1,5,6,1,5,6) is −2048√2. The primitive square is
1024, and the Chow/topological intersection number S·S is3072.

## Global residual identity, including the boundary

Put J=(F,Q1,Q2), a complete intersection of degrees8,4,8 in P5. Its Hilbert
polynomial is128t²−1792t+7744 and its cycle class in X is32h². Let E=J:I.
Exact ideal arithmetic proves

    I ∩ E = J,  dim R/(I+E)=2,
    HP(R/E)=64t²−512t+1184.

Thus I and E have no common surface component and their fundamental cycles
add to [J]. This is an equality of global homogeneous ideals, with no discarded
coordinate-boundary components.

For each of the four roots c⁴=−2 put t=c²/√2, so t²=−1, and define

    Z_c: x2²=c*x0*x1,  x5²=c*x3*x4,  U=t*V.       (1)

Each Z_c is a reduced, saturated complete intersection of type(2,2,4), degree16,
with Hilbert polynomial8t²−16t+20. These four surfaces have no common surface
components. The exact checker proves both

    E:(x0x1x2x3x4x5)^∞ = intersection_c I(Z_c),
    radical(E) = intersection_c I(Z_c) ∩ (x0,x2,F) ∩ (x1,x2,F).   (2)

The first equality also fixes multiplicity1 on all four torus components.
Call the last two degree8 coordinate-section surfaces T0,T1. The swap x0↔x1
preserves J and I, so their residual multiplicities agree. Degree128 for E,
degree64 for its torus components, and degree8 for each T_i force multiplicity4
on each T_i.

There is also an independent generic-local check. Along T0, x1 and x5 are units,
and Q1 eliminates x0 as B*x2²/(x1*x5²). Substitution gives

    Q2 = x2^4*(√2*B²*U/x5^4−V).

The factor in parentheses is generically a unit on T0: its numerator restricts
to √2 B² x1⁴−V x5⁴, nonzero modulo (x0,x2,F). Hence the local length is4.
The swap gives the same check on T1. This calculation concerns the residual
boundary surfaces T_i, not the distinct excess curves C_i from Theory433–434.
The established excess-curve Samuel multiplicity8 versus colength7 is unchanged.

Since [T0]=[T1]=h² in CH²(X), the global cycle decomposition is

    32h²=[S]+Σ_c[Z_c]+4[T0]+4[T1],
    [S]=24h²−Σ_c[Z_c] in CH²(X_C).                 (3)

Omitting T0,T1 would give the wrong degree192 instead of128. No smooth normal
bundle formula is being applied to the singular S, and no point-supported
Segre term is silently set to zero. Formula(3) supplies the global class by a
different complete-intersection calculation.

## Source formula and exact determinant

Primary source: R. Villaflor Loyola, *Periods of complete intersection algebraic
cycles*, arXiv:1812.03964v5, 30March2021, Theorem1.1, Theorem1.2, Definition8.1,
and Corollary8.1; pinned PDF SHA256 in `sources/source-provenance-v1.json`.
For a reduced half-dimensional complete intersection Z=(f1,f2,f3) in our
smooth X, an exact decomposition F=Σf_i g_i gives

    [Z]=deg(Z)/8*h² − (1/4)Res(detJac(f1,g1,f2,g2,f3,g3) Ω/F³).    (4)

The source explicitly reduces singular complete intersections to smooth ones
by deformation (PDFp2 discussion, Proposition5.1). Smoothness of Z itself is
not a missing hypothesis. Reducedness, saturation, dimension, and the literal
factorization are nevertheless checked for every supplied Z_c.

For (1) use

    f1=x2²−cA,   g1=−Σ_{j=0}³ x2^{2(3−j)}(cA)^j,
    f2=x5²−cB,   g2=−Σ_{j=0}³ x5^{2(3−j)}(cB)^j,
    f3=U−tV,    g3=U+tV.

The identity F=Σf_i g_i follows from c⁴=−2 and t²=−1 and is checked as a
literal polynomial identity. Let D_c be its interleaved Jacobian determinant.
Reduce modulo J_F=(x0^7,...,x5^7). Exact summation gives

    (1/4)Σ_c D_c = Q_S modulo J_F.                 (5)

For an easily audited individual entry, D_c has coefficient2048 c²t at
x1⁴x2⁵x4⁴x5⁵. Since c²t=c⁴/√2=−√2, four roots give the coefficient
−2048√2 in Q_S. All other reduced coefficients are retained in the JSON;
there are exactly eight. Equation(4), summed in(3), proves the displayed
class formula including its ambient16h² part.

For the square, put P=ΣD_c and M=(x0x1x2x3x4x5)^6. The independent exact
multiplication check gives

    P² = −2^31 M modulo J_F,    detHess(F)=56^6 M.

Corollary8.1 gives the primitive contribution −(−2^31)/8^7=1024. Adding
128²/8=2048 gives S²=3072. A second computation forms the four-by-four
intersection matrix of the individual Z_c by that same source formula,
then substitutes the Chow identity(3); it gives3072 as well. This is an
independent algebraic recombination, not a second source-theorem proof.

## All coordinate planes and comparison with prior constructions

Every coordinate plane pairing has primitive characters satisfying
α_i+α_j=8 for each of its three paired coordinates. Enumerating all fifteen
pairings shows none of the eight nonzero characters of Q_S satisfies any
pairing. For example (1,5,6,1,5,6) contains no complementary pair at all.
Consequently [S] lies outside the rational and complex spans of all those
coordinate planes. This concludes the degree128 nonvanishing target on the
actual signed octic. It does not compare [S] to a separately normalized
original24 basis.

This is not a new algebraicity theorem for these characters. In Aoki's standard
tuple notation, s_{2,1}=(1,5,6,4), and the multiset of the first nonzero character
is exactly

    (1,5,6,1,5,6) = 2*s_{2,1} − (4,4).

The other seven entries arise from odd Galois multiples and the two binary
coordinate swaps. The checker verifies each such join/delete witness. Thus the
newly computed surface class lies in the established Shioda/Aoki construction
language. The exact object-level advance is its global residual identity and
normalized coefficient computation. The source definitions and operations are
checked in Miranda–Movasati–Rufino–Villaflor, arXiv:2609.27301v2, §3.3–3.4,
Definitions3.7–3.8 and Proposition3.7; the original Aoki1987 primary scan is also
pinned. No priority claim or assertion of a previously unknown Hodge class is
made.

## Execution, changed input, hostile controls, residuals

`check_complete_intersection_v1.py` is a separately callable source adapter for
actual supplied complete intersections in this fixed signed octic and fixed
exact degree-eight coefficient field. It verifies strict input keys, the field
model, homogeneous complementary degrees, F=Σf_i g_i, dimension, saturation,
and reducedness, then returns the determinant and the source-normalized class.
It neither promotes nor mutates an atlas. Public CLI receipts use root c and
the changed valid root i*c; wrong factorization, wrong coefficient field, and
an extra promotion key are rejected. Its output path uses exclusive creation,
so invoking it cannot overwrite an existing frozen receipt.

The actual diagonal phase x0↦ζ8 x0 changes the class polynomial by
Q↦ζ8 Q(ζ8 x0,x1,...), including the determinant factor of Ω. Ignoring that
factor is an orientation/character error. The checker verifies this changed
polynomial has eight nonzero entries. Full translated-intersection Segre terms
are unnecessary for (3)–(5), but their individual local values remain available
as a separate research question. The original24 marking, integral saturation
of a larger nonplane lattice, and any effective curved-family continuation are
not supplied here. The strongest successor is an independently reviewed paper
proof of(3)–(5), followed by a calibrated integral orbit/intersection study.
