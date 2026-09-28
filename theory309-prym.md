# Theory309 — Boundary Chow corners retract through curves

Authority: a receiver-local deduction from the source-scoped Fourier identities
and the rational Chow identities proved in Theories307–308. It is not a proof
of the classical Hodge conjecture or an octic/Prym comparison.

## The named receiver and grading

Keep the good h=2 Prym family M→B=A¹ of Theory308, Γ=J(C)[2] of order16,
the nontrivial η sector S=[D/Γ] supported over ζ∈B, and its character κ.
D is the disjoint union of two smooth projective elliptic torsors. M is smooth
and proper over B, not asserted proper over C. The corrected Fourier cycles
are rational by Theory307; the exact graph-character identity E=eκ is
Theory308's rational Chow identity, not just equality after realization.

The pinned source is 2609.31604v1, main.tex, sections on relative Chow
correspondences and the definition of G (lines1041–1064,1337–1338).
Its convention is Corr^k_B(X,Y)=CH_(dim Y−k)(X×_B Y), whose realization
maps Rπ_X Q to Rπ_Y Q[2k]. Thus

    G_i ∈ Corr_B^(i−1)(S,M),   Ginv_(4−i) ∈ Corr_B^(1−i)(M,S).

Do not assign all three factorizations a common Tate twist. The three source
motives below have twists 1−i=0,−1,−2. Rational Hodge cycle classes use the
corresponding Tate convention, in addition to the displayed cohomological
shifts.

## Three actual factorizations

Write A_i=G_i Ginv_(4−i), P1=A1, P2=A1+A2, E=A1+A2+A3, and use the
already repaired, orthogonal Chow idempotents

    D1=P1,   D2=(E−P1)P2,   D3=E−D1−D2.

The retained triangular identity is P2 P1=P1; E acts identically on all
A_i. Put u1=G1, u2=(E−P1)G2, u3=(E−P1)G3 and v_i=Ginv_(4−i).
Then D_i=u_i v_i. For D2 this follows from (E−P1)P1=0. For D3,
P1 E=P1 gives P1 A2=−P1 A3, so

    D3=A3+P1 A2=(E−P1)A3.

These are identities of the actual relative Chow cycles. No inference from
equal Betti vectors or from a matrix surrogate is used.

## Retraction lemma and its necessary correction

In any Q-linear category, if d=uv and d²=d, define

    a=du,   b=vd,   q=ba=vdu.

Then ab=d, ba=q, q²=q, da=a=aq, qb=b=bd. Consequently (target,d)
is isomorphic, in the idempotent completion, to (source,q).
This proves that (M,D_i,0) is isomorphic to (S,q_i,1−i), a direct summand
of h(S)(1−i), with q_i=v_i D_i u_i. The source idempotents are constructed,
not assumed to be standard Chow–Künneth projectors of an elliptic curve.

The tempting raw source product vu need not be idempotent: take
u=[[1,0,0],[0,1,0]], v=[[1,0],[0,0],[0,1]]. Then uv=diag(1,0) is
idempotent while vu has a nonzero square-zero off-block. The correction
vdu gives diag(1,0,0). This hostile is checked in the literal receiver.
Generic noncommutative ring kernels are checked in Theory309Core.lean;
the geometrical source premises are not formalized there.

## Removing the stack presentation without losing isotropy

The atlas p:D→[D/Γ] is a representable finite étale Γ-torsor of degree16,
even where the coarse action has stabilizers. Hence p_*p^*=16 id over Q,
whereas p^*p_*=Σ_g g_* on D. Define

    A'_i=a_i p_*/16,   B'_i=p^* b_i,   Q_i=B'_i A'_i.

Then A'_i B'_i=D_i and Q_i²=Q_i. This realizes the same corner as
(D,Q_i,1−i), an ordinary smooth-projective-curve source proper over B.
It also avoids requiring an undeclared extension of the source's variety
definition of CHM(B) to stacks. Replacing the atlas by the coarse quotient
and omitting the transfer factor16 is not this construction.

## A scoped native cycle producer

Let α be a rational Hodge class in D_i H^(2p)(M,Q(p)). The algebraic
correspondence B'_i takes it to

    β ∈ H^(2(p−i+1))(D,Q(p−i+1)).

Only degrees0 and2 can contribute on D. These rational classes are represented
by rational combinations of connected components or points. Choose such a
cycle z. Then A'_i(z) is an algebraic Chow class on M whose cycle class is
A'_i β=D_i α=α. Properness needed for this pushforward holds: the
correspondences are supported on D×M_ζ, with D proper. Cycle/Gysin
compatibility is part of the pinned source's correspondence formalism.

For this receiver, the realization ranks are1,2,1 in target degrees2,3,4;
the associated source degrees are2,1,0. Thus D1 and D3 yield the two even
boundary cycle directions; D2 retains the odd elliptic H¹ sector and is not
an extra even Hodge class. This strengthens the native realization of this
particular graph-character corner. It supplies neither a cycle spanning
the arbitrary octic receiver nor a universal algebraicity procedure.

## Residuals and orthogonal reuse

The generic correction q=vdu is portable to graded additive categories and
fold/Work2 receivers only after actual composable u,v and uv=d are provided.
It distinguishes observer idempotence from native factorization and retains
the source kernel that raw vu can hide. RDIC integer degree, trace rank and
Tate shift remain different coordinates. No trace-dimensional client is
constructed by relabeling these finite ranks.

Open: native correspondence to the octic/sixfold; identification of Q_i with
standard curve projectors at Chow level; broader sectors/families and full
cycle spanning. All15 broad benchmark obligations remain open.

Independent source and grading review: theory309-corpus-agent.md.
