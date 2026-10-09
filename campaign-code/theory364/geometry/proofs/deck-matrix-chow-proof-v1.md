# Actual Fermat deck projectors and an exact graph matrix algebra

Advisory written receiver-local theorem; root alone adjudicates. The four
operative questions/proposals, actual current363_v2 Source results and
primary selection are frozen before this proof. automatic_promotions=0.
The Theory363 exact hyperplane/conic Chow comparison and physical compact
comparison are inputs. Their old computations are not repeated as new work.

## Actual operands and authority of the foundations

X is the literal Q-threefold sum_(i=0)^4 Zi^3=0 in P4, K=Q(zeta),
zeta^2+zeta+1=0, and pi=Delta_X-sum_(r=0)^3 h^(3-r)x h^r/3 is the
previous exact self-transpose hyperplane middle projector. Correspondences
act covariantly by proper pushforward, and graph multiplication follows
composition of automorphisms. The admitted exact rational Chow isomorphism
(X,pi) ~= h1(E^5)(-1), E:y^2=x^3-432 over Q, is an actual conic/graph
construction with a finite inverse and the retained 1/9 isogeny operand.
Its accepted primary finite-dimensionality argument makes h(X) Kimura
finite dimensional. Numerical endomorphisms of h(X) are nilpotent (a
sufficient single-element bound4369 follows by the split summand of h(Y)).

The accepted complex primitive-character theorem is reread at pinned
Looijenga1005.1733 logical lines167–179. Its erroneous raw integral norm
formula and its printed general Hodge-type formula are not imported. The
actual residue computation here uses the standard Griffiths primitive
residue/Jacobian theorem already isolated as a foundation in Theory360:
R=C[Zi]/(Zi^2), R1 has basis Zi, and Res(Zi Omega/F^2) is H^(2,1).
The complete analytic proof of that theorem is an imported foundation,
not independently reconstructed or Lean-verified here.

The prospective queries also retrieve mirrored2609.36188v1's rational
order-three graph averaging and the OpenAI Gale source's finite rational
quotient/character selection. Those are method leads; its finite-field
unramified conclusions and the OAI broad CM/generic Hodge theorem are not
imported. All formulas below are constructed on the named actual X.

## 1. Pi is exactly invariant, not just cohomologically invariant

Let G=(mu3)^5/diagonal, order81, with a representative
r=(r0,r1,r2,r3,0) in (Z/3)^4. Its literal diagonal automorphism is

g_r[Z0:...:Z4]=[zeta^r0 Z0:...:zeta^r3 Z3:Z4].

Every g_r and every coordinate permutation sigma in S5 preserves X and
O_X(1). For an automorphism graph a, conjugation takes an exterior product
cycle h^u x h^v to a_*h^u x a_*h^v=h^u x h^v. It also fixes Delta.
Consequently a pi a^-1=pi exactly in CH3(XxX)_Q. This uses equality of
actual Chow divisor classes, not equality of realization operators.

Write alpha_i=(1,...,1,2,1,...,1), with the2 in coordinate i. Its sum is6,
so it is a character of the projective deck group. The ten compact middle
characters are precisely alpha_i and -alpha_i, i=0,...,4: an all-nonzero
five-coordinate tuple has sum5+k with k coordinates equal2, and zero
mod3 forces k=1 or4. The residue Zi Omega/F^2 has diagonal pullback
character alpha_i. Under our graph pushforward convention its eigenvalue
is zeta^(-alpha_i.r); the conjugate residue has the inverse. In particular
rho_i=g_(coordinate i rotation) has eigenvalue zeta on H^(2,1) in this
pair and zeta^2 on H^(1,2). The sign convention is stated explicitly;
paired projectors below are insensitive to replacing alpha by -alpha.

## 2. Five exact rational Chow projectors, and the physical completeness step

Put w_i(r)=2 if alpha_i.r=0 mod3, and -1 otherwise, and define over K

P_i = pi [ (1/81) sum_(r in G) w_i(r) Gamma_g_r ] pi.       (1)

The weights are zeta^(-alpha_i.r)+zeta^(alpha_i.r), hence rational
integers. Finite Fourier orthogonality in Q(zeta)[G] gives
P_i P_j=delta_ij P_i. This is an exact graph-composition identity; the
reference implementation independently multiplies all25 pairs in the
actual finite group algebra, without treating a Betti operator as Chow.
Under the nontrivial basefield Galois action g_r becomes g_-r and
w_i(-r)=w_i(r). Thus P_i descends to a rational-coefficient correspondence
over Q. One entirely explicit descending representative is half the
K/Q corestriction of the displayed cycle; restriction recovers(1).
Rational transfer injectivity retains the degree2 field guard.

The realization of sum_i P_i equals pi on every degree: the accepted ten
primitive middle characters have each been included once, while pi kills
the other degrees. Let N=pi-sum_i P_i. Exact orthogonality makes N an
idempotent, and its full realization is zero. It is therefore numerical.
The admitted finite-dimensionality theorem gives N^4369=0; but an
idempotent satisfies N^4369=N. Hence N=0 in Chow:

                     sum_i P_i = pi.                       (2)

This is the essential actual-carrier step. The Fourier sum is NOT the
identity of the whole group algebra: it includes10 out of81 complex
characters. The exact check retains this hostile. No general conservativity
or equal-Betti-rank-to-Chow cast is asserted. A numerical idempotent is
killed on this finite-dimensional actual motive only.

Each P_i has rank2 in Betti and is stable under the entire diagonal deck
action over K. These are actual rational Chow marks, not integral native
GL10 columns. The1/81 and pi's1/3 denominators are retained.

## 3. Actual permutation matrix units and CM graph generators

Choose sigma_0=id and sigma_i=(0 i) for i>0. The literal permutation sends
P_0 to P_i, since it sends the character pair0 to pairi. Put

E_ij = Gamma_sigma_i P_0 Gamma_sigma_j^-1,
R_ij = Gamma_sigma_i (P_0 Gamma_rho_0 P_0) Gamma_sigma_j^-1.   (3)

Their full graph formulas are callable in graph_chow_v1.py. All terms are
actual pi-sandwiched rational linear combinations of diagonal-permutation
automorphism graphs. P_i=E_ii and E_ij^t=E_ji exactly. Direct composition
and the orthogonal projectors give, for every i,j,k,l,

E_ij E_kl=delta_jk E_il,
R_ij E_kl=E_ij R_kl=delta_jk R_il,
R_ij R_kl=delta_jk(-E_il-R_il).                             (4)

The final identity follows from the exact Fourier identity
(1+rho_0+rho_0^2)P_0=0, not a polynomial inferred only from realization.
Transposition gives R_ij^t=-E_ji-R_ji; the CM Rosati involution is inversion.
The625 matrix-unit products,125 coherent mixed products and five CM
polynomials are checked exactly in the full formal graph algebra.

Consequently the50 classes E_ij,R_ij define an injective algebra map
M5(Q[t]/(t^2+t+1)) into End_Chow((X_K,pi)). Injectivity follows already
in the actual ten-dimensional realization: five mutually orthogonal
rank2 spaces and the non-real CM eigenvalues make each block a faithful
copy of Q(zeta). This is not a claim about the faithfulness of arbitrary
Chow realization. For this subalgebra it follows from the explicit basis.

Under the rational Chow isomorphism to h1(E^5)(-1), the standard curve
h1/Jacobian correspondence functor identifies all its endomorphisms with
End(E^5)_Q. This fully faithful algebraic curve-Chow foundation is the one
already used in the admitted isogeny proof, not general numerical motive
conservativity. For the actual j=0 elliptic E, End_K(E)_Q=Q(zeta), while
End_Q(E)_Q=Q: the CM rotation x -> zeta x is defined over K and the other
basefield conjugation sends it to its square. Thus the injective algebra
above has exactly the dimension of all End_Chow over K and is all of it.
Over Q the25 E_ij similarly give M5(Q). Equivalently basefield conjugation
fixes E_ij and sends R_ij to -E_ij-R_ij; a rational linear combination is
fixed exactly when its R coefficients vanish. Descending a correspondence
is distinct from having rational coefficients.

## 4. Exact Hodge operator span and compiler significance

Let R=sum_i R_ii. Its eigenvalues are zeta on all H^(2,1)(X) and zeta^2
on all H^(1,2)(X), by the residue convention above and actual coordinate
permutations. A rational endomorphism preserves the Hodge decomposition
exactly when it commutes with R: over C the two eigenvalues distinguish
precisely those two subspaces. Since Q[R]=Q(zeta), this identifies

End_Hodge(H3(X,Q)) = End_Q(zeta)(Q(zeta)^5) = M5(Q(zeta)),
                       rational dimension50.                (5)

Each one of these rational Hodge operators now has a literal algebraic
cycle representative sum(a_ij E_ij+b_ij R_ij), a_ij,b_ij in Q, defined
over K;25 basis operators descend over Q. This is a concrete stronger
receiver-local graph compiler, beyond an abstract E5 motive isomorphism.
A supplied coefficient tuple is executable by the research callable; the
callable does not infer an arbitrary target's coefficient tuple, supply a
native raw sort, or promote any source query. The graph constructors retain
actual tensor slot order, covariant variance, rational coefficients and
complex orientation. Native affine84, compact integral marking, integral
MHS/deck extensions and every standing329/octic/KS target map remain open.
