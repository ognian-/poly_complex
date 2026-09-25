# Theory272 — independent solid receiver review

Baseline `a436032b688980c514780ae6f0e5e21968ab7c75`.
This review is independent of the solid construction author; its reviewer
previously worked on the disjoint AC lane. Author files and the source mirror
were read but not edited. `automatic_promotions=0`; main owns admission.

## Verdict and inspected authority

No blocking mathematical error was found in the stated receiver-local
claims. The actual tower bonds, adjunction direction, cohomological shift,
infinite localization quantifier, and nonconservative-sections guard all
survive reconstruction. The all-index proofs, not the finite arithmetic,
support these conclusions. No Lean or native solid-category execution is
claimed.

Inspected the entire Theory272 solid packet, JSON, code, and tests; necessary
Theory266 Sections 1–3; all of Theory267; and the complete Theory271
all-object exchange proof as the required inherited dependency. Read the
entire mirrored `2403.08472v3/source/general_solid.tex` after explicit
blind-freeze authorization, without downloading or editing it. Its digest is
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
The review JSON pins each inspected mathematical/code artifact and the
baseline atlas/grammar manifests, and verifies every author dependency pin.
No prior infinite result was recomputed merely as a trust ritual.

The source supplies the static finite-type base, colimit-preserving fully
faithful symmetric-monoidal discrete embedding, compact solid products and
internal Hom, and the explicitly bounded compact-coefficient product lemma.
It does not identify solid objects with their global sections. The new
coreflection and coefficient classification are local deductions, not quotes
or automatic source promotions.

## 1. Actual triangle and native orthogonality

At level n, use the cofiber triangle `M --t^n--> M -> Q_nM`; from n+1 to n
the first two maps must be `(t,1)`. Commutativity is the identity
`t^n t=t^(n+1)`. Giving both terms identity bonds would not define this
diagram. At n=0 the quotient is zero. Taking the stable-category limit of
these actual triangles gives `T(M) -> M -> Lambda M`. The first map is
evaluation at zero because compatibility gives `t^n x_n=x_0`; the second
is the actual quotient/completion unit. The tail inclusion n>=1 is initial
for this inverse-limit indexing category, so the extra zero stage does not
change completion.

For `V=colim(B --t--> B --t--> ...)`, closed internal Hom gives
`Hom_internal(V,M)=lim(M <-t- M <-t- ...)`, including the map induced by
`B -> V`. This is internal Hom in the solid category, not external Gamma.
Since multiplication by t is invertible on V, it is invertible on T(M).

For t-invertible N, the spectrum `Map(N,Q_nM)` has t^n both invertible
(through N) and nullhomotopic (through the actual B/t^n-module target).
It is therefore zero in all degrees. Mapping out of N preserves limits,
so `Map(N,Lambda M)=0`. The triangle then identifies
`Map(N,T(M))=Map(N,M)`, proving that T is the **right** adjoint to the
t-invertible inclusion. On that subcategory evaluation is an equivalence.

It follows that `T(M)=0` exactly when M is right orthogonal to all
t-invertibles, and exactly when its completion unit is an equivalence.
Mapping the triangle into any such complete object proves the claimed
**left** adjunction for Lambda. The kernel is precisely the t-invertible
subcategory. No reversal of an orthogonality or adjunction is required.

## 2. Defect shift, image, and restricted coreflection

The predecessor provides the unit-compatible equivalence
`Lambda(LM)=Lambda M`. Its compatibility matters: the completion unit of
LM, followed by that equivalence, is the same map as theta_M. Both factor
the original completion unit through the E-localization, and the target is
E-local; the localization universal property identifies them. Thus the
triangle for LM proves `D(M)=T(LM)[1]` with the submitted cohomological
shift, not its inverse.

Theory271's countable exchange intertwines the **actual** multiplication
bonds and evaluations, yielding `T L = L T`; it is needed for this second
description, not for the first triangle or adjunction. Limits of E-local
objects are E-local by idempotent-localization mapping properties. Hence
T(LM) is both E-local and t-invertible.

For N in this intersection, `LN=N` and `Lambda N=0`, so `D(N)=N[1]`.
Therefore `D(D(M))=D(M)[1]`, and every N occurs as `D(N[-1])`. This proves
the essential-image statement, not merely containment. The right adjunction
for `D[-1]` is valid on the E-local category. On all objects it is the
composition `T L`, and the submitted text correctly does not reverse the
E-localization adjunction. The completion reflector restricted to E-locals
has exactly the stated kernel.

The compact-generator criterion uses mapping **spectra** and the entire
source-supplied family of compact solid generators. Representable mapping
functors preserve this limit, and the generating family detects zero. The
nilpotent case is sound even with a supplied nullhomotopy: the finite
geometric polynomial makes the Roos map a homotopy equivalence; no
infinite coherent summation is needed.

## 3. Pure lim-one hostile and finite-precision trap

For `R=Z[[t]][1/p]`, the intersection of `t^n R` is zero, and t is
injective. Thus compatible ordinary sections of the repeated-t tower
vanish. The actual completion of R is `Z[1/p][[t]]`, via its surjective
quotient tower. Applying Gamma to the native triangle therefore gives
H^0(T)=0 and H^1(T)=`Z[1/p][[t]]/R`. The shift in Section 2 places this
same quotient in H^0 of Gamma D, as claimed.

Independently, the Roos equation for `y_n=p^(-n)` forces
`x_0=sum_{j<N}p^(-j)t^j+t^N x_N` for every N. Each coefficient of x_0 is
therefore forced to equal that of `sum p^(-j)t^j`, which has no uniform
p-denominator and is outside R. This argument does not assume R is
t-adically complete. Modulo t^a, the finite sum
`x_n=sum_{j<a}p^(-(n+j))t^j` solves every recurrence. The same obstruction
is invisible at every finite precision, not merely missed in a finite test.

## 4. Arbitrary denominator sets and the linear-growth hostile

I checked all three branches separately. If one nonzero s has zero
constant, factoring off a positive power of t shows that inverting s
inverts t. Completion vanishes while `Z[[t]][S^-1]` remains nonzero in
the fraction field of a domain. If every constant is a unit, all
denominators act invertibly on every actual K_n and on E, so localization
changes neither side and the canonical comparison is an object-level
equivalence. Gamma conservativity is not used in this positive branch.

If all constants are nonzero, modulo t^n the inverse formulas identify
localization at s(t) with localization at s(0). This identification is
compatible with the actual quotient maps. Arbitrary S causes no failure:
localization is filtered, each individual element has one finite denominator
s in S, and B is compact for the left-side section computation. The
surjective ordinary quotient tower computes the right side without lim^1.

Choose p dividing one nonunit constant, so every `p^(-j^2)` belongs to
the target coefficient ring. For an arbitrary proposed denominator s,
put `a=v_p(s(0))`. Expanding its inverse gives denominator exponent at
most `a(1+j)` in degree j, even for an arbitrary integral formal-series
numerator. At `j=a+1` the hostile exponent is larger by exactly one.
This is a **single** hostile series excluding **every** s, not a different
series selected after each proposed denominator. It works when S is
infinite and when the proposed s has a=0. The all-index convolution
criterion is equivalent to `s f in Z[[t]]`, and is not a finite decision
procedure.

For `q=p-t` and `f=sum p^(-k)t^(2k)`, the even-degree coefficient of
`q^e f` is `p^(-k) C_e` once `2k>=e`, with
`C_e=sum_l binom(e,2l) p^(e-l)`. Only even powers of `-t` contribute;
every summand is positive. Therefore C_e is nonzero, and taking
`k>=v_p(C_e)+1` leaves a nonintegral coefficient. This proves all-exponent
nonmembership while the coefficients still have linear denominator growth.
No unproved cancellation assumption or reversal of a necessary bound occurs.

## 5. An explicit independent Gamma-invisible hostile

The submitted warning about testing only the unit can itself be given a
native counterexample. This is an additional reviewer reconstruction, not a
claim quoted from the source or silently inserted into the author packet.
Put `A=B/(t-1)=Z[1/2]`, let J be countably infinite, and form the canonical
map of solid A-modules

```
iota(A^J_ordinary) -> P_A := product_J^solid iota(A),
H := cofiber of that map.
```

All projections define the map; no product is transported through iota.
Exact products and the finite free resolution of B/(t-1) give

```
P_A = cofiber(t-1 : product_J^solid B -> product_J^solid B).
```

Thus P_A is compact, by the source's compactness of solid products and
finite exact closure. Applying Gamma to the defining map for H gives the
identity on the ordinary product A^J, concentrated in degree zero, so
`Gamma(H)=0`. As H is an A-module, t acts as 1 and `T(H)=H`.

Nevertheless H is nonzero. If it vanished, `iota(A^J)` would be compact.
Full faithfulness and colimit preservation of iota would then imply that
the ordinary complex A^J is compact in D(B). Compact ordinary objects are
perfect; over the noetherian B their degree-zero cohomology is finitely
generated. But A^J is not finitely generated over B (nor A): its standard
coordinate vectors stay linearly independent after tensoring with Q.
This contradiction proves H nonzero.

Consequently `Gamma T(H)=0` while `T(H)!=0`: Gamma alone genuinely fails
to decide the general native completeness criterion. This example is
**not E-local**. The unit-constant polynomial t-1 acts invertibly on E,
while it annihilates H, so `LH=0`; it supplies no Gamma-invisible nonzero
D(H). The restricted E-local version of that stronger question is left
open, not conflated with the example proved here.

## 6. Finite arithmetic, execution scope, and residuals

One reviewer-owned exact rational/integer checker, importing no author
module, verified 7,800 coefficient bounds for 200 quadratic denominators,
132 sparse-series hostile coordinates, 135 finite Roos equations, and
1,000 superlinear gap identities. It also checked every submitted dependency
pin. The full standalone checker source is retained in the review JSON;
runtime was about 0.0361 seconds, descriptive only. The author's unit suite
was read but not replayed. There were zero native solid-object executions
and zero mathematical bounded searches. One initial CLI invocation omitted
`-c` and failed before Python ran; it is retained in the execution ledger
and is not mathematical evidence.

No counterexample to the submitted theorem was found. The finite checker
does not validate the native stable category, its internal Hom, or infinite
localizations by sampling. Those depend on the written reconstructions and
pinned foundations above. The unbounded all-object exchange theorem remains
an inherited dependency for `T L=L T`; no other new argument silently
widens the bounded source tensor lemma.

Perfectoid input realization, effective descent, and ComparisonNerve remain
unsupplied. No new Tor-amplitude, dualizability, or Gamma-conservativity
claim is justified. The actual solid comparison now has a precise native
defect criterion; applying it to a different receiver still requires actual
objects, maps, and a separately justified adapter. Main must independently
adjudicate this review's optional Gamma-invisible construction before adding
it to authoritative records.
