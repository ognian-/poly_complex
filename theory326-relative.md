# Theory326 — an explicit relative/log homotopy and its exact weight obstruction

Baseline `784353b46c6bdc5e56673657d648206b800d9fcd`; blind packet frozen first.
Native receiver: the same `(P1_Q,{0,infinity})` relative cone and the separate
ordinary-log input from Theory325. These are local algebraic derivations with
exact companions, not a new source theorem or a standing categorical solution.
`automatic_promotions=0`.

## 1. What can be repaired, and in which filtered category?

Theory325's failure of strict module-algebra compatibility has an explicit
first chain-homotopy correction. It preserves Hodge F and the decalage weight
filtration, and an endpoint-equivariant choice respects the finite Betti/de
Rham Tate comparison. But **no first correction preserving the inherited
complex-weight W exists**. Consequently no higher coherent enhancement with
these same unary/binary data and W-preserving homotopies can begin. This is a
new scoped obstruction, not an assertion that every changed model is impossible.

The construction below is only the first compatibility homotopy. It does not
pretend that exhibiting one homotopy supplies every higher module-algebra
coherence or a multiplicative singular-Betti comparison.

## 2. Actual finite inputs and the compatibility defect

The retained relative DGA B has generators e,c0,ci,v in degrees 0,1,1,2,

    de=c0+ci, dc0=dci=dv=0,
    e*e=e, c0*e=c0, ci*e=ci, e*v=v, v*e=v,                      (1)

with all other products zero. The increasing complex-weight levels are
`W(e)=W(v)=0,W(c0)=W(ci)=-1`; the decreasing Hodge levels are
`F(e)=F(c0)=F(ci)=0,F(v)=1`. The external log DGA is `Lambda(ell)`,
`dell=0`, with `|ell|=1,F(ell)=1,W(ell)=1`. Its right module action is

    c0*ell=v, ci*ell=-v, e*ell=v*ell=0.                          (2)

The ell weight here is complex-weight 1, giving cohomological weight 2.
It is not a compact-support class or an ordinary chart form in the old
relative cone. Equation (2) is already a genuine right DG-module action;
what fails is compatibility with B's **internal left multiplication**.

On `B tensor B tensor Lambda(ell)` define the degree-zero defect

    Delta(a,b,ell)=(a*b)*ell-a*(b*ell), Delta(a,b,1)=0.           (3)

Its only nonzero values on basis inputs with ell are

    Delta(e,c0,ell)=-v, Delta(e,ci,ell)=v,
    Delta(c0,e,ell)=v, Delta(ci,e,ell)=-v.                       (4)

All degrees and signs in the homotopy below refer to this three-factor
complex. Fixing ell and calling the result merely a degree-one map of the
two-factor complex would obscure the differential convention.

## 3. Complete unit-log-normalized first-homotopy family and endpoint symmetry

For t in Q define a degree-minus-one map H_t, zero on the unit-log input and
on every ell input except

    H_t(c0,c0,ell)=t*v,
    H_t(c0,ci,ell)=-(1+t)*v,
    H_t(ci,c0,ell)=-(1+t)*v,
    H_t(ci,ci,ell)=(2+t)*v.                                   (5)

It satisfies the literal chain homotopy equation

    d H_t + H_t d_tensor = Delta,                              (6)
    H_t d_tensor(a,b,ell)
      =H_t(da,b,ell)+(-1)^|a| H_t(a,db,ell).

Proof: dH_t=0. On `(e,c0,ell)` the two column entries in (5) sum to -v;
on `(e,ci,ell)` they sum to v. On `(c0,e,ell)`, the differential sign
is -1 and the first row sums to -v, giving v. The second row sums to v,
giving -v on `(ci,e,ell)`. Every other basis value on both sides is zero.
This proves (6) on the entire finite complex, not only on cocycles.

The family is complete among F-preserving homogeneous first homotopies
**normalized by H(a,b,1)=0**. This normalization is essential: the degree/F
argument below concerns the ell summand and does not classify freely chosen
homotopies on the log-unit summand.
Indeed on an ell input H must raise the sum of the B-input F-levels by at
least one. Degree considerations then permit only an output multiple of v
when both B inputs are degree-one boundary generators. Write their 2 by 2
coefficient matrix as M. Equation (6) says that both row sums and both column
sums are `(-1,1)`. The four elementary equations have exactly the one-parameter
solution (5). No omitted basis slot can contribute under these degree/F guards.

The actual endpoint-exchange automorphism `z -> 1/z` acts on this finite
receiver by

    sigma(e)=e, sigma(c0)=ci, sigma(ci)=c0, sigma(v)=v,
    sigma(ell)=-ell.                                           (7)

It preserves the product, differential and right action. The top class v is
fixed because this is a holomorphic degree-one self-map of the oriented
sphere; the log form changes sign. Equivariance of (5) requires
`t=-(2+t)`, hence selects the unique value t=-1 within this normalized family:

    H(c0,c0,ell)=-v, H(ci,ci,ell)=v,
    H(c0,ci,ell)=H(ci,c0,ell)=0.                              (8)

Thus the displayed correction is not selected solely by a convenient gauge.
Its endpoint naturality is a direct finite-model consequence of the actual
inversion automorphism. Arbitrary geometric gauge naturality is not inferred.

## 4. A strict inherited-W obstruction, and an explicit change of filtration

Every potentially nonzero correction in (5) has input complex weight
`-1-1+1=-1` and output weight 0. Thus it raises inherited W by one. More
strongly, **there is no degree-minus-one W-preserving homotopy at all**, even
if the F requirement is dropped. Evaluate (6) at `(e,c0,ell)`:

- A possible H(e,c0,ell) has degree one, so is a combination of c0 and ci;
  its differential is zero.
- The only differential input is `(c0+ci,c0,ell)`, of complex weight -1
  and total degree three. Its H-image would have degree two. But
  `W_-1 B^2=0`, so W-preservation forces that image to zero.
- Hence the left side is zero, whereas (4) is -v, a nonzero chain element.

This is an exact first-stage obstruction. Higher corrections cannot cure a
failed first homotopy equation while keeping these operations and the same
W-preservation requirement. Enlarging the receiver, altering its filtrations,
or changing its product/action is a new typed construction question.

There is a useful, honest alternative filtration, without rewriting inherited
evidence. For an increasing complex filtration define

    Dec(W)_p B^n = {x in W_(p-n) B^n :
                                  dx in W_(p-n-1) B^(n+1)}.         (9)

Here d lowers W by one on its only nonzero component, so (9) has levels

    DecW(e)=DecW(c0)=DecW(ci)=0, DecW(v)=2, DecW(ell)=2.             (10)

The same applies to the tensor products: their differential also lowers
complex W by one. Now (5) preserves DecW because the relevant input and
output both have level 2. It preserves F as already proved. This is an
explicit F/DecW-compatible homotopy, not an inherited-F/W homotopy. It retains
the diagonal pair and does not retract B to a cohomology skeleton. The old
`GrW_0` obstruction and nonzero weight spectral-sequence differential remain
unchanged facts; decalage is declared, not retroactively substituted for W.

## 5. Native module receiver and finite Betti compatibility

The geometric compact-support kernel
`K=RΓ(Omega_P1(log{0,infinity})(-{0,infinity}))` is a nonunital DGA and a
right module over the ordinary log algebra. At that native sheaf/Cech level,
the products are actually compatible: multiplication by dlog z is ordinary
wedge multiplication on the right, and the compact-support twist remains.
Theory325's `P_q|K` is a strict map of right `Lambda(ell)`-modules to B.
Its chain quasi-isomorphism does not make it a strict algebra map, and the
naively induced W on K is not the mixed relative W comparison. This explains
why that valid geometric action does not contradict Section 4.

At the finite Betti/de Rham level keep the actual relative path normalization
and the positively oriented loop/sphere periods. Writing tau=2*pi*i,

    e_B -> e_dR, c0_B -> c0_dR, ci_B -> ci_dR,
    v_B -> tau^-1 v_dR, ell_B -> tau^-1 ell_dR.                    (11)

These maps respect (1), (2), and every H_t in (5): each nonzero correction
contains one log generator on the input and one top generator on the output,
so both sides of (11) have exactly one tau^-1. This is a constructed
compatibility of the finite enhanced diagrams with the existing native
chain comparison and actual Tate normalization. No rational replacement of
tau, full multiplicative singular-Betti map, E-infinity enhancement, or
all-arity module-algebra transfer is asserted. In particular the chain
comparison's existence must not be renamed as the missing multiplicative
comparison.

The relative/log class remains nonzero and independent of Cech gauge in
cohomology: `u_q=(1-q)c0-q ci` satisfies `u_q*ell=v` and
`u_q-u_p=(p-q)de`. Neither fact solves Section 4's chain-level filtered
compatibility problem. The exact receiver retains both the useful positive
homotopy and the stronger negative filtered result.

## 6. Checks, authority and reopening

The shared `apoly/theory326_hodge.py` relative mode checks (6) on all 16 B
generator pairs, degree/F/DecW bounds, W amplitude one, endpoint symmetry,
and finite Tate scaling. The tests also evaluate several rational members of
the complete unit-log-normalized family and preserve the explicit W counterexample. Unknown
period/filtration labels, invented strict comparison labels, injected
promotion fields, and noncanonical rational parameters reject. The written
classification and impossibility proof are not inferred from sampled t's.

No native off-diagonal response, same-carrier categorical reconstruction,
nonlinear moment correspondence, or broad benchmark discharge follows. The
strongest next construction is a genuinely higher compatible module-algebra
comparison with an explicitly chosen filtered receiver: either a new
W-enhanced geometric model and native comparison, or a declared DecW/weight-
amplitude framework with higher coherence and its Betti realization. Keeping
the old product/action and requesting an inherited-W-preserving first
homotopy is now rejected by an exact witness, not by bounded search failure.
