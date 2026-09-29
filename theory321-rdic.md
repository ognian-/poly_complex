# Theory321 — actual trace relations, singular adjoints, and harmonic transmission spectrum

Baseline `fcf101acfacfe528f40b330af5794ca3fd3308a5`. The strict blind
`theory321-blind-rdic.md` was frozen before this construction. Automatic
promotions = 0. This packet supplies a necessary-and-sufficient relation
criterion in one named analytic receiver, its actual adjoint boundary
conditions, and an explicitly selfadjoint reducing harmonic spectral family.
It does not compute the full singular total spectrum or discharge a standing
benchmark. No external source theorem is invoked.

## 1. Fixed analytic receiver and actual trace images

Retain Theory320's literal matrices

    J=[[-1,1,-1],[-1,-3,3],[2,0,0],[-1,1,-1]],
    S=[[-1,0,0,1]], SJ=0,
    P0=vv*/2, v=(0,1,1), P1=hh*/38, h=(3,2,4,3),
    Q0=I-P0.

The coefficient fibre is the nonzero finite Hilbert space `F=pM_n(C)`, with
an actual orthogonal projection p and the fixed standard matrix Hilbert norm.
Its complex dimension is `m=rank(p)*n`; its normalized coefficient projection
trace is `rank(p)/n`. Neither is the dimension or module trace of the spatial
Hilbert space. All finite cochain and boundary spaces below are tensored with
F; displayed dimensions refer to cochain coordinates before that tensor.
Only the constant right `M_n(C)` action is asserted.

Put `I_-=(-1,0)`, `I_+=(0,1)`, with increasing-x orientation on both.
The cochain dimensions are `(3,4,1)`. On the left let `d0=0,d1=S` and all
connections be ordinary derivatives. On the right let

    d0=wJ, d1=S, nabla0=partial_x+(w'/w)Q0,
    nabla1=nabla2=partial_x,
    w=c*x^a or c*exp(-1/x^a), c>0, a>0.

All derivatives have maximal distributional domains. Vertical d is bounded,
preserves those domains and obeys `nabla d=d nabla`. The total differential is

    D_n(a,b)=(d_n a, (-1)^n nabla_n a+d_(n-1)b),

where only the zero-form a has a derivative-domain condition and b is any
L2 one-form. There are no zero-forms outside degrees 0,1,2.

For the right Q0 part write `L_w u=u'+(w'/w)u=f` and `r(u)=(wu)(0)`.
Here `wu` is H1 because `(wu)'=wf`, so r is graph-continuous. Nonzero r
occurs precisely when `w^-1` belongs to L2 near zero: necessity follows
from continuity of wu and sufficiency from a cutoff of `r/w`. Thus r has
arbitrary Q0 values for power `0<a<1/2` and is automatically zero for power
`a>=1/2` and every displayed flat weight. For r=0,

    u(x)=w(x)^-1 integral_0^x w(t)f(t)dt,
    |u(x)| <= sqrt(x) ||f||_L2(0,x) ->0.                 (1)

The latter uses monotonicity of the specified weights. The right degree-zero
trace is `gamma_+^0(u)=(P0u)(0)+r(Q0u)`; all other traces are ordinary.
Consequently the actual trace-image complexes are

    V_-^0=C^3,       V_-^1=C^4, V_-^2=C,
    V_+^0=C^3       in the subcritical power case,
    V_+^0=P0 C^3    otherwise,
    V_+^1=C^4,      V_+^2=C.

The boundary arrows are `B_-^0=0`, `B_+^0=J` restricted to `V_+^0`, and
`B_-^1=B_+^1=S`. Indeed `(wJu)(0)=Jr(u)`; no extra amplitude c belongs in
the boundary arrow. Every actual trace is attained by a section supported
near the interface: use ordinary cutoff sections in regular channels and
`r/w` times a cutoff in available residue channels. Thus the combined
trace map is onto `V_-^q direct-sum V_+^q`, with outer traces independently
prescribable. This surjectivity is essential for the necessity statement below.

## 2. Complete classification inside the supplied finite-relation schema

Choose any complex-linear subspace
`R^q subset V_-^q direct-sum V_+^q` and impose

    (gamma_-^q(a_-),gamma_+^q(a_+)) in R^q tensor F.     (2)

There are no outer endpoint restrictions. All finite relations are closed;
no graph presentation or invertibility is assumed. Let
`B^q=B_-^q direct-sum B_+^q` on the actual trace images.

**Relation theorem.** These domains give a closed densely defined total
Hilbert complex if and only if

    B^q R^q subset R^(q+1), q=0,1.                    (3)

Here “if and only if” concerns differential-domain invariance for exactly the
trace-defined family (2), not arbitrary closed extensions or other weights.

Proof of closedness and density independently of (3): boundedness of d gives

    ||(a,b)||+||D(a,b)|| equivalent to ||a||+||nabla a||+||b||,

because `nabla a=(-1)^n((D(a,b))_one-form-d b)`. Maximal covariant derivatives
are closed by passage to distributions on compact subsets where coefficients
are bounded. A finite closed relation in continuous trace coordinates pulls
back to a graph-closed domain. Smooth sections compactly supported in the
open strata are dense in L2 and obey the zero trace relation. They also form
an invariant core before graph closure, so the resulting extension contains
the minimal cut complex and is contained in the maximal cut extension.

For sufficiency, `d a` belongs to the next maximal domain by parallelism and
its trace is `B gamma(a)`, which satisfies (2) by (3). No condition on the
one-form component is needed. The mixed terms in D squared cancel as
`(-1)^(n+1)nabla d a+(-1)^n d nabla a=0`; the other terms vanish by d squared.
For necessity, take an arbitrary boundary vector in R, realize it by a
maximal-domain a supported near zero, and set b=0. If D preserves the next
domain, its zero-form d a has trace B times that arbitrary vector in the next
relation. Since F is nonzero, testing one fixed nonzero coefficient vector
proves (3) in the displayed cochain coordinates.

The exact receiver takes an independent rational column basis `L_q` of each
complexified relation. It verifies actual-image membership and

    rank([L_(q+1), B^q L_q])=rank(L_(q+1)),

and produces the exact transition matrix `C_q` with
`L_(q+1) C_q=B^q L_q`. Zero relations are allowed. Canonical column-space
encodings make the relation digest independent of the supplied basis.
The rational service is a bounded implementation of the complex-linear
theorem, not a recognizer of every possible complex coefficient input.

Sharp scope separator: in a supercritical/flat regime identity matching
intersects the actual traces in
`R^0={(z,z):z in P0 C^3}`; with ordinary identity matching in degrees 1,2,
(3) holds. The full ambient identity matrix fails `J I=I 0`. No arbitrary
left Q0 data are transported: they are excluded. In the subcritical regime,
unrestricted identity matching has `R^0={(z,z):z in C^3}` and fails (3):
`z=e1` gives boundary image `(0,Je1)` outside the next identity relation.
This is a new executable actual-relation receiver, not a retroactive change
to the Theory320 full-ambient-map service.

## 3. Actual singular adjoint and the signed boundary annihilator

On the singular right Q0 channel the formal adjoint is

    M_w v=-v'+(w'/w)v=g,
    Dom M_max={v in L2: M_w v in L2 distributionally}.

Such v is locally absolutely continuous and, using its regular value at 1,

    v(x)=w(x)[v(1)/w(1)+integral_x^1 g(t)/w(t)dt].     (4)

Since w is increasing, (4) bounds v near zero by
`|v(1)|+||g||_L2`; hence every maximal formal-adjoint section is bounded
there. In the subcritical case `1/w in L2`, so

    s(v)=lim_(x->0) v(x)/w(x)

exists and is graph-continuous: bound the integral by
`||g||_2 ||1/w||_2`, and bound the regular endpoint value by a graph-norm
estimate on `[1/2,1]`. Every s is attained by a cutoff of `w*s`.
Integration by parts on `[epsilon,1]` therefore yields the boundary pairing

    lim_(x->0) <u(x),v(x)>=<r(u),s(v)>               (subcritical).

In the supercritical/flat regimes r=0 for every primal section; (1) and
boundedness from (4) imply this pairing is zero for every u and v in their
respective maximal domains. There is no right-Q0 adjoint boundary coordinate
to constrain in those regimes. In particular one must not impose `s(v)=0`
or even assume s exists there.

Define the right dual trace eta in degree zero by ordinary P0 trace plus
the Q0 value s in the subcritical regime, and by ordinary P0 trace alone
otherwise. Other right degrees and all left degrees use ordinary traces.
The interface contribution to the Green formula is exactly

    <gamma_- a_-,eta_- v_-> - <gamma_+ a_+,eta_+ v_+>. (5)

The fibre Hilbert pairing is the fixed one, not a reweighted completion.
Let `N_q` denote the piecewise covariant derivative with relation R^q.
Its adjoint consists precisely of maximal formal-adjoint sections satisfying

    v_-(-1)=v_+(1)=0,
    (eta_-v_-,-eta_+v_+) in (R^q tensor F)^perp.      (6)

To prove both directions, compactly supported primal tests first force the
distributional formal-adjoint expression into L2. Formula (5), arbitrary
outer trace values, and surjectivity onto R then force (6). Conversely (6)
makes every boundary term vanish, so the formal-adjoint expression represents
the bounded L2 functional defining the adjoint. This proves actual operator
domains, not only formal signs.

For completeness the total adjoint is, for `(c,e)` in the next total degree,

    D_n^*(c,e)=(d_n^*c+(-1)^n N_n^*e, d_(n-1)^*e),
    Dom D_n^*={c arbitrary L2, e in Dom N_n^*}.

Boundedness of d prevents any hidden cancellation from enlarging this domain.
No singular second-order boundary classification is imported.

## 4. A reducing family with non-isometric matching in the fixed metric

Let `rho0,rho1>0` be supplied rational parameters. A particularly simple
invariant family is

    R0=graph(rho0 P0),
    R1=graph(rho1 P1+(I-P1)), R2=graph(I).

It is valid for every weight above, because `J P0=0`, `S P1=0`, and the
remaining S arrow is preserved. The more restrictive supercritical/flat
identity relation in section 2 also supplies the family with unit scales.

The spectral receiver permits still more general invariant relations: it
checks that the orthogonal boundary projection `Pq direct-sum Pq` preserves
Rq for q=0,1, and that its image is exactly

    {(z,rhoq*z): z in im Pq}.                         (7)

These conditions split the full boundary relations orthogonally into the
displayed harmonic part and an arbitrary compatible complement. The same
projections commute with the spatial connections, kill vertical arrows in
both directions (`JP0=0`, `P1J=0`, `SP1=0` and their adjoints), and preserve
the domains. Thus the corresponding P0/P1 harmonic subcomplex is genuinely
reducing for D and D*, not merely a quotient with a suggestive spectrum.
This does not say that every invariant relation has this reducing property.

For either channel its scalar spatial derivative is

    A_rho u=u',
    Dom A_rho={u_- in H1(-1,0),u_+ in H1(0,1):
               u_+(0)=rho*u_-(0)}.

It is closed and dense in the original unweighted L2 norm. Equation (6)
specializes to

    A_rho^*v=-v',
    Dom A_rho^*={piecewise H1 v:
                 v_-(-1)=v_+(1)=0, v_-(0)=rho*v_+(0)}. (8)

When rho differs from one the primal transmission is not an isometry of
the fixed boundary metric; it still gives the closed operator and exact
adjoint above. In particular the adjoint relation uses rho, not `1/rho`
in the displayed orientation.

## 5. Selfadjoint Dirac, complete spectrum and sharp gap

For harmonic vertical degree q=0 or 1 put `epsilon=(-1)^q` and define

    H_(rho,q)(u,v)=(epsilon*A_rho^*v,epsilon*A_rho u),
    Dom H=Dom A_rho direct-sum Dom A_rho^*.

This is selfadjoint: the definition of the Hilbert adjoint, testing the two
coordinates separately, gives `Dom H^*=Dom A_rho** direct-sum Dom A_rho*`
and the same action; closedness and density of A give `A**=A`.
Its graph norm is equivalent to the piecewise H1 norm on both coordinates.
The compact H1-to-L2 embeddings on the two bounded intervals imply compact
resolvent: `(H-i)^-1` is bounded into the graph domain and that domain embeds
compactly in L2. One elementary proof of the embedding uses piecewise linear
interpolation on a mesh: its L2 error is bounded by mesh size times the H1
derivative norm, and the finite-dimensional approximants are compact.
The Hilbert spectral theorem therefore reduces the complete spectrum to
finite-multiplicity eigenvalues, with no finite accumulation point.

Squaring gives `A* A` on zero-forms and `A A*` on one-forms. The zero-form
operator is the actual nonnegative piecewise Laplacian

    -u'',
    u_-'(-1)=u_+'(1)=0,
    u_+(0)=rho*u_-(0), u_-'(0)=rho*u_+'(0),
    u_- and u_+ in H2.                               (9)

The one-form operator has outer Dirichlet conditions, (8)'s value matching,
and `v_+'(0)=rho*v_-'(0)`. These domains follow directly from compositions
of A and A*, not from a guessed Sturm--Liouville boundary law.

At eigenvalue `k^2>0`, outer Neumann conditions in (9) force

    u_-(x)=A cos(k(x+1)), u_+(x)=B cos(k(1-x)).

The two interface equations become

    (B-rho A)cos k=0, (A+rho B)sin k=0.              (10)

Since `rho+1/rho>0`, a nonzero solution exists exactly when `sin k cos k=0`.
Thus `k=j*pi/2`, j=1,2,..., with a one-dimensional scalar eigenspace:

    A=1, B=rho       for j even,
    A=1, B=-1/rho    for j odd.                      (11)

The kernel consists of piecewise constants `(1,rho)` and has dimension one.
There is no kernel of A*: its two constants vanish by the outer conditions.
Each positive zero-form eigenvector u produces the Dirac eigenvectors
`(u,epsilon*A u/k)` and `(u,-epsilon*A u/k)` at eigenvalues k and -k.
Conversely every nonzero Dirac eigenvector yields such a zero-form
eigenvector by squaring. This and compact resolvent prove the full spectrum
on each harmonic receiver:

    spec H_(rho,q)={0} union {+/- j*pi/2:j>=1}.       (12)

Each eigenvalue has complex multiplicity m after tensoring with F. On the
two-channel orthogonal sum the zero and every signed nonzero eigenvalue
have multiplicity `2m`; the squared operator has zero multiplicity `2m`
and each positive eigenvalue multiplicity `4m`. Both channels have the same
spectrum even when rho0 and rho1 differ. All formulas are independent of the
singular weight because the harmonic projections annihilate its connection
term. No change of fibre metric or measure has occurred.

In particular, for z perpendicular to the kernel,

    ||H z|| >= (pi/2)||z||,
    <H^2 z,z> >= (pi^2/4)||z||^2,

on their respective domains, and equality is attained by first modes.
The fixed two equal interval lengths are essential. For unequal lengths
`ell_-,ell_+`, the secular equation becomes
`sin(k ell_-)cos(k ell_+)+rho^2 cos(k ell_-)sin(k ell_+)=0`;
rho-independent formula (12) is not asserted. Likewise coupling harmonic
channels to their complements invalidates this reducing-receiver argument.

An alternate proof preserves the underlying spectral mechanism. Reflect the
right interval and write `U(y)=(u_-(y-1),u_+(1-y))`, `0<y<1`.
At y=0 both components have Neumann conditions. At y=1, (9) says that
U lies in the line spanned by `(1,rho)` and U' is perpendicular to that
line. The constant orthonormal basis

    e_+=(1,rho)/sqrt(1+rho^2),
    e_-=(-rho,1)/sqrt(1+rho^2)

therefore carries `A* A` unitarily onto the orthogonal sum of the ordinary
unit-interval Neumann--Neumann and Neumann--Dirichlet Laplacians. Their
spectra are `(j*pi)^2`, j>=0, and `((j+1/2)*pi)^2`, j>=0. This recovers
the same complete eigenvalue list and explains why rho changes eigenfunctions
but not eigenvalues. The reflection and orthogonal rotation are a unitary
comparison of spectral receivers, not a replacement of the fixed metric or
a claim that the original interface matching is itself isometric.

## 6. Executable checks, hostile boundaries and authority

`apoly/theory321_rdic.py` checks actual projections, literal J/S, fixed
metric/coefficients, lengths/orientation, power/flat parameters, actual trace
membership, independent relation bases, both relation inclusions, and optional
harmonic reduction/matching. It returns canonical relation digests and exact
induced boundary arrows. Its finite mode probe uses only exact values of sin
and cos at multiples of pi/2; the all-mode statement is the written proof,
not numerical sampling. Any explicit extra asserted conclusion rejects.

Hostiles include unrealizable supercritical residues, subcritical unrestricted
identity matching, degree-one relation mismatch, dependent/oversized bases,
wrong amplitude in J, wrong endpoints or lengths, coefficient/trace conflation,
wrong harmonic scale, a harmonic/nonharmonic coupled relation, and wrong total
sign. Basis changes must not change the normalized relation digest.

No total singular RDIC spectrum, full spatial cohomology, general-weight
classification, building action, global rigidity, solid coefficient passage,
perfectoid realization, or benchmark discharge is claimed. The adjoint/domain
and all-mode spectrum have written mathematical authority; the executable
receipt checks their finite hypotheses. Independent analytic review is required
before root integration, and automatic promotions remain zero.

Provenance: the generated `theory321-rdic.json` pins this proof, its tests and
receiver, the frozen blind packet, Theory320's proof and clarification, and
the literal Theory318 matrix primitives. The corpus mirror was not read or
modified for this lane; all analytic arguments above are receiver-local.
