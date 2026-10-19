# A testable integral route from the explicit involution to a Kummer target

This advisory records a newly identified successor route. Only the displayed
rational-function change of variables is checked here. The fibre, torsion,
integral-lattice and Kummer steps below remain candidate obligations for the
next campaign; they are not admitted conclusions of Theory437.

The independently reviewed actual involution on

    Q_a: y²=x³−r⁴(r−1)²(r−a²)²

has invariant equation

    v²=d(X³−(u−1−a²)²),    d=u²−4a².

Set x'=dX and y'=dv. Direct substitution, on d≠0, gives the exact model

    y'²=x'³−(u²−4a²)³(u−1−a²)².                 (1)

The inverse on this dense open is X=x'/d, v=y'/d. Thus (1) is a model of the
actual invariant function field, not an independently chosen K3 receiver.
The change is verified in `check_successors_v1.py`.

For a≠0,±1 the three finite roots ±2a and 1+a² are distinct. The expected
minimal elliptic fibre types of (1) are I0* at each ±2a, IV at 1+a², and IV*
at infinity. Indeed the finite orders of the j=0 coefficient are 3,3,2;
after the K3 coordinate change at infinity the order is4. A successor must
check minimality, the complete fibre configuration, and the chosen zero
section, rather than treating this order count alone as the theorem.

On the established nonisogenous locus E_plus not isogenous to E_omega,
Q_a has Picard number18. The degree-two symplectic quotient should preserve
the rational transcendental rank, hence have Picard number18. If the above
fibres are verified, their root ranks add to16, so Shioda–Tate would leave
Mordell–Weil rank zero. The trivial lattice determinant has absolute value
4·4·3·3=144.

There is a specific torsion test. In the height formula on an elliptic K3,
the four local maximum contributions would be 1,1,2/3,4/3. An order-two
section has trivial image in the IV and IV* component groups, giving total
contribution at most2, whereas a torsion section needs 4+2(P·O)≥4. An
order-three section has trivial image in the two I0* component groups and
again gives at most2. For other prime orders all four component-group images
are trivial. Every nonzero finite torsion group has a prime-order point;
therefore this calculation, once the height formula and component groups
are bound to this actual fibration, would prove torsion zero. It would give
absolute NS determinant144 and transcendental determinant144.

For the actual degree-two quotient f:Q_a⇢Y_a, retain the integral pushforward
on transcendental cohomology obtained from a resolution. Its expected norm
identity is f* f_* = 1+iota* =2 on T(Q_a), since the involution is symplectic.
Adjointness then makes f_* an integral lattice injection

    T(Q_a)(2) = U(2) ⊕ U(6)  →  T(Y_a).

The left determinant is144. The candidate determinant calculation above
would force index one. This is an actual integral pushforward comparison;
a rational Hodge isogeny or matching determinant without an integral map
would not suffice. Finally the relevant Kummer/Shioda–Inose criterion must
be checked with this exact integral Hodge identification to conclude that
this particular involution, rather than some abstract existence witness,
is Shioda–Inose. The explicit target could then be matched to the associated
abelian surface and its degree-three elliptic gluing.

Keep all these steps pending under the explicit-Nikulin/abelian-bridge
question. Smooth rank-jump fibres still admit the involution and (1), but
the rank18 determinant argument above does not apply to them. No field of
definition, abelian equations, donor marking, or integral descent follows
from this advisory. `automatic_promotions = 0`.
