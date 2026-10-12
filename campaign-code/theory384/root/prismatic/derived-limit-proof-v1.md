# The actual CM source under derived Witt specialization

Candidate written mathematics for independent review. This is a calculation
in ordinary derived categories of modules with derived3-completion. It does
not identify a solid or other topological realization. Cochain degrees below
normalize the original odd elliptic cohomology module to degree0; the geometric
odd complex is shifted by[-1].

## Fixed input and notation

Use the reviewed Theory383 actual geometric CM Nygaard adapter, including its
independent finite perfect-cone/base-change proof, rather than the superseded
informal completeness step. Put R=O_C^flat, A=W(R), k=R/m and W=W(k), with
C algebraically closed complete of mixed characteristic(0,3). For r>=1 the
source tower is L_s=I_(s,0)e1 plus I_(s,1)e2 with inclusions, where

    I_(s,j) = (product_(0<=h<s) xi_h^[r-((h+j) mod2)]),
    xi_h = phi^(-h)(xi).

Theory383 constructs actual nonzero-mod3 periods a,b and proves
intersection_s L_s = aAe1 plus bAe2. Their mod3 valuations are
alpha0=(12r-3)/8 and alpha1=(12r-9)/8 when v(xi mod3)=1. The reductions
J_(s,j)=I_(s,j)R are principal valuation ideals with thresholds beta_(s,j)
increasing to alphaj. They need not increase at every step when r=1.
Their intersection is ajR, where a0=abar and a1=bbar. Every I_(s,j) is
3-saturated, and is free of rank1 over A.

Write K=Rlim_s L_s. The countable Roos complex computes K in degrees0,1:
product L_s --(1-shift)--> product L_s. Let B=H1(K). Short exact sequences
of towers give the exact descriptions, separately in each row,

    B_j = (lim_s A/I_(s,j)) / image(A),
    Q_j = (lim_s R/J_(s,j)) / image(R).

These descriptions do not assert that either completion map is surjective.
Countable towers of modules have no higher derived limits. See the Stacks
Project [Rlim of modules](https://stacks.math.columbia.edu/tag/0CQC) for the
Roos model and its surjective-tower criterion; the quotient towers here have
surjective transitions. They are not the original inclusion towers.

## An elementary valuation lemma

For any nested principal ideals J_s in a valuation ring R, with finite
thresholds beta_s increasing to a finite alpha, define Q=(lim R/J_s)/R.
Then mQ=0, provided m is the ideal of strictly positive valuation.

Indeed choose epsilon in m and compatible representatives x_s in R. Take N
with alpha-beta_N < v(epsilon). For s>=N, compatibility implies
v(x_s-x_N)>=beta_N. Hence epsilon(x_s-x_N) lies in J_s, since its valuation
is greater than alpha. For s<N, compatibility already implies
x_s-x_N in J_s. Thus the family epsilon*x_s is represented by the one element
epsilon*x_N of R. This proves the assertion for every class of Q. A finite
checker may verify the tail inequality, but the argument over all indices is
the proof of annihilation.

In our perfect nondiscrete valuation ring, m is flat: it is the filtered union
of its principal free ideals. Also m^2=m, since each strictly positive valuation
can be split into two positive valuations (R is perfect and its value group
is divisible here). Consequently, for every k-vector space Q,

    m tensor_R Q = (m/m^2) tensor_k Q = 0,
    k tensor_R^L Q = Q[0].

The second identity uses the flat resolution [m -> R] of k. It holds for
arbitrary dimension Q, and is stronger than simply saying Q is almost zero.
We do not infer an Ainf almost-annihilator from its reduction modulo3.

## The reduced derived source and its actual residue tensor

The A-complex R=A/3 is perfect, represented by [A --3--> A]. Tensoring by
this two-term finite free complex commutes with products and the Roos fibre.
Because every L_s is A-free,

    K tensor_A^L R = Rlim_s (J_(s,0) plus J_(s,1)) = Kbar.

In particular H0(Kbar)=abar R plus bbar R, and H1(Kbar)=Q0 plus Q1=:Q;
other cohomology vanishes. Each Qj is killed by m by the preceding lemma.
Apply k tensor_R^L - to the truncation triangle

    (abar R plus bbar R)[0] -> Kbar -> Q[-1] -> .

The first term becomes k^2 in degree0, and the last becomes Q[-1], since
k tensor_R^L Q=Q. The long exact sequence therefore gives

    H0(k tensor_R^L Kbar) = k^2,
    H1(k tensor_R^L Kbar) = Q,
    Hi = 0 otherwise.                                      (1)

This conclusion does not assume Q vanishes, nor that C is spherically
complete, nor any tensor/inverse-limit exchange for the nonperfect residue k.
The retained period generators determine the identification of the first k^2.

The mod3 long exact sequence for K also shows B[3]=0: the map
H0(K)/3 -> H0(Kbar) identifies a,b with abar,bbar and is an isomorphism.
It also gives B/3B=Q. Each L_s is derived3-complete, and derived inverse limits
preserve derived completeness; hence K and its cohomology B are derived
complete. For a3-torsion-free module this implies ordinary3-completeness.
Thus B is a3-adically complete torsion-free A-module, with the explicit
completion-defect description above and residue Q.

For these completion facts see [derived completion](https://stacks.math.columbia.edu/tag/091N)
and [the principal ideal case](https://stacks.math.columbia.edu/tag/0BKF).
Here3 is a nonzerodivisor on A and W, so the derived completion agrees with
the inverse limit of derived reductions; no unbounded-torsion exception applies.

## Derived completed Witt specialization is nonzero

Set D=(W tensor_A^L K)^wedge_3 and B_W=(W tensor_A^L B)^wedge_3. Derived
completion preserves reduction modulo3, so associativity and (1) imply

    D tensor_W^L k = k tensor_A^L K = k tensor_R^L Kbar,
    B_W tensor_W^L k = k tensor_R^L (B/3B) = Q[0].

A derived3-complete W-complex whose derived reduction is concentrated in
degree0 is itself concentrated in degree0 and is3-torsion-free. To check the
claim, induct on n using the triangles for reduction modulo3^n. All reductions
stay in degree0, their transition maps are surjective, and their derived
inverse limit is therefore in degree0. The degree minus one term of reduction modulo3
then says that the resulting module has no3-torsion. This proof works without
finite generation. Thus B_W is a complete torsion-free W-module, with
B_W/3B_W=Q. Its rank or the dimension of Q is not computed here.

Complete the tensor of the truncation triangle for K. The first term is W^2
and the third is B_W[-1]. Therefore

    H0(D)=W^2,    H1(D)=B_W,    Hi(D)=0 otherwise.       (2)

The map from the first W^2 is an isomorphism on H0; the abstract ordinary
source calculation alone would not have justified this. The essential extra
step was the flat, idempotent maximal ideal and its derived tensor with Q.

In contrast the specialized finite source tower has Rlim_s(W tensor_A^L L_s)=0,
by the proved3-adic contraction in Theory382. Therefore the natural completed
comparison D -> Rlim_s(W tensor_A^L L_s) is the map to zero and is not an
isomorphism. Its cone is D[1], with H^(-1)=W^2 and H0=B_W. After reduction
modulo3 these are k^2 and Q. With the original elliptic odd shift[-1], the
nonzero source occurs in degree1 and the comparison cone in degree0.

This is a source-specific failure of completed derived Witt specialization
commuting with the inverse limit. It leaves solid realization, alternative
topologies and a geometrically normalized arithmetic descent comparison as
separate questions. No standing global condensed-perfectoid gate closes.

## Dependence of the first derived limit on the field

There is a useful conditional refinement. If R is separable for its valuation
topology, alpha>0 is attained in its value group, and the beta_s have infinitely
many strict increases, then Q is nonzero. Take a countable dense list d_n and
a cofinal strictly increasing subsequence of thresholds. Recursively choose
nested cosets modulo the corresponding J_s so that the nth coset excludes d_n.
There are at least two subcosets at each strict step. The cosets define a
compatible inverse-limit point. If their intersection contained x, it would
contain x+intersection J_s, which contains a nonempty open ball since alpha is
finite and attained. Such a ball contains some d_n, a contradiction.

Conversely spherical completeness makes every such nested family of closed
balls have nonempty intersection and gives Q=0. In either case (1) and (2)
remain valid. Application of the separability refinement to a specifically
chosen C requires that field hypothesis to be pinned; it is not built into
the arbitrary-C theorem. No finite truncation certifies the nonempty or empty
infinite intersection.

## Hostile controls and reopening

Replacing xi_h by repeated xi changes the thresholds to an unbounded sequence
and destroys this argument. Reducing to W first has exactly that contracting
behavior and cannot reconstruct the original tower. Finite depth has no
lim1, so finite simulations cannot prove the infinite statement. A discrete
valuation maximal ideal is not idempotent and generally has nonzero Tor1 with
its residue field. Positive alpha and actual nonzero-mod3 period sections are
essential to the free residue contribution. Preserve all these controls.

Independent review must verify the geometric source identification, degree
shifts, completion associativity, the3-torsion argument, and the flat-ideal
calculation. The computation is presently candidate mathematics, not a native
execution of an Ainf inverse limit or a formalized theorem.
