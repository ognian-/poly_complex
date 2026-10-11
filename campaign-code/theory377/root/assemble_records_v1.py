"""Append work, source, halo and honest trajectory records after root admission."""
from pathlib import Path
import gzip, hashlib, json
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory377/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,x):
    b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
    if f.exists():assert f.read_bytes()==b,p
    else:f.write_bytes(b)
    return pin(p)
admission=read(D+'root/reviewed-mathematics-freeze-v1.json');assert admission['root_adjudicated']
records=read('atlas-deltas/theory377/reviewed-records-v1.json')['records']
reviews=admission['reviews']
freeze('theory377-source-context-manifest-v1.json',dict(schema='Theory377SourceContext-v1',phase_separated_lane_advisories=admission['lane_advisories'],
    current_fullpool_metadata=pin(D+'root/metadata/receipt.json'),actual_public_written_exposure=pin(D+'root/written-proposals/receipt-v1.json'),
    source_before_constructor_qualification='Dedicated prospective questions and primary-source/actual current queries precede each portfolio construction. Bulk full-inventory exposure can finish later; source-before and after-feedback phases are distinguished in each immutable advisory.',
    phase_evidence=[pin(D+'root/'+x) for x in ['degree-two-question-freeze-v1.json','degree-two-before-search-v1.json','after-feedback-question-freeze-v1.json','after-feedback-manual-probe-v1.json','cubic-reopening-question-v1.json','cubic-reopening-written-proposal-v1.json']],
    append_only_qualifications=admission['corrective_evidence'],after_feedback_retained=True,mirrors_read_only=True,
    mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.md'),fresh_reviews=reviews,
    authority='Source-byte equality, ranked exposure, imported premises, exact computation and receiver-local proofs are distinct. Shared families are not independent solutions.',automatic_promotions=0))
freeze('halo-deltas/theory377/manifest.json',dict(schema='Theory377RootBenchmarkHalo-v1',adjudicated_by='root',
    blind=pin(D+'blind/advisory-v1.json'),blind_adjudication=pin(D+'blind/root-adjudication-v1.json'),
    conditioned=[pin(D+'review-geometry/conditioned-halo-v1.json')],reviews=reviews,
    clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=15,hard_gates_closed=0,original_ASTs_unchanged=True,
    root_conclusions=[
    'Hodge: CM15 sufficient global stabilization and CM19 actual fourbranch/monodromy tests; literal cubic329 global plane exclusion. Proper mixed seed, twelve cycles, actual nonplanar target cycle and KS correspondence remain absent.',
    'Categorical Kahler: metric/linear-spin, retained chart, conservative flow and tensor inputs do not supply actual branes, Floer supports or Hamiltonian categorical response.',
    'Discrete Lie: actual singular rank-one native maps, higher-attachment hostiles, original Work2 phase law and depth-five graph observer do not supply the standing arithmetic boundary/building correspondence.',
    'Condensed perfectoid: finite filtered source guards and derived-limit hostiles remain separate from infinite solid/perfectoid tensor-limit exchange.'],
    blind_native_no_path_bound='Frozen427rule/439interface registry, empty given inputs and declared budgets.13 selectors completed; TensorLimitExchange and PerfectoidRealization were not completed and remain unknown. No global nonexistence conclusion.',automatic_promotions=0))
def source_id(r):return r.get('parent_scoped_record',r.get('original_advisory_record',{}).get('local_input',r['id']))
def group(r):
    if r['integration_lane']=='geometry':return 0
    if r['integration_lane']=='integral-history':return 1
    if r['integration_lane']=='root':return 2
    return 4 if any(k in r['id'] for k in ['contact','retained-Gamma']) else 3
titles=['Global cubic plane exclusion, CM15 level and CM19 period guards',
        'Singular native maps, higher attachments and original Work2 phase law',
        'Complete integral degree-two stabilizers and polarized geometric descent',
        'Selected Stein operators, clock transport and entropy-rate bounds',
        'Critical contact mass and marked Gamma reference refinement']
works=[];seen=[]
for offset,title in enumerate(titles):
    n=41937+offset;rs=[r for r in records if group(r)==offset];assert rs;seen += [r['id'] for r in rs]
    ep=freeze(f'evidence/Theory377-work-{n}-v1.json',dict(schema='Theory377WorkEvidence-v1',work=n,title=title,records=[r['id'] for r in rs],
        statements=[r['statement'] for r in rs],remaining_operands=[r['remaining_operand'] for r in rs],admission=pin(D+'root/scoped-math-admission-v1.json'),reviews=reviews,
        evidence=[p for r in rs for p in r['evidence']],all_broad_original_parents_pending=True,automatic_promotions=0))
    text=f'# Work {n}: {title}\n\nTheory377 root-adjudicated mathematical phase.\n\n'+'\n\n'.join(r['statement'] for r in rs if r['record_kind']=='scoped-result')
    text+=f'\n\nThe [evidence record]({ep["path"]}) preserves full proofs, exact checks, independent qualifications, source imports and every remaining operand. Local results do not close broader original questions.\n'
    f=R/f'work-{n}.md';assert not f.exists();f.write_text(text);works.append(pin(f'work-{n}.md'))
assert sorted(seen)==sorted(r['id'] for r in records)
freeze('theory377-work-evidence-manifest-v1.json',dict(schema='AppendOnlyWorkEvidenceManifest-v1',parent=pin('theory376-work-evidence-manifest-v1.json'),works=works,publication=pin('theory377-scoped-math-publication-v1.json'),automatic_promotions=0))
families={}
for r in records:
    i=source_id(r)
    if 'CM19' in i:f='CM19-fourbranch-period-family'
    elif 'CM15' in i:f='CM15-global-compact-normalization'
    elif 'cubic329' in i:f='literal-cubic329-projective-finite-fibre'
    elif 'jet' in i:f='actual-ruled-invariant-jet-module'
    elif r['integration_lane']=='root':f='marked-integral-degree-two-descent'
    elif 'Work2' in i:f='original-Work2-full-coordinate-phase'
    elif 'UT6' in i:f='native-graph-deep-nilpotent-observer'
    elif 'affine-M' in i:f='affine-EML-nongeneration'
    elif r['integration_lane']=='integral-history':f='native-rank-one-and-higher-attachments'
    elif 'Stein' in i or 'selection' in i:f='selected-fractional-Stein'
    elif any(k in i for k in ['clock-fractional','finite-bit','retained-Gamma']):f='clock-coupling-and-retained-sampling'
    elif 'contact' in i:f='critical-contact-state-mass'
    else:f='whole-clock-entropy-and-fixed-algebra'
    families[r['id']]=f
rows=[dict(record_id=r['id'],mathematical_family=families[r['id']],authority=r['authority_class'],input=pin('atlas-deltas/theory377/reviewed-records-v1.json'),evidence=r['evidence'],evaluation_only=True,independent_training_episode=False,native_transition_inferred=False) for r in records]
path=D+'trajectory/canonical-references-v1.json.gz';f=R/path;assert not f.exists()
f.write_bytes(gzip.compress(json.dumps(dict(schema='CanonicalTrajectoryReferences-v1',parent=pin('campaign-code/theory376/trajectory/manifest-v1.json'),rows=rows,automatic_promotions=0),sort_keys=True,ensure_ascii=False,separators=(',',':')).encode(),mtime=0))
model=freeze(D+'trajectory/model-card-v1.json',dict(schema='AtlasTrajectorySynthesisEvaluation-v1',current_evaluation=pin(D+'trajectory/evaluation-v1.json'),reference_only_rows=len(rows),reference_mathematical_families=len(set(families.values())),admissible_training_ESS=0,prototype_family_ESS=1,
    readiness_gate=False,training=False,learned_inference=False,RL=False,return_conditioning=False,
    temporal_holdouts='Unscored; the actual prototype uses post-discovery current-family evidence and is explicitly in-sample.',whole_lineage_holdouts='Unscored; dependent scoped/residual companions share their complete mathematical family.',
    equal_checker_budget='Two symbolic orders, ten actual typed checks each and seven arithmetic executions each; no learned model or learned performance gain.',
    leakage_audit='No dependent companion is an independent training example. No trained model, evaluation split or statistical generalization claim.',
    hostile_abstention='Coefficient, atomwise charge, original Fold receiver and supplied subgroup/profile guards tested in the actual deterministic environment.',useful_partials='A valid scoped grid construction does not produce an original Fold inverse; this remains an explicit partial.',automatic_promotions=0))
freeze(D+'trajectory/manifest-v1.json',dict(schema='Theory377TrajectoryEvaluationManifest-v1',parent=pin('campaign-code/theory376/trajectory/manifest-v1.json'),dataset=pin(path),model_card=model,ESS=0,prototype_ESS=1,readiness_gate=False,automatic_promotions=0,status='REFERENCE-AND-ACTUAL-TYPED-ENVIRONMENT-EVALUATION; NO-TRAINING'))
print(json.dumps(dict(status='ASSEMBLED',works=len(works),references=len(rows),families=len(set(families.values())),training_ESS=0)))
