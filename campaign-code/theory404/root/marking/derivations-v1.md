# Theory404 original marking: exact transport input and conic pencil

Root research within frozen test89, advisory until fresh mathematical review.
The receiver is the literal Theory396 transported Pham basis, not a newly chosen
basis defined by the geometric correspondence. No numerical kernel is promoted
to a rational lattice and no broad commitment is closed here.

## The actual marked path has an explicit rank-four connection

Put a_j(tau)=(1-tau)j+tau*zeta5^j, j=0,...,4, and
f_tau(x)=product(x-a_j(tau)). On the literal affine surface
v^2=f_tau(x)-u^6 use Omega_j=x^j dx wedge du/v, j=0,...,3.
The cover u=z*r, v=z^3*s, z^6=f_tau(x), s^2=1-r^6 pulls this
form to x^j dx/z^2 wedge dr/s. Thus the relevant character subsystem
is the twisted curve system omega_j=x^j f_tau^(-1/3) dx. Its four
classes form the nontrivial rank-one local-system cohomology on the
sphere with the five finite roots and infinity removed. All six local
monodromies are nontrivial; its dimension is four. This is one character
subsystem of the actual surface, not its whole rank16 coinvariant lattice.

Write f_x and f_tau for the two derivatives. For each j choose the unique
polynomial R_j of degree below five with R_j f_x = x^j f_tau modulo f.
The inverse exists because the roots are simple. Direct differentiation gives

  partial_tau omega_j - d(R_j f^(-1/3))
    = [(-x^j f_tau - 3 R_j' f + R_j f_x)/(3 f)] f^(-1/3) dx.

The bracket is a polynomial of degree at most three. Its four coefficients
are row j of the exact matrix A. Hence a column of periods on one horizontally
transported cycle satisfies P'=A P. `probe_original_connection_v1.py`
constructs all sixteen rational functions in Q(zeta5)(tau), verifies the four
polynomial identities, and keeps the four exact differentials. It also checks
a collision hostile: a repeated root destroys the modular inverse premise.

Only differences a_i-a_j enter the inverse denominators. On 0<tau<=1 the
imaginary parts of all five chosen fifth roots are pairwise different; at
zero the integers0,...,4 are distinct. Thus this actual path contains no
pole. The proper pair transport from Theory396 supplies its topological
marking; this calculation gives the previously missing differential system
on that same path.

At tau=1, put U=exp(pi*i/6)u and W=i*v. Then x^5+U^6+W^2=1 and
Omega_j=exp(pi*i/3) x^j dx wedge dU/W. On the oriented positive simplex,
the integral is B((j+1)/5,1/6,1/2)/30. This follows directly by the
substitution x=s_x^(1/5), U=s_u^(1/6), W=s_v^(1/2).
The actual signed Pham cycle adds the deck factor

 (zeta5^((j+1)(a+1))-zeta5^((j+1)a))
 (zeta6^(b+1)-zeta6^b) (-2).

The source2609.27301 formula is for the residue form dx wedge dU/(2W):
retaining the factor two avoids a normalization error. The resulting normalized
4-by20 matrix and its restriction to the old16 actual integer combinations
both have rank four over Q(zeta30). Nonzero Beta row factors and the fixed
coordinate phase are part of the endpoint data, not absorbed into rational
Betti coordinates.

## Certified continuation is a separate numerical obligation

The ball-arithmetic transport uses a constant polynomial-basis change
((x-2)/2)^j solely for conditioning; it converts its result back to the
literal monomial basis. On each complex disc |z|<=r a rigorously bounded
row norm ||A||<=M gives ||Y(z)||<=exp(Mr) for the local fundamental solution.
The Taylor remainder at |h|<r is at most

 exp(Mr) (|h|/r)^(N+1)/(1-|h|/r)

entrywise. Polynomial evaluation centered at each step reduces enclosure
loss without changing the equation. Interval matrix multiplication includes
every local remainder and rounding error. The initial order48 run produced
a valid but unusably wide enclosure whose determinant was not separated
from zero; it is retained as a failure control. A higher precision/order
run is evaluated separately. No claim of a useful final enclosure should
be inferred merely from a successful program exit.

Even a narrow complex period matrix is not the rational 4-by16 operator of
C, nor its twelve-dimensional rational algebraic kernel. One must compare
actual cycles or prove a separation bound for rational reconstruction.
The literal product cycle of Theory399 and its nonzero period remain an
independent input. Integral saturation, two/three-primary gluing and family
monodromy are separate obligations.

## The conics produce a genus-one pencil on the same surface

Use the positive-diagonal Poincare convention of the reviewed conic proof:
R_i=h+d_i, h^2=2, h.d_i=0, d_i.d_j=-2H_ij. In the actual ordered
E8 matrix, H_04=0. Therefore R_0.R_4=2 and F=R_0+R_4 has F^2=0,
F.h=4. The two conics are irreducible, so F has nonnegative intersection
with every irreducible curve (zero on its own two components). Thus F is nef.

It is primitive. Divisibility would divide F.h=4, and hence imply F/2
integral. But F/2-h=(d_0+d_4)/2 would then be an integral anti-invariant
class of square-2. The actual primitive anti-invariant lattice is E8(-2),
whose norms are divisible by four. This contradiction excludes division.
Huybrechts, Lectures on K3 Surfaces, Chapter2 Proposition3.10 (personally read from the author's draft, PDF page32), therefore
makes |F| a genus-one pencil. This last theorem is a written geometric
input; finite Gram checks do not independently prove basepoint-freeness.

This gives an actual geometric use for the conic equations beyond completing
the sixteen products. Alternative E8-root decompositions of d_0+d_4 give
candidate second reducible fibres and a concrete path to pencil equations.
Neither a section nor a cubic equation has yet been assumed.

The freshly pinned Pichon-Pharabod2401.05131v2 algorithm requires an elliptic
surface with a section and a specified cubic model; its certified periods
are distinct from heuristic numerical Neron-Severi recovery. The obvious
map (t,u,V)->(t,-u^2,V) instead lands on y^2=x^3+P(t), an isotrivial
rational elliptic surface with zero holomorphic two-forms. Its homology
cannot silently replace that of S. The new genus-one pencil must have its
own section or a Jacobian comparison constructed before that source applies.

## An actual original-marked cycle and its push

The order256,1024-bit continuation gives a narrow final transport with determinant
enclosed around -1.72711991642610169751. The written matrix is reparsed outward
before forming the period rows. For original complement basis vector0 the
certified holomorphic period is approximately

  4.29337746915642340262 + 11.18712043928985666263 i.

Its enclosure excludes zero. This is an actual integral combination of the
twenty transported Pham cycles; its precise coefficients are retained in the
comparison receipt. It is therefore not a divisor Hodge class.

For the SAME reduced correspondence, the inherited identities
C_*Omega_S=-c² Omega_A and C C^t=12 imply
C^t_*Omega_A=-12/c² Omega_S, with c the positive real cube root of3.
Thus the period of the actual integral homology push C_*lambda is approximately

  -24.76848724023344055061 - 64.53847858617208589649 i.

This is a receiver-local comparison square, using the exact established
correspondence identity and new original-marked period. It is not an independent
integration on the target and does not specify its four rational Betti coordinates.
The separately callable period service accepts an actual bounded integer vector,
returns its twenty original Pham coordinates and exact rational rectangle
arithmetic on the certified enclosures, and reports nonzero or unresolved.
It never promotes an enclosure containing zero to an algebraic class.
Seven direct positive, changed, zero-input and hostile tests pass.

The transport's earlier max_entry_radius metadata used a lexical maximum of
strings. The comparison receipt records the corrected conservative numeric
maximum from serialized enclosures; the erroneous summary field has no authority.
The actual per-entry balls and their determinant certificates are unaffected.
