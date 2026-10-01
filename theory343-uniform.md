# Theory343 — intrinsic module transport and the unchosen section torsor

Baseline `384ff2f444a2b35aecf5aff5aaba4991aaaea181`; prospective foundation
`f15b1c50c`. This is a new finite ordinary-module theorem, not a rewrite of
Theory342 or a completed/solid extension. Its polynomial arithmetic and Smith
classifier are necessary unchanged inputs from `theory342-uniform.md`.

## Actual commuting squares

Let R=F_ell[x]/x^B and D:R^n->R^m be any finite presentation. Supply actual
R-linear isomorphisms T:R^n->R^n and P:R^m->R^m and D' satisfying D'T=PD.
Both inverse identities are part of the receiver. Then T restricts to a
kernel isomorphism, P restricts to an image isomorphism, and

    [v] in coker D -> [Pv] in coker D'

is a well-defined R-linear isomorphism: changing v by Du changes Pv by D'Tu.
The inverse uses P^-1. All three intrinsic cyclic-length profiles and all
x-power ranks are therefore preserved. Equal field dimensions alone do not
supply any of these arrows; a matrix that does not commute with x is excluded.

If s:im D->R^n is a section, its transport is T s P^-1 on im D'. This gives
an actual bijection of section sets and composes strictly for composable
squares. A matrix extension S:R^m->R^n realizes s precisely when DSD=D.
The transported extension is TS P^-1. Neither this law nor the chosen Smith
algorithm asserts that separately computed Smith sections are equal.

## A native torsor action, not merely a parameter count

For a split image, two sections differ by exactly Hom_R(im D,ker D). Given
one extension S, put E=DS; E is a projection onto im D. Every section
difference h extends to H=hE on R^m, satisfying DH=0 and HE=H. Conversely
these two equations describe exactly such differences, without counting
arbitrary changes off the image. Thus S+H restricts to another section.

There is an actual automorphism of the presentation realizing every shift:

    T_H=I+HD,       T_H^-1=I-HD,       DT_H=D.

Indeed (HD)^2=H(DH)D=0. For every section s, T_H s-s=h, not just for the
chosen s. Hence if h is nonzero, no section is fixed by T_H. A natural
section under all these presentation automorphisms is impossible whenever
Hom_R(im D,ker D) is nonzero. This is an all-sections equivariance obstruction
within the stated category, not a rejection of every more restricted category.

The supplied witness has R=F3[x]/x², D=[1,0], h(1)=(0,x), and
T_H=[[1,0],[x,1]]. Its nine image sections form a genuine affine R torsor;
T_H translates each by nonzero h. Ordinary image/kernel/cokernel fingerprints
are unchanged, while the chosen section changes. The integral lift to a
native automorphism strengthens the old numerical section count.

## Truncation is not an isomorphism

Reduction R_B->R_b preserves matrix identities and sends a chosen matrix
section satisfying DSD=D to a section of the reduced image. The converse
fails. D=[x] over F3[x]/x² has nonzero image and no module-linear section;
after reduction to F3 it is zero, with zero image and its unique section.
That reduced section cannot imply a section of the original image. Kernel
and image formation do not silently commute with this nonflat base change.
For tensoring a presentation, coker does base change by right exactness, but
the image/kernel and ambient reconstruction data still need their own maps.
No inverse tower or infinite-tail realization is produced.

## Search-prompted pointed square-zero realization

The frozen Q3 source query returned the exact older declarations P1865 and
P1866 (Theory118), building and recovering pointed square-zero coefficients.
Root read those declarations before adding the following native adapter. The
transport proof above had already been constructed: this is source-prompted
composition, not a search-first proof of the transport theorem or a novel
general theorem about square-zero extensions.

For a commutative R and an R-module M, write A(M)=R plus M, with
`(r,v)(s,w)=(rs,r*w+s*v)`. Retain both the base inclusion and augmentation.
Every R-linear f induces the pointed R-algebra map `(r,v)->(r,f(v))`;
expanding the two products proves multiplicativity, and identities and
compositions are preserved. Therefore the actual module square D'T=PD
lifts to an actual commuting square of pointed square-zero algebras. The
augmentation ideal recovers the module and its original map, without losing
the x-action, kernel or occurrence data.

When D splits onto its image, its image algebra is R plus im(D), NOT all of
R plus R^m. Pointed R-algebra sections over and under R correspond exactly
to the R-linear image sections: augmentation fixes their second component,
and multiplication by `(r,0)` forces R-linearity. The native automorphism
I+HD lifts to an algebra automorphism and carries the same nonzero torsor
translation. Thus the absence of an automorphism-invariant module section
becomes the absence of such a pointed algebra section. Forgetting the
augmentation or replacing the image by the ambient target changes the
problem. The new receiver computes actual polynomial maps and tests their
products, but does not silently bind historical atlas records to current
ports, or identify ordinary algebras with solid/completed coefficients.

## Receiver and authority

`PrincipalPartTransportInput -> NativePrincipalPartTransport` has modes
isomorphism-transport, section-torsor, truncation-separator and square-zero-lift. It checks
all polynomial actions, both inverse identities, the actual square, Smith
profiles, transported section and the entire kernel-translation data.
Operational bounds are prime ell<=31, 1<=B<=4 and 1<=m,n<=4. The written
theorem is unrestricted for finite presentations over the stated R.

Exact tests include all 256 two-by-two presentations over F2[x]/x² under a
fixed nonidentity isomorphism, independent enumeration of all four sections
of the F2 split witness, transport composition, zero image, false inverses,
false squares, malformed coefficients, torsor and truncation guards.
Computations, this argument and selective algebraic Lean kernels have distinct
authority. No canonical selector, continuous section, arbitrary ring Smith
theorem, Hodge class or benchmark discharge is claimed. Automatic promotions
remain zero; preserve the full torsor and actual map square in any fold.
