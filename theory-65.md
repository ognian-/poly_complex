# Theory 65 — Residual-enriched harmonic comparison

Status: scoped synthesis through Work 1026. Date: 2026-09-03.

## 1. The common object is a packet, not a scalar invariant

Let `P` be a finite oriented incidence presentation with vertex and edge
objects `C0(P)` and `C1(P)`, incidence map

\[
B_P:C^0(P)\longrightarrow C^1(P),
\]

guarded weak ramps `f_e`, edge offsets `c`, and prescribed divergence
`theta`.  At a metric representative `x`, put

\[
u=B_Px+c,
\qquad y_e=f'_e(u_e),
\qquad \mathcal F_P(x)=B_P^Ty-\theta.
\tag{65.1}
\]

Theory 65 assigns the **residual-enriched harmonic comparison packet**

\[
\mathcal H(P)=
\bigl(
 \operatorname{Sol}_\Gamma(P),
 \mathbb T_x(P),
 R_{\rm cyc}(P),R_{\rm Tate}(P),R_{\rm den}(P),R_{\varprojlim}(P),
 \operatorname{Obs}_{\partial}(P),\Gamma
\bigr).
\tag{65.2}
\]

Its coordinates deliberately live in different semantic species.

| coordinate | native meaning | typical carrier |
|---|---|---|
| `Sol_Gamma` | guarded nonlinear assignments or minimizers | sets, spaces, or a sheaf of sets |
| `T_x` | linearized deformation at a supplied regular point | an additive two-term complex |
| `R_cyc` | obstruction to integrating edge data | `coker B`, dual to `ker B^T` over a field |
| `R_Tate` | failure of norm descent | kernel and cokernel of a group norm |
| `R_den` | forbidden division or localization | a coefficient cofiber |
| `R_lim` | failure of levelwise data to pass to a limit | a derived inverse-limit residual |
| `Obs_partial` | effective boundary response | relative flux, energy, or Schur data |
| `Gamma` | legality data | domain, branch, regularity, coefficient, source, and authority guards |

This typing is substantive.  A solution set does not become a solid module;
a Hessian does not exist for a merely `C1` ramp; a valuation is not additive;
and equal residual ranks do not construct a natural map.

## 2. The guarded comparison theorem

### Residual-enriched harmonic comparison theorem

For the finite presentations and admitted maps frozen in Works 1003--1025,
the assignment (65.2) has the following compatible structure.

1. Incidence maps compose in a category.  An admitted morphism
   `(F0,F1):P -> Q` satisfies

   \[
   F_1B_P=B_QF_0.
   \tag{65.3}
   \]

2. The incidence cofiber is covariant,

   \[
   [u]\longmapsto[F_1u],
   \tag{65.4}
   \]

   whereas its cycle tests are contravariant,

   \[
   z\longmapsto F_1^Tz,
   \qquad
   \langle F_1u,z\rangle=\langle u,F_1^Tz\rangle.
   \tag{65.5}
   \]

3. Local nonlinear edge-law assignments form an equalizer sheaf on the
   tested finite graph cover.  The zero-divergence fibre is not
   restriction-local across a cut; relative boundary flux is the missing
   cosheaf-like coordinate and the global `theta` fibre is imposed only
   after gluing.

4. At a supplied `C2` point the tangent is the gauge-reduced two-term
   deformation operator with

   \[
   H_x=B_P^T\operatorname{diag}(f''_e(u_e))B_P.
   \tag{65.6}
   \]

   The three-term display `C0 -> C1 -> C0` using `B` and `B^TW` is not a
   chain complex: its composite is the generally nonzero Hessian.

5. Calibrated serial refinement is exact, nested, and tangent-natural.  It
   preserves the nonlinear boundary observer and differentiates to the
   Green--Schur fold.

6. A regular oriented cyclic cover carries a native push--transfer packet,
   and its homology-level norm cokernel recovers the base cycle quotient.
   This comparison requires the cover and action provenance.

7. Stabilizer strata, valuation data, signed totalization, completed-solid
   tangent descent, and finite nonlinear associated-set descent attach to
   the packet through guarded adapters.  None is licensed to manufacture a
   missing analytic or coefficient-level operation.

These clauses define a common comparison geometry, not an equivalence of all
coordinates and not a theorem about arbitrary graphs, actions, perfectoid
spaces, buildings, or Kähler categories.

## 3. Nonlinear locality needs a relative boundary coordinate

For a subgraph `U`, vertex and edge assignments satisfying

\[
y=f'(Bx+c)
\tag{65.7}
\]

restrict and glue by an ordinary equalizer.  The equation

\[
B^Ty=\theta
\tag{65.8}
\]

does not: cutting an internal edge exposes equal and opposite boundary
fluxes.  Consequently the correct local object is

\[
(\text{edge-law solution},\text{relative boundary flux}),
\tag{65.9}
\]

and global harmonicity is a fibre of the glued flux map.  This is the
nonlinear analogue of relative homology: restriction exposes rather than
destroys the datum crossing the cut.

The same principle recurs throughout the theory.  Quotienting, descent,
folding, or filling may make a defect invisible to one observer, but a
typed relative coordinate retains what was lost.

## 4. Tangent geometry and object-per-dimension

The tangent equation at a regular solution is

\[
H_x\,\delta x=\delta\theta,
\qquad
H_x=B^TW_xB.
\tag{65.10}
\]

After quotienting the constant gauge, this is a genuine one-arrow complex

\[
C^0/\ker B\xrightarrow{\ H_x\ }C^0_{\sum=0}.
\tag{65.11}
\]

Object-per-dimension therefore gains a relative interpretation:

| relative degree | retained datum |
|---:|---|
| 0 | metric representatives and gauge |
| 1 | strains, currents, and tangent transport |
| relative 1 | boundary flux and `coker B` |
| 2 | cycle tests or certified fillers |
| 3 | coherence between duplicate fillers |
| cover direction | norm, transfer, stabilizer, and Tate residual |
| tower direction | refinement comparison and derived-limit residual |

The dimension belongs to an attachment problem, not permanently to a named
mathematical object.  The same semantics may occupy a different relative
degree after a boundary has been filled or a comparison cone has been
formed.

## 5. Exact fold versus full presentation

For `s` serial pieces, the unique calibration compatible with the coarse
ramp is

\[
f_s(v)=\frac1s f(sv).
\tag{65.12}
\]

It satisfies

\[
\inf_{v_1+\cdots+v_s=\lambda}\sum_i f_s(v_i)=f(\lambda),
\qquad
f_s'(\lambda/s)=f'(\lambda),
\qquad
(f_s)_t=f_{st}.
\tag{65.13}
\]

At a `C2` point, the refined conductance is multiplied by `s`, and Schur
elimination returns the coarse Hessian.  Any two serial refinements admit
the least common refinement indexed by their least common multiple.

The boundary observer also survives a calibrated series--parallel
replacement with `s` serial stages and `p` parallel branches when each
branch uses `f(sv)/(sp)`.  But the replacement creates

\[
s(p-1)
\tag{65.14}
\]

independent cycle directions.  Hence

\[
\boxed{\text{effective boundary equivalence}\ne
       \text{presentation equivalence}.}
\tag{65.15}
\]

The full packet remembers the created cycle cofiber.  This separates what a
fold preserves from what it intentionally hides.

## 6. Cycle, action, and Tate: a native bridge and a no-go theorem

For a regular degree-`d` cyclic cover of oriented cycles

\[
p:C_{dn}\longrightarrow C_n,
\tag{65.16}
\]

cellular pushforward and transfer commute with the boundary and satisfy

\[
p_*\operatorname{tr}=d,
\qquad
\operatorname{tr}p_*=N_G.
\tag{65.17}
\]

The cellular permutation modules are Tate-acyclic, yet after taking first
homology the deck action fixes the fundamental cycle and

\[
H_1(C_n;R)/d
\cong
\operatorname{coker}
\bigl(N_G:H_1(C_{dn};R)_G\to H_1(C_{dn};R)^G\bigr).
\tag{65.18}
\]

Dual cycle tests pull back adjointly, and relative cut flux scales by `d`.
This is a boundary-transfer or Mackey-like law for the whole packet.

The ordering matters: Tate-acyclic chain modules can acquire Tate residual
after homology.  Moreover the same cycle module with different actions has
different Tate behaviour.  There is therefore no action-blind universal
cycle--Tate equivalence or injective comparison.  The surviving general
question is derived and provenance-sensitive.

## 7. Residual suspension

The blind grammar exposed, and the independent checker reconstructed, a new
homological law.

### Residual-suspension theorem

Let a simple cycle over `Q` generate `H1`.  Attach `m >= 1` two-cells, each
with that cycle as boundary.  Then

\[
H_1=0,
\qquad
\dim H_2=m-1.
\tag{65.19}
\]

The new `H2` is generated by differences between duplicate fillers.  Attach
`m-1` three-cells with boundaries `e_i-e_m`; then

\[
H_2=0,
\qquad
H_3=0.
\tag{65.20}
\]

Thus a certified filler kills the visible cycle, but multiplicity of ways
to fill it becomes a coherence residual one degree higher.  Coherence cells
can then kill precisely that residual without creating another one in this
finite model.

This theorem supplies a mechanism shared by poly complexes, ETP attachment,
proof-path retention, and descent:

\[
\boxed{
\text{observation can erase a defect in degree }k
\text{ while provenance survives in degree }k+1.}
\tag{65.21}
\]

It does not assert that every cofiber is a suspension or that every semantic
equality admits a finite filler.

## 8. Exponential ramps unify EML, factorization, and ETP

For the positive-real exponential ramp, write

\[
y_e=q_e\exp(x_{h(e)}-x_{t(e)}).
\tag{65.22}
\]

Then

\[
\log(y_e/q_e)=x_{h(e)}-x_{t(e)},
\tag{65.23}
\]

and an integral cycle `z` is integrable exactly when

\[
\prod_e (y_e/q_e)^{z_e}=1.
\tag{65.24}
\]

Equation (65.24) is simultaneously:

- the exponential-ramp form of inverse-ramp cycle holonomy;
- a Laurent factorization certificate;
- an EML macro-computation using `exp` and `log`;
- the semantic admission guard for the declared ETP harmonic cycle cell.

The ETP extension attaches a 2-cell only to an oriented integral closed
chain carrying this certificate and its branch/provenance record.  Two
certified fillers expose the difference generator in `H2`; a declared
3-cell records their identification.  This is a bounded extension of ETP,
not a reinterpretation of the native one-operation magma, and EML branch
history is not erased.

## 9. Perfectoid, valuation, and condensed-solid adapters

A controlled perfectoid action groupoid refines the action residual by
stabilizer or inertia.  On a transitive orbit `G/H`, the norm is controlled
by `|H|`, not merely by the ambient group order.  Residual support therefore
stratifies over the action groupoid.

The valuation/`A_inf` bridge is two-layered.  In the tested rank-one model,
the multiplicative coefficient datum contributes

\[
c_e=v(\theta(\alpha_e)),
\tag{65.25}
\]

and a basis change transforms

\[
c\mapsto c-Bt,
\qquad x\mapsto x+t,
\qquad Bx+c\mapsto Bx+c.
\tag{65.26}
\]

This is gauge invariance of strain, not additivity of valuation and not an
`A_inf` evaluation of real weak ramps.

The four admitted additive directions totalize with the signed differential

\[
d_{m Cech}
+(-1)^q d_{\rm Witt}
+(-1)^{q+w}d_{\rm ref}
+(-1)^{q+w+r}d_{\rm harm}.
\tag{65.27}
\]

Modulo two the signs disappear, so characteristic-two checks alone cannot
validate the integral theorem.  Completed-solid descent transports these
already natural additive diagrams.  Finite nonlinear associated sets also
descend by an independent set-valued argument, and an invariant functional
with a unique minimizer supplies a fixed section without averaging.  Neither
result constructs the full nonlinear Kähler solution `v`-sheaf.

## 10. Paths, compactness, and the Kähler source boundary

The explicit rank-one harmonic-line endpoint coordinate admits a canonical
affine resolved profile.  Its values on every factorial mesh are the unique
calibrated minimizers, restrictions are exact, and the tangent norm has an
exact continuum limit.

More generally, compatible real scalar profiles on nested interval meshes
with one fixed gauge value and uniformly bounded discrete Dirichlet energy
satisfy

\[
|u(x)-u(y)|^2\le E|x-y|.
\tag{65.28}
\]

They extend uniquely to a `1/2`-Hölder limit and their piecewise-linear
interpolants converge uniformly.  Removing the energy bound permits spike
towers; removing the anchor permits drifting zero-energy representatives.

The Kähler re-audit consequently records ten scoped advances, including
three path statements for the explicit rank-one family and three thin
strongly-connected rank-one statements related to Question 6.24.  All 29
audited global source obligations remain open, with zero global source
closures.  Conjecture 3.4 and Question 5.18 are not advanced here.

## 11. Higher rank is a fibre over an apartment

When rank-`r` arrow data preserve a common apartment and the potential is
coordinate-separable, the packet is the product of `r` rank-one packets.
The Hessian is block diagonal, the gauge has one constant channel per
coordinate, and Weyl permutations act by conjugacy.

This is a useful object-per-dimension form:

\[
\text{rank-one packets}\longrightarrow
\text{split apartment packet}\longrightarrow
\text{Weyl-wall boundary data}.
\tag{65.29}
\]

It is not buildingwise.  Noncommuting arrow maps need not preserve a common
apartment, and Weyl invariance does not imply the source predicate that
`Core(E)` is `theta-star`-semistable.  Wall gluing, ordered singular-value
filtrations, and stabilizers remain live rather than frozen as failures.

## 12. Reflective discovery and its authority

The reflection corpus contains 100 anonymous rows from ten balanced
families, sourced from all Works 1003--1022, plus 48 sealed attacks.  The
blind search opened only that corpus, retained 48 independently addressed
paths for 16 requests, rejected six overstrong controls, and promoted no
claim.

Independent reconstruction then decided every request once.  It promoted
two new scoped theorems—residual suspension and cyclic boundary transfer—
reused six scoped results, derived one corollary, and retained seven open
requests.  All 48 attacks were rejected.  Fourteen theorem declarations
form a warning-free, `sorry`-free Lean spine for the finite algebraic core.

The lesson is methodological but mathematical:

\[
\text{typed chart search exposes intersections}
\longrightarrow
\text{independent reconstruction supplies authority}
\longrightarrow
\text{all proof paths remain in the relation complex}.
\tag{65.30}
\]

Search visibility is not proof.  The successful residual-suspension request
shows, however, that the reflective layer can now generate a theorem not
stipulated by the campaign charter.

## 13. Consequences for the unified lineages

The campaign strengthens each lineage without identifying them.

| lineage | new isolated strength | common interface |
|---|---|---|
| poly complex | higher attachments retain erased incidence data | residual suspension |
| fold | exact nonlinear, tangent, boundary, and cover-transfer laws | calibrated observers plus cofibers |
| ETP | certified cycle residual becomes a native attaching boundary | factor certificate and provenance |
| EML | one repeated exp/log macro carries value, jet, and branch history | exponential inverse-ramp law |
| factorization | Laurent product detects cycle integrability | equation (65.24) |
| object-per-dimension | semantics moves by relative attachment degree | filler/coherence tower |
| ComparisonNerve | nonlinear, tangent, action, refinement, and descent axes remain comparable | typed packet and signed totalization |
| work2 topology | homology records multiplicity of fillers and transfer | equations (65.18)--(65.21) |
| Kähler | rank-one solutions, paths, compactness, and split apartments are explicit | guarded source dictionary |
| perfectoid/condensed | inertia and admitted additive descent are operational | stabilizer and coefficient residuals |

The emerging global principle is not that all mathematics is one residual.
It is that a computation arranged on a complex has several functorial
shadows, and the comparison data between shadows is itself geometric.  A
fold chooses an observer; a cofiber records what it forgets; a higher cell
records competing witnesses; transfer records how the package moves over a
cover; and typed totalization records which comparison directions commute.

## 14. Current frontier

Seven requests survive the independent review.

1. construct a genuinely derived cycle--Tate comparison beyond regular
   cyclic covers;
2. glue split apartment packets across general building walls;
3. insert an occurrence-sensitive branch axis into the signed totalization;
4. establish the full nonlinear solution `v`-sheaf under source-relevant
   coefficient hypotheses;
5. relate stabilizer/inertia strata to ETP fillers by a natural construction;
6. prove compactness with a varying monodromy fibre;
7. glue certified local constructors across overlaps and cancelling fluxes.

The broader Kähler gates—general paired filtrations, `Core` semistability,
universal seminorms, curvature flow, and the remaining source conjectures—
stay open.  These are invitations for the next relation campaign, not
negative ontological declarations.

> **Freeze evidence, not ontology.**
