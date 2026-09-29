# Theory326 — independent tropical and Artin variance review

Reviewer role: receiver-local skeptical reconstruction, after the blind paired
sentinel was frozen and after completing the separate analytic lane. Baseline
`784353b46c6bdc5e56673657d648206b800d9fcd`. Only this review file is written;
no reviewed implementation, evidence or authoritative manifest is mutated.
`automatic_promotions=0`.

## Verdict and review bounds

No blocking mathematical error found in the locally claimed complete endpoint
quotient, nilpotent Koszul transport, explicit theta/product cycles, or the
coordinate-subtorus Artin pilot. The local arguments below independently recover
the delicate signs, periods, intersection and variance checks; this is not merely
a rerun of the authors' tests. The tropical source's global filling compiler
remains unimplemented/source-scoped. The Artin source's general uniform exponent
is not established by its coordinate-subvariety example.

One nonblocking scope clarification was sent to the integrator: explicitly say
that endpoint vertices lie in `R tensor_Q U`, or in a single specified affine
torsor over it. If vertices were allowed throughout a larger real vector space,
relations of displacement in `R tensor U` could not connect its distinct cosets,
so the stated single endpoint quotient would be insufficient. The group-ring
presentation already uses the correct restricted domain, making this an explicit
quantifier repair rather than a change to the proof.

## 1. Completeness of the endpoint quotient

Write `a_i(s)=T_(s e_i)-1`. Its defining incidence relation kills any coefficient
containing e_i. For a basis coefficient `beta=e_b wedge eta` with i not in its
support, use direction `e_i+e_b` and expand its translation. Since translations
commute and each coordinate kills its own coefficient direction, the polarized
relation reduces exactly to

    a_i(s)(e_b wedge eta)=-a_b(s)(e_i wedge eta).

Multiplying by `a_i(t)` annihilates the right side, for every s,t in R. Thus
the full coordinate augmentation ideal squares to zero on all basis coefficients,
not merely its one-parameter diagonal. A product of m-p+1 coordinate ideals
either repeats an index or meets the p coefficient indices and is zero. This
justifies the finite logarithm of translations used in the main proof.

Because translations commute in this nilpotent algebra, finite log/exponential
identities prove `L_(x+y)=L_x+L_y`; rational division in the translation group
gives `L_(q x)=q L_x`. Polarizing `L_(su)(u wedge eta)=0` alternates the U
slots. Commuting adjacent L's while exchanging their U slots also introduces
the second sign in the R slots. Hence the asserted double-exterior normal
form is well-defined. Its inverse sends decomposables to products of the L's.
The two composites agree on generators, so the argument proves completeness,
not only that the displayed moments vanish on boundaries.

The hostile mixed difference is independently recovered by expanding
`(exp D_x-1)(exp D_y-1)e3`, x=`1 tensor e1`, y=`sqrt(2) tensor e2`.
Only `D_x D_y e3` survives, with sign +1 and value
`(1 wedge sqrt(2)) tensor (e1 wedge e2 wedge e3)`. Multiplication
`sqrt(2)^2=2` in a scalar field is irrelevant to this exterior coefficient.

## 2. Koszul conjugation and the marked integral group

On the I-component let `S_I=product_(i in I) F_i` with
`f_i=exp D_i-1=D_i F_i`. Then

    d_D S_I = S_(I minus i) f_i

termwise with precisely the Koszul deletion sign. Thus S maps the translation
complex to the linear D complex, and its inverse, not S, lifts a linear cycle
to a translation cycle. The implementation uses that direction correctly.
Every F_i has identity in moment degree zero, so S preserves augmentation.
The degree-one part of `d_D z=0` is exactly the eigenwave equation on z's
degree-zero part; conversely an eigenwave-zero degree-zero chain is already
a D-cycle. This proves the augmentation image/kernel equality without replacing
the acting integral group by its rationalization.

The recorded 3x3 period determinant is independently `1-2*(sqrt(2))²=-3`,
so those marked periods are independent. Their rational coefficients must remain
marked throughout; no factor of the determinant, lattice cover or factorial
is licensed merely by the matching dimension calculation.

## 3. Theta geometry and absence of hidden intersections

Put t=sqrt(2), a=2-t and periods gamma1=(2,t), gamma2=(t,2). The three lifts
are `d(s)=(-s,-s)`, 0<=s<=t; `x(u)=(u,0)`, 0<=u<=a; and
`y(v)=(0,v)`, 0<=v<=a. They start at A and end at the claimed B lifts.
Their primitive coefficients sum to zero. The positive definite symmetric
period matrix has determinant2 and eigenvalues2+t,2-t, so the specified
dual-basis polarization is positive.

Here are the quotient-intersection checks omitted from a mere flux calculation:

- x(u)-y(v) has coordinate sum in [-a,a]. A period has sum
  `(2+t)(k+l)`, forcing k+l=0; then u=v=ak and k=0 or1 gives just endpoints.
- d(s)-x(u) has sum in [-(2+t),0], so k+l is 0 or-1. In the first case,
  s=ak and u=-2ak force s=u=0. In the second case,
  s=ak+2 and u=-a(1+2k) force k=-1, s=t,u=a. The y case is symmetric.
- Self-intersections of a horizontal or vertical edge would force an irrational
  integral relation between 2 and t, hence the zero period. A diagonal
  self-intersection forces k=l, giving displacement length `(2+t)|k|>t`
  unless k=0.

Thus only the intended endpoints are identified, and the cycle is genuinely
embedded edgewise in the original torus. Its coefficient/displacement flux is
the period matrix itself; multiplying by its exact inverse gives the identity
marked tensor, not just matching dimensions. Wedge with the circle's fixed
orientation produces exactly the two stated product class terms. Half-circle
subdivision makes all six product cells injective; neither signed weights nor
an algebraic-cycle lift are being inferred from a drawing.

## 4. Artin: ordinary degree, Tor degree and variance

For the coordinate B=E^b, multiplication by m on the transverse E^{g-b}
has m^{2(g-b)} distinct fibres. Each is a copy of B. The ordinary Betti numbers
are therefore `binom(2b,j)*m^{2(g-b)}`, and shifting the sheaf by b puts these
in perverse degree j-b. On each component, pullback on H^j is ell^j;
the transpose in complementary degree under integral Poincare duality is
the trace ell^{2b-j}. Over F_ell, pullback survives only in j=0 and trace
only in j=2b. Component replication and component summation have full old-space
rank even when their composition vanishes modulo ell. The implementation does
not confuse the sum map with multiplication by the number of components.

For the Koszul resolution, a one-variable H1 representative is x^{m-1},
and H0 is represented by1. Quotienting the longer truncated ring to the shorter
one kills `x^(ell*m-1)` and preserves1. Tensoring all first2b factors shows
positive Tor transitions are zero. But Tor degree r corresponds to ordinary
degree `j=2b-r`, since the source transform is `M[-b]`; the surviving Tor0
is therefore the top-degree **trace**, not the degree-zero pullback. This
checks the potentially dangerous shift and variance simultaneously.

An additional independent stdlib computation constructed multiplication-by-x
chain maps for ell=2,3,5 and n=0,1,2, and checked the quotient on every basis
vector. In the group basis t=1+x, it verified all3570 equalities

    binom(j,i) mod ell = binom(j mod m,i) mod ell, 0<=i<m,

which express component-index reduction in the truncated x-basis. It also
checked the H1 representative is killed and H0 preserved. This is an exact
finite variance check, not a proof of the general source theorem. The b=0
skyscraper control remains necessary: it has nonzero pullback of constants.

## Source and implementation audit scope

The complete two local proof files and implementations and their test files were
read. For Artin, read-only mirrored `2609.35404/source/main.tex` lines70–220,
571–642 and1315–1375 independently confirm TheoremsA–C, finite-level quotient
maps corresponding to trace, and the coordinate transform `M[-b]`. No corpus
files were modified. The tropical external PDF's general proof was not reread;
this review concerns the local independent proof and explicit constructions.

Reviewed SHA256 pins at inspection time (later integrator scope edits may change
the proof-file digest while leaving this audit's inspected bytes unambiguous):

| Artifact | SHA256 |
|---|---|
| `theory326-tropical.md` | `3d6cd9b9806b70d61618b4dd50c23936a44f1828ba1a3acadc1cdd8df5ade20c` |
| `theory326-artin-tower.md` | `11846c351b4457cc09ec3f8da2b0103c98704237edfd573e762868a02524a724` |
| `apoly/theory326_tropical.py` | `540a9c14d825b29d69bfb93df7bf7811d102ecbd1820bb43575b7ee72b1006a3` |
| `apoly/theory326_artin.py` | `2ff6c941089722ef70bd959ab2a7614efc9311903eff026009337835167a987f` |
| mirrored Artin `source/main.tex` | `81028ad89623c6eaf9038fa93f10d1b384a2808b507579e0bf6aca94c6d1157d` |

Advisory conclusion: accept these bounded local consequences subject to main
adjudication and the explicit endpoint-domain clarification. No broad Hodge,
condensed/perfectoid, action or geometric realization obligation is discharged.
