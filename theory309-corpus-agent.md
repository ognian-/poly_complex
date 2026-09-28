# Theory309 — exact-source, adapter and orthogonal advisory audit

The parent acknowledged the frozen blind packet before this role read any
corpus source or Theory309 proposal. The read-only primary source is
`../poly-assist/sources/arxiv/2609.31604v1/source/main.tex`, SHA256
`24b4cc69754b913bd8d21679d640fd46b58e2a5d15abcc725835b3ea38c49df8`.
No mirror file was downloaded, edited or managed. `automatic_promotions=0`.
This is an independent reconstruction of a bounded proposed adapter from the
already-published Theory306–308 Prym receiver, not a new proof of the source's
Fourier theorem, the good-fibration theorem, or the rational tau construction.

## 1. Exact source audit and the degree convention

The source defines `Corr_B^k(X,Y)=CH_(dim Y−k)(X×_B Y)_C`
(lines1040–1044), composition by the smooth middle diagonal, and

    Hom((X,e,n),(Y,f,m)) = f Corr_B^(m−n)(X,Y) e

(lines1058–1064). The maps to B need be proper but not flat for Chow
correspondences. The homological map of `Corr^k` shifts cohomology by `2k`
(lines1067–1082). Its relative motive realization uses the shift `[2n]`.
These conventions, rather than a guessed codimension based on fibre dimension,
determine the signs below.

For the actual nonidentity eta sector, Theory306 gives

    B=A1, dim M=3, h=2, h_eta=1,
    S=M^(eta,vee)=[D/Gamma], dim S=1,
    D = two smooth projective elliptic torsors, |Gamma|=16.

The fixed locus is the double locus D at one nodal parameter. Its stabilizer
is `{1,eta}`; S is not silently replaced by a free-action coarse quotient.
The source's explicit components at lines1337–1338 give

    G_i : S -> M,          degree i−1,
    Ginv_(4−i) : M -> S,  degree 1−i.

Theory307 constructs their actual rational preimages using singular tau,
the exact Todd factors and ambient refined Gysin maps. The source initially
uses complex Chow coefficients; the Q statement is inherited from that
specified construction, not from an unproved descent of arbitrary projectors.
The source's Fourier inverse identities are at1367–1370; the projector and
realization theorem is at1351–1362. The stack theorem of square at1958–1966
and Chow translation formulas at2006–2023 support the already-published
Theory308 identification of the eta Fourier corner with rational graph
averaging. The current audit does not replace those hypotheses by equal
Betti realizations.

## 2. The proposed factorization is exact in Chow

Write `A_i=G_i Ginv_(4−i)`, `P1=A1`, `P2=A1+A2`, `E=A1+A2+A3`.
Theory307 supplies the corrected orthogonal idempotents

    D1=P1, D2=(E−P1)P2, D3=E−D1−D2.

The proposed factors are valid:

    u1=G1, u2=(E−P1)G2, u3=(E−P1)G3,
    v_i=Ginv_(4−i),        D_i=u_i v_i.

For D2 this uses `(E−P1)A1=0`. For D3, `A1E=A1` and `A1²=A1`
give `A1A2+A1A3=0`. Therefore

    D3=A3+A1A2=A3−A1A3=(E−P1)A3.

This is not obtained by declaring all raw A_i idempotent: that declaration
is false in the retained triangular matrix hostile.

In any associative additive category, if `d=uv` is idempotent, put

    a=du, b=vd, q=vdu.

Then `ab=d`, `ba=q`, `q²=q`, `da=a=aq`, and `bd=b=qb`, directly by
substituting `uv=d` and `d²=d`. This is the split image construction,
not a cohomological argument. Applying it to each D_i gives a genuine Chow
retract through S with the indicated graded arrows.

The twists are crucial:

| i | degree u_i | degree v_i | source motive | source degree realizing target degree i+1 |
|---|---:|---:|---|---:|
| 1 | 0 | 0 | `(S,q1,0)` | 2 |
| 2 | 1 | −1 | `(S,q2,−1)` | 1 |
| 3 | 2 | −2 | `(S,q3,−2)` | 0 |

Thus there is one curve-stack carrier for each retract, but not one common
Tate shift for the three factors. The realized target pieces are respectively
`Q(−1)`, `H1(elliptic)(−1)`, and `Q(−2)`, with ranks1,2,1 in degrees2,3,4.
This does not identify q_i with a preferred Chow–Künneth projector or remove
all homologically trivial morphisms.

## 3. Finite étale transfer gives ordinary curve motives

There is a representable finite étale Gamma-torsor

    p:D -> [D/Gamma]=S

of degree16. The degree is16 even though stabilizers of the Gamma action
on D have order2: this is the quotient STACK atlas, not the coarse quotient
map. Flat pullback and proper pushforward give `p_* p^*=16 id` on rational
Chow groups and correspondences. The same transfer identity holds in rational
cohomology. Division by16 must remain visible.

The primary source formally defines `CHM(B)` for varieties, mentioning the
nice-quotient extension parenthetically. The following construction avoids
needing to promote that parenthetical extension into an unproved foundation.
Starting from the stack correspondences a_i,b_i, define

    A'_i=a_i p_*/16,  B'_i=p^* b_i,  Q_i=B'_i A'_i.

Then `A'_i B'_i=D_i` and `Q_i²=Q_i` as actual rational correspondences.
The ordinary relative Chow motive `(D,Q_i,1−i)` is therefore isomorphic to
`(M,D_i,0)`. D is a smooth projective (disconnected) curve, proper over B
via the point. M is smooth and proper over B, but not claimed projective
over C. All compositions lie in the source's proper-over-B framework.

## 4. What the cycle conclusion proves

Put `r=i−1`. For a rational even-degree class

    alpha in D_i H^(2p)(M,Q(p)),

the retraction sends it to

    B'_i alpha in Q_i H^(2(p−r))(D,Q(p−r)).

Every rational even class on a smooth projective complex curve is algebraic:
fundamental classes generate H0 in codimension0, and chosen closed points
generate H2 in codimension1, component by component. Other even degrees
vanish. Choose a rational cycle z representing `B'_i alpha`. Then

    cl(A'_i z)=A'_i B'_i alpha=D_i alpha=alpha.

Here `A'_i:CH^(p−r)(D)_Q -> CH^p(M)_Q` has the degree dictated above,
and `D_i A'_i=A'_i` ensures the output is in the Chow corner. Thus cycle
class is surjective onto the EVEN realized classes of this one specified
point-supported corner. D1 contributes degree2, D3 contributes degree4,
and D2 has no even realized part. Fundamental classes and point classes of
the two components give correspondence-defined finite spanning cycles after
applying A'_i. This is not a literal polynomial-cycle extraction algorithm.

Algebraic correspondence functoriality makes these maps compatible with the
relevant mixed Hodge structures, with the stated Tate shifts. Since M is
not asserted smooth projective over C, the formulation must use its actual
cohomology/mixed-Hodge realization or the named relative corner. It is not a
theorem about every class on M, a full filtered-period comparison, an octic
correspondence, or the universal Hodge conjecture. All standing broad gates
remain open.

## 5. Hostile checks and remaining guards

- Neglecting the dimension of the target in `Corr^k` reverses the twists and
  sends the middle factor to the wrong cohomological degree.
- Taking all three factors through unshifted h(S) fails for target degrees3
  and4, since S has cohomology only in degrees0,1,2.
- Replacing `p_*p^*=16 id` by identity or by a degree8 coarse quotient
  formula changes the retraction scalar. Stabilizers cannot be erased.
- A factorization of an observed matrix is not a Chow factorization. Here
  actual source cycles G_i and their rational construction are indispensable.
- Splitting `uv=d` without idempotence of d does not give `ab=d`; the repaired
  projectors, not the raw triangular differences, supply that premise.
- Rational transfer and rational Chow classes do not prove an integral
  statement. The even corner does not prove algebraicity of odd cohomology.

No geometric premise was independently reproved from scratch. Native octic
transport, universal spanning, stronger multiplicative splitting, integral
descent and arbitrary-family versions remain separate debts.

## 6. Orthogonal RDIC/Work2 evaluation

The pinned `fold.chain-fibre-retention.v1` mechanism retains the actual kernel
of a chain quotient and requires addressed attachments. Its cheapest probe
is `q d − d q` plus a retained reconstruction fibre. This can guard a
particular chain reduction, but does not give integral-unimodular reduction,
an isometric complement, or a Chow factorization. No new RDIC theorem or
benchmark tie is justified by the present contact packet.

The Work2 residual-tower theorem proves injective reconstruction for
`(GF,sF,r)` when the two input repairs are injective. Its separate coherence
note gives a free C2 action whose separating residual fails equivariance if
the target action is trivial, and a three-chart triangle defect1. These
are directly relevant HOSTILE TEMPLATES for any proposal to choose points
of sharp fibres: pointwise nonempty fibres do not imply an equivariant
section. A native section proposal must name the actual stabilizer action
and solve its fixed-point condition on each orbit representative. This is
a candidate checking discipline, not an imported existence theorem.

The Work2 free relative UX completion has C3=Z^14 -> C2=Z^14 by identity;
its strict context naturality holds in the enlarged free receiver, while
native filler absence remains. Hence formally adjoining a section or a
Chow arrow cannot repair a native-existence debt. All occurrence addresses
and the distinction between free extension and source realization survive.

The orthogonal lane ran as a bounded historical reopening and guard audit.
It found useful failure tests but no automatic binding, new source theorem,
or independent positive training family. No old evidence was rerun merely
as a trust ritual. The separate contact packet accounts for all16 frozen
retrieval contacts and four interpretation proposals.

## 7. Independent review of the main proof

I read the main `theory309-prym.md` after the independent derivation above.
Its factorization, graded retraction, degree16 transfer and scoped even-class
producer agree with the source audit; no mathematical correction was required.
I suggested saying that the target corner is *isomorphic to*
`(S,q_i,1−i)`, itself a direct summand of the unprojected shifted curve motive.
The parent incorporated this wording, and I reread the resulting file, SHA256
`d3a569194adcaa6f6d407712049b2ed31b89d5f21ef0bfabfa32d4828e9b78aa`.
The initial reviewed version had SHA256
`43a99ef79aa4a14a360469639e0130808634a033c4d0e8b40930092cdabbbd3f`.
Both retain the native-source, mixed-Hodge, coefficient and non-universal guards.
