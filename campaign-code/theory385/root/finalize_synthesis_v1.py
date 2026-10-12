"""Publish root synthesis only after actual manual/publication and continuity checks."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory385/'
def read(p):return json.loads((R/p).read_bytes())
def freeze(p,s):
 f=R/p;b=s.encode()
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
manual=read(D+'review-runtime/manual-validation/review-v1.json');audit=read(D+'review-publication/published-audit-v1.json')
assert manual['status']==audit['status']=='PASS'
for p in ['official-closure-check-v1.json','official-successor-check-v1.json']:assert read(D+'root/'+p)['status']=='PASS'
s='''# Theory385: full integral images, actual source objects and retained analytic laws

Theory385 is the fifth and final campaign authorized by the Theory381–385
goal. Its clean baseline is `c8165ff56db26598f423b0965f8768276d168f59`.
It adds37 root-adjudicated scoped records in30 conservative mathematical
families,18 separately callable checked services and nine work records.
Reviewed search now has755 entries:510 scoped results and245 pending
questions. The88 checked services remain separate from427 global native
rules and439 interfaces. No broad parent, new whole binding or standing
benchmark gate closes; automatic_promotions=0.

The strongest integral change is a completed full-image calculation. All3990
admissible weight10 inputs give720 nonzero boundaries and3270 zero ones.
An integral right inverse onto the rank300 face kernel proves that all three
previous two-classes die. The old index8 result remains correct for its
specified300-column subgroup. Weight11 has an actual28986 by3822 matrix and
retained face data, but its dense computation stopped at an explicit memory/time
bound. The next method must exploit block structure and integral reconstruction.

Work2 has the neighboring b>a chamber with radius(a+b)/14, and the complete
weighted wall69/151:105 minimizing sectors among162 admissible sectors,
with full H-polytopes and integral/real gauge directions. Changed weights give
radii9/166 and27/550. These are exact regional laws rather than the full
84-period phase diagram. An eight-point minimizing fibre with orbit sizes2
and6 again has sharp factor2 cost for an invariant correction. The seven-input
ordered defect has degree5 and an ordinary degree6 filler; its nonzero larger
witness and integral signed descent remain open. Nonunimodular exterior
relations retain actual coefficient torsion and explicit parity conditions.

The original X3 now has a first integral bilinear power correction at powers
2,3,4, including the opposite prism convention and all324 edge equations.
It is not an all-arity multiplicative homotopy. Actual nontrivial local
coefficients change source variance to chi^m and target variance to chi:
H3 has rank81, the relative image has index2 and the compact quotient has
Z/2. This supplies the proper input for the next signed bilinear descent;
the old untwisted84/80/81 sequence cannot be reused silently. Fox derivatives
separate attaching words with equal ordinary incidence.

For the geometric compiler, CM11 A²(3,3) and A³(2,2,2) divisor-product matrices
have ranks240 and1205 and integer coordinate retractions. Together with the
independent weight bound these prove saturation at every prime. Other
multidegrees, physical markings and prescribed target correspondences remain
separate. Cubic surface incidence is now proved effective by proper
intersection, allowing finitely many two-dimensional Eckardt fibres. Both
2g-s and the new polar surface4g remain inside the old span.

CM19 gains an actual nonproduct complete-intersection surface of irregularity10
with its required ninefold H1 factor. Its product-divisor fundamental class
has even elliptic degree, so all six prescribed elliptic1/B3 coordinates vanish.
The next producer must change that class. CM15 retains its own explicit global
Hermitian plane, quotient, Schwartz datum, common cover and nonzero ordered-cup
problem. Local operators and the conditional norm estimate do not construct
those data or four rational H1 maps.

Actual genus10 and genus2 source-curve markings have integral unimodular cup
and deck actions. The retained K3 graph and all12 exceptional entries remain
unconstructed. The October K3 source now contributes18 exact rational Clifford
matrices on a512-dimensional multiplicity space, inducing1024-dimensional H1
actions, and a checked19-dimensional solution subspace. A split external-line
object needs at least18 summands and Ext2 at least2354706, above523779.
A separate pure-algebraic cap obstruction has lower rank523796 under the
source Todd/trace/Lefschetz hypotheses. Neither supplies the missing nonsplit
controlled perfect complex, its actual Ext map or a marked specialization.
These source-conditioned obstructions retain their narrower producer classes.

Categorical geometry now includes an actual hyperbolic genus2 character
receiver, six-sheet genus7 cover, H1 rank14 and well-defined harmonic
representatives. Its full Laurent pairing is reconstructed; numerical smooth
periods and a comparison with cellular gauges remain pending. Independent
two-parameter Rees scaling has a P2 central fibre and is nonflat. Local nodal
intersection gives the row(4,0) with conductor lengths1 and2 but no global
Cartier descent. Independent review corrects the chamber claim: swapped
polarizations(+1/4,-1/4) and(-1/4,+1/4) lie in the same chamber. The brane
injection test requires either a missing compensating contribution or a failed
source hypothesis; no bounding cochain or quilt map is constructed.

The initialized machine work constructs an actual two-atom path law, consistent
finite cylinders and local Hamiltonian control routes, with retained histories
and lengths. The law is time-dependent and singular to rectangle Lebesgue.
All-branch source forcing remains open. Projective charts give all eight ordered
third partials, without adding original scalar extraction. The Stokes statement
is corrected: a three-chain uses a two-form; a planar three-current vanishes
without making the singular chain zero. A changed smooth weight1+x exposes the
necessary weighted divergence term on the actual branch.

A changed nilmanifold product correspondence supplies an orientation class
while preserving history and X3 as factors. Its point shear is(z,y)->(z*y,y).
It does not defeat the original graph-times-torus homomorphism obstruction or
yet couple history nontrivially to geometry. The C((t)) framing retains its
cocharacter, punctured frame and reference lattice. The finite transpose
numbers describe scalar7 on Z/n, separately from full building coinvariants.
Fresh literal source repairs include all six signed circuits of a changed
two-triangle graph, an actual star-clique Tietze trace, quarter-translation
loop quotients and a161-node pure log/power tag DAG with every subterm domain.
The latter is a distinct source from376; its collision needs discarded history.

Rational Gamma shapes in[1/8,1] now have unconditional rejection/fallback and
Fisher error control on a declared product-bit law. The original angular
second variation is positive at4.9 and negative at5; a finite amplitude1e-4
gives descent at5, while4.95 remains unresolved. Full81-unit ancillary
projection and faithful BKM tests do not establish a global optimum. Refining
finite Dirac/CP constructions have vanishing norm errors under a heat-displacement
hypothesis; deck-aligned partitions and full amplified Clifford return remain
necessary. CIR has a joint duration/inverse-clock transform, and its whole
excursion clock diverges at the endpoints. Contact estimates include toral
and central mass; actual curvature and partial higher heat coefficients are
new source operands, not a complete global heat package.

The u4 Thorin law has a positive convolution construction. A valid tested
inverse-Gamma Fox-H proposal fails the original negative-moment boundary,
excluding that proposal only. A positive192-atom original-Thorin approximation
has explicit tails. The growing bounded Stein series identifies the law in its
infinite written limit, while finite features have explicit competitors. Its
separately callable pilot runs the actual two-rule ObjectRegistry/SearchEngine
composition with both histories, no raw intermediate injection and all532
outer dependency pins. These local rules do not alter global native Source.
An initialized-history Gamma state map after adjoining a uniform variable
fails the deterministic-versus-diffusion generator comparison explicitly.

The changed square-root clock gives a full-algebra weak-star sector, with
predual domain and resolvent. All97 original-clock obligations remain open.
Jump entropy uses logarithmic production, and the explicit finite boundary
sequence has time-integrated uniform integrability. All68 unrestricted diffuse
entropy obligations remain open. Every exact Stein flat-test facet now consumes
the bounded damped law argument; an unrelated trajectory template is not its
mathematical test. The165 source qualifications remain additive.

Full G_Q3 descent is constructed for the actual CM curve at3, including the
outside-coset Tate-image square-Id and divided-Frobenius target twist. This
makes no finite-order claim about the Galois lift. The coefficient-extension
argument uses injectivity on finite-free entries, not faithful flatness.
The actual reduced Solid_R Roos complex has H0=R² and a nonzero H1 defect
annihilated uniformly on compact families; derived specialization preserves
the defect while the specialized finite tower has zero limit. Full solid
Witt/Ainf realization remains open. CM11 has a special-divisor quotient with
four regular C5 summands, giving fixed dimensions4 or20 over F_(3^n) according
to divisibility of n by5. Equations for the new cycles remain missing. Actual
curve/theta correspondences give an H2 projector with sharp denominator5,
integral at3; no H1 bridge follows.

Independent source review also constructs the actual27-line lattice of the
F4 Hermitian cubic, of rank7 with a unimodular seven-cycle basis, and tests
positive-characteristic recursion and the F4/F16 Milnor/deRham separator.
These remain distinct receivers. Before publication, root corrected twelve
misassociated geometry source-action links using an append-only selectedv2
record. All37 statements, targets, guards and services were unchanged. Source
adjuncts retain their own parents, proofs and residuals; no cross-receiver
construction follows from sharing a retrieved record.

Fresh blind four-client sentinels preceded source exposure. Conditioned source,
adapter, surprise, independent mathematical, runtime and publication lanes ran.
Protected paper implementation receives40.5 of111.5 estimated substantive
units, exactly81/223. Source reading, administration, unchanged replay, written
proofs alone and future budget receive no protected credit; transport-only
review credit was removed conservatively. No new Lean kernel is claimed here.
Runtime made199 actual public invocations and checked all532 analytic dependency
pins, including individual stale-digest controls. The70 inherited services
were preserved without unrelated replay.

'''
s+=f"All{manual['literal_fenced_commands']} literal current manual commands passed, including18 new service recipes,\ncorpus queries and the native policy-view interface recipe. The publication\naudit passed. There are62 canonical trajectory cases and124 traces across10\nconservative service families. Each equal-budget symbolic policy returned38\nvalidated instances,20 invalid receivers,3 useful partials and1 bounded missing-\nproducer abstention. Nested statuses remain distinct. Training ESS is zero;\nlearned holdouts are unscored and reinforcement readiness remains false.\n\n"
s+='''The [root adjudication](campaign-code/theory385/root/mathematical-adjudication-v1.md),
[publication](theory385-scoped-math-publication-v1.json),
[work evidence](theory385-work-evidence-manifest-v1.json) and
[tested manual](theory385-search-manual-v1.md) preserve authority and provenance.
The complete Theory386 handoff has50 tests consuming all37 current clauses and
all38 inherited test lineages. It preserves63 parents,557 facets,2298 bindings,
46 literal actions,5307 contexts and86 completed whole inputs. All15 benchmark
gates remain open. A sixth campaign is not executed under this goal. Actual
clean closure, documentary push and the final five-campaign audit are separate
required completion steps.
'''
freeze('theory385-synthesis-v1.md',s)
frontier=(R/D/'root/successor-primary-frontier-v1.txt').read_text()
nexttext='''# Successor after Theory385

This is the complete future Theory386 handoff. It does not authorize or execute
a sixth campaign under the completed five-campaign scope. The
[complete scope](planning/after-theory385/scope-v1.json) and
[root-adopted50-test portfolio](campaign-code/theory385/root/successor-test-portfolio-v1.json)
preserve63 parents,557 facets,2298 bindings,46 literal actions,5307 contexts and
86 completed whole inputs. All37 current clauses and all38 inherited test
lineages are inputs. Priority order sequences work without dropping questions.

'''+frontier+'''
The [readable design](campaign-code/theory385/successor-prep/next-frontier-v1.md)
and [mandatory qualifications](campaign-code/theory385/successor-prep/root-adoption-qualifications-v1.json)
state exact changed receivers, hostile controls, source actions and reopening
conditions. Independent source adjuncts keep their own named receiver and
proof; they cannot establish a different clause by proximity. Original97
clock and68 diffuse-entropy qualifications remain additive. Native producer
admission requires actual source/domain/variance/law guards and complete
runtime dependencies, separately from a callable finite checker.

Future planned source implementation is22 of64 substantive units. Reconcile
actual work and independent reviews against the minimum25%; do not count
planning, reading or artifact administration as paper-to-execution. Run fresh
blind sentinels, source/adapter/surprise readers, independent reconstruction
and verifier-constrained trajectory evaluation. Freeze prospective questions,
proposals, probes and feedback; preserve failures with bounds and reopening
conditions. Use the current tested search manual and perform actual retrieval
and source checks before construction. Commit and push coherent phases.

The previous five campaigns are completed only after their actual clean
closures and chain audit; this handoff alone makes no claim that any future
test has run. Automatic promotions remain zero.
'''
freeze('next-campaign-after-theory385.md',nexttext)
print(json.dumps(dict(status='ROOT-SYNTHESIS-WRITTEN',campaign=385,manual_commands=manual['literal_fenced_commands'],remaining_requested_campaigns=0)))
