# Selected clock: every L2 graph domain, with explicit norm comparison

This is a new reviewer construction recommended for manual root adjudication.
It answers a scoped clause and does not close any original broader parent.

Let L be any nonnegative selfadjoint operator on a Hilbert space H. Use the
literal original driftless clock Psi(lambda)=int(1-exp(-lambda s))nu(ds),
with Psi(0)=0. Fix c>0 and define Psi_c(lambda)=Psi(c+lambda)-Psi(c).
Both functions are finite for every nonnegative real lambda. Directly from
the positive Levy integral,

  Psi(lambda)-Psi_c(lambda)
    = int (1-exp(-lambda s))(1-exp(-c s))nu(ds).

Thus 0<=Psi-Psi_c<=Psi(c). The bound is independent of lambda. For the actual
original Levy measure, this difference is strictly positive for lambda>0.
Consequently

  1+Psi_c(lambda) <= 1+Psi(lambda)
    <= (1+Psi(c))(1+Psi_c(lambda)).

For every real m>=0, taking powers preserves these inequalities. Spectral
functional calculus therefore gives exactly the same weighted L2 domain

  D((1+Psi(L))^m) = D((1+Psi_c(L))^m),

and on that domain the explicit weighted graph norms obey

  ||(1+Psi_c(L))^m v|| <= ||(1+Psi(L))^m v||
    <= (1+Psi(c))^m ||(1+Psi_c(L))^m v||.

These are graph norms for the powers, equivalent to their usual sum norms.
In particular D(Psi(L)^m)=D(Psi_c(L)^m) for m>0, and their intersections over
all m agree. Spectral truncations 1_[0,n](L)H provide a common dense core.
No change of Hilbert space, metric or underlying L is permitted in this
statement. The finite constant need not be uniform as c grows.

The identity operator is not a generator intertwiner: for every positive
spectral value the two scalar generator symbols differ strictly. The proof
is an L2 spectral argument. It does not supply a weak-star bounded analytic
semigroup on L-infinity, a cb sectorial estimate, a native EML/random port,
or a map between the original E81/Fermat/RDIC and changed flat receivers.
Those remain the exact missing producers of the parent commitments.

Primary-source guard: 2609.22898v1, semigroupCampanatospaces2.tex:340--433,
defines and uses bounded weak-star analyticity and operator-norm sectorial
resolvents. The displayed L2 weight inequalities do not establish that
source premise. This result is independently derived, not a source import.

Applicable local facets include t368-Gamma-L2-allorder-difference-domain,
t368-surprise-original-Gamma-Campanato-geometric-regularity-separator and
t372-frontier-analytic-actual-band-cb-sector-component, only for this new
same-L selected graph-domain clause. Their L-infinity, increasing-band/cb,
complex-sector and original-native comparison debts remain pending.
