# Blind orthogonal probe: total variation does not control Shannon entropy

This is an advisory guard separator on a changed, explicitly named receiver.
It is not a claim that the original GEM Gamma mixtures have divergent entropy.
No corpus source or Theory413 proposal was used.

Use the fixed countable alphabet of nonnegative integers. Let P be point mass
at zero. For every integer n at least two, let M_n = 2^(n^2), put mass 1-1/n at
zero, and distribute the remaining mass uniformly on {1,...,M_n}. Call this
probability distribution Q_n. Its tail atoms have mass 1/(n M_n), so

    d_TV(P,Q_n) = (|1-(1-1/n)| + M_n/(n M_n))/2 = 1/n.

In base-two units its Shannon entropy is exactly

    H(Q_n) = h_2(1/n) + (1/n) log_2(M_n) = h_2(1/n) + n >= n.

Thus the total variation distance tends to zero while the finite entropies
grow without bound; H(P)=0. The exact rational checker verifies normalization,
the total variation identity and the tail entropy lower bound on the five
declared finite examples n=2,3,4,8,16. It does not formally prove the displayed
all-n argument. No entropy log evaluation is necessary for the lower bound:
each tail atom contributes log_2(n)+n^2 at least n^2 per unit tail mass.

The same diagonal distributions are normal states in the commutative algebra
ell-infinity of this alphabet. This observation needs no claim about a
particular heat operator, quantum geometric receiver or physical clock.

Falsifier of an unqualified proposed TV-to-entropy adapter: instantiate that
adapter on these distributions with their changing finite support sizes.
The adapter must carry a dimension bound, an energy constraint with a proved
entropy continuity estimate, or a suitable uniform integrability hypothesis.
Which such guard holds for the original Gamma/normal-UCP receiver remains a
separate question. The retrieved original Theory365 TV result remains an
inherited input and is neither challenged nor rediscovered by this probe.

There is an independent atomicity guard for finite digital approximants: if
P is atomless and Q has finite support S, then P(S)=0 and Q(S)=1, hence their
total variation distance is one. This conditional measure-theoretic statement
does not identify any undeclared digital output law with the original GEM
truncations. It sharpens the retained distinction between the two receivers.

Authority: fresh written elementary derivation plus separately saved finite
exact rational checks; advisory pending root adjudication. No automatic
promotion, native execution, standing-client discharge or Lean proof.
