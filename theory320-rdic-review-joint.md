# Theory320 independent RDIC review of the joint geometric-response family

Reviewed files before main integration fixes:

- `theory320-joint.md`, SHA256
  `263c37d23cf163710b75626bc6fc55b46e60f112f0628d1f7a9aeda3f142f19d`.
- `apoly/theory320_joint.py`, SHA256
  `42ea536f3dd3462899fb89f256810d2fba82e93be5233d49bceeb886ceb7c306`.
- `tests/test_theory320_joint.py`, SHA256
  `1a70a83b1527fd51fcf86db48f10c2e370bd42c0be2982813a959e1c2422c3da`.

Role: independent skeptical review by the fresh RDIC sentinel after its blind
packet was frozen. Six joint tests ran and passed. No joint files edited.
Automatic promotions = 0.

## Reconstruction and verdict

The explicit geometric and analytic construction checks out within its
declared decomposable calibration. The sections have exactly the degrees
claimed because x has pole order two and y pole order three at O; their
leading pole coefficients prevent hidden origin zeros. The only same-factor
overlap between plus and minus divisors is x1=2 at t=4. For t!=4 there is
no common divisor component, so the two local equations are a regular
sequence in the smooth fourfold. The fibrewise regular complete intersection
has the constant relative codimension needed for the stated flatness argument.

The explicit moving factor ring has basis 1,x,y,xy over Q[t]. At t=0,
x has order two in the local parameter y, so x squared has multiplicity
four. At t=1 the two ramification points each occur with multiplicity two.
There is no loss of degree in the nonreduced collision.

The Chern calculation gives c2(N)=2h1h2 and
c2(N tensor H^3)=20h1h2+18 times the five other pair classes. Independently,
the ordered divisor degrees give the same six coefficients. The principal
ratio (x1 squared-t)/(x1 squared-u), intersected properly with the fixed
minus divisor, is a genuine Chow rational-equivalence certificate for the
allowed parameters. This does not rely on equality of Betti classes.

The local analytic normalization x1 squared=u^4 is valid after choosing
a sufficiently small coordinate neighborhood at P. At a general point of
a distinct-factor minus component the remaining equation has a regular
coordinate v, giving (u^4-t,v). The regular Koszul complex at t=0 and the
degenerating Jacobian response are genuinely different complexes.

For the specified four-branch L2 response, M-star M=16 t^(3/2) I.
The primitive of I has squared normalized-trace norm
(1/16) integral t^(-3/2) dt, which diverges, whereas the logarithmic moment
is finite. Kernel zero and dense range follow directly from multiplication
by a nonzero scalar magnitude a.e.; nonclosed range follows from the absent
bounded-below estimate. The isolated nonreduced fibre contributes no dt
trace, so its scheme multiplicity must remain separate. The pullback of
the original energy under t=r^4 is |du/dr| squared divided by 4r^3 dr,
which still diverges. Changing to an unweighted dr metric changes the receiver.

## Two required scope clarifications sent to the main agent

1. In section 4 choose epsilon sufficiently small that the local normal-form
   chart and unit removals from section 3 apply, in addition to epsilon<=1.
   An arbitrary upper bound epsilon<=1 by itself does not specify that chart.
2. The service currently emits `Koszul_regular_at_collision=True` and the
   fixed response flags even for input parameter 4 or arbitrary t. They are
   true reference facts about the t=0 family germ, but are not current-fibre
   assertions for every submitted parameter. Tag or nest this companion
   explicitly as the fixed t=0 collision response, separate from
   `section_pair_regular` and current-fibre output. In particular no valid
   t=4 codimension-two section producer may be inferred from those flags.

Authority remains explicit written geometry and analysis with exact finite
companions, not an arbitrary geometric constructor, formal analytic proof,
nondivisor Hodge discovery, or implication from L2 response failure to
obstruction of algebraic cycle transport. Subject to the two scope fixes,
no mathematical blocker was found.
