# Theory268 — pinned semistable-source challenge

Fresh source/orthogonal skeptical review, advisory only. The blind packet was
frozen first at SHA-256
`aaca0f916535e2cb3fcef96907099e0fb77f2c83e6d530ab265beab84bd9e9d7`.
`automatic_promotions=0`. The corpus mirror was read only: no archive was
downloaded, unpacked again, edited or managed.

## Exact primary-source scope

Adiprasito–Liu–Temkin, *Semistable reduction in characteristic 0*,
arXiv:1810.03131v2, is the single new mathematical source inspected.
The [official version page](https://arxiv.org/abs/1810.03131v2) confirms v2
dated 17 June 2019. Mathematical reading used the existing mirrored TeX,
not a fresh download. Its SHA-256 is
`b755818238494fce853dd079bf79ec1fe9656ecde0b4dabcc0e2da51b5bc62b7`;
the archived source has SHA-256
`a170606519a134faa6e46c2d98df3bf42fb4d7ed6e64a5bd9c60111ef43ed8ce`.

The exact TeX anchors are:

- Lines 190–209, definition `def:semistable`: lattice surjectivity and
  regular cones distinguish weak semistability from semistability;
  a convex piecewise-linear function certifies projective subdivision.
- Line 333, the remark in “Canonical subdivisions”: individually projective
  cell subdivisions do not by themselves ensure projectivity globally;
  compatible height functions are required.
- Lines 791–805, theorem `liftth` and its proof: quasi-local fan constructions
  lift through compatible charts and étale descent. Arbitrary unrelated
  local modifications are not such input.
- Lines 829–845, “Semistable morphisms” and theorem `semistableth`: regularity,
  saturated monoidal structure and log smoothness give local reduced-product
  equations. The general construction may alter the base.
- Lines 857–884, theorem `mainapp` and following discussion: the global
  characteristic-zero theorem permits stack-theoretic base modification;
  making the base change projective as a scheme can require an alteration.

These foundations are source-scoped. They neither compute this octic's fan
nor prove a particular higher-cycle boundary nonzero.

## Receiver-local challenge and resolution

The proposed quotient has lattice
`Z^4 + (1/m)(1,-1,-1,-1)Z`, not the standard lattice. Its base character is
`(1,0,0,1)`, not a freely chosen height. Both must remain fixed. The explicit
unimodular fan and its character pairings meet the source's regularity and
reduced-product tests; this is an independent calculation recorded in
`theory268-hodge-independent-review.md`, not an application that hides a new
base alteration.

The project's particular support function is stronger than a generic
existence citation: standard-ray heights are zero and
`h(v_k)=-k(m-k)`. Its integral supporting forms and exact inequalities prove
projectivity of the whole quotient fan. Since its divisor is supported only
over the two closed quotient sections, extend the local Cartier divisors by
zero and add them. That supplies a global relatively ample line bundle on
the glued local modification. Merely saying that projectivity is local on
the target would omit this required compatibility data.

For the actual octic, pull back that one construction through the explicit
common étale chart on `x1=1`, `x4!=0`, `x0*x3!=0`. This is a real gluing
mechanism covering the sixteen line interiors, including simple zeros of
`1+eta^8`; it is not an inference from sixteen formally similar germs.

## Guards, hostile tests and non-claims

Retain characteristic zero, integer `m>=1`, the named ramified `R` base,
the strict rather than total transform, and `C,C'` without a common zero.
At `C=eta^2`, the `R` chart is singular at
`u=v=a=b=eta=0`; freezing eta at a simple zero would also give the wrong
smoothness test. Discarding the quotient lattice or replacing character
height by a geometric dimension falsifies the claimed certificate.

The general source theorem does not justify “no further ramification” for
this family; the explicit construction does, on its stated open only.
The eight endpoint charts, a global projective octic model through them,
the transported joined cycle, and contraction-kernel survival remain open.
Semistable reduction alone supplies no nonvanishing theorem and discharges
none of the three standing Hodge hard obligations.
