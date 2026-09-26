# Theory274 — adaptive stopping saves calls but loses two fresh cases

The frozen success-adaptive policy solves4/8 new source orbits, exactly the
same set as uniform signed-eight and fewer than the inherited single worker's
6/8. It uses fewer calls than running all eight signed workers, but more than
the single control and has no selected path-cost improvement. This is a
bounded negative scheduling result, not a theorem against adaptation or AC.
`automatic_promotions=0`; no global native interface or atlas was changed.

## Freeze and scope

`theory274-ac-design.md` and its generated JSON were installed before any new
native move or test. Freeze SHA256:
`444d9c77b141567f76d90c0f5a8dc877fc1cd20f437ab60ed72757118d42b982`.
The fixed hash selects eight new signed orbits from1309 eligible orbits of
10560 length-eight unimodular literal sources, excluding122 historical signed
orbits from the Theory265–273 freezes. Source selection performs no native
moves or feasibility test and took1.15547 seconds, including deterministic
enumeration and pin preparation. Imports/process startup are not timed.

All arms retain the literal target `((1,),(2,))`, resource box `(7,10,58)`
and4096 author-native-call ceiling. Equal ceilings do not mean equal consumed
work after early success. Each arm/case is run once, with rotated order.
One inherited calibration is separate. No old full experiment was rerun,
and no pilot, retuning or discarded native computation occurred. Attempt001
completed. Three schedule/guard tests passed using mocks and zero native calls.

The adaptive arm runs identity with512 calls, stops on a literal certificate,
otherwise runs unsigned swap with512, then after two failed outcomes restarts
one genuinely signed worker with the remaining allowance. The signed action
is selected statically by fewest negative rows, lexicographic transformed
source and group element. Native outcomes govern whether later stages run;
there is no learning or fitted ranking. All searches restart from scratch.

Every worker reuses Theory273's paid boundary law. With q negative rows,
reserve2q atoms and q*(Lsource+2) work. Search the transformed source to the
positive literal target, lift with the inverse signed action, and replay both
interior and full literal paths. All these author-native calls are included.
No signed state merging, target-orbit acceptance, boundary cancellation or
free transport is used. Within-worker merging is only the inherited unsigned
target-fixed C2.

## Observed panel

| Arm | Fresh solved | Fresh native calls | Calls including calibration | Independent replay calls |
| --- | --- | --- | --- | --- |
| C2 single | 6/8 | 12052 | 12126 | 84 |
| Uniform signed-eight | 4/8 | 27990 | 28446 | 204 |
| Success-adaptive | 4/8 | 17112 | 17190 | 56 |

The shared successes are fresh04–07. Single additionally solves fresh01 with
cost `(A,B,W)=(7,8,39)` and fresh03 with `(7,8,36)`. Both portfolio policies
stop on quota there. Fresh00 and02 stop on quota in every arm. No full-cap
negative oracle was run; these are not infeasibility or optimality statements.
All three arms solve the separate calibration source.

Selected costs agree on each shared success, respectively `(7,8,39)`,
`(4,8,23)`, `(7,8,35)`, `(6,8,41)`. There are zero adaptive-only successes,
zero uniform-only successes versus adaptive, and two single-only successes.
The adaptive policy saves10878 fresh calls versus uniform signed-eight but
spends5060 more than single while missing two of its solutions. Thus savings
against a policy that always continues after success are not evidence that
the new allocator improves the strongest control.

The four adaptive fresh successes all stop after the identity pilot. The
other four fresh cases reach all three stages and remain quota stops; the
remaining signed restart adds no success. In particular fresh03 is solved
by the single worker after623 calls, just beyond the512 pilot. This is direct
evidence of the opportunity cost of the frozen restart policy, not grounds
to tune this panel retrospectively.

## Full accounting and verification

There are27 actual arm invocations and98 worker invocations:9 single,
72 uniform and17 adaptive. Total author-native work is57762 calls, decomposed
in `theory274-ac.json` into search, interior replay and literal-lift replay.
The independent inherited kernel makes344 additional calls, for58106 total
recorded native calls. It verifies every retained positive interior and lifted
certificate, exact literal endpoints, full state digests and all three costs.
This is an independent implementation from Theory270, not a fresh mathematical
lineage. All alternate successful worker certificates remain in the raw file.

The adaptive third-stage policy evaluates six signed source actions on each
of four failures:24 policy-selection actions over192 input letters, all
separately recorded. Worker source transformations, canonicalizations,
unused allowances, allocations and every stopping decision are retained per
arm. Selection transformations are algebraic relabellings, not native AC
steps, and are not hidden in the native-call total. No transition graph or
cache is precomputed. The complete run, tests and independent replay take
2.57952 seconds after startup; there is no memory or asymptotic performance
claim and no repeated timing experiment.

## Successor

The paid alignment theorem survives literal replay. This particular adaptive
allocator does not earn deployment. A fresh freeze could preserve a deeper
identity reserve or compare continuation against restart on different source
orbits, charging repeated exploration and all replay work. The present result
must remain unchanged: it identifies a two-case loss against single search
under these exact caps, not a universal failure of signed methods or adaptive
allocation. Main campaign adjudication owns any broader synthesis.
