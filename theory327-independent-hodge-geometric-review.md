# Theory327 — independent cut/bar/geometric review

Fresh cross-assigned review after the blind freeze and construction packets.
Advisory receiver-local scrutiny, not agreement counted as authority.
`automatic_promotions=0`. Baseline
`178580730367ed6e159134840d6da87153a1aced`. Only this review file was
written; the mathematical packets, code and source mirror were not changed.

## Frozen inputs and method

| Reviewed input | SHA256 |
|---|---|
| `theory327-hodge.md` | `83eaa97a858b070f61f97b0c1004ed5f8e918d66b29885a49b2e2c4b85ae3c99` |
| `theory327-relative.md` | `358228329106af03faf4c6b144700752a03c059d7df884168c209fe6248a0100` |
| `theory327-geometric.md` | `802397de5414af169e520670eede52d984397ca9034eb09f9db6f8a4657e196d` |
| `apoly/theory327_hodge.py` | `23ce2665ed3fcd8d7a339c92ca52ff38657df87954ee5443cdcbf0b5b45c12e4` |
| `apoly/theory327_geometric.py` | `e95e7327d1597cc892d20c3ab7e91e732e54a7e7715e54a4756342f7e478870d` |
| `theory327-hodge-evidence.json` | `f85783f9301e62298202c78ce39661eb23daed394b697ede81d93bc006b24be6` |
| `theory327-geometric-evidence.json` | `5363e210898de16e5058b6e0678f7f52122a2465b7a61c25e3aae9f298c74f6a` |
| necessary inherited input `theory325-hodge.md` | `4cee6c7c0fc07499e61fb1b339d062f347f15a37b784266da34ca36c672ad04c` |

Read all three new written proofs, their modules, focused test sources and
evidence. Inspected the necessary inherited W-domain boundary/Ehresmann
argument; did not replay its old test suite. No new general-source theorem
audit, official-version verification or corpus mutation was performed.

Independent diagnostics were inline exact computations, not new evidence
mutations: two new rational quartic targets using separately written
polynomial arithmetic; both cut endpoint-layer leading coefficients;
arity-three marginal equations at two new rational gauges; an arity-nine
one-e slice of 18 words; Chern discriminants and circle distributional signs.
The slice is a falsifier search beyond the old bounded checker, not an
all-arity proof by sampling.

## 1. Actual cut, plumbing and the local membrane obstruction

The logarithmic branch determines increasing s on both arcs: the value
`(s-1)/(s+1)` goes from minus infinity to0 on `[-1,1]`. With the stated
attachments, the D arc and Eold arc close in opposite component directions.
The exceptional coordinates obey the conic equation identically, and their
interior projective ratios give one embedded exceptional arc, not a
multiple winding.

I independently expanded the endpoint layers. For `s=sign+epsilon*lambda`,
the leading numerator/denominator for x are
`1-2 sign lambda` and `1+2 sign lambda`. The imaginary z coefficient
is `2 sign/(1+2 sign lambda)=sign*(x+1)`. Thus the minus layer has
`z=-i(x+1)` and the plus layer `z=i(x+1)`. For negative epsilon their
parameter ranges are exactly `lambda:0->-infinity` and
`lambda:+infinity->0`, respectively. This recovers both adjacent component
arcs; merely keeping the open exceptional limit would lose them.

The local r-blowup chart has nonzero Z derivative at each new node and
parameter exactly `epsilon=r E`. It supplies ordinary multiplicity-one
plumbing. The two smoothed internal edges form a tree inside the component
graph, so their contraction preserves its sole integral H1 generator. The
displayed incidence map retains the two outer Eold attachments. The cut
uses every central edge once in a coherent orientation and maps to the
generic two-edge cycle once: its primitivity is not assumed from rank alone.

The remaining topology input is the actual inclusion into W. The inherited
proper smooth Kummer family and regular outer t-boundary justify
manifold-with-boundary Ehresmann transport. The central isolated I4
neighborhood's retraction remains a pinned source/topological input; the
regular annular fibration adds a collar only. Under these hypotheses,
the explicit component/plumbing paths identify the actual cut with the
transported primitive class of `H1(W,Z)=Z`. I found no missing extra
vanishing-cycle relation in the fixed W domain: its centre retraction and
smooth domain transport already account for its full topology.

Consequently the obstruction to a membrane **inside W** for nonzero m is
valid over Z and Q. Ambient existence follows separately from
`H1(K3,Z)=0`; it is neither a constructed membrane nor an evaluated
regulator. The relative exact-sequence and affine period ambiguity statements
are compatible with fixing the actual one-chain boundary.

The Gauss–Manin continuation is honestly conditional. The moving-chain
boundary term cannot be dropped. The equation
`L(D_a)Omega=d eta` must be based on the *global cohomology-class*
Picard–Fuchs annihilator, not inferred from the single matching period Z
alone; the written packet invokes that native identity and still requires
the globally patched eta, ambient membrane and transport. KLM/Asakura sign,
Tate and integral-period normalization are separately retained. No regular
forcing coefficient, analytic bound or fixed-parameter nonvanishing is
obtained from this conditional route. This boundary is essential to admission.

## 2. All-arity suffix-bar action

I checked the actual finite DGA products against the retained differential:
in particular `d(ee)=de e+e de=de`, and the other nonzero products obey
Leibniz and associativity. The stated suspension is degree minus one,
`b1=-s d`, `b2=(-1)^|a|s(ab)`. Suffix extension with the prefix-degree
sign is a left-comodule operation, not a coderivation; treating it as an
arbitrary-interval insertion would change the equations.

The arity-three marginal solution has exactly one gauge parameter. Its
complement antisymmetry holds for every parameter, so endpoint symmetry
does not select the diagonal-local gauge. I independently checked two
additional rational parameters. Removing r3 leaves the stated nonzero
length-three core; it is a genuine repair.

The all-arity core proof is exhaustive. For homogeneous boundary words
every differential/product contribution is zero. With one e, the unary
replacement contributes `-(-1)^n epsilon_c`; either the initial e-v
product or the preceding c-e merge contributes its opposite. Mixed boundary
labels make both cores vanish. With two or more e's, no single differential
or binary merge removes all of them. A v is retained in every surviving
input core, and the possible terminal product is zero. These cases also
cover n=2. At n=1 the two endpoint terms cancel. Graded coaction makes
the anticommutator itself a comodule map, so vanishing length-one cores
determine the full operation by conilpotent induction.

Every R output ends in v, hence every possible second suffix contains v;
`R²=0` follows directly. Eighteen arity-nine one-e diagnostic words passed,
but the preceding written recursion, not these checks, establishes all
arities. The degree and F/DecW statements agree with desuspension. The
inherited W amplitude is genuinely n-1 and unbounded; the old first
obstruction is not repaired by receiver relabeling.

The finite Betti/Tate square commutes **with the log input also scaled by
tau^-1**. At fixed unscaled ell the two R operators would instead differ
by that Tate factor. The packet explicitly retains both v and ell scaling,
so its scoped finite enhanced-bar comparison is valid. It supplies no
enhanced native compact-support sheaf comparison or singular-Betti
multiplicative realization, and therefore no broad categorical hard gate.

## 3. Quartic inverse and stack tangent receiver

The generic quartic inverse matches its fixed constant/quadratic/linear
coefficients. The remaining two coefficient residuals have independent
value/derivative tests at t, determinant `-t^6`; the argument is valid
exactly when ta is nonzero. Two unrelated rational parameter sets reconstructed
coefficientwise using my independent polynomial arithmetic. The zero-root
retained point follows by direct x=0 compiler expansion. The opposite
marking has the genuine y=2/t pole and fibre determinant -2, not a
discriminant-ramification excuse. Critical a=0 and q=0/infinity remain
different guards. No unmarked full-fibre enumeration follows.

For `P(1,1,k)`, k=2,3, the transition matrices are differentiated coordinate
maps with invertible overlap determinants; their triple and inverse identities
have the correct directions. The mu_k character multiplies both tangent
components and is intertwined by those Jacobians. The Euler quotient kills
the infinitesimal gauge and has a unit rank-two minor. Thus its Chern
polynomial follows from an actual exact sequence, not inferred labels.

The map from P2 is genuinely a map to the quotient stack: take the line
bundle O(1) with sections U,V,W^k of the required powers; there is no
simultaneous zero. Its pullback proves h² nonzero. The Cox-open Picard
argument makes algebraic line bundles integral characters. Consequently
negative splitting discriminants -4 and -3 obstruct every possible sum of
two line bundles, not merely a bounded list. The source's strict rank-below-
dimension condition fails here. Full tangent inertia blocks coarse pullback
even when its determinant inertia is trivial at k=2; determinant data alone
is not a valid descent receiver.

## 4. Smooth currents, dd^c and the circle Green bounds

The bump recurrence is the chain rule with `r'=2t r²`; all powers of r
are dominated by exp(r), so every boundary jet vanishes. The factorial
coefficient bound and rational exponential tail correctly bound normalization.
The irrational period guard is unchanged, and positive here means
semipositive current, not a strictly positive Kähler metric.

Equal-mass even periodic bumps give odd H vanishing near0 and1/2. This
makes the d-primitive invariant under the Kummer involution and zero near
fixed-point neighborhoods. The potential Phi is even and **locally
constant**, not necessarily zero, near those neighborhoods. Extension by
its corresponding constants is exactly the condition needed for a smooth
potential on the resolution.

For `G=(y²-y+1/6)/2`, the derivative jump is -1, so its periodic
distribution satisfies `G''=1-delta_0`. With `Phi=-G*k` and mean-zero k,
`Phi''=k`. Under `d^c=-d composed with J`, this gives
`d^c Phi=-H dx1` and the correct positive-sign
`dd^c Phi=k dx1 wedge dy1`. The sup bounds use `||k||_1<=2`;
the L2 bound uses the mean-zero circle's first eigenvalue4pi². All are
the declared circle/coordinate norms, not bounds for a missing Ricci-flat
K3 Green operator. No metric, GH or algebraic-cycle statement is admitted.

## Review verdict and residuals

No blocking proof gap was found for these **stated local constructions and
conditional obstructions**, under the explicit inherited/source-backed
topology inputs. The strongest admission boundaries are the global rather
than single-period GM annihilator; log-scaled finite Tate comparison;
q/marking/infinity chart; full inertia rather than determinant; and circle
rather than geometric metric norms. Preserve all of them verbatim in typed
integration. None of the broad Hodge or categorical gates is discharged.

Remaining producers: actual normalized ambient regulator membrane/global
primitive and analytic bounds; native all-arity sheaf/singular-Betti comparison;
infinity-chart enumeration; building interpretation of the actual nonsplit
bundle; and a metric-dependent Green comparison. A later change to these
inputs can reopen the scoped results; this review is not a permanent
ontology or an automatic promotion certificate.
