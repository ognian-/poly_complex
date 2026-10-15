# Actual principal sections and the anti-conic family

This is the root mathematical working derivation for Theory416. Independent
review and authoritative publication remain separate. The fixed receiver is
the smooth complex K3

    S_a: V²+u⁶=t z(t²−z²)(t²−a²z²),  a=2 at the retained marking,

with weights (1,1,1,3), and H the pullback of a line. H is ample, H²=2.
The exact192 divisor catalog and integral NS18 marking are the completed
Theory409–415 inputs. Neither a numerical period kernel nor an arbitrary
isometry is substituted for those geometric inputs.

## A section construction without a primitive coefficient compositum

Let D=C_i+C_j−C_k−C_l be one of the24 selected relations in
`pair-relation-span-v4.json`. All four are actual retained anti-conics.
Their opposite sheets are also retained and div(q_k)=C_k+C_k^opp,
div(q_l)=C_l+C_l^opp. The four components of

    E=C_i+C_j+C_k^opp+C_l^opp

are distinct, prime and smooth in the fixed fiber. The exact class matrix
gives [D]=0 and [E]=4H. Since H¹(S,O_S)=0, the exponential sequence makes
Pic(S)→H²(S,Z) injective. Thus O(E)≅O(4H), and the space of sections of
O(4H) vanishing along E is H⁰(O(4H−E))≅C. This uses the actual integral
marked class relation; matching degrees alone would be insufficient.

For the double-plane presentation, π_*O_S=O_P²⊕O_P²(−3). Consequently
H⁰(S,4H) has exactly the18 monomials consisting of the15 ordinary quartics
in t,u,z and Vt,Vu,Vz. On a conic (q=u²+A(t,z), V−B(t,z)), substitute V=B
and replace u² by −A. Equating the resulting binary coefficients supplies
nine linear conditions. The four conics therefore give the exact36×18
restriction matrix in `cofactor-catalog24-v1.json`.

For each relation, the computation selects17 rows and certifies a nonzero
17×17 minor using512-bit outward complex intervals at the retained exact
algebraic places. Pivot selection is numerical; nonvanishing is an interval
proof, with every pivot excluding zero. The geometric argument above gives
the upper rank bound17. Thus the selected rows have exactly the same kernel
as the full restriction matrix. Define

    c_j=(−1)^j det(M with column j deleted),  F=Σ_j c_j m_j.

This is an exact algebraic expression DAG for a nonzero polynomial, with
all coefficients, root polynomials, places, row references and monomials
specified in the artifact. It is not an approximate polynomial. Expanding
the common primitive number field is unnecessary. The earlier direct
compositum attempts overflowed or were stopped; they do not supply a
negative mathematical result.

The divisor of F contains E. Its ample degree is (4H).H=8; the four
distinct conics already have total H-degree8. Any additional effective
component has strictly positive H-degree. Hence div(F)=E, with multiplicity
one on each component and no missing component at infinity. Therefore

    div(F/(q_k q_l))=C_i+C_j−C_k−C_l.

This proves the complete divisor statement for each of the24 exact DAGs.
It does not identify a period annihilator with a geometric ideal. The
first exploratory relation C0+C41−C35−C45 is an additional displayed
example of the same method; it does not add another independent direction
beyond the24 selected basis extensions.

The exact lattice calculation adds these24 vectors to the old rank90
principal-function lattice. The resulting rank114 lattice is saturated in
Z^192. Its support lies in the old132-divisor subcatalog, whose relation
lattice has rank114. Saturation and equal rational span therefore prove
equality of these integral relation lattices. Combining the old functions
with the24 new functions constructs every integral relation in that
subcatalog by multiplication and integral powers. The192-divisor relation
lattice has rank174, leaving a free rank60 quotient unconstructed by these
functions. The original312 product-catalog witnesses and broader markings
remain separate commitments.

The K3 Picard fact was already a proved input to Theory410's catalog Chow
argument and is standard in Huybrechts, *Lectures on K3 surfaces*, Chapter17
§1.1. This section algorithm arose from the internal inverse question; no
external first-origin or retrospective source-execution credit is assigned
to its initial discovery. Its finite symbolic output is presently written
and computational authority, not native grammar composition or Lean proof.

## An explicit family for every retained anti-conic

Introduce r with r⁴=a² and put λ=r²+r⁻², L=λ−2. Choose b satisfying

    b⁴−8b³+(6λ+12)b²−(8λ+16)b−3λ²+4λ+20=0,

and set

    e=(b³−6b²+(6+3λ)b−8)/(2(λ−2)),
    c³=g²=r⁵/(2e−3b).

Over the locus with the displayed denominators nonzero, define

    A=c((t/r)²+b(t/r)z+z²),
    B=g((t/r)³+e(t/r)²z+e(t/r)z²+z³).

The quartic implies e²+2e−3b²−3=0. Comparing the coefficients of
B²−A³, the even terms vanish and the odd terms are proportional to
x⁵−λx³+x, with x=t/r. The scale equation gives exactly
B²−A³=t z(t²−z²)(t²−a²z²). Hence (u²+A,V−B) is an actual divisor in
the original family. This identity is checked over Q(r)[b]/(quartic), with
the c³ and g² relations reduced explicitly, not by sampled parameters.

`anti-family-specialization-v1.json` checks all96 original catalog equations
against this family. If their coefficients are
A=a2 t²+b1 tz+c0 z² and B=d3 t³+e2 t²z+f1 tz²+g0 z³, the actual parameters
are r=4d3/g0, b=b1 r/c0, c=c0, g=g0, e=e2 r²/g0. Every identity is reduced
in the original coefficient algebra, preserving the selected complex
places. Thus this is a family of the marked curves already used in NS18,
not a newly introduced abstract E8 lattice.

The conic discriminant can vanish at additional smooth K3 parameters.
At such a value retain the whole effective divisor; a claim that every
member remains a smooth prime conic would be false. The finite label cover
and its coefficient equations remain the relevant continuation objects.

## The common tau cover and the remaining continuation obligation

Shifting y=b−2 gives

    y⁴+6Ly²+16Ly−3L²=0,
    2e−3b=y³/L,
    g²=c³=r³(r²−1)²/y³.

In particular (cy/r)³=(r²−1)². On r²=a this cubic coefficient is already
supplied by the tau cover s_plus³=a−1; on r²=−a it is supplied, with the
retained cube-root choice, by s_minus³=a+1. The quartic resolvent is

    (z−2L)³=64L²(L+4).

On r²=a, a cube root of L²(L+4) is s_plus⁴ s_minus²/a. Thus the old tau
cover supplies both the cubic resolvent operand and the cubic scale operand
for the new anti-conic family. Remaining square roots and their integral
gluing must still be tracked. This is an actual common algebraic producer,
not merely matching dimensions of two lattices.

The local names in this paragraph are swapped relative to Theory414:
`s_plus_here = s_minus_414` and `s_minus_here = s_plus_414`.
Theory414 uses s_minus³=a−1 and s_plus³=a+1. The continuation code avoids
this naming ambiguity by retaining eps and using s³=eps*a−1. In
particular the eps=−1 operand differs by a retained cube root of −1
from Theory414's s_plus. These constants and sheet choices are data.

The exact quartic discriminant is

    −110592 r⁻¹²(r−1)⁸(r+1)⁸(r²+1)⁴,

and the norm of 2e−3b is −27 r⁻⁴(r−1)⁴(r+1)⁴. These support a Kummer
analysis over the smooth a-line. The read source2609.33491's valuation and
root-permutation method is transferred to these actual radicands. Its
generic full-symmetric-group theorem is inapplicable: the quartic
discriminant is a square over complex constants.

The current numerical proposals transport all96 labels around specified
loops at a=1,0,−1. Combining these proposals with the already proved tau
and branch transport gives integral18×18 NS isometries of orders3,2,3.
These exact lattice checks do not by themselves certify the paths. The
separate Rouche continuation computation must prove uniform root disks,
retained starts, endpoint containment in the same disks and exact final
label identification before the matrices acquire geometric authority.

Even certified NS18 transport would leave the larger original geometric
cochain, cup-product and de Rham comparisons, and all other benchmark
receivers, under their existing guards.
