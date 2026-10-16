"""Root publication support: bounded service authority, source IDs, effort and halo."""
from pathlib import Path
from hashlib import sha256
import json,copy
ROOT=Path(__file__).resolve().parents[3];D=ROOT/'campaign-code/theory425/root'
def read(p):return json.loads((ROOT/p).read_bytes())
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(name,x):
 p=D/name;p.write_bytes(canonical(x)+b'\n');return pin(p)
reviews=[pin('campaign-code/theory425/'+p)for p in ['review-root/advisory-packet-v1.json','review-lanes/advisory-review-v1.json','review-analytic/advisory-review-v1.json','review-runtime/advisory-review-v1.json']]
qual=pin(D/'receiver-qualifications-v2.json')
services=copy.deepcopy(read('campaign-code/theory425/runtime/candidate-service-contract-proposals-v1.json')['services'])
for s in services:
 s.update(root_adjudicated=True,root_admission_pending=False,authority='Root-admitted separately callable exact/certified checked instance on the literal receiver; no native Source composition.',root_decision=qual)
 s['guards'].append('Child candidate-stage root_admission_pending is historical provenance; current service authority comes from this exact root-admitted registry and qualified dispatcher. The child never self-promotes.')
 s['evidence']+=[qual,reviews[-1]]
put('admitted-service-contracts-v1.json',dict(schema='Theory425RootAdmittedServiceContracts-v1',services=services,root_adjudicated=True,adjudicated_by='root',new_native_ports=0,automatic_promotions=0))
aliases={'conditional-entropy-BKM':'2609.15902v1-conditional-entropy','amenable-AF':'cantor-af-2610.01460','fractional-Gamma-kernel':'2610.06136-fractional-Gamma-kernel','positive-Gamma-Tonelli':'2609.22952v1-positive-Gamma-Tonelli','Hesselholt-Witt':'hesselholt-big-de-rham-witt-notes','Stacks-PD':'Stacks07GK-divided-power-axioms','DLMF-Euler':'dlmf-euler-hypergeometric-2026-10-14','DLMF-hypergeometric-ODE':'dlmf-euler-hypergeometric-2026-10-14','Gamma-Dirichlet':'james-roynette-yor-0708.3932v2'}
put('source-identity-adjudication-v1.json',dict(schema='Theory425RootSourceIdentityAdjudication-v1',aliases=aliases,root_adjudicated=True,adjudicated_by='root',identity_audit=pin('campaign-code/theory425/publication-engineering/source-identity-audit-v1.json'),decision='Same primary work retains one canonicalsource identity, with distinct guardedapplications.15902/06136 canonical versionedwatch IDs do not assert firstintake; no artificial firstpapercredit.2609.35467 is a newly registered watchedbody mechanism, not automatic import of its geometric theorem.',all_first_source_read_credits=0,automatic_promotions=0))
# Retrospective estimates; reserve placeholders removed and independent reviews
# charged separately. This version is a publication checkpoint, finalized at closure.
rows=[dict(lane='root-primary',total=43,protected=26,basis=pin(D/'effort-v1.json')),
 dict(lane='integral-author',total=32,protected=17,basis=pin('campaign-code/theory425/integral-history/effort-v1.json'),normalization='Root conservative normalization of32estimated substantive author effortunits to32active-agent-minute equivalents; remove3reservedreviewunits; no stopwatch precision.'),
 dict(lane='geometry-author',total=27.6,protected=16.8,basis=pin('campaign-code/theory425/geometry/effort-ledger-v1.json'),normalization='Remove4reservedreviewminutes; use27.6actualauthor estimate.'),
 dict(lane='analytic-author',total=23.3,protected=14.9,basis=pin('campaign-code/theory425/analytic/effort-v1.json')),
 dict(lane='root-runtime',total=24,protected=0,basis=pin('campaign-code/theory425/runtime/effort-v1.json')),
 dict(lane='root-independent-review',total=17,protected=6.5,basis=pin('campaign-code/theory425/review-root/effort-v1.json'),normalization='Conservatively retain17denominator including2reading/2freeze estimates; onlyactual6.5implementation protected.'),
 dict(lane='integral-geometry-review',total=16,protected=0,basis=pin('campaign-code/theory425/review-lanes/effort-v1.json'),normalization='Conservative16minute entireelapsed-review proxy; no protectedcredit and no additionalreservedreview.'),
 dict(lane='analytic-review',total=8.5,protected=0,basis=pin('campaign-code/theory425/review-analytic/effort-v1.json')),
 dict(lane='runtime-review',total=8,protected=1.5,basis=pin('campaign-code/theory425/review-runtime/advisory-review-v1.json')),
 dict(lane='publication-independent-review-through-checkpoint',total=20,protected=0,basis='Reviewer current20minute estimate; finalclosurewillreconcile anyadditional effort.'),
 dict(lane='root-integration-substantive-review-through-checkpoint',total=12,protected=0,basis='Receiver/proof/authority comparisons and schema/guard implementation; routineassemblyexcluded.')]
total=sum(r['total']for r in rows);protected=sum(r['protected']for r in rows)
put('paper-execution-effort-v1.json',dict(schema='Theory425RootEffortReconciliation-v1',status='PASS',stage='Publicationcheckpoint; finalactualreview/implementationreconciliationrequiredatclosure',unit='Estimated active substantive agent-minute equivalents; coarse estimates, not wall-clock claims',rows=rows,total_substantive_units=total,protected_implementation_units=protected,protected_fraction=protected/total,minimum_fraction=.25,reserved_review_counted=False,duplicated_reading_admin_replay_credit=0,formal_proof_added=False,automatic_promotions=0))
clients={
 'classical-hodge':dict(result='Actual C49 integral old6 comparisons/order4quotient; localized octicmonodromy and original-Z Hodge obstruction; analytic theta basis and guarded conic/supports.',remaining='Original markings, Prym periods/chain homotopies,2primary lattice, effective compatible octic cycles, geometric correspondences and same-object globalExt/semiregularity.'),
 'categorical-kahler':dict(result='Exact Q(g) arity7 identity family with independently reconstructed signs; same-W triple overlap compatibility.',remaining='Integral/g0/cyclic and actual Floer/brane/quilt/Novikov adapter; same-W conductor/globalExt and sixteen directions.'),
 'discrete-lie':dict(result='Original unsuspended P2(Q2) invariantnormalstate obstruction, actualcablememory and Q8 lattice-torus/exterior metric comparisons.',remaining='Originalfullbuilding/PF/state/energy/clock and arithmeticfourcell; no substitute receiver.'),
 'condensed-perfectoid':dict(result='Actual targetA5/J7 highprecisionF,V; C11W2F9 semilinear obstruction; singularWitt/PD choicefamily.',remaining='OriginalAS3matchingoperators/filteredpolarizedmarking, positiveWittimages and infiniteNygaard/solidtensor-limit bridge.')}
put('conditioned-halo-adjudication-v1.json',dict(schema='Theory425ConditionedHaloRootAdjudication-v1',clients=clients,blind=pin(D/'blind-adjudication-v1.json'),fresh_blind_all_four=True,conditioned_scope='Named boundedmathematicsafterblindfreeze; noasserted15hardgatecompletion.',hard_gates_closed=0,hard_gates_total=15,root_adjudicated=True,adjudicated_by='root',independent_reviews=reviews,automatic_promotions=0))
put('source-context-adjudication-v1.json',dict(schema='Theory425SourceContextRootAdjudication-v1',root_adjudicated=True,adjudicated_by='root',canonical_identity_admission=pin(D/'source-identity-adjudication-v1.json'),primary_source_reviews=[pin('campaign-code/theory425/review-root/source-review-v1.json'),pin('campaign-code/theory425/review-lanes/source-inspection-v1.json'),pin('campaign-code/theory425/review-analytic/primary-source-review-v1.json')],source_body_pins=pin(D/'source-read-v1.json'),local_receiver_decision=qual,new_native_constructors=0,new_separately_callable_checked_instances=3,written_results_separate=True,reading_not_execution=True,mirror_read_only=True,source_counterexample='Noninteger2610.06136entirenessclaimrejectedatitsdisplayedpole; validpositiveintegralmechanismretained.',automatic_promotions=0))
print(json.dumps(dict(effort=total,protected=protected,fraction=protected/total,services=3)))
