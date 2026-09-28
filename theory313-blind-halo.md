# Theory313 — frozen blind benchmark sentinel

Baseline: `7c3180e319b03915b24ea2b0dbb0f32ff07733f0` (closed Theory312).
Fresh bounded sentinel; no Theory313 plan/results, corpus mirror, external
literature, or expected conclusions were read. Theory312 results are baseline
inputs, not discoveries of this pass. The companion JSON pins byte hashes,
semantic digests, client versions, residual digests and search bounds.
Advisory packet only; `automatic_promotions=0`; no atlas/grammar edits.

## Exact sentinel outcome

All four v31 specifications still declare their 15 hard obligations open.
Their normalized residual ASTs equal the `standing_residual_after` arrays in
the closed Theory312 conditioned packet. All 15 expected output types were
compared exactly against the 11 Theory312 grammar additions (P45023–P45033):
zero literal output-sort matches. This is a bounded signature check, not a
global no-path theorem, compositional search, or inference from names alone.
The native receiver guards were also read; no hard discharge is proposed.

| Client | Obligations (full stable IDs in JSON) | Blind receipt |
| --- | --- | --- |
| Classical Hodge | cycle passage; global cycle span; filtered period | Unchanged open. One scoped explicit-CM specialization below; no rank4072 reduction. |
| Categorical Kähler | off-diagonal response; native arrow; same object; nonlinear moment | Unchanged open. A graph square or strict algebraic fold supplies no conjecture-specific geometric arrow or full nonlinear response. |
| Discrete-Lie | equivariant chain map; measurable boundary; apartment gluing; rigidity | Unchanged open. Q8 crossed-module interchange does not supply a named lattice/building action, boundary map or globalization. |
| Condensed-perfectoid | finite-free comparison; solid base change; tensor/limit exchange; realization | Unchanged open. A finite integral lattice extension is not a completed-tensor or effective-descent comparison. |

Old hostile examples were retained, not replayed. The Hodge packet's old
`residual_after` prose is interpreted through `theory312-halo-interpretation.md`:
rank128 is inherited from Theory311, and Theory312's graph rank64 lies inside
the already-covered rank6300. Uniform coverage10635 and complement4072 stay
unchanged; 4072 is projector rank, not a count of rational Hodge classes.

## Independently identified scoped reopening: the smooth CM fibre s=t=0

Candidate `T313-BLIND-CM-ZERO`: specialize the actual two-isogeny (Theory312
graph arithmetic, equations16–18) to `s=t=0`, with the same chosen `c` and
`c^4=-4`. This is allowed by `(s^2-4)(t^2-4)!=0`. The anti-diagonal map becomes
an actual pointed endomorphism `psi:J_0^c -> J_0^c` with `psi^2=[-2]` and
`dual(psi)=-psi`. Hence `id,psi` are Q-linearly independent: a scalar rational
psi would square to the impossible rational square -2. The inherited elliptic
Hom description then makes these a rational CM Hom basis.

The coefficient calculation gives `j(J_0^c)=8000`, but equality of j is NOT
used to manufacture any map. The actual map and its composition are inherited
literal geometry. On rational H1 choose any nonzero v; `(v,psi v)` is a basis,
so psi has matrix `A=[[0,-2],[1,0]]`. Exact integer arithmetic gives

    A^2=-2I, det(A)=2, det(I-A)=3,
    Gram(D_id,D_psi)=diag(-2,-4).

The off-diagonal entry is `deg(id-psi)-1-2=3-1-2=0`. For a retained surface
orbit O of size q, Theory312's actual native cup formula consequently gives

    Gram(C_id,O, C_psi,O), including q deck translates each,
        = diag((q/4) I_q, (q/2) I_q).

The six orbit sizes `(4,4,2,2,2,2)` therefore yield 32 independent native
rational cycles, with dual multipliers `4/q` and `2/q` in the respective
blocks. This is an explicit specialization of the inherited conditional
rank32 statement, not a new general Hodge theorem or a uniform rank gain.
Main-agent receiver-local adjudication is still required. No new service or
automatic atlas binding is installed by this packet.

Reproducible small arithmetic core (standard-library Python, exact fractions):

```python
from fractions import Fraction
A = ((0,-2),(1,0))
mul = lambda X,Y: tuple(tuple(sum(X[i][k]*Y[k][j] for k in range(2))
                              for j in range(2)) for i in range(2))
det = lambda X: X[0][0]*X[1][1]-X[0][1]*X[1][0]
assert mul(A,A) == ((-2,0),(0,-2))
assert det(A) == 2 and det(((1,2),(-1,1))) == 3
assert Fraction(256*(64-3*8)**3, 8**2*(64-4*8)) == 8000
assert sum(2*q for q in (4,4,2,2,2,2)) == 32
```

Hypotheses/guards: smooth named elliptic models over C; Q Chow coefficients;
chosen finite-root cover and origins; actual degree1 and degree2 maps; both
degree16 curve channels; the six Tate surface orbits; the named degree64
native transfer; inherited cup orientation and Koszul sign. Signed classes
are not asserted effective, integral, or individually descended from the
root cover. The class basis is only for the named rank64 receiver on this
fibre. It has no non-Tate component and leaves the4072 complement untouched.

Falsifiers: a failure of the literal self-map/negative-duplication specialization,
of the named native transfer/orthogonality hypotheses, or of the displayed
nondegenerate cup matrix defeats this scoped claim. Outside `s=t=0` the same
formula is generally an inter-fibre isogeny, not this self-endomorphism.
Repeating j8000 or merely matching a type is not a construction certificate.

## Bounds and handoff

Four client sentinels; 15 hard obligations; 11 new grammar signatures; one
small exact CM specialization calculation. Zero atlas reconstruction,
compositional searches, primitive/interface executions, old hostile replays,
source retrievals, corpus reads, broad gate discharges, or promotions.
Literature, conditioned halo, trajectory policy and campaign-wide integration
belong to the parent campaign and were intentionally not attempted here.

Deep reopening is justified only for the scoped explicit CM-cycle basis if
useful to the frontier. Other clients reopen only upon a literal native output
or checked adapter satisfying their stable obligation and receiver guards.
No bounded absence is frozen as a permanent impossibility.
