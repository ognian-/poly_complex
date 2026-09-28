# Theory314 — independent DB path/cone transfer and corrected Bernoulli indices

This post-blind source reconstruction is separate from the noncommutative
Theory313/314 Hom client. The mirror was read-only. Source:
`../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex`, SHA256
`a368975a6001ae521380c9bb2813280d2116621dfe54e86220a1f04a6ec3103c`.
Read the explicit contraction at639–654, statement at659–674 and complete
recursive proof at678–742. `automatic_promotions=0`.

## Receiver and exact contraction

Use the rational scalar interval shadow of the source path model,
Omega=Q[t,dt], with d(t)=dt, dt^2=0. The finite cone receiver C has basis
e0,e1 in degree0 and u in degree1, d(e0)=-u, d(e1)=u. Define

    i(e0)=1-t, i(e1)=t, i(u)=dt;
    p(f)=(f(0),f(1)), p(g dt)=integral_0^1 g;
    eta(f)=0, eta(g dt)=t integral_0^1 g-integral_0^t g.

Then p i=id, d eta+eta d=ip-id, eta^2=p eta=eta i=0. For a polynomial f,
eta(df)=t(f(1)-f(0))-(f(t)-f(0))=ip(f)-f. For g dt, differentiating eta
gives (integral g-g)dt=ip(gdt)-gdt. The other identities follow because eta
outputs a degree-zero polynomial vanishing at both endpoints. These proofs
hold in the whole polynomial algebra; no polynomial-degree truncation is
used. The 18 monomial checks through degree8 are independent controls.

This is a rational scalar cochain realization of the explicit contraction,
not a supplied arbitrary mixed-Hodge diagram, a geometric variety, or a
filtration-preserving rational/complex splitting. Ext groups of MHS and
the full DB comparison remain outside this receiver.

## Two separate indexing corrections, independently derived

The source gives b2(t)=(t^2-t)/2 at701. Its recurrence at729 is

    bk(t)=t integral_0^1 b(k-1)-integral_0^t b(k-1).        (1)

Let B^-_k be Bernoulli numbers with B^-_1=-1/2. The polynomial formula at692
is consistent with (1):

    bk(t)=(-1)^k/k! sum_(s=0)^(k-1) binom(k,s) B^-_s t^(k-s).

The Bernoulli recurrence proves integral_0^1 B_k(t)=0 for k>=1. Subtracting
its constant term therefore yields the corrected identity

    integral_0^1 bk = (-1)^(k+1) B^-_k/k!.               (2)

The printed source740 has B^-_(k+1), not B^-_k. Already at k=2 it predicts
zero while direct integration gives -1/12. This is an exact source defect.

There is a second shift in the operation coefficient. A k-ary vertex uses
one degree-zero lift of a (k-1)-ary subtree. The source's own formula704–710
therefore contains b(k-1), not bk. Thus its source-convention operation
coefficient in the scalar receiver is

    integral b(k-1)=(-1)^k B^-_(k-1)/(k-1)!, k>=3.       (3)

The printed663 instead uses (-1)^(k+1) B^-_(k+1)/k!, giving -1/180 at k=3
instead of -1/12. The code rebuilds the p-kernel recursion independently,
including the tensor sign for eta p_r of degree1-r, and checks (3) against
every basis tuple in arities3–5. The source's epsilon/binomial expression
for e_k matches those351 checks. This proves the stated correction in this
receiver; it is not a claim to have issued a full-paper erratum or checked
every source quantifier. Eight polynomial identities b2 through b9 are
also checked separately against the Bernoulli recurrence.

## Explicit sign transport to the native interval

The scalar path cdga is commutative. Set h=-eta, so dh+hd=1-ip. Construct
the native shifted transfer recursively with vertices

    T(A,B)=(-1)^|A| A B,

using i at leaves, h at internal edges and p at the root. The resulting
operations have b1=-d on |sx|=|x|-1. If m_n^src denotes the source's
unshifted p-kernel convention, the exact conversion for n>=2 is

    b_n(sx1,...,sxn)
      =(-1)^(n+sum_(j=1)^n (n-j)|xj|) s m_n^src(x1,...,xn). (4)

To prove (4), compare one split i+j=n of the two recursions. Its source
tensor sign is (i+1)+(1-j) sum_left |x|. The native left-lift degree is
sum_left |x|-i+1; each nonleaf lift also changes eta to -eta. The exponent
difference telescopes to (4). The constants satisfy c1=0 and c_n=n mod2
for n>=2. In particular a sign rule inferred solely from n=3 can be wrong
at n=5; that hostile is retained.

The native values are

    b3(e0,u,u)=u/12,
    b4(e0,u,u,u)=0,
    b5(e0,u,u,u,u)=-u/720.

Theory290's unshifted m3(e0,u,u)=-u/12 is compatible: its native convention
has b3=(-1)^|middle| m3. The new code agrees with every existing Theory292
interval basis operation in arities1–5, after explicit identification of
e0,e1,u. That comparison is justified by the changed source/sign dependency;
unrelated triangles/gluing results are not replayed.

All363 interval coderivation-square equations through arity5 and all1278
shifted shuffle equations vanish exactly. The 360 source/native sign
comparisons and351 corrected source-formula comparisons are separately
counted. Replacing b3's coefficient by the printed value scales it by1/15
and breaks an actual arity-three identity. Floats, Booleans, invalid basis
indices and inhomogeneous lifts are rejected.

This constructs a bounded commutative C-infinity receiver with nonzero
differential and a certified source-to-native sign bridge. It does not give
integral transfer, mixed-Hodge formality, a DB-to-relative-cyclic map at all
Hochschild lengths, or an algebraic cycle producer. The next useful step is
a genuinely filtered same-object comparison with supplied admissible
contractions, not relabelling the 14D noncommutative client.
