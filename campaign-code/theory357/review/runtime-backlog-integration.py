"""Advisory completion-test integration; no ledger/atlas writes or math replay."""
from pathlib import Path
from hashlib import sha256
import json

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
def read(p):return json.loads((ROOT/p).read_text())
def lines(p):return [json.loads(s) for s in (ROOT/p).read_text().splitlines()]
def pin(p,**selector):
 path=ROOT/p
 return dict(path=p,sha256=sha256(path.read_bytes()).hexdigest(),**selector)

SEARCH={
 'search-reviewed-mechanism-adapter':(
  'Actual49 TechniqueContracts (38 historical,11 newly source-reviewed), common typed role index/adapter and8 frozen question/probe/feedback rounds execute or abstain. No source-to-native operand is invented.',
  ['campaign-code/theory357/mechanisms/reviewed-contracts.json','campaign-code/theory357/mechanisms/first-rounds.json','campaign-code/theory357/mechanisms/probe-evidence.json','campaign-code/theory357/mechanisms/feedback-rounds.json','campaign-code/theory357/mechanisms/execution-summary.json'],
  'Selected proposal bridge and feedback are operational; unregistered receiver roles and missing native mathematical outputs remain explicit.',
  'Feed the actual new native producers into the reviewed role schemas; execute or reject a changed receiver with its exact applicability guards.'),
 'search-literature-federation':(
  'Actual pinned retrieval federates September/October mechanism cards, cardless paper leads and original slots, retaining multiple mechanisms from a paper and advisory authority. Maintained current postpublication native/query validation is awaiting activation.',
  ['campaign-code/theory357/prospective-root-queries.json','campaign-code/theory357/prospective-root-retrieval.json','campaign-code/theory357/mechanisms/cli-proposal-control.json','apoly/theory357_literature.py','campaign-code/theory357/review/runtime-prospective-queries.json'],
  'Actual federation is recorded; the final maintained default backend/manual binding recipes still need the released runtime receipt. Lexical homonyms and corpus-wide relevance remain visible debt.',
  'Run the already frozen default queries after activation; compare both libraries, cardless/slot provenance and concrete manual binding execution without card-to-input casts.'),
 'search-prospective-cross-lineage':(
  'Prospective root/reader questions, before-constructor retrieval, actual probe feedback and newly registered successor questions preserve source-conditioned chronology. Cross-lineage mathematical constructions exist, but authored/in-sample trajectories establish no first-origin or discovery-breadth score.',
  ['campaign-code/theory357/prospective-root-queries.json','campaign-code/theory357/prospective-root-retrieval.json','campaign-code/theory357/geometry/original-questions-before-sources.json','campaign-code/theory357/computation/questions-before-construction.json','campaign-code/theory357/mechanisms/first-rounds.json','campaign-code/theory357/discoveries-first.json','campaign-code/theory357/trajectory/summary.md'],
  'Chronology and useful source-conditioned alternatives are supplied; prospective breadth/whole-lineage out-of-sample discovery and robust historical reopening remain unproved.',
  'Use the newly frozen original-question revisits with whole-lineage holdouts and equal-checker budgets; keep authored family leakage and suggestion exposure explicit.'),
 'intake-targeted-mechanism-extraction':(
  'Bounded primary proof extraction from source376 plus EML, HSI, Gamma, Gale, CM, prism, ordered-circuit and other exact anchors generated guarded contracts and actual receiver constructions. Full-paper/whole-corpus semantic completion is not claimed.',
  ['campaign-code/theory357/mechanisms/source-review.json','campaign-code/theory357/computation/source-review.json','campaign-code/theory357/geometry/attempt-packet.json','campaign-code/theory357/poly-work2/source-investigation.json','campaign-code/theory357/gamma/exact-companions.json'],
  'Selected proof mechanisms received real probes; card/proof-move coverage beyond these anchors and source-native adapters remain incomplete.',
  'Extract the exact remaining marked-chain, coefficient/descent, forcing or analytic producer needed by an original question; update its proof-map/card correspondence and probe the actual receiver.'),
}
FOLLOW={
 'gamma-tightness-coercive-features':(
  'New post-registration actual-law proof gives E[X^p]<infinity for0<p<1/2 from Psi(a)<=2pi*c*sqrt(a). A uniform p-moment bound gives M/R^p tails and tightness; bounded Stein discrepancy then identifies the limit. Discrepancy alone still admits delta_n escape.',
  'Actual-law coercive moment/tail theorem is supplied on the declared guarded half-line family. A moment bound must be separately imposed or evaluated; it is not a consequence of bounded discrepancy.',
  'Implement the coercive p-moment/tail observer with an explicit resource/domain contract and combine its uniform bound with the bounded two-leg discrepancy.'),
 'gamma-diffuse-torus-subordination':(
  'Post-registration reconstruction retains the actual side6 probability torus, closed Psi(-Delta) graph domain, normal CP subordination and a positive finite refresh component; finite-complete relative entropy follows by convexity/data processing.',
  'Named normalized torus theorem is supplied. Source-forced noncommuting transport evolution, original RDIC response/forcing and an intrinsic optimal constant still require their own comparison.',
  'Construct the full source transport+viscosity/forcing domain comparison to this torus channel while retaining the normalized trace and constant M2 fixed algebra.'),
 'ricci-normalized-spectral-trace-choice':(
  'Actual full positive product-mode receiver has fixed exponentially weighted probability trace, convergent infinite logdet and concave responses. Collapse retains vertical modes and produces logarithmic divergence; moving trace terms and geometric heat/zeta trace are separated.',
  'Frozen normalized trace/collapse comparison is supplied. An intrinsic geometric-heat or original-RDIC trace/domain adapter is absent.',
  'Supply a marked trace/domain comparison to the actual geometric spectral or RDIC client, including zero sectors and explicit normalization/renormalization terms.'),
 'compiler-gale-higher-target-cycle-producer':(
  'The complete first quadric H2 cycle producer is retained. Post-registration dimension/degree check shows that a map from the surface target to the cubic fourfold would shift degree by4; no such target map is supplied.',
  'The local quadric cycle producer does not instantiate the stronger Hodge target. A proper target map and class computation remain missing.',
  'Produce an actual map/correspondence into the named higher Hodge target and compute its full cycle class, rather than transferring matching coordinates.'),
 'compiler-cm-primitive-field-extension':(
  'Actual Jac(y^2=x^5-1) with Q(zeta5) supplies a primitive quartic non-permutation relabelled switch, actual identity surface maps and pure Poincare divisor kernels. Four rational coefficient classes are independent; the alternate divisor-product route has the same entire cohomology class.',
  'A concrete primitive quartic extension is supplied. Its tensor is already a divisor product; this supplies no exotic-cycle, all-CM or Kuga-Satake theorem. Numeric marked Betti/theta data remain absent.',
  'Test a primitive CM switch whose physical tensor is not paired into opposite-label divisor factors, or export the actual Jacobian marking/theta normalization before a numeric native interface.'),
 'cubic329-planes-away-directrix':(
  'Post-registration exact substitution excludes all20 coordinate projective planes, separately from the complete directrix-containing-family exclusion. The modulo3 Gram criterion still shows what an actual plane would add.',
  'Only the declared coordinate and directrix families are excluded; the full Grassmannian and other surface producers remain open. No additional cubic Hodge class is claimed.',
  'Parameterize a genuinely different Grassmannian chart or produce another exact-fibre surface, then compute its marked intersections and independence.'),
 'poly-log-metric-cell-adapter':(
  'Post-registration receiver comparison retains logarithmic pullback scale9 and native deck full-metric conjugation on their actual different carriers. Without the meridian-marked integral cellular map these do not constitute a metric adapter.',
  'Actual derivative/metric identities are known; the integral marked chain, geometric-cell norm and normalized observer comparison are still unsupplied.',
  'Construct the meridian/deck-marked integral cellular comparison and then derive a geometric-cell energy/norm inequality on a declared full metric/domain.'),
 'poly-snc-integral-weight-comparison':(
  'Actual SNC strata and rational H3 weight pieces10,30,20,24 are reconstructed; post-registration review keeps triple-point multiplicity, integral extensions and the80 additional native periods distinct. Rank84 equality is not an integral realization.',
  'Rational weight data and four primitive log periods do not supply the full integral extension lattice or native filtered map.',
  'Produce a marked integral filtered chain map, full84 native period classes and the weight extension/deck-action data; retain rational and integral coefficient boundaries.'),
 'cutoff-gamma-mellin-spectral-bridge':(
  'New actual infinite diffuse H=ad(A_a)^2, Q=I-E_A, a>0 supports F_t=E_A+exp(-H/t)Q, normal CP/unital/tau preserving with retained zero sector. It is norm-smooth/flat at0 and has Bochner Mellin Gamma(-s)H_Q^sQ forRe(s)<0. At a0 the Q norm is1, so uniform flatness fails.',
  'The complete named gapped diffuse Mellin theorem is supplied, beyond a finite spectral pilot. Positive-heat Fox-H and full forcing/weighted-RDIC comparisons remain separate absent producers.',
  'Adjudicate the full named diffuse spectral proof and expose its fixed-sector/branch/domain contract; build any desired positive-heat/Fox-H or forcing comparison separately.'),
 'eml-generator-completeness-invariant':(
  'Post-registration comparison retains the integer-linear syntax invariant for the identity/subtraction nongenerator and the actual positive exp/log reconstruction. This separates source-law agreement from generating completeness.',
  'A necessary obstruction and one positive generator chart are supplied; classification of additional primitive/inverse pairs and cos/arccos reconstruction are not supplied.',
  'Find a stable invariant for another genuinely different primitive/inverse pair and either construct multiplication/reciprocal or prove the relevant syntax closure obstruction.'),
 'dispatch-recorder-native-compiler-adapter':(
  'A new two-symbol supplied recorder has302 branches and1510 routing slots; all302 retained dispatch roundtrips pass. The locally affine rho/state conjugacy keeps each control state and independent tails while retaining floor seams.',
  'A second concrete table and local transition conjugacy are supplied. Global smooth floor realization, universal machine instantiation and marked nonlinear native-chain comparison remain missing.',
  'Construct the marked compiler/native-chain comparison for the two-symbol table, keeping every analytic-cell seam, state level and full tape-history fibre.'),
 'recorder-native-chain-forcing-observer':(
  'Post-registration nonlinear restricted homotopy yields the standard integral singular simplex prism with complete boundary cancellation; the concrete2-simplex control passes. Original truncated poly C4 remains absent and no forcing/observer adapter is supplied.',
  'Actual singular-chain homotopy is supplied on the routed geometric receiver. It is not a native original-poly realization or a complete force/observer comparison.',
  'Supply the original meridian/orientation-marked chain functor, then construct a genuine forcing and observer-avoidance adapter on the standing client domains.'),
}

def main():
 immutable='campaign-code/theory357/questions/questions.jsonl'
 qrows=lines(immutable);q={r['commitment_id']:r for r in qrows}
 ledger=lines('discovery-frontier/commitments-v1.jsonl')
 registrations=[r for r in ledger if r['event']=='register'];reg={r['commitment_id']:r for r in registrations}
 assert len(q)==64 and len(reg)==76 and set(reg)-set(q)==set(FOLLOW)
 root_followups={r['id']:r for r in read('campaign-code/theory357/root-followup/questions.json')['questions']}
 assert set(root_followups)==set(FOLLOW)
 for cid,r in q.items():assert r['original_question']==reg[cid]['question'] and r['original_completion_test']==reg[cid]['completion_test']
 for cid,r in root_followups.items():assert r['question']==reg[cid]['question'] and r['completion_test']==reg[cid]['completion_test']
 geometry=read('campaign-code/theory357/geometry/attempt-packet.json')
 poly=lines('campaign-code/theory357/poly-work2/portfolio.jsonl')
 comp=lines('campaign-code/theory357/computation/attempts.jsonl')
 gamma=read('campaign-code/theory357/gamma/questions-and-results.json')['attempts']
 contact_packet=read('campaign-code/theory357/poly-work2/source-investigation.json')
 poly_contacts={r['source_contact_id']:r for r in contact_packet['source_contacts']}
 math={}
 for r in geometry['attempts']:math[r['commitment_id']]=('geometry',r)
 for r in poly:assert r['commitment_id'] not in math;math[r['commitment_id']]=('poly',r)
 for r in comp:assert r['commitment_id'] not in math;math[r['commitment_id']]=('computation',r)
 for r in gamma:assert r['commitment_id'] not in math;math[r['commitment_id']]=('Gamma',r)
 assert len(math)==60 and set(q)==set(math)|set(SEARCH)
 attempts=[]
 for registration in registrations:
  cid=registration['commitment_id'];r=q.get(cid)
  roots=[pin(immutable,commitment_id=cid)] if r else [pin('campaign-code/theory357/root-followup/questions.json',question_id=cid),pin('discovery-frontier/commitments-v1.jsonl',registration_sequence=registration['sequence'])]
  original_question=registration['question'];completion_test=registration['completion_test']
  source_refs=[];evidence=[];proof=[];blockers=[];fresh_followup=False
  if cid in math:
   lane,item=math[cid]
   if lane=='geometry':
    result=item['exact_bounded_conclusion'];unmet='; '.join(item['current_remaining_inputs'])
    next_action=item['proposed_successor_question']['question']
    file,section=item['proof_ref'].split(':',1)
    proof=[pin('campaign-code/theory357/geometry/'+file,section=section)]
    evidence=[pin('campaign-code/theory357/geometry/attempt-packet.json',commitment_id=cid),pin('campaign-code/theory357/geometry/exact-probes-v2.json'),pin('theory357-geometric-adjudication.md')]
    blockers=[b['producer_id'] for b in item['missing_producer_obligations']]
    source_refs=[geometry['sources'][sid] for sid in item['source_anchor_ids']]
   elif lane in ('poly','computation'):
    result=item['substantive_result'];missing=item['missing_producer'];unmet=missing.get('description',missing.get('research_sort'))
    next_action=item['strongest_successor_question'];evidence=item['executed_probe_refs']
    if lane=='poly':
     proof=[pin('campaign-code/theory357/poly-work2/receiver-results.md')]
     evidence=evidence+[pin('campaign-code/theory357/poly-work2/portfolio.jsonl',commitment_id=cid)]
     for sid in item['source_contact_ids']:
      source_refs.append(contact_packet['primary_classical_source'] if sid=='Deligne-HodgeII-primary' else poly_contacts[sid])
    else:
     proof=[item['proof_ref']];source_refs=read('campaign-code/theory357/computation/source-review.json')['sources']
     evidence=evidence+[pin('campaign-code/theory357/computation/attempts.jsonl',commitment_id=cid)]
    blockers=[cid+':missing-producer']
   else:
    result=item['result'];unmet=item['next_action'];next_action=item['next_action']
    proof=[pin(p) for p in item['evidence_paths'] if p.endswith('.md')]
    evidence=[pin('campaign-code/theory357/gamma/questions-and-results.json',commitment_id=cid)]+[pin(p) for p in item['evidence_paths'] if not p.endswith('.md')]
    if not proof:proof=[pin('theory357-gamma-regularity.md')]
    source_refs=read('campaign-code/theory357/gamma/exact-companions.json')['source_pins']
    blockers=[cid+':missing-producer']
  elif cid in SEARCH:
   lane='search';result,paths,unmet,next_action=SEARCH[cid]
   evidence=[pin(p) for p in paths];proof=[pin('campaign-code/theory357/mechanisms/README.md')]
   source_refs=[pin('campaign-code/theory357/mechanisms/source-review.json')]
   blockers=[cid+':unresolved-coverage-or-native-role']
  else:
   lane='new-discovery-followup';fresh_followup=True;result,unmet,next_action=FOLLOW[cid]
   proof=[pin('theory357-discovery-followups.md')]
   evidence=[pin('campaign-code/theory357/root-followup/exact-probes.json',commitment_id=cid),pin('campaign-code/theory357/root-followup/retrieval-before-probes.json')]
   blockers=[cid+':broader-comparison-or-domain-producer']
   if cid=='compiler-cm-primitive-field-extension':
    proof.append(pin('campaign-code/theory357/primitive-cm/proof.md'))
    evidence.extend([pin('campaign-code/theory357/primitive-cm/attempt-packet.json'),pin('campaign-code/theory357/primitive-cm/exact-probes.json')])
    source_refs=read('campaign-code/theory357/primitive-cm/attempt-packet.json')['source_anchors']
   if cid in ('poly-log-metric-cell-adapter','poly-snc-integral-weight-comparison'):
    proof.append(pin('campaign-code/theory357/poly-work2/receiver-results.md'))
    evidence.append(pin('campaign-code/theory357/poly-work2/actual-probes.json'))
   if cid in ('gamma-tightness-coercive-features','gamma-diffuse-torus-subordination','ricci-normalized-spectral-trace-choice'):
    proof.extend([pin('theory357-gamma-observers.md'),pin('theory357-gamma-regularity.md')])
    source_refs=read('campaign-code/theory357/gamma/exact-companions.json')['source_pins']
   if cid in ('cutoff-gamma-mellin-spectral-bridge','eml-generator-completeness-invariant','dispatch-recorder-native-compiler-adapter','recorder-native-chain-forcing-observer'):
    proof.append(pin('theory357-computation-advisory.md'))
    evidence.append(pin('campaign-code/theory357/computation/new-commitment-candidates.json',commitment_id=cid))
    source_refs=read('campaign-code/theory357/computation/source-review.json')['sources']
  completion_candidates={
   'eml-raw-jet-execution':'The registered test explicitly asks for an actual raw derivative receipt; all234 primitive nodes, domain guards and exact output comparison have been executed. Wider compiler/generative parents are distinct.',
   'compiler-integral-thimble':'The literal oriented integral singular thimble for the exact stored sphere is supplied on the unramified total family. Smooth-fibre filling and Floer refinement are distinct unsupplied claims.',
   'gamma-tightness-coercive-features':'The full actual-law fractional-moment and uniform coercive tail theorem is supplied with an explicit additional moment constraint, not a claim that bounded discrepancy itself gives tightness.',
   'cutoff-gamma-mellin-spectral-bridge':'The new argument covers the entire named infinite diffuse gapped receiver, its fixed zero sector and the complete Re(s)<0 Mellin domain, beyond a finite spectral example.',
  }
  attempts.append(dict(schema='Theory357FullQuestionAttemptIntegrationAdvisory-v1',commitment_id=cid,
   original_question=original_question,original_completion_test=completion_test,
   immutable_question_refs=roots,question_sha256=r['question_sha256'] if r else None,
   registered_facets=registration.get('facets',[]),registered_dependencies=registration.get('dependencies',[]),
   registered_lines=registration['lines'],original_guards=r['guards'] if r else registration.get('facets',[]),
   original_missing_producer_obligations=r['missing_producer_obligations'] if r else [],
   alternate_routes_retained=r['alternate_angles'] if r else registration['dependencies'],
   advisory_lane=lane,substantive_result=result,proof_refs=proof,evidence_refs=evidence,source_refs=source_refs,
   completion_test_disposition=dict(proposed_status='partial-until-root-adjudication',
    satisfied_components=result,unmet_components=unmet,
    full_local_completion_candidate=cid in completion_candidates,
    candidate_reason=completion_candidates.get(cid),
    full_question_closed=False,closure_decision='root only; compare complete frozen question, not constructor label'),
   next_action=next_action,blocker_ids=blockers,residual_ids=['T357Residual-'+cid+'-full-scope'],
   residual_id_authority='advisory suggested IDs; root registers or maps to existing authoritative residuals',
   residual_description=unmet,post_registration_followup_receipt=fresh_followup,
   integration_activity='Completion-test/source/evidence comparison only; no mathematical constructors or source audit replay executed by this packet',
   scope_boundary='A smaller result stays partial for the full question; conditional impossibility and missing producer are distinct.',
   authority='advisory synthesis of written/exact/source-scoped packets; root independently adjudicates',
   automatic_promotions=0))
 assert len(attempts)==76 and len({r['commitment_id'] for r in attempts})==76
 packet=dict(schema='Theory357CompleteFrontierAttemptIntegrationAdvisory-v1',
  question_count=76,original_immutable_count=64,discovery_followups=12,
  automatic_promotions=0,ledger_mutated=False,atlas_mutated=False,pointers_mutated=False,
  mathematical_replays=0,source_audit_replays=0,authoritative_completion_decisions=0,
  prospective_runtime_questions=pin('campaign-code/theory357/review/runtime-prospective-queries.json'),
  scope_pins=[pin(immutable),pin('campaign-code/theory357/questions/manifest.json'),pin('campaign-code/theory357/root-followup/questions.json'),pin('discovery-frontier/commitments-v1.jsonl')],
  dependence_boundary='Many questions share one native family/constructor/proof; records are commitments, not independent discoveries, readings or training samples.',
  corrections_retained=['Independent-tail separation2/B^n applies only with equal later tails; authoritative arbitrary-tail correction is in theory357-discovery-followups.md.',
   'Arbitrary old-chain pair addition is a contractible algebraic extension; a CW expansion needs selected cell/attaching data.',
   'Primitivequartic switch is a divisorproduct, not an exotic-cycle advance.'],
  native_binding_shape=dict(field='native_binding',required=['input_path','request_path','goal_path','input_sort','output_sort','interface','profile'],
   input_file='list of explicit id/type/value records; value is exact native fixture(profile)',
   request_file={'interface':'final reviewed interface','inputs':['explicit occurrence ID']},
   goal_file={'output_type':'exact output sort','alternatives':[{'rule':'same reviewed interface','inputs':[{'object':'same explicit occurrence ID'}]}],
    'accepted_statuses':['constructed','obstructed'],'label':'same reviewed interface'},
   manifest_guard='Three local files/version hashes pinned; query return does not execute or infer this operand.'),
  attempts=attempts)
 path=OUT/'backlog-attempt-advisory.json';path.write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
 print(json.dumps({'questions':len(attempts),'path':str(path.relative_to(ROOT)),'sha256':sha256(path.read_bytes()).hexdigest(),'root_decisions':0}))

if __name__=='__main__':main()
