"""Root-authored synthesis installed only after actual current validation receipts."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory384/'
def read(p):return json.loads((R/p).read_bytes())
def freeze(p,s):
 f=R/p;b=s.encode()
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
manual=read(D+'review-runtime/manual-validation/review-v1.json');audit=read(D+'review-publication/published-audit-v1.json')
assert manual['status']==audit['status']=='PASS'
for p in ['official-closure-check-v1.json','official-successor-check-v1.json']:assert read(D+'root/'+p)['status']=='PASS'
s='''# Theory384: integral maps, retained laws and derived specialization

Theory384 is campaign four of the active Theory381–385 goal, based on the
actual clean, pushed Theory383 documentary commit
`918eebaeb7f1dac3f7d63c2eb8b85b85b600ddef`. It adds32 root-adjudicated clauses
in28 conservative mathematical families,15 separately callable finite checkers
and nine work records. Reviewed search now has718 entries:473 scoped results
and245 pending questions. The70 checked services remain separate from427
native rules and439 interfaces. No new whole binding, broad parent or standing
benchmark gate closes; automatic_promotions=0.

The previously unfinished CM11 blocks are now complete: A²(4,2) has rank170
and A³(2,1,1) rank130, both with unit integral Smith factors matching the
actual marked CM weight kernels. Saved unimodular certificates were independently
reconstructed. The next distinct square(3,3) and cube(2,2,2) blocks remain
open. On the actual original X3 cellular target, integral binomial power
homotopies for m=2,3 through weight3 satisfy999540 equations each, retaining
all84 H3 coordinates and80 punctures. Their strict exterior derivation
refinement is impossible; a bilinear higher correction is the next target.
Actual relative powers2,4 also retain the rank81 source and boundary square.
None supplies geometric attaching data or a nontrivial local-coefficient map.

Original Work2 now has two certified off-diagonal triangles, with radii
(a+b)/14 and(1-a)/8 in their specified regions. For the changed weights
w_j=1+(j mod3)/4, the diagonal law is min(8t/69,4(1-t)/41) on
2/5<=t<=47/100, with wall69/151 and a new active integer sector. Exact
lower bounds exhaust sectors only on those regions. The full wall fibre and
remaining chambers stay pending. The actual cellular symmetric correction
orbit has sharp factor2 loss for an invariant integral correction; the
universal selector problem remains.

The weight10 joint-face kernel modulo the declared300-column attachment
lattice has quotient(Z/2)^3 and index8. A primitive denominator2 witness has
an integral doubled boundary, and its bracket produces a91-term weight11
face. The full allowed degree3 boundary image has not been identified, so
this is not yet homology of an enlarged simplicial model. The named integral
third exterior kernel has rank18; coupled c(x+y+z) reduces only by its explicit
unimodular shear. The sixth ordered cubical defect is closed and filled by the
ordinary integral carrier. Its small public domain has zero outputs; the
18-minute expanded power3/degree3 stop gives no mathematical conclusion.
Twisted coefficients and all-arity coherence remain separate.

All seven actual source376 instruction rules are now validated on complete
control/work/history/mark tuples for two declared normalized machines.
Retained lengths and a specified blank tail support all-length finite-prefix
inversion; four registers have determinant1. Actual nonlinear projective
branch overlaps have nonzero Hessians and exact chain rules. They use external
pair arithmetic, adding no scalar reciprocal or multiplication to the original
EML language. Naive variable exponentiation fails projective congruence.
Initialized Cantor/transcript laws, physical control gaps, forcing and full
machine realization remain required. The actual primary table and rectangle
source anchors accompany the searchable records.

The signed SL3 transpose satisfies K²=7K and descends as7T^-1 on retained
coinvariants; normalization requires1/7. A complex toric framing is a separate
source object, with no Q2-building functor inferred. Every homomorphism from
F570 times Z3 to the integral Heisenberg group kills its orientation pullback.
The proof uses the actual centralizer factorization; it does not exclude
correspondences or changed source carriers with new attaching data. The
Artin–Schreier norm correction is retained: coefficient17 belongs to a chosen
cyclic C17 subgroup, while the full(Z/17)^4 norm has coefficient17^4.

For the geometric compiler, a proper Rees blowup has central E plus P1, both
multiplicity1. It retains the actual elliptic response on the resolved domain;
the cusp contraction loses that response. Genus2 nodal Chow localization
gives sp(nonzero2-torsion)=15[zero], making the proposed fibre rows dependent.
A transverse positive-dimensional test remains necessary. Opposite disk
boundaries have linked spin signs; in the inherited range0<l<1 the lower-energy
torus forces an aggregate curved residual. The source determinant frame,
additional disks, bounding cochain and quilt map remain missing. Cellular
harmonic gauge3zeta6/7 differs from the centered(6+9zeta6)/19, with no smooth
metric realization inferred.

The cubic329 refined incidence class2g-s still needs its literal effectivity
check. A distinct actual effective divisor has class5g, square150 and g-pair30;
both remain in the old span. An actual nonproduct Fano surface has H1rank10,
excluding its proposed simple CM19 rank18 factor but not other surfaces.
CM15 local switch operators at61 and151 have phase1 under the specified
canonical Weil lift; the opposite lift has phase-1. These local operands do
not supply four rational H1 maps and their ordered cup on one common surface.

The K3 candidate rank16 Gram has Smith2^4,6^12. The actual fixed-locus
complement discriminant is3^4, but the predicted pullback index81 and four
3-factors remain conditional on the integral geometric marking. A candidate
rank8 Phi6 quadratic form fails the prescribed target Hasse test; a smaller
actual transcendental lattice after Picard jumps is not excluded. Fresh source
search reopened the October3 all-K3 manuscript. Its actual starting Picard19
K3, controlled perfect complex on S times E^512,18 symmetric Clifford matrices
in the512-dimensional multiplicity space, specified Mukai component and
Ext²/deformation conditions are distinct producer obligations. The source
claim is not admitted; neither our dimension12 seed nor linear matrices
construct that object. Three dedicated successor tests and eight pinned
chapter groups retain this lead, including specialization to our K3.

Positive half-integer Gamma now has an unconditional finite-prefix error
including every stop and an unshifted Fisher bound. Non-half-integer shapes
remain the next producer. The angular RDIC sufficient certificate changes
sign between q10 and q11; this is not the sharp threshold. A genuinely
noncommuting tested corner is an ascent. An actual finite Dirac on the original
two sine cells realizes the contrast seminorm and a normal CP return with
non-scalar kernel, quotient distortion below12.842 and nonzero error. A
refining family and relative-kernel convergence theorem are still needed.

Coordinate CIR excursions have scale-normalized height intensity and
Dirichlet marks, using the actual martingale problem and stationary two-sided
angular entrance law. The scalar service does not simulate excursions or
compute the joint duration/angular-clock transform. The critical contact
observer gives the conditional central survival law exp(-y)z^(1-u/2) with
explicit uniform error; whole-branch mass and the original81 generator map
remain pending. Positive original Thorin inversion extends to0<u<=2 with
Gamma(u/2) retained, implemented at1 and3/2. Its half-moment boundary rejects
a specified constant-scale Gamma proposal, not every finite Fox-H list.
A distinct positive three-atom law annihilates the two tested Stein features;
finite discrepancy does not identify the continuous law. A validated source376
rectangle mixture has a conditional Gamma1/history law with common normalizer,
remaining distinct from the initialized or stationary source law.

Independent analytic review restored165 additive source qualifications:97
for the weak-star complex-sector operator/domain obligation,68 for the original
entropy-production and time-integrated-energy obligation. They preserve each
literal and family residual. A capped high-frequency sine sequence has
unbounded original local Dirac energy; it proves no divergence for a different
nonlocal Psi energy. Strict CIR and Stein wrappers fix actual object-as-array
parser defects. These corrections are operational and mathematical inputs,
not reasons to discard their broader parent questions.

For the actual CM elliptic Nygaard source, completed ordinary-derived Witt
specialization has H0=W² and H1=B. Independent review strengthens the primary
argument: W(m)B=0 and B_W=B; for C=C3 both row residue defects are nonzero.
The specialized finite tower has zero derived limit, so the comparison fails.
Restore the original geometric odd shift to source degrees1,2 and cone
degrees0,1. No solid/topological realization or numerical infinite representative
is supplied. Actual E:y²=x³-x arithmetic identifies Lubin–Tate uniformizer-3
and constructs G_Q3(i) descent with inverse conjugate Tate character and
fG_g=q_g^r G_gf. The remaining G_Q3 coset is open. Actual CM11 point counts
through degree8 give slopes1/5 and4/5, excluding direct crystalline H1 maps
to the elliptic slope1/2 source. Absolute simplicity excludes abelian group
homomorphisms in characteristic zero, not constant maps, translations, higher
tensors or cycle correspondences. Higher-tensor routes are a new dedicated test.

Fresh blind sentinels preceded conditioned source, adapter and surprise work.
Four independent mathematical reviews, public runtime/trajectory review and
publication review ran. Protected implementation is23.5 of71.5 estimated
substantive units, exactly47/143; reading, administration and unchanged replay
receive no protected credit. Runtime review made166 public calls on15 new
services, preserving55 inherited contracts without their replay. The source
CLI separately passed six real queries and25 isolated controls. The missing
policy-view indexes were restored from pinned originals, and one full
historical-owner source query completed. New advisory card retrieval remains
separate from reviewed atlas retrieval and native execution; exact arXiv cards
and lexical paper leads have different matching semantics.

'''
s+=f"All {manual['literal_fenced_commands']} literal published manual commands passed, including15 new service\nrecipes and the separate corpus-card and native policy-view commands. The\npublication audit passed. Runtime trajectories comprise49 canonical cases\nand98 traces across10 conservative service families. Both equal-budget symbolic\npolicies returned30 checked routes,3 useful partials,15 rejected receivers\nand1 bounded missing-producer abstention. Nested partials remain explicit.\nTraining ESS is zero; temporal and whole-lineage holdouts are unscored, and\nlearned or RL training was not enabled. All15 standing gates remain open.\n\n"
s+='''The [root adjudication](campaign-code/theory384/root/mathematical-adjudication-v1.md),
[publication](theory384-scoped-math-publication-v1.json),
[work evidence](theory384-work-evidence-manifest-v1.json) and
[tested manual](theory384-search-manual-v1.md) preserve distinct authority.
The complete successor has38 tests consuming all32 clauses and every inherited
test lineage within63 parents,557 facets,2298 bindings,46 literal source actions
and5307 contexts. Its86 completed whole bindings remain inputs. Theory385
opens after actual clean closure and push; one requested campaign remains.
'''
freeze('theory384-synthesis-v1.md',s)
frontier=(R/D/'root/successor-primary-frontier-v1.txt').read_text()
nexttext='''# Successor after Theory384

Theory385 is the fifth campaign in the active Theory381–385 goal. Open only
after actual clean, pushed Theory384 closure. The
[complete scope](planning/after-theory384/scope-v1.json) and
[root-adopted38-test portfolio](campaign-code/theory384/root/successor-test-portfolio-v1.json)
carry all63 parents,557 facets,2298 bindings,46 literal actions,5307 contexts
and86 completed whole inputs. All32 current clauses are inputs; priority
order sequences the full frontier without dropping its remaining operands.

'''+frontier+'''
The [source precision qualifications](campaign-code/theory384/successor-prep/root-adoption-qualifications-v1.json)
are mandatory: the new all-K3 source starts on Picard19 S with non-CM E,
uses Clifford matrices in M_512(Q), and induces a1024-dimensional H1 action.
An actual controlled perfect complex, its Mukai/Ext² data and a specialization
to the retained K3 must be constructed, not inferred from dimensions or retrieval.
All165 analytic source qualifications remain additive to their literal and
family residuals. Native stochastic ports require their own reviewed guards
and implementation; finite checked services alone do not install them.

Reserve18.5 of58 planned substantive units for actual source implementation,
then reconcile changed scope and all reviews against the minimum25%. Fresh
blind, source/adapter/surprise, skeptical review and verifier-constrained
trajectory lanes are required. Use the repaired source-card entry point and
actual current reviewed search before construction. Record questions,
proposals, probes and feedback, including bounded failures and reopening
conditions. Any new producer triggers a later pass on affected lineages.

Close with complete Theory386 successor coverage, actual clean closure,
regular push and the five-campaign chain synthesis/audit. Do not open a sixth
campaign under this goal. Benchmark and native gates close only on actual
receiver-local evidence; automatic_promotions=0.
'''
freeze('next-campaign-after-theory384.md',nexttext)
print(json.dumps(dict(status='ROOT-SYNTHESIS-WRITTEN',campaign=384,manual_commands=manual['literal_fenced_commands'],remaining_requested_campaigns=1)))
