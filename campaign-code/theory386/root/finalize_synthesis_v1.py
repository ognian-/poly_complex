"""Publish synthesis after actual public recipes, publication and continuity pass."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory386/'
def read(p):return json.loads((R/p).read_bytes())
def freeze(p,s):
 f=R/p;b=s.encode()
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
manual=read(D+'review-runtime/manual-validation/review-v1.json')
audit=read(D+'review-publication/published-audit-v2.json')
assert manual['status']==audit['status']=='PASS'
for p in ['official-closure-check-v1.json','official-successor-check-v1.json']:
 assert read(D+'root/'+p)['status']=='PASS'
assert read(D+'root/paper-execution-effort-reconciliation-v1.json')['protected_fraction']=='239/822'
s='''# Theory386: integral producer growth, original analytic domains and retained descent

Theory386 executes the single requested successor campaign from clean baseline
`1b5bec63bb3a65128ddc6cb0cf6b55350150dac1`. It adds48 root-adjudicated scoped
results in31 conservative mathematical families,21 separately callable checked
services and nine work records,42013–42021. Reviewed search now has803 records:
558 scoped results and245 historical question records. One historical question
is now locally completed, discharging its eight exact Gamma-normalization
bindings. Its history remains visible. The broader63 parents and all15 standing
benchmark gates remain open. The109 services are separate from the unchanged
427 global native rules and439 interfaces. Automatic promotions remain zero.

The strongest integral result is the full weight11 Moore-image calculation.
The actual28986-by3822 face matrix has rank2880 and kernel rank942. All10410
admissible Lyndon inputs yield2196 nonzero Moore columns; an integral right
inverse proves that the entire retained kernel is the permitted image. The
quotient is zero. This resolves the prior resource-bounded calculation on that
receiver and becomes an input to new weights and actual ambient chain maps.
It does not prove an all-weight resolution or a degree-zero augmentation section.

Work2 gains the exact wall48a+131b=83 for the two declared triangles, complete
sector certificates across85 periods and three full metric fibres with unique
winners. This is a bounded phase family, preserving all minimizers and retained
observers. A changed group of order18 has four integer minimizers, two invariant,
and normalization loss1; the older order6/loss2 example remains correct for its
own receiver. The sevenary m3 defect is genuinely nonzero, with2862 terms and
an integral189-term filler in the explicit signed character grading. Addressed
power composition retains81 relative marks and all source/intermediate/target
characters. Fox-word lifts and a derived mod2 map separate cases whose ordinary
incidence or endpoint homology agrees. Full signed bar coherence remains open.

The geometric compiler gains the CM11 A2(4,2) block: the9450-by350 matrix has
rank170 and an integral coordinate retraction, proving saturation at every
prime in this block. Actual Theta and four Frobenius divisor recipes generate
the special F3 Néron–Severi module over Z3. The geometric rank25 lattice still
requires additional marked directions. Signed curve correspondences of degrees
5 and9 give an integral Tate-H2 retraction through Bezout. Their retained choices
are transported by U=1+P-Q under PQ=Q and QP=P; the square-zero difference,
inverse and conjugacy identities have five kernel-checked Lean proofs.
These formal ring results do not formalize geometric realization, and these
H2 retractions do not construct the rational H1 maps needed by CM15.

A fresh independent surprise calculation shows why some apparent producer
growth still fails descent. All retained two-term Bezout curve functionals span
a regular C5 lattice whose invariant degree image is5Z. The corresponding
augmentation torsor has nonzero H1(C5,I)=Z/5. This excludes invariant degree1
within that generated functional lattice. It neither excludes all special
cycles nor supplies a sufficient Chow descent test. The successor must seek
an actual outside-lattice curve producer or genuine compatible Chow descent,
rather than another Bezout pair inside the same span.

CM15 review finds a concrete obstruction in the historical input: even/even
Schwartz parity forces the initial theta wedge to vanish. An odd/odd four-coset
replacement removes that forced zero but has no certified nonvanishing, common
Weil cover, rational same-surface H1 maps or twelve target switch cycles yet.
CM19 ample double covers preserve the retained H1 and leave all six odd mixed
periods zero, redirecting the search to nonample/new-H1 producers. The literal
cubic33880-plane census finds no plane in its declared rational RREF alphabet;
it is a bounded exclusion, not a statement about every algebraic plane.

For K3, the actual degree6 graph has rank16 abstract cokernel(Z/3)^4 and Smith
diagonal1^12,3^4. Its entrywise marking is still absent. An actual ideal-point
object has Ext2=131841 but zero target tau; an external-line construction supplies
only the algebraic component, not the full Mukai/HH2/Ext2/deformation target.
Positive-characteristic source execution separately constructs112 Hermitian
quartic lines over F9 generating geometric NS of rank22 and discriminant-9.
No characteristic-zero or CM target correspondence follows from that example.

Categorical Kähler gains a corrected geometric test: the actual brane has a
primitive ambient H2 kernel, so the proposed source trace-injection hypothesis
fails there. Separating theta gluing gives theta-square2 and the actual wall
phi1=1/2. A base blowup repairs the Rees family to flat projective cubics, while
exceptional nonreduced fibres remain. A cusp has BettiH1=0 and coherenth1=1;
those invariants cannot be substituted for each other. A genus7 six-sheet cover
has a rank4 primitive character projector with least denominator6. Actual
Floer/quilt, smooth period and supported-nearby adapters remain obligations.

EML, fold and object-per-dimension now have a richer set of distinct producers.
An initialized Bernoulli product law gives exact finite cylinders and event
mass6/25. Three simultaneous local Hamiltonian routes map to actual ruled charts
with full third jets; independent review corrects the injective chart bound to
9/64. Tangent/cotangent variance, singular branch law and discrete history remain
explicit. Full spacetime3-current Stokes calculations retain all faces and the
weighted divergence term. The force is chosen, so an original prescribed-force
equation is still missing. A changed176-node pure log/power tag DAG has an inverse
when old length and discarded bit are retained; it is distinct from the original
seven-rule machine. A broad semialgebraic macrochain proposal is refuted without
refuting the narrower original EML claim.

Discrete-Lie and group work builds an actual signed SL3(Q2) closed-star module
with71 cells and H0=R/(2), leaving the full building boundary/arithmetic maps
open. A nonproduct Heisenberg-monodromy bundle retains history and has an
integral orientation preimage with Gysin1. The cohomology existence argument
does not supply its explicit bar3-cycle or an original heat map. Twelve signed
circuits and legal clique Tietze moves give actual low-degree chain inputs and
Z timesF3 presentations while retaining nonabelian history. Affine logarithmic
loops retain translation cocycles and integral divisibility, and an actual
degree9 Artin–Schreier cover has genus3/H1 dimension6 without an integral marking.

On the original RDIC carrier, the full-algebra weak-star sector, predual domain
and resolvent argument now use the unchanged originalPsi. Numerical geometric
minorization constants remain conditional inputs until certified. An explicit
unbounded density in every finite Lp has amplified logarithmic production with
L1 uniform integrability, including initial time; arbitrary finite entropy is
still open. The actual angular expectation is positive at4.945 and negative at
4.96, while4.95 and4.955 remain unresolved. Current search explicitly qualifies
older ancillary outputs computed for a different depolarizing receiver.
Actual Fourier pinchingE has rank27/kernel54;
its generator has fixed/kernel dimension27. Tr9-to-tau9 density conversion is
retained. Deck-aligned CP approximation exposes a factor-at-least3 Pauli/Clifford
obstruction to the specified contractive return. This is not an exclusion of
every changed return map.

Gamma has an ideal positive-rational decomposition and guarded finite-bit
constructors on declared component ranges. Independent CIR duration and clock
parameters give stopped interior BVPs; whole zero-end clocks diverge. The
initialized-history product kernel adjoins independent noise and must match
eta to the exact event mass for a common-event interpretation. Noninteger Thorin
has a positive convolution and a precise counterexample to one proposed
Beta-prime/Fox-H list. A requested-tail Stein pilot composes two local typed
rules prospectively and preserves useful partials; its source moment failure
prevents an undamped global theorem. The declared Laplace-objective Hessian is
not automatically a source MSDE/Fisher metric. Contact systole is sharpened;
historical Theory375 full heat coefficients are recovered without new-discovery
credit. Closed and Robin domains remain distinct.

The repaired shared Gamma/Beta numerical DAG counts and outward-rounds every
operation, including the final reciprocal. It meets the original finite
existential test on all eight carried bindings. Root and independent review
therefore close those exact local tests, preserve their evidence as inputs and
remove them from current residual lists. No artificial native/H1 requirement is
appended to keep that narrow test pending. Native EML/Source primitive lowering
and law/core maps are separately retained on their actual existing obligations.

Condensed-perfectoid work constructs the actual finite solid Witt layers and
full two-coset G_Q3 comparison. The divided target twist isphi(g(xi)/xi)^r;
the outside-coset Tate image squares to minus identity without an order-two
claim for the Galois lift. The flat ideal isM_n, not(3). The solid defect has
n Q_top layers; specialized finite-stage limits vanish. An analytic Ainf
completion, its transition maps and completed tensor/limit comparison remain
to be specified and proved. Finite prefixes are not an infinite-tower bridge.

Fresh blind four-client sentinels ran before source suggestions. Conditioned
exact-source, adapter, historical/surprise, independent mathematical, runtime
and publication lanes all ran. Root personally adjudicated the48 clauses and
all2298 carried bindings. Five independently scoped source adjuncts and all64
source attachments cover46 literal actions, each with its own receiver, proof
and residual; sharing a record does not construct a transfer map. All165
analytic source qualifications remain additive. Postchange comparisons apply
new normalizers, ruled jets, metrics, history and CM producers to the watched
literal receivers rather than counting family proximity as progress.

Protected paper implementation is59.75 of205.5 conservatively estimated
substantive units, exactly239/822 (about29.1%). Reading, administration,
unchanged replay, written proofs alone, parser engineering and future planning
receive no protected credit. The five new Lean ring proofs are narrowly scoped.
Runtime validates all21 new services and preserves the88 inherited records.
There are165 prepublication public invocations,65 canonical trajectory cases,
130 traces and two equal-checker-budget symbolic policies. Each policy has40
validated routes,16 invalid results,6 typed/bounded abstentions and3 angular
partials. Ten conservative mathematical families plus the missing-producer
control are not independent training examples. Learned holdouts are unscored,
training ESS is zero and reinforcement readiness remains false.

'''
s+=f"All{manual['literal_fenced_commands']} literal published manual commands passed, including all21 new service\nrecipes, corpus queries and the native policy-view recipe. Independent installed\npublication and official commitment closure/successor checks passed. The strict\npublic dispatcher rejects duplicate keys/nonfinite values and retains historical\noutputs with explicit current receiver qualifications.\n\n"
s+='''The complete unopened Theory387 handoff contains54 changed tests consuming all48
current clauses and all50 inherited test lineages. It retains63 broad parents,
556 operative facets,2290 live bindings,46 literal source actions and5307
historical contexts, plus94 completed whole inputs. New cross-line questions
explicitly join object metrics/Jacobians with Gamma/RDIC, fold/history with poly
higher relations, retained retractions with derived diagrams, and outside-lattice
cycle producers with descent. These are persistent commitments, not optional
suggestions. Future planned paper implementation is26/72 substantive units.
Theory387 is neither opened nor executed by this handoff.

The [root adjudication](campaign-code/theory386/root/mathematical-adjudication-v1.md),
[work evidence](theory386-work-evidence-manifest-v1.json),
[publication](theory386-scoped-math-publication-v1.json),
[tested manual](theory386-search-manual-v1.md) and
[complete successor](next-campaign-after-theory386.md) preserve full authority,
provenance and remaining debt. Actual clean closure, documentary push and live
remote verification are required separately before completing the tool goal.
'''
freeze('theory386-synthesis-v1.md',s)
nexttext='''# Successor after Theory386

Theory387 is the unopened next campaign. The
[complete scope](planning/after-theory386/scope-v1.json),
[root-adopted54-test portfolio](campaign-code/theory386/root/successor-test-portfolio-v1.json)
and [complete binding assignment](campaign-code/theory386/root/successor-whole-view-assignment-v1.json)
preserve63 broad parents,556 operative facets,2290 live bindings,46 literal
source actions,5307 historical contexts and94 completed whole inputs.
All48 current clauses and all50 inherited test lineages are consumed. The eight
exact completed Gamma-DAG bindings remain inputs; broader native and law/core
questions remain on their own live bindings. A new standalone DAG replay does
not count as the required existing-native primitive/evaluator integration.

'''+(R/D/'root/successor-primary-frontier-v1.txt').read_text()+'''
The [readable54-test design](campaign-code/theory386/successor-prep/next-frontier-v1.md)
and [mandatory qualifications](campaign-code/theory386/successor-prep/root-adoption-qualifications-v1.json)
specify changed receivers, source actions, hostile controls and missing producers.
The full binding assignment is mandatory: a family-level attempt cannot stand
in for every literal historical question. A solved bounded example does not
close its broader parent. New findings must grow the persistent backlog, while
genuinely completed exact tests must become inputs instead of remaining stale.

Prioritize actual maps between the new integral, metric, law, history and cycle
producers. CM15 needs odd-input nonvanishing/common-cover rationalH1; CM11 needs
outside-generated-lattice producers and actual Chow descent; K3 needs entrywise
graphs and controlled objects. The original object/Jacobian/metric/Gamma/RDIC
square and fold/history/poly bridge have explicit new tests. Preserve all165
analytic qualifications, source adjuncts, field/coefficient/branch choices and
the distinction between written results, callable checkers and native rules.

Future planned paper implementation is26 of72 substantive units, reconciled
against actual work at the minimum25% requirement. Run fresh blind sentinels
before conditioned exact-source/adapter/surprise readers, independent skeptical
reconstruction and verifier-constrained trajectory evaluation. Freeze prospective
question/proposal/probe/feedback records and test the actual public search/manual.
Commit and push coherent mathematical phases. This handoff itself performs no
successor research or goal opening. Automatic promotions remain zero.
'''
freeze('next-campaign-after-theory386.md',nexttext)
roadmap='''

## Theory386: actual producer maps, original domains and retained descent

[Theory386](theory386-synthesis-v1.md) adds48 scoped results and21 callable
services, giving803 reviewed records and109 services. Native rules/interfaces
remain427/439. The full weight11 integral Moore image equals its rank942 kernel;
Work2 gains the48a+131b=83 metric wall, complete retained fibres and an order18
loss1 example. Nonzero signed sevenary, relative powers and derived-map witnesses
strengthen the integral and retained-choice lines.

CM11 gains a third saturated block, actual special Z3 divisors and signed
integral TateH2 retractions. The generated C5 functional lattice has invariant
degree image5Z, redirecting producer growth outside that lattice. CM15's historical
even input vanishes; odd-input nonvanishing and common-cover rationalH1 are now
explicit tasks. CM19 ample covers retain zero mixed periods. Abstract K3 graph
indices and algebraic components still require actual marked objects/maps.
Categorical brane kernels, theta walls and a flat Rees repair; building modules
and history-coupled nilmanifolds; and finite solid Witt/Galois comparisons advance
the other clients without closing any of their15 gates.

OriginalPsi now has full-algebra weak-star sector/domain results. Diffuse
logarithmic production is controlled for an explicit unbounded all-finite-Lp
family, leaving arbitrary finite entropy open. Actual angular/coupled pinching,
Clifford obstruction, CIR, Thorin and local Stein results retain exact receivers.
Initialized history, actual ruled jets and retained log/power inverses provide
new object/fold/EML inputs. The repaired outward-rounded Gamma DAG completes
eight literal local tests; native primitive lowering and law maps stay separate.

The [54-test successor](next-campaign-after-theory386.md) consumes all48 current
clauses and50 inherited lineages across63 broad parents,556 operative facets,
2290 live bindings,46 source actions and5307 contexts, retaining94 completed
inputs. Cross-line metric/Gamma/RDIC, fold/poly/history, derived retraction and
outside-lattice descent tests are explicit persistent obligations. Protected
paper implementation is239/822 of estimated substantive effort. All34 current
manual recipes passed. No successor campaign is opened and no automatic
promotion occurs. Actual clean closure and live remote verification are
recorded separately.
'''
p=R/'global-relation-complex-roadmap.md';old=p.read_text()
if '## Theory386: actual producer maps, original domains and retained descent' in old:assert old.endswith(roadmap)
else:p.write_text(old+roadmap)
print(json.dumps(dict(status='ROOT-SYNTHESIS-WRITTEN',campaign=386,manual_commands=manual['literal_fenced_commands'],successor_opened=False)))
