# Theory260 secondary review: cut variance, reflection, and source boundary

Advisory role: independent skeptical review of the main agent's new cut and
reflection arguments and the source/payload boundary. This reviewer previously
implemented the finite equipment kernel, so this is independent of the main
agent's cut/reflection/planner work, **not** an independent review of that
equipment kernel. No held-out questions or keys were read. No frozen planner,
receiver, reflection, or search file was changed by this reviewer; no atlas or
grammar promotion and no commit was performed. `automatic_promotions = 0`.

Verdict: **no mathematical blocker in the reviewed claims**, with the bounded
implementation limits below. Two API observations were sent to the main agent
before writing this review. One prompted a main-agent change to the search
envelope guard, which was then independently tested; the other remains a
fixture-helper limitation rather than a defect in the supplied examples.

## Cut argument

The statement in `theory260-multirepresentable-cut.md` has the correct
variance. For `I_a(b)=1` when `a<=b`, a morphism `b<=c` acts from `I_a(b)`
to `I_a(c)`, so this is covariant on `B`. Under `P:A×Bop→Set`, it is a
point-to-`Bop` profunctor. In particular its representable at `u` has values
`Hom_B(u,b)`, not `Hom_B(b,u)`. The new nondiscrete two-object test checks
this using an actual reversed arrow table; it does not rely on the discrete
coincidence `B=Bop`.

For a finite upward-closed support `U`, every element is above some minimal
element. The natural coproduct-to-incidence comparison has fiber cardinality
equal to the number of these minima below that element. Therefore unique
coverage is exactly its bijectivity condition. Naturality follows because
postcomposition keeps the minimal-element summand label unchanged. When two
minima have a common upper bound, both labels survive there while the
incidence fiber is a singleton: the comparison remains surjective but is
not injective. It must not be replaced by Boolean support equality.

The empty-support case gives the empty coproduct and cannot be represented
by an object of `B`, since any representing object would contribute its own
identity. A nonempty row is represented exactly when its support has a
least element, equivalently one minimal element in this finite setting.
These facts also justify the single-representability rejection in the pilot.

The lower-ideal hypothesis gives the intended cut geometry, but the rowwise
proof actually only uses finiteness and upward closure. The proof does not
yet construct compatible family transport as `a` varies, nor a derived
equivalence for branching cuts. The text correctly presents these as
successor work, not as an implemented theorem.

## Finality versus representability

For the V-poset `0→1, 0→2`, its map to a point is ordinary final because its
single comma category is nonempty and connected. The unique arrows from
`0` define `const(0)⇒id`; naturality is the literal composition equation
`f∘(0→source(f))=(0→target(f))`. This proves nerve contractibility and hence
homotopy finality by a separate explicit argument. There is no terminal
object: neither leaf receives an arrow from the other. A right adjoint to
the map to a point would select a terminal object, so none exists, and its
conjoint is not representable. The terminal-only executable finality checker
correctly returns `unknown` in this homotopy subcase. No implication from
connectedness to contractibility, adjointness, or equivalence is being used.

## Reflection signs and naturality

Both displayed round-trip differentials agree with the convention
`Cone(f)^n=Y^n⊕X^(n+1)` and `d[−1]=−d`. In particular the map
`T(g)(z,y)=−y` is a chain map, and the signs in the two homotopies are correct.
For `TS(f)`, substitution gives

    (dh+hd)(u,v,w) = (u,0,w+f(v)) = (1-jr)(u,v,w).

For `ST(g)`, it gives

    (dh+hd)(y,z,v) = (y,-g(y),v) = (1-jr)(y,z,v).

The strict comparison directions are also correct: `(j,id)` maps `f` to
`TS(f)`, while `(id,r)` maps `ST(g)` to `g`. The first retraction generally
fails the arrow equation `t=fr`; the independent test exhibits this failure.
Consequently the paper's localized equivalence statement is not being
mistaken for strict inverse functors before localization.

For a commuting square `(a,b):f→f'`, the `TS` source map is
`diag(b[−1],a,b)`. Commutativity `bf=f'a` gives its naturality with `j`,
and the block formulas give naturality with `r` and `h`. On `ST`, the target
map is `diag(a,b,a[1])`; the equation `bf=f'a` gives naturality with `r`.
The independent test checks these equations, the chain-map equations, and
homotopy naturality on a nonidentity square `f=1`, `f'=2`, `a=3`, `b=6`
between two-term complexes with nonzero differential. This is additional
instance evidence, not a replacement for the displayed general block proof.

Cone short exact sequences and their natural long exact homology sequences
show that both reflections preserve objectwise quasi-isomorphisms. The
natural comparison maps have objectwise chain-homotopy-equivalent components,
so they become natural isomorphisms on localization. This justifies the
claimed elementary equivalence. All algebraic formulas use only additions,
negations, and module maps, so the stated division-free extension to modules
over a fixed ring is valid; the executable receiver remains bounded exact Q.

## Search source/payload boundary

`AtlasConstructiveSearch.propose` keeps retrieval and structured planning in
separate fields. It passes only the explicit `given` list to the planner;
neither retrieved record text nor source-card metadata is a constructor
argument. The new test supplies a fake source card containing an apparent
rational-chain payload: without `given`, there are no construction inputs
or candidates; explicitly supplying the same data enables a checked plan.
The fake retrieval avoids loading any benchmark question or key.

Execution checks current source pins, and the planner verifies the packet
digest then reconstructs the typed proposal graph before accepting the AST.
Explicit reviewer/evidence strings remain an external manual attestation,
not an authentication system or a mathematical proof. They do not waive
receiver guards. Separate source and structured portfolio caps are disclosed;
their union must not be reported as one equal-budget arm.

The initially inspected `run` implementation did not bind its outer question
to the construction packet and retrieval question. This was a provenance
limitation, not a route for source prose to become a payload: the inner plan
still regenerated from explicit inputs. After the observation was sent, the
main agent added the equality guard. The reviewed final search hash below
includes it, and the independent test rejects a changed outer question.
Full source-retrieval content is still not itself a signed mathematical
certificate, which is appropriate to its advisory role.

The helper `theory260_cut_pilot.poset` validates a thin category but does not
independently reject antisymmetry failure. Its fixed pilot inputs and this
review's fixtures are actual posets; no unrestricted poset-validation claim
should be attached to that helper. If it becomes a public receiver, add an
explicit antisymmetry guard in a separately recorded change. No such change
was made during this review.

## Checks and reviewed versions

Command: `PYTHONPATH=apoly python -m unittest test_theory260_cut_pilot -v`.
Result: **8 tests passed**. Coverage includes empty/unary/branching support,
nonempty target with empty support, disjoint branch supports and unreachable
objects, overlapping minima, nondiscrete opposite variance, the initial-object
finality separator, nonidentity-square reflection naturality, and the
source/payload distinction. The tests are new development controls, not a
held-out efficacy benchmark.

SHA256 pins at completion:

| Reviewed file | SHA256 |
| --- | --- |
| `theory260-multirepresentable-cut.md` | `e9d23b9b150487833713a2886572998bef26c502a919306f0ac4278c4b66a3d4` |
| `theory260-arrow-reflection-theorem.md` | `0c54f9ec23a3cac1138723ae5dd15b885701c8efd8b366b9ac5175c3b7459f76` |
| `apoly/theory260_cut_pilot.py` | `42edf3385edbe67b38f3ff4025af867730c9ff776e1159cc4f6a3ce90139d563` |
| `apoly/theory260_reflection.py` | `cbee85b5db42d15f4b6def4da8f7f1ba6dd3241f39cc4bbba3cfaf27080c7af2` |
| `apoly/theory260_search.py` | `0a6d9fa630fd1a27f87e0df6df2aa1fe9347537af9c8197c4575084605f493d5` |
| `apoly/theory260_planner.py` | `f0316cf8a285cbfdb64aaae81ac387de850dc7048a294dc46f2407a55a208cd4` |
| `apoly/test_theory260_cut_pilot.py` | `c96fe46c100d4d49fb11d40f05e3e2f58d24e818eb1e62099891465688e7ad93` |

Residuals: general noninvertible equipment squares, coherent cut-family
transport, arbitrary derived cut mutation, complete homotopy-finality
decisions, and formal kernel checking remain successor debt. Nothing in this
review resolves Hodge/Kähler native effectivity or permits automatic promotion.
