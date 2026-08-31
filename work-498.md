# Work 498 — adversarial frontier of the intersection theorem

Status: complete. Date: 2026-08-31.

## Outcome

Twenty-five constructive counterfixtures attack stronger statements around
Work 497.  These are not environmental replays.  Each fixture either gives
an exact counterexample to an overextension or says what extra mathematics
would be needed to reopen it.

All attacks passed across fifteen categories: geometry, serialization,
orientation, basepoint, gauge, fold order, coefficient type, flatness,
observers, ETP, coherence, incidence, typing, presentation, and ontology.

## Load-bearing hypotheses

The nested forest theorem genuinely uses all of the following:

- **acyclicity**: a declared fold self-loop is rejected, because a cycle can
  retain holonomy;
- **face disjointness**: even a closed forward/reverse use of a fold edge in
  an attaching word lies outside the proved normal form;
- **units**: zero has no inverse with which to construct a vertex frame;
- **ordered paths**: exact noncommuting \(S_3\) transports give
  \(G_hG_c\ne G_cG_h\);
- **separate components**: bridging the side root to the main root changes
  the component count from two to one.

This is useful delimitation, not a reason to abandon the excluded cases.
A fold cycle should be reopened by choosing a spanning tree and retaining
the residual cycle holonomy.  A face-crossing fold calls for a relative or
groupoid normal form whose attaching word is transported during collapse.

## Three selective relation probes

The attacks reveal a sharper internal architecture.  The three faces are
not redundant instances of “flatness”:

| face | equation | selective role | principal blind observer |
|---|---|---|---|
| `k` | \(K=1\) | normalization / killed-loop flatness | graph cycle data without the face |
| `[x,y]` | \(AB=BA\) | nonabelian interaction and based-word incidence | abelian characters and ordinary \(d_2\) |
| `t²` | \(S^2=1\) | two-torsion and involutive monodromy | torsion-free actions and valuations of signs |

The carrier is therefore a small *selective probe array*: killing,
commutation, and torsion test different failure modes.  That is stronger
than treating all three 2-cells as an undifferentiated relation list.

Exact nonflat fixtures violate each equation separately.  Work 492 then
turns each violation into nonzero \(d_1d_2\), so no homology is assigned to
the resulting non-chain-complex.

## Convention attacks

Noncommuting permutation witnesses make four otherwise easy-to-hide errors
visible:

- \((ab)^{-1}=b^{-1}a^{-1}\), not \(a^{-1}b^{-1}\);
- cyclic basepoint shifts can be conjugate without being literally equal;
- gauge-conjugate generator matrices can differ entrywise;
- reversing the frozen right-Fox convention makes the exact `ABC=1`
  sentinel violate the chain law.

The same witnesses show why the order of the nested choice/history frames
is mathematical data even though the resulting forest transports are
gauge-exact.

## Observer and typing attacks

The strict losses remain independent:

- integer deck/action characters kill `t`, while `t=1` survives modulo 2;
- prime valuation kills the rational-unit sign;
- exponentiation kills logarithmic deck number;
- symmetric root data kills sheet order;
- ordinary abelian homology kills the nontrivial ETP commutator `[t,x]`;
- the commutator's ordinary boundary is zero although its archived word has
  length four;
- additive measure on labels `2,3` gives `5`, while multiplicative transport
  gives `6`.

The last witness blocks a tempting but false merger: a measure may pair with
or be acted on by transport, but it is not transport merely because both
decorate the same complex.

Directed ETP repair is also kept outside the local-system lane: the map
`(0,0,2,3)` is not invertible.  Conversely, flat ETP transport demonstrates
that `t` need not commute with `x` or `y`; the presentation never imposed
that extra relation.

## Coherence and serialization

The carrier has integral \(H_2\cong\mathbb Z\), but its archive supplies no
3-cell.  A homology class is not silently promoted to a coherence witness.
That line remains open once literal 3-cells or syzygies are provided and
\(d_2d_3=0\) is tested.

Semantic and byte identity are also separated.  An unsealed semantic
mutation is rejected; compact and canonical byte serializations can differ
while decoding to the same sealed semantic object.  This protects the
mathematics without treating formatting as ontology.

## Reopening register

Nothing here is frozen as a permanent dead end.  Six extensions retain
explicit entry conditions:

1. fold cycles — spanning-tree gauge plus residual holonomy;
2. faces crossing folds — transported relative/groupoid relators;
3. nonunits — partial maps, relations, or correspondences;
4. higher coherence — supplied 3-cells or syzygies;
5. measure/transport interaction — a typed pairing or action;
6. analytic approximation — domains, branch guards, and error certificates.

~~~text
report  Coh_poly/work498-holonomy-intersection-attacks/v1
digest  3e0ae087b5982d623b720057296beec488881c2ffd7e2f6bb550731e5aea1d0e
~~~

> **Freeze evidence, not ontology.**
