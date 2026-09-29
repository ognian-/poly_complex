# Theory318 — terminating higher projection and an unfiltered geometric square

These are two distinct advances of Theory317's comparison problem. Neither
asserts the unresolved full rational/complex W/F/DB comparison, nor identifies
the coefficient CDGA with the noncommutative S,T receiver.

## 1. The singular projection has a complete, finite higher correction

Use the actual CDGA A=Q[x]/x³ tensor Lambda(y), |x|=2,|y|=1,dy=x,
and H=Lambda(v), |v|=5. Let p1 retain only1 and x²y, identifying x²y with v.
Set p2(x,x²)=p2(x²,x)=v and p2=0 on all other basis pairs. Put pn=0
for n>=3. This is a strictly unital A-infinity quasi-isomorphism A→H,
not merely the arity-two jet previously supplied. Its first component has
rank2 and cannot be strictly inverted on A. The strict inclusion i(v)=x²y
obeys p1 i=id and p2(i(-),i(-))=0, so p i is the strict identity morphism.
The inherited chain SDR remains; no full A-infinity homotopy i p~id is
claimed to have been produced here.

Fix the unshifted convention

 sum_(r+s+t=n) (-1)^(r+st) p_(r+1+t)(1^r,m_s,1^t)
 =sum_(i1+...+ik=n) (-1)^(sum_(j)(k-j)(ij-1))
                     m'_k(p_i1,...,p_ik),                 (1)

with the usual Koszul signs when maps pass preceding inputs. In arity2 this
is exactly the inherited equation

    p2(da,b)+(-1)^|a|p2(a,db)=p1(ab)-p1(a)p1(b).

In arity3 the new condition (p3=0) is

    p2(ab,c)-p2(a,bc)
      =(-1)^|a|p1(a)p2(b,c)-p2(a,b)p1(c).                (2)

For inputs in the augmentation ideal, the right side is zero because any
nonzero positive-degree p1 and every nonzero p2 land in Qv, whose square is
zero. On the left the only nonzero case is (x,x,x); its two terms are v and
v and cancel. If a unit occurs, strict unitality proves(2) directly. Thus
(2) holds universally by trilinearity, not by extrapolation from a sample.

In arity4 the only possible surviving term is a signed product p2*p2,
which vanishes since v²=0. In every arity>=5 neither side can contain any
nonzero component: m_s and m'_s vanish outside arities1,2, and pn vanishes
outside1,2. This proves all equations. The inherited arity1/2 and SDR proof
therefore complete the theorem. The maps preserve split W/F with
(W,F)(x)=(W,F)(y)=(2,1), (W,F)(v)=(6,3).

The service checks every basis pair/triple and the only arity4 expression,
plus explicit higher-component support. A modified coefficient k*p2 can
pass only for k=1: the input(y,x²) forces that value. Omitting p2 fails even
though p1 is a chain quasi-isomorphism. This supplies a useful positive
terminating comparison; it is not a statement that arbitrary SDRs terminate.

## 2. A geometric homotopy after forgetting W and F

Let K be Theory317's free CDGA on X,C,a,b, with da=X³ and db=C²-XC.
The actual projective bundle Z=P_quot(O+O(1))/CP² has H³(Z;C)=H⁵(Z;C)=0.
Choose a smooth triangulation and the standard common piecewise-smooth
de Rham CDGA B. Rational PL forms tensored with C and smooth complex forms
map to B by the standard de Rham comparison. These comparison maps and their
cohomology identification are source premises, not outputs of a finite test.

The rational PL map and complex curvature map of Theory317 thus give f,g:K_C→B
with the same marked degree2 classes. They are CDGA-homotopic after forgetting
W/F. Here is an explicit choice-parametric construction, which supplies the
previously missing unfiltered comparison rather than merely matching ranks.

Choose degree1 kappa_X,kappa_C with d kappa_X=g(X)-f(X), similarly for C.
Use coefficient-first dt notation and define

    H(X)=f(X)+t(g(X)-f(X))-kappa_X dt,                 (3)

and likewise H(C). They are closed with the prescribed endpoints.
For b, write H(C)^2-H(X)H(C)=R(t)+U(t)dt. Closedness gives dU=-R'.
Every R(t) is exact, since the interpolated degree2 classes are constant
and satisfy the relation. Choose polynomial beta(t) with d beta=R and
endpoints beta(0)=f(b), beta(1)=g(b): an arbitrary coefficientwise primitive
can be corrected by linear interpolation of its closed endpoint errors.
Then U+beta' is closed. Since H³(B)=0, choose polynomial eta(t) of degree2
with d eta=U+beta'. Setting H(b)=beta+eta dt solves D H(b)=H(db), since
D beta=d beta-beta' dt. The same argument for H(X)^3 uses H⁵(B)=0
and constructs H(a). Freeness of K extends these generator assignments to
a CDGA homotopy. This proof keeps all primitive choices visible.

The homotopy gives a homotopy-commuting rational/complex geometric comparison
after scalar extension and forgetting filtrations. It is not F-filtered:
the inherited strict-real obstruction forbids promoting this particular
real endpoint with fixed curvatures to that claim. Nor have we proved a
weight-strict comparison or its DB/relative-cyclic endpoint compatibility.
The absent filtered lifts are the residual, not missing unfiltered formality.

## 3. Source and scope

The geometric premise is the same PL/smooth de Rham comparison used and
scoped in Theory317. The read-only 2609.21034 source, Definition mhc-defi
and its MHD section, requires W-compatible comparison arrows and strictness
on associated graded pieces. An unfiltered homotopy does not satisfy those
requirements automatically. Its warning that ordinary smooth-projective
formality need not imply mixed Hodge formality is an essential hostile guard.
The all-arity coefficient theorem in section1 is receiver-local mathematics;
no source theorem about that explicit projection is imported.

Automatic promotions=0. The executable interface implements section1 only;
section2 is a written construction requiring the named geometric maps and
chosen primitives, not a fabricated global analytic routine.
