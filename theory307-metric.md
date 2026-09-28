# Theory307 — port-complete minimal realizations compose under symmetric gluing

Advisory mathematical packet at repository baseline
`0babea95b68e7fe89f9d30822aa42ebd320e68b2`. The inherited receiver is
Theory306's exact rational observer-minimal symmetric pencil, with its full
hidden-spectrum sidecar. Atlas/grammar and source SHA256 pins are frozen in
`theory307-metric.json`. No corpus mirror was read for this lane. This packet
does not itself promote atlas or grammar claims; `automatic_promotions=0`.

## Scope, success criterion, and receiver

The bounded question is whether local minimal realizations can be composed
without erasing modes activated by a later coupling. The answer is yes for
fixed-positive-metric, symmetric, finite-rank energy coupling, PROVIDED every
coupling port is included in the local observed receiver before minimizing.
External-only minimalization before gluing is not a safe substitution.

For each component i let K_i=K_i^t and G_i=G_i^t>0 be rational n_i-square
matrices. Let E_i and P_i be rational dual-load matrices, for external
observations and internal coupling ports respectively. Empty individual
external/port lists are allowed. Coordinates and port order are declared.
Write direct sums K,G,E,P, and choose any symmetric rational port matrix J.
The coupled system has energy and external transfer

    K_J = K + P J P^t,
    T_J(z) = E^t (K_J + zG)^(-1) E.

This covers positive spring couplings, including singular J. It is NOT the
operation of imposing exact equality constraints on port coordinates, nor
an infinite-coupling limit. The construction fixes G. If all K_i and J are
positive semidefinite, every z>0 is regular. Without that additional
positivity, the theorem is a rational-function identity with explicit
nonsingularity guards, not an assertion that every positive z is regular.

## 1. Port-complete composition theorem

Put L_i=G_i^(-1)K_i, C_i=[E_i,P_i], and

    W_i = span {G_i^(-1)C_i, L_i G_i^(-1)C_i, ...,
                L_i^(n_i-1) G_i^(-1)C_i}.

Choose rational bases U_i of W_i and V_i of its G_i-orthogonal complement.
Theory306's argument gives rational bases: Cayley–Hamilton makes W_i
invariant, L_i is self-adjoint for G_i, and hence its orthogonal complement
is invariant too. In particular

    U_i^t G_i V_i = U_i^t K_i V_i = 0,
    V_i^t E_i = V_i^t P_i = 0.

The last two zeroes follow directly because the columns of G_i^(-1)E_i and
G_i^(-1)P_i lie in W_i. Set U=diag U_i and V=diag V_i. In the invertible
basis F=[U,V], define G_o=U^t G U, K_o=U^t K U,
E_o=U^t E, P_o=U^t P, G_h=V^t G V, K_h=V^t K V. Then

    F^t G F = diag(G_o,G_h),
    F^t K_J F = diag(K_o + P_o J P_o^t, K_h),
    F^t E = [E_o;0],     F^t P = [P_o;0].

Proof: the original K and G cross-blocks vanish, and every cross or hidden
block of P J P^t vanishes because V^t P=0. No inverse of J is used.
All old hidden blocks remain exactly unchanged by this declared coupling.
Positive definiteness of the retained and hidden metrics follows from
restriction to independent basis columns, including the empty-space case.
Consequently

    T_J(z) = E_o^t (K_o + P_o J P_o^t + zG_o)^(-1) E_o,

initially where the full inverse exists, then as a rational identity. Thus
local port-complete minimalization followed by gluing is faithful for the
declared external receiver. It need not yet be external-minimal.

Every old hidden sidecar remains required for the full generalized spectrum:

    chi_(G^(-1)K_J)(t)
      = chi_(G_o^(-1)(K_o+P_o J P_o^t))(t)
        product_i chi_(G_hi^(-1)K_hi)(t).

This statement includes multiplicities, even coincident visible and hidden
eigenvalues. For determinants, basis volume is NOT omitted:

    det(K_J+zG) det(F)^2
      = det(K_o+P_o J P_o^t+zG_o) det(K_h+zG_h).

Equivalently retain det G and use
det(K_J+zG)=det G (-1)^n chi_(G^(-1)K_J)(-z). The receipt freezes the
characteristic factors, det G, and det F; the in-memory packet retains the
actual hidden K/G blocks and bases as well.

### Independent transfer-level derivation

Where Q(z)=K+zG is invertible, let R_ab=a^t Q(z)^(-1)b for a,b in {E,P}.
Solving (Q+PJP^t)x=Ef first for x and then for P^t x gives

    T_J = R_EE - R_EP (I + J R_PP)^(-1) J R_PE,
    det(K_J+zG) = det(Q) det(I+J R_PP).

The inverse of I+J R_PP is separately guarded. This alternative proof shows
exactly why preserving the whole multiport transfer is sufficient and why
J itself may be singular. It does not give an unguarded formula at an
uncoupled singularity; rational continuation and full inverse existence
are distinct assertions. `feedback_transfer` checks the finite-probe form.

## 2. Minimalization after gluing and repeated composition

Apply Theory306's Krylov construction again to
(K_o+P_o J P_o^t,G_o,E_o). Let d be the dimension of this final external
Krylov space. It produces a d-state external realization and a NEW hidden
sidecar. Its finite block Hankel matrix is Q_Krylov^t G_o Q_Krylov, so
positivity gives rank d. Any ordinary finite-dimensional linear realization
of the same strictly proper transfer has Hankel rank at most its state
dimension. Hence this final realization is externally minimal, and has the
same minimal dimension as minimizing the original fully coupled pencil
directly. Its characteristic polynomial need not equal the full one:

    chi_full = chi_external_minimal
               chi_new_hidden product_i chi_old_hidden_i.

This also states the safe order for additional gluing. Before another
coupling, retain all ports that it may use in the next declared observer.
An induction using the theorem preserves responses under any finite number
of such fixed-metric symmetric couplings; sidecars accumulate. Previously
hidden blocks stay hidden only for ports that annihilate them. A changed
port declaration must reopen the original block or its sidecar; projecting
the new port into the old visible space is not a certificate. Addition of
J_1 and J_2 at fixed ports is associative at the full-energy level, and the
test suite checks staged retained-port composition against coupling J_1+J_2.
Its staged caller explicitly accumulates the first hidden characteristic
factor; merely passing the smaller state matrix would lose that factor.

Once ports are permanently retired, final external-minimalization is valid,
and may be strictly smaller. An explicit nonzero spring example below has
4 original states, 3 locally port-complete states, and only 1 final external
state, with 1 old and 2 new hidden states. There is no claim that the
componentwise port-complete realization is minimal among all network
architectures, integral complexes, nonlinear encodings, or sparse bases.

## 3. Exact hostile: an externally invisible direction activated by gluing

Use component 1 and component 2

    K_1=diag(1,2,7), G_1=I_3, E_1=e_1, P_1=e_1+e_2,
    K_2=[3], G_2=[1], E_2=P_2=[1],
    J=[[1,-1],[-1,1]].

J is positive semidefinite rank one. The added energy is
(x_1+x_2-y)^2. Local external-only minimalization keeps e_1 and y,
discarding e_2 and e_3. Port-complete minimalization instead keeps
e_1,e_2,y, while e_3 remains a genuinely unchanged hidden eigenvector of
eigenvalue 7. After gluing, the external load columns e_1,y together with
K_J e_1 generate all e_1,e_2,y, so the external-minimal dimension is 3.

Writing d(z)=z^3+9z^2+23z+17, the correct transfer is

    T_J(z) = [[z^2+7z+11, z+2],
              [z+2, z^2+5z+5]] / d(z).

At z=1 this is [[19,3],[3,11]]/50. Projecting P_1 into the old external
minimal space and then gluing gives [[5,1],[1,3]]/14 instead. Both systems
have positive metrics and positive energies. Thus failure is not caused by
an indefinite metric, spectral singularity, or numerical roundoff: it is
precisely an undeclared coupling direction discarded too early. The full
characteristic polynomial remains (t-7)(t^3-9t^2+23t-17).

For the complementary post-gluing example replace P_1 by e_2 and make E_2
empty. The same nonzero spring couples only e_2,y. The final external
transfer is 1/(z+1), the new hidden polynomial is t^2-7t+11, and the old
hidden polynomial is t-7. Keeping both sidecars recovers the four-state
spectrum despite a one-state final external realization.

## 4. Addressed native K7 component

The pinned `theory173-k7-incidence-carrier.json` has SHA256
`3d96cf5ab319e9c80b2405ec4c5351ee852f21a98389e1b36e28ef0d69038011`.
Its addressed d4=A is 120x20, its d5=B is the all-ones 20x1 vector, and
AB=0. Take the UNFILLED energy K_1=A^t A, G_1=I, external dual load E_1=B,
and internal dual port P_1=e_0 (the first addressed facet). The source's
orientation and chain addresses are unchanged.

The external-only local dimension is 1, but the jointly declared [B,e_0]
dimension is 10 with 10 hidden dimensions. Add one scalar component with
K_2=[2], G_2=[1], E_2=P_2=[1], and the same spring J. Exact arithmetic gives

    full 21 -> port-complete retained 11 -> final external-minimal 11;
    unchanged old hidden dimensions = 10, new hidden dimensions = 0.

Thus nine state directions invisible in the original K7 external transfer
become externally observable after coupling. Direct exact probes at z=1,3
agree with both compositional reductions and full determinants, while the
external-only 1+1-state shortcut disagrees. For example the correct T_J(1)
is [[36927077860,441176960],[441176960,490451159]]/1912530437, whereas the
shortcut gives [[1600,20],[20,21]]/83. The frozen receipt retains the full
degree-21, retained degree-11, and hidden degree-10 characteristic factors.

The K7 component is a native addressed chain input; the added scalar and
port spring constitute a rational pencil coupling. No new native cellular
gluing, chain-level Hodge realization of that spring, all-degree chain
equivalence, torsion preservation, or topological reconstruction is claimed.

## 5. Guards, validation, and portable mechanism packet

Coefficient/domain guard: exact rational entries only. Raw matrix lists are
checked before SymPy parsing, rejecting booleans, floats, irrational or
symbolic entries, and expression strings such as `"1+1"`. K,J must be
symmetric and G positive definite. Each matrix's dimensions and literal
record keys are checked. A change of state coordinates x=Fy sends dual
loads to F^t E,F^t P; it does NOT identify a primal embedding with a dual
load. A nontrivial rational metric and coordinate covariance test protects
this variance guard. No square root or irrational orthonormal basis is used.

Effectivity guard: the companion accepts 1–4 components, at most 24 total
states, at most 4 total declared ports per component, 1–4 aggregate external
columns, and at most 8 rational probes. Those are executable budgets, not
limits of the theorem. Probe evaluation checks the FULL determinant; the
final observed transfer may separately extend through a hidden full pole.
The test at z=-3 of diag(2,3) with observer e_1 makes this distinction
explicit. There is no positivity assumption on z hidden in the theorem.

`apoly/test_theory307_metric.py` passes 12 exact tests in the audited runtime
(initial complete run: 0.779s), including the actual native source, direct
post-gluing reconstruction, singular J, staged composition, empty and zero
observers, old/new hidden sidecars, coordinate covariance, and hostile input
guards. Reproduction:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly:/home/ogi-agent/github/poly_complex /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -m unittest -v apoly.test_theory307_metric

Portable mechanism: **declare all future interaction ports before taking an
observer-minimal quotient, then carry invariant hidden blocks separately**.
Producer: rational symmetric component pencils plus declared dual ports.
Receiver: fixed-metric symmetric coupling K+PJP^t. Local certificate:
V^tG U=V^tK U=V^tE=V^tP=0, followed by exact characteristic-factor and
transfer checks. Falsifier: a proposed future port with V^tP_new nonzero;
the current compressed receiver must abstain or reopen its sidecar.
Failure witness: the e_2 spring hostile above. Reopening conditions include
new ports, metric-changing gluing, exact constraint gluing, nonsymmetric
feedback, indefinite metrics, native chain realization, or claimed sparse
optimality. These are guarded research questions, not consequences of the
present theorem. No learned ranker, source proximity, or agreement between
agents crosses the receiver-local promotion boundary.

Authority: written rational finite-dimensional proof and exact receiver
computations, advisory pending main-agent adjudication; no Lean kernel
claim. Inherited unpaid obligations remain dense-basis native realization,
integral/torsion guards, numerical conditioning, and measured search cost.
Other recurring campaign lanes are owned by the main agent, not silently
claimed as executed by this bounded attacker packet.
