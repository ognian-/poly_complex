# Independent late NS and bounded runtime review

This review is confined to the new NS coefficient-cover tower and its written
normalizations, the zero/infinity formal chart checker, and the two proposed
Theory418 callable services. It does not certify every campaign result.

## The actual coefficient cover

An independent tuple-permutation closure of the three inherited, certified
monodromy permutations has order144 and acts regularly on the selected ordered
conic-pair orbit. Its kernel on the nine retained tau phases has order16. Direct
commutator enumeration gives a subgroup of order2, central even in the full
order144 group. Every square in the kernel lies in that subgroup, so the
quotient is (C2)^3. GAP identification on this independently reconstructed group
agrees with SmallGroup(16,13). The central involution fixes r,b,c and negates g
on all144 interval-certified initial coefficient labels.

The pair (first-conic label, tau phase) distinguishes all144 labels. The
functions r,y=b−2,h=g/(c sm), together with tau, recover the first coefficient
conic by c=sm²h² and g=(a−1)h³. Their displayed field tower has degree at most
2·4·2=16 over tau and separates every point of the actual generic degree16
fiber. Thus its degree is exactly16; it is the selected function field, rather
than a different cover suggested only by a matching order. The argument uses
the inherited certified continuation and connected regular cover as inputs.

I independently rebuilt the original polynomial B²−A³ in the quartic quotient
Q(r)[y]/(y⁴+6Ly²+16Ly−3L²), obtaining exactly
t z(t²−z²)(t²−a²z²). This verifies the coefficient reconstruction against the
original receiver. The quartic discriminant is
−110592(r−1)^8(r+1)^8(r²+1)^4/r^12. Its possible branch points and the zeros or
poles of r/y lie above a=0,1,−1,infinity.

The independent expansions give the four unit-root models stated by the root
proof. At zero, z=ry has four distinct nonzero limiting roots of z⁴+6z²−3;
k=h/r then has two distinct roots. At one, the long and short scalings give
16z−3 and z³+16, and k=t³h or th is a unit. At minus one, the quartic is
(y−6)(y+2)^3; the triple-root scaling gives −8(z³+2), with h a unit.
At infinity v=1/r and z=y/r reduce the quartic to the same zero model, while
w²=u(1+u³) is smooth with w uniformizing and u of order2. These implicit
equations have invertible derivatives at their retained unit roots, so they
provide actual normalized local branches, not merely a valuation count.

On the intermediate degree-eight quotient, the radicand r/y has respective
orders 2, −6, −2, 0, 0, 0 at zero, the two one-chart types, the two minus-one
types, and infinity. All are even. Away from these points it is a unit. Over
algebraically closed characteristic-zero constants the connected quadratic
cover is therefore everywhere étale. Riemann–Hurwitz gives genus49→genus25;
the Prym has dimension24. Writing div(r/y)=2D gives a nontrivial degree-zero
two-torsion line bundle: if D were principal, the radicand would be a constant
times a square and the connected quadratic cover would split.

This does not identify the Prym with the octic rank24 sector. Original marked
H4/de Rham comparisons, principal-function scalar transitions, Chow descent,
and an expanded fourteen-variable component ideal remain outside the result.

## Executable scope

Fresh CLI tests used shape2, offset3/4, u7 in the corrected Mellin service,
and ell2/3 in the moving elliptic isogeny service. The latter returns degree-six
rational coordinates, checks the source/target equations, and retains its
unselected lambda branch. Singular input ell−3/2, the sharp Mellin boundary,
and a fabricated original-rank24 marked receiver were rejected. The actual
service dispatcher also accepted the new ell2/3 request as a checked instance.
This is useful partial construction, not a marked cycle.

The original281 services are an exact prefix of the proposed283-service
registry. Both additions are separately callable; the native rule/interface
union remains436/443. The corrected Mellin version expressly disqualifies the
old unguarded numerical certificates. This review checks the corrected
contract and fresh executions; its analytic correctness also depends on the
earlier, separately pinned mathematical review of the branch-disk correction.

All declared selected implementation/dependency/evidence pins passed. An
independent copied-leaf mutation with an old expected digest was rejected
before evaluation. This is a selected pre/post snapshot boundary: dynamically
nested imports, the lower-level Sage launcher and external Sage/Arb packages
are not a hermetic transitive snapshot. A restored A after A→B→A remains
accepted by content pins. The proposed runtime states these limitations.

The standalone NS checker is not one of the283 registered services. Its
two-branch version, SHA0772db442fc36d9497aad7590af01cd34a785c8f1d8f74cfd5d88962c6e24dd4,
was tested at zero with phases(2,2), order3, and infinity with phase1, order7.
It retains abstract constant-field generators and verifies residuals using
min(valuation, absolute precision), so a zero big-O series is not mistaken for
unlimited precision. Invalid infinity phase was refused. Root subsequently
extended a separate v2 checker; those new one/minus-one executable branches
are not certified by this review. Their written local models are included in
the independent mathematical review above.

The policy evidence has22 paired traces,11 cases,2 mathematical families and10
actual callbacks. Each policy reports6 bounded abstentions,2 invalid inputs,
2 checked instances and1 useful partial. No model was trained, training ESS
is0, and no ranking or generalization gain is claimed. I checked those counts
and bounds against the evidence; I did not rerun the full policy experiment.

Three early reviewer-harness mistakes are retained in the logs: a polynomial
keyword used a Python alias rather than its ring-variable name, a local
polynomial shadowed an input-path variable, and a dispatcher success wrapper
was initially compared with its nested result's status. Corrected runs pass;
none is evidence of a producer mathematical failure.
