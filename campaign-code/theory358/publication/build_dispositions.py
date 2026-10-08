"""Root mathematical dispositions; original full questions retained verbatim."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
original={x['commitment_id']:x for x in read('planning/after-theory357/scope-v1.json')['questions']}
source={x['commitment_id']:x for x in read('campaign-code/theory358/frontier-sources/advisory-by-question.json')['rows']}
geometry={x['commitment_id']:x for x in read('campaign-code/theory358/geometry/attempt-packet.json')['attempts']}
search=read('campaign-code/theory358/search/advisory-packet.json')
M={}
def group(ids,result,missing,paths,next_action=None,facets=()):
 for cid in ids.split():
  assert cid not in M
  M[cid]=dict(result=result,remaining=missing,proof_paths=paths,next_action=next_action or missing,new_facets=list(facets))
group('original-poly-affine-cube-cover t356-affine-native-chain',
 'The actual deck-equivariant phase map is a meridian-marked homotopy equivalence by the pinned angular theorem, explicit radial retraction and covering lift. Literal integral J triangulation checks1134 boundary columns and all84 native basis cycles, giving an actual integral comparison zigzag; independent reconstruction agrees.',
 'For the retained-choice/fullreceiver refinement supply a chosen cellular inverse or physical decomposition only when needed, retaining its entire choice fibre; no full numeric period/weight table follows.',
 ['theory358-affine-phase.md','campaign-code/theory358/root/integral-phase-freeze.json','campaign-code/theory358/review/search-agent-phase-freeze.json'],
 facets=['actual forward integral deckmarked comparison zigzag','sourcepremised angular homotopy theorem separated from exact J','chosen inverse/physical decomposition retained when required'])
group('poly-affine-metric-distortion poly-log-metric-cell-adapter metric-attachment-response',
 'Actual F_X has piecewise derivative norm at most1/(3m)<4 on X, giving global one-way logarithmic path-length control; rational actualpoint ingress verifies the defining equation and outputs native addresses. The original Euclidean distortion, metric/projector and attachment guards are not erased.',
 'Supply a physical-to-addressed full metric G, inverse energy/norm comparison, closedness and trace/domain map; path-length control alone is not a Laplacian or RDIC adapter.',
 ['theory358-affine-phase.md','apoly/theory358_phase.py'],facets=['one-way logarithmic comparison','inverse metric and energy adapter still separate'])
group('poly-affine-period-compactification poly-snc-integral-weight-comparison',
 'All84 integral classes now have a marked topological comparison; new actual geometric boundary-torus periods are independently examined in the period packet. The full integral weight filtration/extensions do not follow from the rational SNC ranks or character decomposition.',
 'Use the actual triple-torus lattice and exact forms as inputs; supply remaining weight3–5 classes/periods, integral extensions and all84 declared-form evaluations.',
 ['theory358-affine-phase.md','theory358-period-adjudication.md'],facets=['actual SNC triple-torus lattice','retained integral deck extension','remaining weight3–5 geometric producers'])
group('work2-original-nonuniform-radius poly-work2-polynomial-extension',
 'A literal nonuniform full85-period family f=t e+delta h+J has sharp global modular optimum |t|/8. Exact certificate and all324 signed edge orbits are independently reconstructed; dense inputs and every integer branch are controlled by an actual l1=8 retained cycle.',
 'Determine arbitrary rank84 phase-class optima and actual all-degree polynomial/extension comparison; the solved entire one-edge family is a partial producer for this broader question.',
 ['theory358-work2-flow.md','campaign-code/theory358/review/flow-freeze.json'],facets=['sharp full-period one-edge phase family','arbitrary full84-class optimum remains'])
group('ordered-circuit-work2-relift group-tree-path-presentation',
 'The actual41vertex54edge Work2 graph now has a chosen continuous comparison to the marked cubical torus: four chord loops map to meridians. Ten killed generators and six actual3by3 commutator disks realize the quotient Z4 on a separate extended source; original F14 is retained.',
 'Retain signed chosen chord maps and distinct source extension; develop canonical/comparison-compatible circuit relifts, useful broader group invariants and higher-degree maps without identifying F14 with Z4.',
 ['theory358-work2-group.md','campaign-code/theory358/root/work2-poly-group-comparison.json'],facets=['actual chosen Work2-to-poly group surjection','changed-source16relation-cell realization','infinite-rank kernel and noncanonical chord choice'])
group('exterior-schreyer-general-transfer',
 'Selected LiftTree primary proof retains actual exterior leading-term sign and coefficient division. New exact e1wedgee2+e2wedgee1 cancellation and coefficient2 control show the field lift1/2 fails the integral receiver; full native correction uses integer/rational operands separately.',
 'Construct an actual monic integral resolution or record localization/descent and the higher comparison map; field correctness imports do not establish arbitrary integral Schreyer transfer.',
 ['campaign-code/theory358/root/remaining-guard-probes.json','campaign-code/theory358/frontier-sources/selected-source-reading.json','theory358-work2-flow.md'])
group('retained-splitting-parallel-transfer',
 'New complementary projectors p_r=[[1,r],[0,0]] and q_r=[[0,-r],[0,1]] retain the parameter-dependent kernel while satisfying all complementary identities. The semistable deck exchanges actual ruling choices; canonical descent is not manufactured.',
 'Transport the complete splitting fibre and parallel obstruction through the actual integral/semistable maps; no selected complement can replace the family.',
 ['campaign-code/theory358/root/remaining-guard-probes.json','theory358-geometric-adjudication.md'])
group('object-variety-law-adapter object-jacobian-metric-gamma-rdic cosine-metric-gamma-native-adapter',
 'The actual cosine/arcsine chart supplies full inverse metric, Gamma-normalized moments and allmode even-circle/Chebyshev heat with its zero sector/domain; the literal finite polynomial receiver executes. The elliptic x-only addition collision proves a derivative/sheet operand is necessary. Determinant or dimension metadata does not supply either law.',
 'Supply marked originalpoly/EML law and fullmetric/trace/domain adapters, retaining the inverse branch and elliptic derivative/sheet; chart-local heat is not the original diffuse A_a or allarity object law.',
 ['theory358-eml-fold-adjudication.md','campaign-code/theory358/search/cosine-metric-proof.md','campaign-code/theory358/search/elliptic-derivative-probe.json'],facets=['elliptic derivative/sheet is necessary law operand','arcsine/Chebyshev native example distinct from originalpoly adapter'])
group('376-eml-affine-jet 376-object-retained-transition 376-fold-full-tail-history t356-true-recorder recorder-simultaneous-routing dispatch-recorder-native-compiler-adapter',
 'Nine formerly abstaining typed roles now receive actual reviewed proposals/probes/feedback. A new supplied left-moving recorder executes retained20-step history and all41 inverse rules;146 whole boxes route through730 actual pulse descriptors, with positive neighborhood and all clock supports certified.',
 'Keep every state/tag/tail/floor seam and smooth versus analytic domain; construct the original marked chain/global floor adapter and a literal universal machine only on its declared receiver.',
 ['theory358-eml-fold-adjudication.md','campaign-code/theory358/search/proposal-probe-feedback.json','campaign-code/theory358/forcing/forcing-freeze.json'],facets=['actual new146branch/730pulse suppliedtable','universal table and alltime observer remain missing'])
group('376-rdic-smooth-core gamma-diffuse-torus-subordination recorder-native-chain-forcing-observer',
 'The actual side-six mean-zero Hamiltonian corridor field and both clock forces now solve the local forced NSE square, separate conservative transport/viscosity and prove normalized energy balance. The divergent slow clock preserves accumulated autonomous time; the actual Gamma torus generator stays separately typed.',
 'Supply original chain/meridian/orientation functor, universal processor and full observer-avoidance or noncommuting response comparison; local viscosity is not Psi(-Delta).',
 ['campaign-code/theory358/forcing/actual-forcing-proof.md','campaign-code/theory358/forcing/forcing-freeze.json','theory358-analytic-adjudication.md'],facets=['actual source finite-table forcing','stationary versus divergent slow clock','local viscosity and Gamma generator distinct'])
group('376-poly-whole-box-map',
 'Actual whole-box proposals retain determinant1 Hamiltonian routing and exact boundaries; the independent singular J now supplies the original affine target comparison. Source boxes and target affine variety are distinct carriers, so their maps do not compose without an actual marked source-to-target functor.',
 'Supply the marked integral source-box chain map into the original affine/native carrier and verify complete seams; no source dimension or prism C4 cast.',
 ['theory358-affine-phase.md','campaign-code/theory358/forcing/actual-forcing-proof.md','campaign-code/theory358/search/proposal-probe-feedback.json'])
group('t356-source-filtration',
 'New exact affine pullback x->x+1 preserves degree filtration but introduces constant and lower-degree terms; a homogeneous-kernel cast fails. Current source query and saturated flag/minor spans retain the required coefficient/base-change hypotheses.',
 'Supply the actual finite filtered integral complex and comparison maps, retaining filtration versus graded kernel and saturation defects.',
 ['campaign-code/theory358/root/remaining-guard-probes.json','campaign-code/theory358/frontier-sources/selected-source-reading.json'])
group('t356-source-inseparable',
 'On literal characteristic3 polynomials, Frobenius degree3 has derivative0 while degree2 prime-to-p map has derivative2x. This new actual field control prevents a separability/inverse cast; Hermitian saturation remains on its actual declared field.',
 'Supply observer grading and an actual field receiver with the required prime-to-p comparison, retaining inseparable degree and descent.',
 ['campaign-code/theory358/root/remaining-guard-probes.json','theory358-geometric-adjudication.md'])
group('t356-source-cube-prior gamma-stein-jump gamma-stein-charts',
 'Actual Thorin-clock cells now have rational interval masses and rigorously enclosed Psi/Psi_prime with nearzero/oscillation/tail errors. First and last cell mass intervals exclude uniform cube-prior weights. These are Thorin atoms, not actual law-mu_u atoms; no finite first moment is imposed.',
 'Compute actual law-cell masses/coercive chart representatives and convention-safe jump/discrepancy maps; retain tail resources and identifiability instead of substituting Thorin or cube weights.',
 ['theory358-thorin-quadrature.md','campaign-code/theory358/root/remaining-guard-probes.json','campaign-code/theory358/review/thorin-freeze.json'],facets=['effective actual Thorin enclosures','actual law atomic masses still separate'])
group('search-prospective-cross-lineage',
 'All62 original questions were frozen and queried on the current backend before producer selection; fresh blind4client, exactsource, adapter and surprise roles produced angular/period/group/forcing/Thorin/Gale alternatives. All9 state recipes execute local feedback; authored in-sample repair has no first-origin/holdout credit.',
 'Use current358 bindings and actual new producers in changed-question probes; retain whole-lineage discovery/semantic corpus-coverage limits and all accepted surprise facets.',
 ['campaign-code/theory358/frontier-sources/advisory-freeze.json','campaign-code/theory358/search/freeze.json','theory358-main-integration.md'],facets=['historical cos inverse reopened','new primary angular map supplies actual original integral comparison'])
group('hsi-polynomial-fibre-fold',
 'Prospective source query retains shared-atom positive exponential quotient, polynomial-fibre uniqueness and unital/operation hypotheses. New odd/cosine primitives show that transported laws alone do not establish generating syntax; no original Fold identification is supplied.',
 'Construct the original Fold adapter on the complete shared-atom quotient with admitted-operation and unital uniqueness guards; do not identify the new odd syntax with that quotient.',
 ['theory358-eml-fold-adjudication.md','campaign-code/theory358/search/odd-bijective-proof.md'])
group('eml-generator-laws eml-generator-completeness-invariant',
 'Principal cos/arccos bounded-range and explicit historical inverse-extraction counterexamples are proved; the global sinh/asinh zero-constant syntax has a structural joint-oddness obstruction to multiplication. The derivative/sheet elliptic collision supplies a separate object-law operand guard.',
 'Classify or construct genuinely different primitive/inverse generators with their constants and branch domains; bounded multiplication, other constants and the elliptic native adapter remain separate.',
 ['theory358-eml-fold-adjudication.md','campaign-code/theory358/search/cosine-generator-proof.md','campaign-code/theory358/search/odd-bijective-proof.md'],facets=['principal-real cosine range guard','global bijective odd syntax obstruction','elliptic derivative/sheet retained'])
group('gamma-native-finite-ancilla gamma-relative-optimal-entropy',
 'Actual sparse epsilonI+Gram realizes normalized M81 tensorMn at every positive finite n without dense identity allocation. The original Gamma clock has81 probability orbit matrices, five exact Fourier and15 square blocks. Entangled orbit eigenvalues yield a closed actual-clock entropy formula; refresh is separately typed.',
 'Extend native complex Gram and support-log domains; determine the optimal relative/complete constant and any infinite/diffuse amplification. Companion n receipts are one family.',
 ['campaign-code/theory358/gamma-sparse/proof.md','campaign-code/theory358/gamma-sparse/freeze.json','theory358-analytic-adjudication.md'],facets=['allfinite sparse actualclock amplifier','rank81 entangled witness','complex Gram and epsilon0 support logs','optimum remains distinct'])
group('semigroup-difference-regularity',
 'New four-shell Fourier/projector proof gives actual finite ellp/Schattenp derivative-difference equivalence on0<beta<M without Hilbert orthogonality. Independent reviewer checks endpoint limits separately; infinite diffuse projector sums require additional bounds.',
 'Supply uniform non-Hilbert Campanato/source-domain equivalence on the intended infinite receiver, retaining endpoint, zero-sector, order and norm guards.',
 ['theory358-analytic-adjudication.md','campaign-code/theory358/review/integration-draft-review.json'],facets=['finite allp/finiteancilla Fourier-shell comparison','endpoint limits separated','infinite uniform projector/domain bridge'])
group('rdic-normalized-diffuse-gamma ricci-spectral-rdic-bridge ricci-integral-period-heat-bridge ricci-normalized-spectral-trace-choice',
 'Actual affine marked cycles and one-way logmetric bound, allfinite Gamma-clock blocks and actual smooth forcing provide new comparison inputs. Selected Ricci scale proof still needs simultaneous metric/complex convergence and integral Chern periods; normalized finite probability, affiliated/diffuse and side6 traces remain separately declared.',
 'Construct the exact metric/complex/period and normalized trace/domain map to the intended RDIC receiver; do not infer it from spectra, homology rank or local viscosity.',
 ['theory358-analytic-adjudication.md','theory358-affine-phase.md','campaign-code/theory358/frontier-sources/selected-source-reading.json'],facets=['new actual integral cycles available','source scale quantization needs geometric convergence','three native trace choices remain distinct'])
group('foxh-positive-heat-producer',
 'Current prospective retrieval and effective Thorin Psi/Psi_prime enclosure provide real positive-a Gamma-clock data. The old gapped offcommutant Mellin/flat-cutoff branch remains distinct; these new Laplace data are not an evaluated inner Mellin Gamma quotient or Fox-H representation.',
 'Derive actual positive-heat inner Mellin integral on its convergence strip and principal branch, with zero/gap and Bochner/domain guards; retain the Thorin enclosure as a separate effective input.',
 ['theory358-analytic-adjudication.md','theory358-thorin-quadrature.md'])
for cid,a in geometry.items():
 assert cid not in M
 M[cid]=dict(result=a['exact_bounded_conclusion'],remaining='; '.join(a['current_remaining_inputs']),proof_paths=['theory358-geometric-adjudication.md','campaign-code/theory358/geometry/attempt-packet.json'],next_action='; '.join(a['current_remaining_inputs']),new_facets=[])
assert set(original)<=set(M),set(original)-set(M)
# New full-period question is pursued by prospective source selection and actual tori.
group('affine-pochhammer-full-period-producer',
 'The standard affine Pham relative rank16 chain has coordinate-zero faces and is not a chain in X. Actual boundary-torus alternatives have explicit defining-equation branches and marked integral cycle data; selected source period formulas keep absolute/relative/resonant and coefficient distinctions.',
 'Complete all84 actual declared-form periods and integral extension marking; retain the actual SNC triple-torus producer while constructing missing weight3–5/relative-to-absolute adapters.',
 ['theory358-period-adjudication.md'],facets=['actual SNC triple-torus producer','Pham rank16 faces require relative-to-absolute repair','resonant character producers'])
late={}
def add_late(ids,facets):
 for cid in ids.split():late[cid]=facets
add_late('categorical-moment-floer-adapter poly-affine-period-compactification object-jacobian-metric-gamma-rdic', ['actual SNC moment Lagrangian on retained logarithmic local metric','ambient Fermat metric hostile control','actual Floer/global descent/response required'])
add_late('376-rdic-smooth-core rdic-normalized-diffuse-gamma gamma-diffuse-torus-subordination recorder-native-chain-forcing-observer',['actual transport/local heat commutator17520log18','whole Gamma heat family noncommutation with transport','ordered composition/common domains and entropy remain'])
add_late('affine-pochhammer-full-period-producer poly-snc-integral-weight-comparison poly-affine-period-compactification',['Gysin16 cyclotomic class existence; literal integral regularizations missing','six infinity-resonant classes overlap weight4','distinct weight3/4/5 debt10/30/20; alternate task split16/24/20','full rank24 norm/difference splitting index59049'])
ledger=[json.loads(x)for x in (R/'discovery-frontier/commitments-v1.jsonl').read_text().splitlines()]
registrations={e['commitment_id']:e for e in ledger if e['event']=='register'}
rows=[]
for cid in list(original)+['cosine-metric-gamma-native-adapter','affine-pochhammer-full-period-producer']:
 reg=registrations[cid];m=M[cid];q=original.get(cid,{})
 evidence=[pin(p)for p in m['proof_paths']]
 if cid in late:
  m['new_facets']=list(dict.fromkeys(m['new_facets']+late[cid]))
  m['result']+=' See the append-only discovery addendum for new receiver-local connections and corrected task accounting.'
  evidence += [pin('theory358-addendum-main-integration.md'),pin('campaign-code/theory358/frontier-sources/surprise-supplement-freeze.json'),pin('campaign-code/theory358/frontier-sources/surprise-dimension-supplement-freeze.json')]
 if cid in source:evidence.append(source[cid]['prospective_query_receipt'])
 closed=cid=='original-poly-affine-cube-cover'
 rows.append(dict(commitment_id=cid,question=reg['question'],completion_test=reg['completion_test'],result=m['result'],remaining=m['remaining'],next_action=m['next_action'],retained_facets=list(dict.fromkeys(q.get('retained_facets',reg.get('facets',[]))+q.get('new_facets_from_theory357',[]))),new_facets=m['new_facets'],retained_guards=q.get('retained_guards',reg.get('guards',[])),dependencies=reg['dependencies'],watch_lines=reg['watch_lines'],watch_inputs=reg['watch_inputs'],evidence=evidence,outcome='closed' if closed else 'partial',adjudicated_by='root',completion_test_addressed=reg['completion_test'] if closed else None,residual_commitment_ids=['poly-affine-period-compactification','poly-snc-integral-weight-comparison','poly-log-metric-cell-adapter','t356-affine-native-chain'] if closed else [],atlas_disposition=dict(status='published',reason='receiverlocal written/finite/sourcepremised result with full guard and residual; not broad automatic completion'),automatic_promotions=0))
out=dict(schema='Theory358RootCommitmentAdjudication-v1',original_carried_count=62,registered_new_count=2,full_questions=rows,full_parent_closed=1,partial_count=63,automatic_promotions=0)
(R/'theory358-commitment-adjudication.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('rootdispositions',len(rows),'closed1 partial63')
