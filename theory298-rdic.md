# Composed projection incidence and compatible moment transport

Main mathematical packet, based on Theory297's bounded adjointable
coisometries. Proofs below, not search agreement, supply the authority.
Finite computations use rational matrices; general trace assertions assume
the stated finite faithful tracial module setting. automatic_promotions=0.

## 1. A two-stage fold has an orthogonal loss decomposition

Let W:E→F and V:F→G be coisometries of finitely generated Hilbert modules
over a finite tracial von Neumann algebra. Put P=W*W, R=V*V and Q=W*RW.
Then VW is a coisometry and Q is its initial projection. Direct multiplication
gives PQ=QP=Q and

    1-Q = (1-P) + W*(1-R)W.                              (1)

Both right-hand terms are orthogonal projections and their product in
either order is zero. Thus

    ker(VW) = ker(W) orthogonal-sum W*(ker(V)),
    dim ker(VW) = dim ker(W) + dim ker(V).                (2)

The restriction W*:ker(V)→E is isometric. Consequently this is an actual
module decomposition, not dimension arithmetic substituting for a map.
Repeated composition gives a nested flag of initial projections and an
orthogonal sum of transported losses. It retains addressed target transport;
equal projections without W do not identify the same fold.

Assume W and V intertwine the specified unitary actions. Their composition
and both loss submodules retain the actions. No algebra multiplication or
chain differential is supplied by (1).

## 2. Curvature has a compositional law, not a monotone size law

Let d_(q-1)d_q=0 on E. Use degreewise coisometries W_q:E_q→F_q and
V_q:F_q→G_q. Write delta_q=W_(q-1)d_q W_q* and
epsilon_q=V_(q-1)delta_q V_q*. No chain law is assumed for delta. Then

 epsilon_(q-1)epsilon_q
   = V_(q-2)(delta_(q-1)delta_q)V_q*
     -V_(q-2)delta_(q-1)(1-V_(q-1)*V_(q-1))delta_q V_q*. (3)

Insert R+(1-R)=1 to prove (3). With U_q=V_q W_q it equals the direct
Theory297 residual

    -U_(q-2)d_(q-1)(1-U_(q-1)*U_(q-1))d_q U_q*.

Hence defect histories compose exactly. The two terms in (3) can vanish,
cancel or be erased by the outer maps. A zero final defect does not prove
that every intermediate object was a chain or that homology was preserved.

An exact hostile source has degrees(0,1,2) of dimensions(2,3,1),

    d1=[[1,1,0],[0,0,0]], d2=(1,-1,0)^t,
    W0=I2, W1=[1,0,0], W2=1,
    V0=[0,1], V1=V2=1.

The first compressed boundary square is(1,0)^t, whereas the final one is
zero. The final composition is even an actual surjective chain map. Yet
source Betti numbers are(1,1,0), final numbers(1,0,0): the kernel still has
a nontrivial homology class represented by the third degree-one coordinate.
Thus acyclicity of the deleted kernel is an independent condition. For a
surjective map of ordinary complexes the long exact sequence of its kernel
gives the exact criterion for quasi-isomorphism. In Hilbert-module analysis,
closed ranges/reduced homology must be specified separately; no analytic
quasi-isomorphism is inferred from this finite example.

## 3. Noncentral incidences can preserve Hamilton symmetry

Use E=(e L2(M3(C)))^4, e=diag(1,0,0), with the normalized matrix trace.
Theory297 gives dim(E)=4/3, ordinary complex dimension12. On the four-copy
coordinate use left quaternion multiplications L_i,L_j,L_k and right
multiplications R_i,R_j,R_k. They commute across left/right actions. Right
multiplication is an opposite representation: R_i R_j=-R_k. Put

    c1=(3/5)R_i, c2=(4/5)R_j, W=[c1,c2]:E+E→E.

Then WW*=1 and sum c_i*c_i=1. The coefficients do NOT commute with each
other, but they commute with each L_i,L_j,L_k. This is a noncentral exact
Hamilton-equivariant incidence, not only scalar weighting. Its initial
projection has genuinely operator-valued off-diagonal blocks c_i*c_j.
The kernel trace rank is4/3. These are module and operator statements; no
fractional-dimensional division algebra or point-set cell is asserted.

## 4. Full moment preservation is a fixed-algebra condition

In a finite faithful tracial star algebra, let

    Phi(x)=sum c_i x c_i*, K=sum c_i*c_i=1,
    sum c_i c_i*=1.

Thus Phi is bistochastic. Expansion using cyclic trace gives

 sum_i ||x c_i-c_i x||_2^2
   = 2||x||_2^2-2 Re tau(Phi(x*) x).                   (4)

If Phi(x)=x, every term on the left vanishes by faithfulness. Applying
the same argument to x* shows commutation with c_i* too. Conversely an
element commuting with all coefficients and adjoints is fixed by Phi.
Therefore

    Fix(Phi) = {c_i,c_i* : all i}'.                     (5)

For b_i=c_i a, the full loop moment residual is

    sum[b_i,b_i*]-[a,a*] = Phi(aa*)-aa*.

Consequently, under BOTH bistochastic hypotheses, it vanishes exactly
when aa* commutes with every c_i and c_i*. Individual a need not commute
with them. This classifies the local repair left conditional in Theory297.
Without the unital hypothesis the fixed-algebra proof is not licensed.

For a nontrivial positive example in M4(Q), use 2-by-2 blocks, Pauli X,Z,

    a=[[0,I2],[0,0]], c1=(3/5)diag(X,X),
    c2=(4/5)diag(Z,-Z).

The c_i fail to commute with a, but both mass sums are identity and they
commute with aa*=diag(I2,0). The full moment before/after is
diag(1,1,-1,-1), not zero. The complex coefficient-commutant has dimension4.
The Theory297 M2 hostile still has a nonzero full residual and is not
retroactively made a valid full-gauge presentation.

## 5. A genuine relative-gauge presentation theorem

Now work in finite complex matrices and assume only K=1. Let G_C be the
compact unitary group commuting with every c_i and c_i*. Define the complex
linear map T:a↦(c_i a)_i. For the Hilbert-Schmidt Kähler metric,

    T*T=1, T*(b)=sum c_i*b_i, (TT*)_(ij)=c_i c_j*.

T is an isometric isomorphism from M_n(C) onto its complex linear image,
specified by the full dependency equations b_i=sum_j c_i c_j*b_j.
It is equivariant for simultaneous conjugation by G_C; hence it preserves
the symplectic form. The relative moment equality also has a direct proof:
for every h in the coefficient commutant,

    tau(h*(Phi(aa*)-aa*))=0,

since sum c_i* h c_i=h K=h. Thus the orthogonal projection of the full
moment to the Hermitian part of this commutant is exactly preserved for
EVERY a, even when the full matrix moment is not.

At any common invariant moment level, T and T* give mutually inverse maps
of level sets and orbit sets for this SAME G_C. On any common smooth
symplectic-reduction stratum their induced Kähler structures agree, because
the equivariant ambient linear map and inverse preserve the forms/metrics.
No free or regular stratum is asserted to exist merely from these formulas.

This is a real construction of a dependency-preserving relative presentation,
not a proof of full U(n)-presentation independence. Noncentral coefficients
usually shrink G_C. Enlarging the gauge group requires new data; it is not
a harmless change of labels. Scalar frames recover the old full-unitary
receiver. The source and image are fixed finite matrix representations,
not arbitrary quiver categories, smooth moduli spaces or Conjecture5.8.

## Evidence and authority

`apoly/theory298_rdic.py` records the nested projection, masked chain,
opposite Hamilton, noncentral full-moment and relative-only examples with
exact rational arithmetic. The tests reject noncoisometries, broken source
chains and wrong frame mass. General proofs (1)–(5) are written arguments,
not inferred from those samples. Source-assisted contacts and independent
reviews are recorded separately. Useful next targets are equivariant
families of coefficients, higher-chain coherence and controlled gauge
enlargement, not the claim that every operator frame is multiplicative.
