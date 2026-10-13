# Theory398: actual block forms and an explicit changed amenable carrier

Use the original interleaved AF filtration, PF state and base of dimension
D=419004. The source spectrum has kernel104436, multiplicity314568 at4,
and b_n=(26*6^n-6)/5, t_n=(46*6^n-6)/5 with multiplicities3D36^n and32D36^n.
The faithful action from Theory397 groups uniform six-copy factors into
successive blocks of lengths m_j=ceil(log_6(|SL2(F_pj)|)), for consecutive
odd primes. Set N_j=sum_(i<=j)m_i and N_0=0. These are actual chosen path
blocks, not an assertion that every earlier finite endpoint algebra is a
full tensor factor. The first ends are2,5,9.

## Action-invariant form and strict domain cost

Keep the base kernel and eigenvalue4. On F_(N_j)-F_(N_(j-1)), set
mu_j=t_(N_j-1). This projection is the sum of the original two interleaved
details at every n in that block. Its dimension is

    D sum_(n=N_(j-1))^(N_j-1)35*36^n
      =D(36^N_j-36^N_(j-1)).

The new positive closed form is the weighted sum of these mutually orthogonal
projections on the actual GNS Hilbert space. Its semigroup is completely
positive and PF-preserving: increasing mu_j express it as a nonnegative
combination of the nested block-end conditional expectations, with the
original base expectation and kernel projection retained. The finite union
is a form core by spectral truncation. Every block-end expectation commutes
with the actual faithful action; the earlier interior commutator remains.
Base modular localization and relative gauge also commute with these maps.
Their source hypotheses are unchanged. The nonscalar centralizer still
prevents use of the later ergodic theorem requiring M_phi=C1.

On each detail b_n,t_n<=mu_j, so E_original<=E_block. But
mu_j/b_(N_(j-1)) tends to infinity because m_j tends to infinity. Thus no
reverse form bound exists. More strongly choose a subsequence of blocks with
ratio at least4^k, and unit vectors v_k in their first b-detail. Then

    x=sum_k 2^-k b_(N_(j_k-1))^-1/2 v_k

belongs to L2 and to D(E_original), while E_block(x)>=sum_k1 diverges.
The form-domain inclusion is strict. Analogous squared eigenvalue weights
give strict inclusion for operator domains. This is not a common-core
identification with the original physical operator.

## The heat envelope changes even though the exponent remains two

The changed positive heat trace is

    314568 exp(-4t)+D sum_j (36^N_j-36^N_(j-1)) exp(-t mu_j).

It is finite for t>0 since the new eigenvalues dominate the old ones.
The positive spectral zeta series converges absolutely for Re(s)>2;
at s=2 its summands approach D(30/46)^2 and do not tend to zero.
This is an abscissa result, not a meromorphic continuation claim.

At t=1/mu_j, the j-th term of t²H(t) tends to
D(30/46)^2/e>0. At the times
 t_j=(mu_j mu_(j+1))^-1/2,
the contribution from all blocks up to j tends to zero, bounded by a constant
times mu_j/mu_(j+1). For later blocks write y_k=t_j mu_k. We have
y_(j+1)=sqrt(mu_(j+1)/mu_j) tending to infinity. The mu_k grow by at least
a fixed factor greater than one; dimensions are bounded by a constant times
mu_k². Thus sum_(k>j) y_k² exp(-y_k) tends to zero by a geometric majorant.
Therefore liminf_(t->0) t²H_block(t)=0 while the limsup is positive.
The original positive continuous log-periodic coefficient has a strictly
positive minimum on a compact log-period. These heat envelopes cannot be
identified, or bounded below by a common positive constant. Neither heat
trace is the normalized PF state.

## A positive amenable construction, with its changed guards explicit

The source2610.01460 produces amenable actions on unital simple AF algebras
through a special Cantor system. The invariant PF state of our action rules
out those action hypotheses. It does not prevent an explicit changed
receiver: let

    B=c0(F2) tensor A,
    beta_h(f)(g)=alpha_h(f(h^-1 g)).

This is a separable AF algebra: finite direct sums of the finite AF stages
are dense. Its center has the discrete proper translation carrier F2.
The field of probabilities m(g)=delta_g is continuous and exactly equivariant,
m(hg)=h m(g); it supplies the central amenability witness. Equivalently the
coordinate change f(g) -> alpha_(g^-1)(f(g)) conjugates beta to pure left
translation on c0(F2) tensored with the identity action on A. Its reduced
crossed product is K(l2(F2)) tensor A. This directly supplies the proper
action's amenable receiver, without labeling the old action amenable.

This B is **nonunital and nonsimple**. It has no invariant state: restricting
any state to the central c0(F2) approximate unit gives a probability measure,
and invariance would assign the same mass to all points. The original A is
the corner at the identity, whose translates are mutually orthogonal corners.
It embeds equivariantly as constant functions only in M(B), not inside B.
There can be no equivariant unital positive retraction from the multiplier
center l-infinity(F2) into A compatible with its invariant PF state; composing
with that state would be an invariant mean on the nonamenable group F2.

Finite-support corner expectations, relative gauge and modular localizations
can be applied fiberwise. The state at the identity corner is explicitly
not invariant. The semifinite sum of the original PF states is an invariant
weight, generally not a trace and not normalized. Consequently no global
Hilbert heat trace is recovered by simply summing over F2: it acquires infinite
multiplicity. These coefficient, state, unitality, simplicity and heat guards
are the price of this concrete source-related construction. The original
unital simple source adapter remains a separate question.
