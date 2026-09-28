# Theory300 Hodge — actual symmetry correspondences exhaust the Fermat receiver

Advisory receiver-local proof for main-agent adjudication; campaign baseline
`92b9639a989c7bb8b37701ece169ad56fb0c5ca2`, `automatic_promotions=0`.
No external source or mirrored-corpus file was consumed in this lane.

**Outcome.** Every rational degree-four Hodge class on the **specific signed
Fermat octic fourfold** `X_(0,0)` is represented by an actual signed rational
algebraic cycle. Its primitive rational Hodge rank is **5881**, and its full
rank including `h²` is **5882**. This is a Fermat-fibre theorem, not an
all-smooth-fibre theorem and not a general solution of the Hodge conjecture.
The novelty claimed is a native constructive atlas realization, not a first
proof of the classical Fermat case. The parent corpus lane separately checks
the historical theorem and its precise attribution; no source theorem is
substituted for the receiver-local proof below.

The substantive new operation is an actual signed-coordinate symmetry
adapter: it transports the proved exceptional-centre cycle producers into
15 overlapping opposite-pair receivers, and transports the literal native
ABCD complete intersections into 45 disjoint rational character orbits.
An elementary multiplicity argument proves that these are all the rational
Hodge possibilities. In particular this covers **1672 rational Hodge
dimensions at the Fermat point inside the inherited rank4504 non-Tate
projector remainder**. The rank4504 is not a rational Hodge dimension and
its all-fibre obligation is unchanged.

## 1. Precise inputs and authority boundary

The following are necessary inherited proved premises, not conclusions
manufactured by the finite enumeration:

1. The full primitive Betti character representation of the smooth Fermat
   fourfold has one-dimensional lines indexed by
   `alpha in {1,...,7}^6, sum(alpha)=0 mod8`. A line of sum `8k` has type
   `(5-k,k-1)`. Rational Betti orbit projectors group the characters under
   all units `1,3,5,7 mod8`. Theory293 section2 derives this from the
   integral diagonal action and equivariant Betti/residue comparison.
   The proof there is not restricted to its selected e-sector; only its
   example enumeration was so restricted.
2. Theory297 sections2–4 resolve the actual degree64 product map and prove
   algebraicity of every rational Hodge class in `P_zero`, the receiver
   where `alpha0+alpha1=0` or `alpha3+alpha4=0 mod8`. In particular it
   supplies actual signed rational cycles in the smaller first-pair-zero
   receiver. Its producer takes rational (1,1) divisor classes on named
   exceptional blowup centres, realizes them by divisors, and pushes them
   through the resolved maps. This is an actual geometric existence theorem,
   not an unspecified assumption that products of curves satisfy Hodge.
3. Theory293 section3 constructs the actual signed rational native cycles
   `A,B,C,D`. Their complete intersection has degrees `(2,2,4)` and ideal

       (x2²-a*x0*x3, x5²-a*x1*x4,
        x0^4+x3^4+i*(x4^4+x1^4)),   a^4=-2.

   Its containment, saturation, regular-sequence property and actual CI
   Betti comparison were checked. The four cycles, obtained by the specified
   diagonal pullbacks and rational projector e, span exactly the unit orbit

       O_* = orbit(1,1,6,5,5,6),     Gram(A,B,C,D)=32*I4.

The source comparison, resolution, divisor theorem, and native CI formula
remain these pinned inherited mathematical premises. New finite tests
corroborate the new symmetry and classification steps; they do not re-prove
topology, Lefschetz (1,1), or the old resolution as a ritual.

## 2. Signed-coordinate permutations are actual Fermat automorphisms

Write

    F0=sum_j epsilon_j*x_j^8,
    epsilon=(1,1,-1,1,1,-1), eta=exp(pi*i/8),
    lambda_j=1 if epsilon_j=1, and eta otherwise, y_j=lambda_j*x_j.

Then `F0=sum y_j^8`. For every permutation sigma of six coordinates define

    a_sigma(x)_j=(lambda_sigma(j)/lambda_j)*x_sigma(j).       (1)

Term by term, `epsilon_j*(lambda_sigma(j)/lambda_j)^8`
equals `epsilon_sigma(j)`, so (1) preserves F0. This gives a literal
complex algebraic automorphism, with an algebraic inverse, of the native
signed fourfold. Its graph and inverse graph are actual correspondences.
The eta powers in all45 exceptional orbit routes are frozen in the JSON.

The pullback sends a character alpha to beta specified by

    beta_sigma(j)=alpha_j.                                  (2)

Scaling and the residue volume determinant can change a residue column's
nonzero scalar, but cannot change this support. We use the **actual pullback
of a cycle**, not a guessed scalar normalization of its residue polynomial.
Thus no missing determinant factor is being suppressed in a claimed Betti
column. Pullback preserves rational Betti classes, the Hodge structure and
the intersection pairing, even though the automorphism need not be defined
over Q. Rational cycle coefficients and arithmetic field of definition are
different assertions here.

For any unit-stable support O the character projector

    p_O=sum_(alpha in O) (1/|G|) sum_(g in G) chi_alpha(g)^(-1)*g^*

has rational coefficients: unit Galois action permutes its summands. It is
therefore represented by an actual signed rational sum of diagonal graphs.
All projectors below are degree-four cohomological projectors; no
Chow-idempotence or arithmetic descent of their individual generators is
needed or claimed.

## 3. Opposite-pair routing is a cycle producer, not a similarity argument

Suppose alpha has an opposite pair `alpha_i+alpha_j=8`. Every unit multiple
has the same opposite pair. Choose sigma with `sigma(i)=0,sigma(j)=1`,
and send the remaining indices in ascending order to2,3,4,5. Formula(2)
sends the **entire rational orbit** into the inherited first-pair-zero
receiver.

If v is a rational Hodge class in that orbit receiver, `a_sigma^*v` is a
rational Hodge class in the inherited zero-pair receiver. Premise2 supplies
an actual signed rational cycle Z with `[Z]=a_sigma^*v`. Then

    (a_sigma^-1)^* Z                                      (3)

is an actual signed rational cycle with class v. Its construction is the
old resolved exceptional-centre producer followed by a literal inverse
automorphism. This proves a receiver-local implication for every class,
not merely an equality of character counts. It does not list a numerical
divisor basis of every exceptional centre; that more explicit enumeration
is not claimed.

There are only15 choices of pair. Let Q_ij be the associated conjugate of
the first-pair-zero projector. They commute: at the Fermat point each is
diagonal in the character decomposition. The union projector is

    R_pair = 1_prim - product_(i<j)(1_prim-Q_ij).             (4)

The identity here is the primitive degree-four identity, represented by
the usual diagonal minus the ambient `h² tensor h²/8` correspondence in
this degree. Formula(4) is an actual rational correspondence under
composition and sum. An explicit nonoverlapping decomposition, for any
fixed ordering Q1,...,Q15, is

    R_pair = sum_k Q_k * product_(l<k)(1_prim-Q_l).           (5)

Every summand sends rational Hodge vectors to the Q_k receiver, where (3)
applies. Thus overlaps do not cause a false dimension sum or a loss of
cycle generation. Equivalently one can decompose directly by rational
orbit projectors and use the frozen deterministic route.

## 4. A short exact classification of every rational Hodge orbit

The Betti rationality criterion in premise1 says that a rational orbit
supports Hodge classes exactly when

    sum_j (u*alpha_j mod8)=24 for u=1,3,5,7,                (6)

where residues lie in1,...,7. The conditions for u=7 and5 follow from
those for u=1 and3 by negation: six nonzero residues have total complement
48. This is not a test of alpha and -alpha alone.

Let n_r be the multiplicity of r and set

    d1=n1-n7, d2=n2-n6, d3=n3-n5.

Since there are six coordinates, direct subtraction gives

    sum(alpha)-24 = -3*d1-2*d2-d3,
    sum(3*alpha mod8)-sum(alpha)=2*(d1+2*d2-d3).

Hence (6) is equivalent to the integer condition

    d2=-d1, d3=-d1,
    or equivalently n1-n7=n6-n2=n5-n3.                    (7)

Now suppose there is **no** opposite pair. Then `n1*n7=n2*n6=n3*n5=0`
and `n4<=1`. If d1=d>0, condition(7) forces

    n1=n5=n6=d, n2=n3=n7=0, 3d+n4=6.

Consequently d=2 and n4=0. If d<0 the complementary argument gives two
copies each of2,3,7. If d=0 all non-four multiplicities vanish, forcing
n4=6, which contradicts no opposite pair. Thus the **only** exceptional
multisets are

    (1,1,5,5,6,6), (2,2,3,3,7,7).                        (8)

Each has `6!/(2!^3)=90` ordered characters. Units act freely, exchanging
the two multiset types; hence there are180 characters and45 rational
rank4 orbits. This classification is an elementary proof, not a bounded
search that has been promoted to completeness.

For transparency the companion independently enumerates all14707 primitive
characters and all30 Hodge multisets. It finds5881 rational Hodge
dimensions, of which5701 have an opposite pair. The complex primitive
H22 dimension is9331, not5881. The hostile pair-free character
`(1,1,4,6,6,6)` is complex middle type, but its unit k-values are3,2,4,3;
it supplies no rational Hodge orbit.

The unit action is **not free on all characters**. The opposite-pair
receiver has one orbit of size1,70 of size2 and1390 of size4, giving
`1+70*2+1390*4=5701`. In particular `(4,4,4,4,4,4)` has rank1, not4.
Only the45 pair-free orbits in(8) are proved to have size4. No global
division by phi(8) or free-orbit shortcut enters the dimension calculation.

## 5. Forty-five explicit native CI correspondence routes

The multiset of the seed `(1,1,6,5,5,6)` is the first one in(8). Its
u=3 multiple has the second multiset. Therefore for each of the45 target
rational orbits O there is a literal permutation sigma with

    a_sigma^*(O_*)=O.

The exact receipt gives a canonical sigma for each lexicographic orbit
representative, including the seed unit and eta powers. The four actual
cycles

    a_sigma^*A, a_sigma^*B, a_sigma^*C, a_sigma^*D           (9)

span O. Their independence follows from the actual inverse automorphism,
or from preservation of the inherited Gram32*I4. Distinct rational orbits
are orthogonal: diagonal polarization invariance pairs a character only
with its negative, which is in the same unit orbit. Thus the180 specified
rational cycles in(9) form a basis with Gram **32*I180** for the complete
pair-free rational Hodge receiver. This is an actual native CI producer
family, not a collection of hypothetical curve factors or divisibility
claims about integral cycles.

Every rational Hodge orbit is now either in section3 or section5. The
ambient class h² is a literal codimension-two linear section. Together
these prove the stated rank5882 full rational Hodge algebraicity theorem
for X_(0,0).

One useful stronger bookkeeping statement retains the non-Hodge sectors:
R_pair has projector rank13243 and its rational Hodge rank is5701.
The rank180 CI projector is disjoint. Their sum has rank13423, with an
actual algebraicity guarantee for every rational Hodge vector in it.
The remaining projector has rank1284 and complex H22 dimension150, but
**zero rational Hodge dimension at this fibre**. This is not a claim that
the residual projector is zero or that its complex H22 lines are algebraic.

## 6. Receiver comparison, hostile controls, and deliberately unpaid debt

The inherited Fermat rational Hodge dimensions split as follows:

| Inherited family receiver | Rational Hodge rank at(0,0) |
| --- | ---: |
| Zero-pair receiver | 2107 |
| Tate-surface receiver | 2070 |
| Four-elliptic non-Tate receiver | 32 |
| Remaining non-Tate projector | 1672 |
| Total primitive | 5881 |

Sections3–5 prove algebraicity of the last1672 as well. They do not turn
the all-smooth-fibre rank4504 projector into a rank1672 bundle of Hodge
classes. The previous all-fibre algebraicity-projector rank10203 and its
rank4504 complementary obligation are unchanged.

The larger symmetry is unavailable generically. In the all-plus chart
the family is

    sum y_j^8+s*y0^4*y1^4+t*y3^4*y4^4.

Swapping y1 and y2 changes its equation by
`s*y0^4*(y2^4-y1^4)`, nonzero for s!=0. Therefore the Fermat routes cannot
be parallel transported as algebraic cycle producers by assertion. A
changed receiver or an independently constructed relative correspondence
would be needed. Some individual permutations survive special subloci;
no exhaustive relative classification is claimed.

The following routes were considered and left honestly open:

- The inherited four constant-j1728 elliptic maps already use four of the
  five holomorphic lines in the relevant deck eigenspace. The remaining
  `(3,3,2)` character does not itself supply a fifth constant elliptic map;
  the other Hodge component and actual variation must be analyzed. No
  no-go theorem or additional all-fibre map was proved in this lane.
- The new global-at-Fermat rational cycle result does not divide an integral
  cycle. It does **not** give integral representatives for either of the
  Theory299 glued half-cosets, and does not decide whether the quotient
  of `(Z/2)^2` there is zero. A rational representative of an integral class
  is insufficient to discharge that integral obligation.
- Absolute graph coefficients a_m,b_m remain uncomputed. Neither symmetry
  orbit sizes, Gram matrices, graph degrees nor this exhaustion supplies
  their missing absolute comparison.

All cycles and correspondence coefficients here are rational; complex
algebraic field-of-definition constants are allowed. Individual generators
need not descend arithmetically over Q or from a root-labelled parameter
cover. No effectivity, minimal denominators, integral saturation of the
180-cycle lattice, Chow-idempotence, or general Hodge assertion is made.

## 7. Validation, pinned dependencies, and strongest successor

The new companion and tests check the full multiplicity criterion,
all720 signed permutations, rational-orbit compatible pair routing,
all45 explicit exceptional CI routes and disjoint supports, exact ranks,
the failure of generic permutation symmetry, strict integer inputs and
JSON serialization. The actual correspondence and Betti arguments are the
written proof above with the named inherited premises.
All nine tests passed in1.044s, including the imprimitive-orbit hostile.

Runtime command (the wrapper resets the directory to /):

```
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly:/home/ogi-agent/github/poly_complex /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/tests/test_theory300_hodge.py
```

Necessary inherited SHA256 pins:

```
theory293-hodge.md          dea4a1a03432a68b884b980994e2ea0a2d3eeb19b627d2d14e1a16a6e19d3d8b
theory293-review-hodge.md   fb6529bf2b96977e3beb378635bf386b91ca013e6d43aa1b5dea84b0dd4979f6
theory297-geometry.md       11004e88f913fb2f3a21c1193e801188083b2f02b4070ed51ff4f9f5e5d72070
theory297-review-geometry.md de6991a97ba1ace36f395ff24abd69d7d31706b68f8af30a5dc8338f1e56da89
theory299-hodge.md          b01f013aa2abfbf05afdc42ee6f2b42608e7732ffaa32b8816f1bee1d68e688e
theory299-review-hodge.md   be175c7299fd63208bece6a85e791e15f7f18988f9a4e6729dcd0ff737ba7552
```

The strongest relative successor is now concrete: determine which of the
45 native CI orbit families admit actual relative algebraic producers on
specified Hodge loci, using marked connection/CI equations rather than
generic S6 symmetry. A complementary integral successor is to intersect
the new automorphic CI cycle lattice with the known rank347 plane+ABCD
gluing lattice and construct literal cycles for its two half-cosets; a
rational projector application is not enough. The multiplicity criterion
and commuting-projector union identity are small reusable Lean candidates;
formalizing those kernels would not certify the inherited geometry.

Parent campaign owns fresh halo/corpus/trajectory lanes, literature-priority
comparison, independent review, authoritative atlas/grammar integration and
commits. This bounded lane changes none of those records itself.
