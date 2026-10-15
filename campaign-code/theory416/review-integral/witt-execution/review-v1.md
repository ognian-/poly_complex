# Fresh review of the finite Witt F,V,R implementation

Verdict: accept the new separately callable, bounded degree-one construction
under its explicit source-dependent quotient theorem. This followup does not
alter the sealed integral review. Root adjudication remains the promotion
boundary; automatic promotions are zero.

The producer's 55-file seal was checked before testing. The independent
review derives the component orders from the polynomial weight theorem and
the exact nilpotent boundary, derives F,V,R from rational weights, and compares
all324 operator columns,338 induced kernel/image/cokernel columns and81
naturality columns. Every comparison passes. The review also recomputes the
minimal additive source closure and image closure and executes52 fresh valid
mixed-coefficient/word requests and20 hostile requests through the public CLI.
The valid cases include bounded64-letter words, short nonzero mixtures,
negative coefficients, extremal allowed coefficients and source-kernel
controls. Invalid levels, boundary crossings, wrong source/target rings,
coefficient types and bounds, wrong vector width, excess word length,
unsupported dt/full-complex fields, duplicate keys and nonfinite JSON numbers
all return typed rejection and exit2.

## Mathematical sufficiency of the bounded quotient

The inherited written proof is used as a theorem input, not replaced by an
order table. Its essential ingredients are Hesselholt's polynomial basic
forms and operator formulas, initiality Proposition2.5, truncation-independence
Corollary5.7, and the degree-zero kernel Lemma7.1. The last lemma by itself
would not establish the differential-Witt quotient; the explicit initiality
argument supplies that step.

At leveln, write a weight as a/3^(n-1), reduced to j/3^s. Its polynomial
one-form coefficient group has order3^(n-s). The source indices1..9 lie
strictly below the ideal boundary10 at every level and have no quotient
relations. The target indices1..27 include exactly the ideal boundary27.
At that boundary the minimal degree-zero Witt-ideal generator is
3^(n-1)[d]^(27/3^(n-1)), and its derivative coefficient is27. It vanishes
in lengths1,2,3; in length4 it imposes27B1=0 on a polynomial group of order81.
This independently derives the target order27 at that component.

There is no hidden multiplication relation inside these windows. After
restriction is commuted to every factor and every ideal input, the inputs
remain W_n((x^m)) at their shortened lengths. F and V preserve the scaled
weight index while changing length; products add nonnegative weights and d
preserves weight. Strictly below the ideal's first weight there is no ideal
factor. At the first weight, only weight-zero scalars can multiply the
minimal degree-zero ideal generator; no positive-weight one-form factor
can enter the window. Thus degree-zero derivatives and their F,V,R closure
exhaust the possible boundary one-form relations. Relations formed above
the window cannot be brought back unnoticed by R: moving R to their input
factors either retains the weight exclusion or kills the shortened
coefficient. Corollary5.7 separately excludes extra relations introduced
by using an ambient truncation set with lengths above4.

The constructor implements this bounded presentation through a first
nonzero Witt-coordinate valuation condition, actual differentiation and
operator closure, with gcds computing the cyclic relation subgroups. It
computes the boundary rather than inserting the nine former image orders.
Its sufficiency remains mathematical authority from the source and this
weight argument. It is not a solver for arbitrary Witt ideals or weights
outside the stated window.

## Actual operators and generated modules

The independently reconstructed formulas agree in every case, including
F(D1,j)=j Bj, V(Bj)=(3/j)D1,j when3 does not dividej, and the ring-map
coefficient3j on D1,j. The inverse ofj is taken only in a3-power coefficient
group wherej is a unit. No division by3 is introduced. Restriction correctly
kills the maximal denominator at the shortened length.

The original nine length-four seeds generate all nine source components at
each of the four levels under additive F,V,R closure. The image obtained
by mapping that generated source agrees with the additive F,V,R closure
of the nine original images. The target's27-weight space is a safe closed
envelope; no minimality claim about that ambient envelope is needed.

| Length | Source | Kernel | Image |
|---|---|---|---|
|1|C3^9|C3^9|0|
|2|C9^3 + C3^6|C3^3|C3^9|
|3|C27 + C9^2 + C3^6|C3|C9^3 + C3^6|
|4|C27 + C9^2 + C3^6|C3|C9^3 + C3^6|

These groups are reconstructed by exhaustive enumeration in each cyclic
source component, not by trusting the producer's gcd classification.
Different source components map to different target weights, so the cyclic
calculations determine the complete selected-module kernel and image.
Actual embeddings independently reconstruct all induced kernel and image
operator matrices. In particular F carries the length-four kernel
9D1,1 isomorphically onto the length-three kernel9B1, while R kills it.

The cokernel of this selected source into the chosen27-weight target
is C3^27 at every level. Its induced F matrices have rank27, V matrices
are zero, and each one-step R matrix has rank9. Comparing the actual saved
matrices gives R²:length4→2 rank3, with nonzero entries(1,9),(2,18),(3,27),
and R³:length4→1 rank1, with entry(1,27), using one-based indices and
coefficient1. These are finite four-level invariants; no inverse-limit or
infinite-tower statement follows. The two-term comparison has degrees-1,0
and this selected ring map as differential. It is not the full de Rham-Witt
differential, full ring-map cokernel or a derived/solid comparison cone.

Inclusion of the t-free rings and evaluation at t=0 still provide compatible
split maps to the actual F3[t] receivers. The computed cyclic groups are
additive modules over the constant Witt coefficients. Arbitrary polynomial
multiplication and full W_n(F3[t])-module closure are outside the service.
Public start-level initialization deliberately applies R to the original
length-four seeds; it does not assert that such restricted input alone
parametrizes all lower-level source groups. Those lower groups are reached
by F from the original seeds.

## Execution authority and effort

This is a new executable source adaptation: it constructs component
presentations, all operator and comparison matrices, generated subgroups,
induced quotient maps, and arbitrary bounded mixed inputs with strict
receiver guards. The documented public invocation and changed-input tests
satisfy the requirements for a separately callable checked constructor.
There are no native grammar ports and no formal proof claim.

The producer's new26-unit substantive estimate contains22 estimated units
of source-to-execution implementation and4 units of independent controls.
The22 units are eligible as new implementation effort; this is an estimate,
not measured labor inferred from test counts. None of the earlier14 written
Witt units is reclassified. This followup review contributes6 estimated
substantive units and zero protected execution credit. Root must combine
these with the full campaign allocation without double counting.

Remaining obligations are unchanged in kind: multiplication beyond the
finite envelope, absolute dt, the full compatible differential and comparison
with the seven negative cotangent classes, filtered PD/Nygaard, the actual
integral AS3 comparison and solid limits. Runtime registration/projection
is a separate root-owned integration task and must preserve the selected
source/envelope scope and no-native-authority guard.

Reproduce the independent checks with:

```sh
python campaign-code/theory416/review-integral/witt-execution/independent_checks_v1.py
python campaign-code/theory416/review-integral/witt-execution/check_restriction_composites_v1.py
```

The scripts read the sealed producer packet and write only this followup
review directory. No producer mathematics, prior review, global file or git
state was changed.
