# Theory320 — relative F-filtered curvature homotopy on the geometric bundle

Let Z=P_CP2(O⊕O(1)) and let D be the section given by quotient onto O.
The tautological quotient bundle is trivial on the open chart near D where
that quotient is nonzero. Choose two Hermitian metrics trivial in that
chart; their curvatures η0,η1 are closed (1,1) forms vanishing near D.
Fix ω=π*ω_CP² for a closed (1,1) base representative; ω³=0 pointwise.
As in319 use the rational model
K=Q[X,C]⊗Λ(a,b), da=X³, db=C²−XC, with degrees2,2,5,3 and
filtrations1,1,3,2 respectively. This statement concerns K⊗C and the
complex F-filtration on smooth forms. It is not a rational W/F/DB comparison.

The two maps send X toω,C toηj,a to0,b toβj, where
dβj=ηj²−ωηj. We now choose βj in F²Ω³(Z,D), not merely globally.
The whole map is not relative (X restricts nontrivially); the homotopy is
over its fixed restriction to D.

Here is an existence proof for all relative primitives used. Z and D are
smooth projective with diagonal Hodge cohomology. Strictness identifies
H^k(F^pΩ) with F^pH^k. The difference η1−η0 is globally dκ for
κ∈F¹Ω¹. Its restriction toD is a closed (1,0) form, hence zero since
H^(1,0)(CP²)=0. Thus κ is relative. The global primitive of each
ηj²−ωηj can be made relative: its restriction is closed inF²Ω³(D),
whose cohomology vanishes; subtract d of an extension of an F²Ω²(D)
primitive. Smooth extension preserves type by a tubular chart and a
partition of unity. The relative filtered long exact sequence gives
H³(F²Ω(Z,D))=0 because H²(F²Ω(D))=H^(2,0)(D)=0 and
H³(F²Ω(Z))=0. These are actual filtered existence premises, not numerical
rank tests treated as a construction.

Put η(t)=η0+tδ, δ=η1−η0. Its squared relation has coefficients
R0=η0²−ωη0,R1=(2η0−ω)δ,R2=δ², all relative exact inF² degree4.
For R1,R2 exactness also follows directly from dκ=δ and the displayed
expressions. Choose β(t) inF²Ω³(Z,D)[t] with dβ(t)=η(t)²−ωη(t)
and endpoints β0,β1 (adjust by a closed endpoint difference). Then
U(t)=(ω−2η(t))κ satisfies dU=−dβ'(t). Thus U+β' is closed relative
F² degree3 and admits relative ξ(t)∈F²Ω²[t] with dξ=U+β'.

With dt placed on the right, the map

 HX=ω, HC=η(t)−κ dt, Ha=0, Hb=β(t)+ξ(t)dt

is a CDGA homotopy: dHC=0, dHb=HC²−ωHC. Its restriction toD is the
constant map X↦ω|D,C,a,b↦0. Assign F(dt)=0. All displayed assignments
preserve the filtration. The explicit relative correction, not merely
endpoint cohomology agreement, is the new content.

The finite graded-commutative checker verifies the universal signs and
filtration with generators w,e,δ,κ,B0,B1,B2,Ξ0,Ξ1,t,dt and
dB0=e²−we,dB1=(2e−w)δ,dB2=δ²,
dΞ0=(w−2e)κ+B1,dΞ1=−2δκ+2B2. It checks d²=0 and the homotopy
identity in the C/b sector. It leaves w³ formal: the relation for Ha=0
is supplied separately by the geometric base-dimension identity ω³=0.
It is not an algorithm producing smooth primitives. Choices
of primitives and higher relative comparisons remain data; no claim of
canonical homotopy, integral refinement or full rational filtered inverse
is made. This advances the relative attachment part of the frontier.
