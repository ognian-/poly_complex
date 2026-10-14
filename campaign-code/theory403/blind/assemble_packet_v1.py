"""Freeze source-free blind advisory evidence before conditioned intake."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def load(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    path = Path(path)
    if not path.is_absolute(): path = ROOT / path
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(data), sha256=hashlib.sha256(data).hexdigest())


def write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')


cfg = load(OUT / 'search-current-opening.json')
queries = load(OUT / 'question-freeze-v1.json')
freeze_followup = load(OUT / 'exact-address-followup-freeze-v1.json')
theory402_halo = load('halo-deltas/theory402/manifest.json')
manifest = load('benchmark-clients/manifest-v31.json')
details = {
 'classical-hodge': {
  'hypothesis': 'The actual primitive E8(-2) anti-lattice can advance a same-K3 comparison if an ordered full marking with explicit two-primary glue and compatible periods is supplied.',
  'receiver': 'Literal rho18 K3 and C:z^6=t(t^2-1)(t^2-4), with D:v^2=1-r^6; later Chow-to-filtered-period comparison remains on this same variety.',
  'next_typed_trigger': 'Ordered sixteen Pham coordinates and periods, primitive rank10 invariant lattice, and actual two-primary glue vectors verified against the integral intersection form.',
  'falsifiers': ['Index or discriminant mismatch after gluing', 'Only rational comparison supplied for a claimed integral marking', 'Switch to unrelated Picard19 or Kuga-Satake target without a constructed correspondence'],
  'residual': 'Ordered Pham polarization/period comparison, invariant rank10 basis, actual two-primary gluing, common compositum field, then coefficient-correct same-object cycle/filtered comparison.',
 },
 'categorical-kahler': {
  'hypothesis': 'The explicit Hamiltonian suspension may simplify the disk/quilt receiver if all brane data, original normal directions, constraints, and almost-complex data are transported explicitly.',
  'receiver': 'Actual L_mu ~= S1 x P1 x A5 inside (T*S1)^- x (P1 x A5)^- x (P1 x A5), original normal rank7 and retained symplectic signs.',
  'next_typed_trigger': 'An explicit original seven-direction Fourier/normal-connection identification and natural maps on the constrained disk/quilt operations carrying all six response terms.',
  'falsifiers': ['Using the changed equator rank5 receiver as the original rank7 receiver', 'Treating suspension as an inherited metric isometry', 'Inferring all response operations from vanishing Maslov2 curvature or finite jets'],
  'residual': 'Original physical Fourier frame, constrained disk/quilt maps, all six response terms, continuation and same-carrier nonlinear comparison.',
 },
 'discrete-lie': {
  'hypothesis': 'The full arithmetic coefficient extension and explicit Q8 words give a concrete starting point for coefficient-one transgression if the periodic-to-bar-to-cellular comparison is normalized with basepoint tracks retained.',
  'receiver': 'Original 22-generator 31-relator arithmetic K(N,1), its 120 section lifts and integral H1 coefficient module; Q8 restriction carries its actual coefficients.',
  'next_typed_trigger': 'Coefficient-one Q8 periodic -> bar -> original cellular/Smith filtered chain map commuting with augmentation, action and the chosen nonconstant tracks c(g,h).',
  'falsifiers': ['Replacing moving-basepoint coherence by based homotopy', 'Dividing a nonunit coefficient to obtain coefficient one', 'Forgetting the central stabilizer or coefficient module in orbit truncation'],
  'residual': 'Coefficient-one normalized Q8 chain lift, Smith filtration, remaining three-primary class and original cup/state/core; global building and measurable boundary maps remain separate.',
 },
 'condensed-perfectoid': {
  'hypothesis': 'The finite W2 lift computations can sharpen the original comparison only after determining the actual V-image relations and transporting them through the correct derived Witt/Nygaard transition maps.',
  'receiver': 'Actual singular R=F3[e]/(e^10), finite W2 lifts and negative cotangent complex; the prime-to-two etale Kummer test has a distinct receiver.',
  'next_typed_trigger': 'Exact relations/nonvanishing among the three V-images plus a compatible derived Witt/Nygaard coefficient sequence and both comparison kernel/cokernel in the completed receiver.',
  'falsifiers': ['Calling the remaining three Witt lifts exact order9 from annihilation by9 alone', 'Substituting ordinary cotangent Frobenius for a Nygaard-divided transition', 'Using finite-stage surjectivity to infer completed tensor/limit exchange'],
  'residual': 'Three V-image relations, original coefficient sequence, derived Witt/Nygaard transition comparison, completed kernel/cokernel and original solid/perfectoid geometric realization.',
 },
}
clients = []
for item in manifest['clients']:
    c = item['client_id']; spec=load(item['path'])
    broad=load(OUT / ('reviewed-'+c+'-stdout.json'))['result']['reviewed_frontier']
    exact=load(OUT / ('exact-'+c+'-stdout.json'))['result']['reviewed_frontier']
    assert len(exact['matches'])==1 and exact['matches'][0]['id']==freeze_followup['addresses'][c]
    record=exact['matches'][0]['record']
    obligations=[]
    for h in spec['hard_obligations']:
        path=OUT / ('type-'+h['expected_type']+'-stdout.json')
        result=load(path)['result']
        obligations.append(dict(obligation_id=h['id'], expected_type=h['expected_type'],
          discharge_test=h['discharge_test'], declaration_count=result['matched_before_cap'],
          declarations=[m['declaration']['id'] for m in result['matches']],
          declaration_evidence=pin(path), native_execution_attempted=False,
          status='baseline-open', no_absence_inference=True,
          residual=next(r['ast'] for r in spec['normalized_residuals'] if r['obligation_id']==h['id'])))
    clients.append(dict(client_id=c, specification=pin(item['path']),
      semantic_specification_digest=spec['digest'], type_guards=spec['type_guards'],
      baseline402_receipt=theory402_halo['client_receipts'][c],
      exact_local_record={k:record[k] for k in ['id','statement','actual_receiver','remaining_operand','guards'] if k in record},
      exact_record_evidence=pin(OUT / ('exact-'+c+'-stdout.json')),
      lexical_probe=dict(query=broad['query'], eligible_records=broad['eligible_records'],
        displayed_ids=[m['id'] for m in broad['matches']], evidence=pin(OUT / ('reviewed-'+c+'-stdout.json')),
        qualification='Lexical rank is retrieval only; neither recency nor named client constrains this arm.'),
      obligations=obligations, advisory=details[c], hostile_control_ref=dict(path=str((OUT/'hostile-controls-v1.json').relative_to(ROOT)),key=c),
      deep_attack_triggered=False, trigger_disposition='Prospective typed producer required; pre-frontier baseline exposes no new campaign403 delta.',
      hard_discharges=0, automatic_promotions=0,
      bounded_conclusion='Local Theory402 outputs are present with current qualifications. Standing hard gates remain open under their original discharge tests. No claim of global route absence.'))
inputs = ['AGENTS.md','benchmark-halo-protocol.md','benchmark-clients/manifest-v31.json',
          'search-current.json','search-manual.md','halo-deltas/theory402/manifest.json',
          'campaign-code/theory402/blind/advisory-v1.json','campaign-code/theory402/blind/type-HODGE-CYCLE-CLASS-PASSAGE-command.json',
          'apoly/current_atlas_search_389.py','apoly/theory368_search.py',
          'apoly/reviewed_frontier_search.py','apoly/reviewed_frontier_qualified.py',
          'campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh']
inputs += [c['path'] for c in manifest['clients']]
inputs += list(cfg['data'].values())
inputs += [cfg[k]['path'] for k in ['current_written_atlas','current_written_grammar','current_written_coordinates']]
inputs += [cfg['reviewed_frontier']['manifest']['path'],cfg['reviewed_frontier']['current_receiver_qualifications']['path'],
           cfg['native_composition_extension']['admission']['path'], 'atlas-deltas/theory402/reviewed-records-v1.json']
pins = [pin(p) for p in dict.fromkeys(inputs)]
commands=[load(p) for p in sorted(OUT.glob('*-command.json'))]
assert len(commands)==23 and all(c['exit_code']==0 for c in commands)
packet = dict(schema='Theory403BlindBenchmarkAdvisory-v1',campaign='Theory403',
  repository_commit='6bf1f2d446055afa896370dc20d8a3fed145f769',
  observed_head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
  role='fresh-blind-sentinel-attacker', authority='advisory only; root adjudication required',
  freeze_status='FROZEN-BEFORE-CONDITIONED-INTAKE', frozen_utc=datetime.now(timezone.utc).isoformat(),
  source_visibility=dict(new_discussion_supplement_read=False,campaign403_expected_conclusions_read=False,
    poly_assist_corpus_read=False,web_search_used=False,literature_suggestions_read=False,
    completed_theory402_repository_evidence_visible=True,
    independent_source_free_controls=True),
  configuration=pin(OUT/'search-current-opening.json'),manual=pin(OUT/'search-manual-opening.md'),
  input_digests=pins,search_bounds=queries['bounds'],
  question_freeze=pin(OUT/'question-freeze-v1.json'), adaptive_followup_freeze=pin(OUT/'exact-address-followup-freeze-v1.json'),
  clients=clients,executed_commands=23,all_commands_passed=True,
  source_free_guard_controls=pin(OUT/'hostile-controls-v1.json'),
  native_checker_calls=0,automatic_promotions=0,hard_gates=15,hard_discharges=0,
  authority_mutations=0,native_interface_guard='Exact grammar declarations are not current native bindings. Empty declarations do not imply mathematical impossibility or absence under another sort. No native execution requested.',
  cross_client_observation='Preserving the actual receiver, integral/coefficient normalization, moving-basepoint or geometric transport, and topology through limits is essential. Similar residual wording does not establish a common executable adapter.',
  recurrent_lane_disposition='Fresh blind pass complete for all four clients. Deep attacks not triggered in this baseline. Conditioned literature may start after this freeze; only the main integrator adjudicates later atlas changes.',
  limitations=['Fifteen exact grammar output-sort declarations plus eight bounded reviewed retrievals; no exhaustive path search.',
    'Generic local hostile controls challenge inference schemas, not the full standing conjectures; no novelty claim.',
    'The declared latest client registry remains v31, with append-only conditioned state carried through the Theory402 halo.',
    'Native Source owner and separately callable checkers were not executed; reviewed written records retain their existing authority.'])
write('advisory-packet-v1.json',packet)
artifacts=[pin(p) for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='freeze-manifest-v1.json']
write('freeze-manifest-v1.json',dict(schema='Theory403BlindFreezeManifest-v1',freeze_status=packet['freeze_status'],
  frozen_utc=packet['frozen_utc'],artifacts=artifacts,automatic_promotions=0,
  advisory=pin(OUT/'advisory-packet-v1.json')))
print(json.dumps({'packet':pin(OUT/'advisory-packet-v1.json'),'freeze':pin(OUT/'freeze-manifest-v1.json'),
                  'clients':4,'commands':23,'hard_gates_open':15,'automatic_promotions':0}))
