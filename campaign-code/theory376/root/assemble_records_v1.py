"""Append work, source, halo and honest trajectory records after root admission."""
from pathlib import Path
import gzip, hashlib, json
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory376/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,x):
    b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
    if f.exists():assert f.read_bytes()==b,p
    else:f.write_bytes(b)
    return pin(p)
admission=read(D+'root/reviewed-mathematics-freeze-v1.json');assert admission['root_adjudicated']
records=read('atlas-deltas/theory376/reviewed-records-v1.json')['records']
reviews=admission['reviews']
freeze('theory376-source-context-manifest-v1.json',dict(schema='Theory376SourceContext-v1',phase_separated_lane_advisories=admission['lane_advisories'],
    current_fullpool_metadata=pin(D+'root/metadata/receipt.json'),actual_public_written_exposure=pin(D+'root/written-proposals/receipt-v1.json'),
    source_before_constructor_qualification='Dedicated prospective questions and primary-source/actual current queries precede each portfolio construction. Bulk full-inventory exposure can finish later; source-before and after-feedback phases are distinguished in each immutable advisory.',
    phase_evidence=[pin(D+'root/general-grid-question-freeze-v1.json'),pin(D+'root/general-grid-source-proposal-v1.json'),pin(D+'root/general-grid-afterfeedback-freeze-v1.json'),pin(D+'root/degree-two-question-freeze-v1.json'),pin(D+'root/degree-two-afterfeedback-freeze-v1.json')],
    append_only_qualifications=admission['corrective_evidence'],after_feedback_retained=True,mirrors_read_only=True,
    mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.md'),fresh_reviews=reviews,
    authority='Source-byte equality, ranked exposure, imported premises, exact computation and receiver-local proofs are distinct. Shared families are not independent solutions.',automatic_promotions=0))
freeze('halo-deltas/theory376/manifest.json',dict(schema='Theory376RootBenchmarkHalo-v1',adjudicated_by='root',
    blind=pin(D+'blind/advisory-v1.json'),blind_adjudication=pin(D+'blind/root-adjudication-v1.json'),
    conditioned=[pin(D+'review-geometry/conditioned-halo-v1.json')],reviews=reviews,
    clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=15,hard_gates_closed=0,original_ASTs_unchanged=True,
    root_conclusions=[
    'Hodge: conditional CM19 one-seed orbit reduction and bounded producer obstructions; CM15 actual finite bad-prime local stabilizers. No seed, global level, twelve cycles, cubic329 cycle or KS correspondence supplied.',
    'Categorical Kahler: metric/linear-spin, retained chart, conservative flow and tensor inputs do not supply actual branes, Floer supports or Hamiltonian categorical response.',
    'Discrete Lie: signed native higher maps, prescribed-pi1 realization and lift cocycle do not supply the standing arithmetic boundary/building correspondence.',
    'Condensed perfectoid: finite filtered source guards and derived-limit hostiles remain separate from infinite solid/perfectoid tensor-limit exchange.'],
    blind_native_no_path_bound='Frozen427rule/439interface registry, empty given inputs and actual declared sentinel budgets; no global nonexistence conclusion.',automatic_promotions=0))
analytic_observer={'t376-analytic-whole-joint-sharp-scalar-reset','t376-analytic-cusp-exact-Gamma-Poisson-physical-law','t376-analytic-fractional-characteristic-Stein-RKHS','t376-retained-Gamma-Poisson-chart-metric-fibres'}
def source_id(r):return r.get('parent_scoped_record',r.get('original_advisory_record',{}).get('local_input',r['id']))
def group(r):
    if r['integration_lane']=='geometry':return 0
    if r['integration_lane']=='integral-history':return 1
    return 2 if source_id(r) in analytic_observer else 3
titles=['CM19 one-seed cycle reduction and CM15 local Weil stabilizers',
        'Signed native maps, prescribed fundamental groups and sharp retained-choice laws',
        'Sharp whole Gamma reset, physical cusp sampler and characteristic fractional observers',
        'Unbounded entropy, full contact tensors and guarded metric and operation receivers']
works=[];seen=[]
for offset,title in enumerate(titles):
    n=41933+offset;rs=[r for r in records if group(r)==offset];assert rs;seen += [r['id'] for r in rs]
    ep=freeze(f'evidence/Theory376-work-{n}-v1.json',dict(schema='Theory376WorkEvidence-v1',work=n,title=title,records=[r['id'] for r in rs],
        statements=[r['statement'] for r in rs],remaining_operands=[r['remaining_operand'] for r in rs],admission=pin(D+'root/scoped-math-admission-v1.json'),reviews=reviews,
        evidence=[p for r in rs for p in r['evidence']],all_broad_original_parents_pending=True,automatic_promotions=0))
    text=f'# Work {n}: {title}\n\nTheory376 root-adjudicated mathematical phase.\n\n'+'\n\n'.join(r['statement'] for r in rs if r['record_kind']=='scoped-result')
    text+=f'\n\nThe [evidence record]({ep["path"]}) preserves full proofs, exact checks, independent qualifications, source imports and every remaining operand. Local results do not close broader original questions.\n'
    f=R/f'work-{n}.md';assert not f.exists();f.write_text(text);works.append(pin(f'work-{n}.md'))
assert sorted(seen)==sorted(r['id'] for r in records)
freeze('theory376-work-evidence-manifest-v1.json',dict(schema='AppendOnlyWorkEvidenceManifest-v1',parent=pin('theory375-work-evidence-manifest-v1.json'),works=works,publication=pin('theory376-scoped-math-publication-v1.json'),automatic_promotions=0))
families={}
for r in records:
    i=source_id(r)
    if 'CM19' in i:f='CM19-cyclic-seed-and-producer-calculus'
    elif 'CM15' in i:f='CM15-integral-local-commutators'
    elif any(k in i for k in ['grid-entropy','alternating-rank','anisotropic-choice']):f='native-integral-choice-lattices'
    elif r['integration_lane']=='integral-history':f='native-signed-lifts-and-prescribed-pi1'
    elif any(k in i for k in ['cusp','Poisson']):f='cusp-law-retained-sampling'
    elif 'Stein' in i:f='fractional-characteristic-observer'
    elif any(k in i for k in ['sharp-scalar-reset','critical-damping']):f='marked-free-radial-whole-clock'
    elif 'entangled' in i:f='unbounded-block-conditional-entropy'
    elif 'contact' in i:f='contact-metric-and-conditional-state'
    elif 'Dirac' in i:f='relative-coefficient-Dirac'
    elif 'theta' in i:f='actual-theta-filtered-jets'
    else:f='weighted-unital-transport'
    families[r['id']]=f
rows=[dict(record_id=r['id'],mathematical_family=families[r['id']],authority=r['authority_class'],input=pin('atlas-deltas/theory376/reviewed-records-v1.json'),evidence=r['evidence'],evaluation_only=True,independent_training_episode=False,native_transition_inferred=False) for r in records]
path=D+'trajectory/canonical-references-v1.json.gz';f=R/path;assert not f.exists()
f.write_bytes(gzip.compress(json.dumps(dict(schema='CanonicalTrajectoryReferences-v1',parent=pin('campaign-code/theory375/trajectory/manifest-v1.json'),rows=rows,automatic_promotions=0),sort_keys=True,ensure_ascii=False,separators=(',',':')).encode(),mtime=0))
model=freeze(D+'trajectory/model-card-v1.json',dict(schema='AtlasTrajectorySynthesisEvaluation-v1',current_evaluation=pin(D+'trajectory/evaluation-v1.json'),reference_only_rows=len(rows),reference_mathematical_families=len(set(families.values())),admissible_training_ESS=0,prototype_family_ESS=1,
    readiness_gate=False,training=False,learned_inference=False,RL=False,return_conditioning=False,
    temporal_holdouts='Unscored; the actual prototype uses post-discovery current-family evidence and is explicitly in-sample.',whole_lineage_holdouts='Unscored; dependent scoped/residual companions share their complete mathematical family.',
    equal_checker_budget='Two symbolic orders, six actual typed checks each; no learned model or learned performance gain.',
    leakage_audit='No dependent companion is an independent training example. No trained model, evaluation split or statistical generalization claim.',
    hostile_abstention='Coefficient, atomwise charge, original Fold receiver and supplied subgroup/profile guards tested in the actual deterministic environment.',useful_partials='A valid scoped grid construction does not produce an original Fold inverse; this remains an explicit partial.',automatic_promotions=0))
freeze(D+'trajectory/manifest-v1.json',dict(schema='Theory376TrajectoryEvaluationManifest-v1',parent=pin('campaign-code/theory375/trajectory/manifest-v1.json'),dataset=pin(path),model_card=model,ESS=0,prototype_ESS=1,readiness_gate=False,automatic_promotions=0,status='REFERENCE-AND-ACTUAL-TYPED-ENVIRONMENT-EVALUATION; NO-TRAINING'))
print(json.dumps(dict(status='ASSEMBLED',works=len(works),references=len(rows),families=len(set(families.values())),training_ESS=0)))
