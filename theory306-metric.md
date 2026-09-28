# Theory306 — simultaneous native existence beside noisy enclosure

Baseline `7167b0488ef73250facf822c724368dd04055ffe`. This receiver advances
Theory305's expressly unpaid correlated-feasibility obligation. It concerns
the known addressed one/two-apex triangle model, not unknown incidence or
authentication of an unrestricted external apparatus. No corpus mirror was
read. The following proofs are elementary receiver-local arguments; exact
companions and hostile controls accompany, rather than replace, the proofs.
Independent review and main-agent adjudication remain separate.

## 1. One geometry, every observation

Fix positive rational intervention epsilon and distinct positive rational
codes c_i. Native parameters are positions p_i in R and heights h_i>0. Set

    a_i=1/(2h_i), mu_i=1+epsilon c_i, lambda_i=a_i/mu_i,
    w_i=(1-p_i,p_i)^t, L=[[1,-1],[-1,1]],
    R_theta(z)=zI-sum_i[a_i w_i w_i^t+h_i L/2
                         +a_i lambda_i w_i w_i^t/(z-lambda_i)].

The input gives 2m distinct negative rational nodes z_j, rational measured
matrices M_j, and certified entrywise errors gamma_j>=0. A returned witness
is ONE address-ordered rational vector theta=(p_i,h_i) satisfying

    |(R_theta(z_j)-M_j)_ab| <= gamma_j

for EVERY j,a,b, with strict positivity of every h_i. This is a finite exact
rational check: lambda_i>0 makes every negative-frequency denominator
nonzero. The same theta supplies every pole, residue and constant block;
there is no independent choice of values from unrelated interval residuals.
The displayed construction itself supplies the actual native triangle cells
and their common addressed base. Therefore a successful certificate proves
simultaneous existence inside all the supplied measurement intervals.

The certificate stores the shared geometry, its full predicted sample
matrices, every signed residual, and the minimum entry slack. It does not
assert that the apparatus is this geometry, that this witness is unique,
that all compatible geometries are rational, or that an algebraic root was
obtained by an allowed marked-ruler move sequence. The physical model and
validity of the measurement-error guarantees remain external premises.

Unlike the separated spectral enclosure, this witness theorem allows pole
collisions. The two-apex stiffnesses 2,3 with codes 1,2 collide at epsilon=1;
their positive-height native witness still passes every sample check.
Theory305's separated extraction properly refuses that input. Its refusal
never implied that this already explicit native geometry was nonexistent.

## 2. A genuine but bounded witness producer

The search input includes rational compact boxes for each p_i,h_i, with
strictly positive lower height bounds. For a denominator bound D it forms

    Q_D([l,u])={a/b in [l,u]: a in Z, 1<=b<=D},

deduplicates these rationals, and enumerates their address-ordered Cartesian
product. Each candidate is sent to the shared-geometry checker above. This
is not a confidence score or a collection of independently zero-containing
residuals. A complete finite grid contains exactly every rational parameter
tuple in the boxes whose reduced coordinate denominators are at most D:
for each denominator b, ceil(bl)<=a<=floor(bu) enumerates its entire numerator
range, and reduction/deduplication neither removes a value nor adds one.

Candidates are deterministically ordered near interval midpoints. If the
checker budget stops first, the result records that budget and not a complete
finite-grid search. Exhaustion proves only the absence of accepted witnesses
in the explicitly finite rational grid, never infeasibility over R. Empty
grids, insufficient denominator bounds, and boxes missing feasible geometry
are retained reopening conditions. The callable implementation supports
m=1,2; D<=128; at most 4096 rationals per coordinate; and at most 65536 exact
candidate checks. Literal rational inputs have a 512-bit cap. Wider searches
and algebraic-coordinate producers are different service scopes.

There is a useful theoretical completeness boundary. Suppose a real native
theta lies in the INTERIOR of the parameter boxes and all sample inequalities
are STRICT. The response functions are continuous on h_i>0 at all negative
nodes. Finitely many strict inequalities therefore hold on an open
neighborhood of theta. Rational tuples are dense in that neighborhood, so
some rational native witness exists and has finite coordinate denominators.
The abstract enumeration with unbounded increasing denominator and checker
budgets eventually finds one. This is not a guarantee for the present capped
implementation, exact zero-error data, boundary-only feasible points, or
irrational isolated solutions. No existence theorem follows from mere
non-strict zero containment in independent intervals.

## 3. Producer composed with the prior universal enclosure

`from_enclosure` recomputes Theory305's certified pole/residue/geometry boxes
from the measured samples, rather than accepting a claimed old certificate.
It rounds parameter endpoints OUTWARD onto an exact 10^-18 rational grid to
keep public witness-search inputs bounded; this can weaken localization but
cannot discard a compatible model. If a positive lower-height bound is lost
by this coarsening, the current search refuses, without asserting nonexistence.
The universal enclosure and the existential witness retain separate flags.

For the existing two-apex fixture with positions 1/3,2/3 and heights 1/4,1/6,
the measured centers are deliberately perturbed by gamma L/2, gamma=10^-12.
At epsilon=2,3,4 the bounded denominator-32 producer finds an exact common
native witness (the displayed geometry), with entry slack gamma/2. The sample
centers are not simply treated as an exact native response. A one-apex
example with position -2/3, height 2/5 and noncentral measured diagonals also
produces its rational witness.

The denominator-2 search on the same compatible two-apex data has an empty
parameter grid. Its negative bounded output and the explicit valid witness
coexist in the tests: this prevents a finite-search failure from being
misreported as geometric impossibility. Another control changes only the
fourth sample by L at zero error. The shared witness checker rejects even
though the scalar contraction and the first three matrix samples are
unchanged. Every matrix entry remains part of the existential obligation.

## Evidence, authority, and remaining debt

`apoly/theory306_metric.py` implements exact witnesses and bounded synthesis;
`apoly/test_theory306_metric.py` supplies eight tests. Together with the
refinement lane, all 16 initial tests pass using the audited `apoly-audit4`
interpreter through `glibc-local-run`, bytecode disabled. `SETUP.md` was read;
its older activation shortcut was not assumed to name the current interpreter.
`theory306-metric.json` is the deterministic finite receipt. No files in the
source mirror, atlas, or grammar were modified by this packet.

The new result is a constructive finite native witness producer, not a
complete real feasibility decision procedure. Correlated interval-Newton or
semialgebraic/algebraic witnesses could address isolated nonrational or
boundary solutions, and rigorous infeasibility could prune boxes. Neither
has been silently inferred from the present rational search. Global
noise-optimal design, physical intervention availability, unknown incidence,
and model authentication remain open. `automatic_promotions=0`.
