# A sharp word-channel reset exists at every positive base time

This new receiver construction arose while auditing the distinction between
normal coefficient densities and CP multiplier floors. It follows the bounded
and critical density reconstruction, rather than being attributed retrospectively
to the initial portfolio. The only Haagerup–Knudby source role remains the radial
recurrence; the construction here uses elementary actual tree geometry.

Let q=1139 and choose one boundary end of the actual(q+1)-regular Cayley tree
of the marked F570. Every vertex then has exactly one parent toward that end
and exactly q children away from it. For0<r<1 and finitely supported complex
coefficients x_g, define

    y_v=sum_{g descendant of v} x_g r^{dist(v,g)}.

This vector really is inL2 of the vertices: for each fixedg its ancestors form
one ray, and the associated ray vector has squared norm1/(1-r²). There are
only finitely manyg in the support ofx, so the finite sum isL2. Define the
bounded child-sum operator (Cy)_v=sum_{w child ofv}y_w. Cauchy–Schwarz and the
unique parent give ||C||<=sqrt q; applying C* to a delta shows equality.
The defining descendant sum gives the exact identity

    x=(I-rC)y.

For two verticesg,h their common ancestors are their first meeting vertex
toward the chosen end, followed by its infinite parent ray. Their distance
sum starts atdist(g,h) and then increases by2 each step. Absolute convergence
of these geometric sums justifies the finite support expansion, yielding

    sum_{g,h} conjugate(x_g)x_h r^{dist(g,h)}=(1-r²)||y||².

Consequently, for EVERY0<r<1,

    Gram_r(x)>=[(1-r²)/(1+r sqrt q)²]||x||².

Put beta(r)=(1-r²)/(1+r sqrt q)². The function
r^{|g|}-beta(r)delta_e(g) is positive definite: its finite Gram forms are
exactly the left side minusbeta||x||². Its value ate is1-beta, so division
gives a normalized PD residual and therefore the normalUCP Fourier multiplier.
All finite amplifications are positive, with the same trace reference. Thus

    W_s=beta(e^{-s})tau_B(.)1+(1-beta(e^{-s}))R_s,       EVERYs>0.

No normal coefficient-state density is required by this argument. In particular
for0<s<log(q)/2 the coefficient function has no bounded reduced-C* extension,
while this actual CP residual remains valid. At the critical time the normalL1
density is unbounded outsideL2, as separately proved. At later times it is
bounded. These three density regimes do not change the positive multiplier
floor theorem. Forr=0 the channel is the trace reset and beta=1 with zero
residual; the normalized residual division is used only forr>0. Forr=1 there
is no positive scalar reset floor, because a nonzero finite coefficient vector
with sum0 has Gram0.

## The coefficient is optimal for the marked base word channel

Choose a complete finite q-ary descendant cone, with levels0 throughR-1
below a vertexv. Put y_w=(-1)^k q^{-k/2} on levelk and zero elsewhere. The
exact combinatorial sums are

    ||y||²=R,
    <y,Cy>=-sqrt q(R-1),
    ||Cy||²=q(R-1)+1.

The final1 is the parent ofv, which must not be omitted. Setx=(I-rC)y;
it has finite support. Telescoping the finite descendant sums gives T_rx=y,
where T_r is the above ray/descendant construction. Therefore

    Gram_r(x)=(1-r²)R,
    ||x||²=R+2r sqrt q(R-1)+r²[q(R-1)+1].

Their ratio tendsbeta(r) asR tends infinity. If beta'>beta, some finite cone
violates PD ofr^length-beta'delta_e. Hence beta(r) is the EXACT maximal CP
scalar trace coefficient for the marked base word channel, for every0<r<1.
The algebraic sums and limit are checked in `end-oriented-floor-checks-v1.json`.
This optimal base coefficient does not establish the optimal joint wholeGamma
entropy constant or an original fixed-B conditional-reference constant.

## A whole-clock consequence keeps its actual probability law

At every base times>0 the whole flatT4 heat has a positive trace1 density.
In its full Gaussian periodization ontheta in[-1/2,1/2]^4, the central term
gives the explicit lower bound

    m(s)=(4pi s)^-2 exp[-1/(4s)]>0.

Its maximum as a function ofs is below1, so it is a valid subprobability reset
coefficient. Tensoring with the word floor gives a joint base coefficient
b(s)=beta(e^{-s})m(s)>0. Let S_u have the original WHOLE Gamma clock law.
Its atom at0 islim_{lambda->infinity}exp[-uPsi(lambda)]=0, since the actual
positive log integral givesPsi(lambda)->infinity. Therefore

    b_u=E[b(S_u)]>0,       EVERYu>0,

and whole probability averaging gives a normal complete scalar trace reset
with coefficientb_u. It is a legitimate whole-law integral, not a truncation
or an evaluated numerical optimum. The explicit earlier[4,5] event coefficient
from `free-resolvent-proof-v1.md` remains available and stronger than this coarse
Gaussian choice on that band. One may take the larger of certified floors,
or integrate a sharper fullT4 floor with beta(s), after exact source/receiver
checks. Optimal joint floor, actual fullclock entropy rate, native state/history
initializer, original81 reference and physical RDIC interfaces remain pending.

The normality boundary, impossibility of a whole reduced coefficient-state
density and infinite Hilbert trace remain unchanged. This proof is advisory,
written receiver-local mathematics with exact finite-cone controls; root
reconstruction and admission are still required and automatic_promotions=0.
