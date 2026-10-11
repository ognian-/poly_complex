"""Root-only publication after mathematical admission; never run on advisory drafts.

Input: root/record-assembly-input-v1.json. The root supplies work groups,
mathematical family assignments and source/halo conclusions; this script only
preserves and publishes those decisions. See README.md beside this file.
"""
from pathlib import Path
from hashlib import sha256
import gzip,json
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory380/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x,raw=False):
 b=x if raw else (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
 assert len(b)<100_000_000,p
 f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
from preflight_v1 import validate as publication_preflight
publication_preflight('assemble')
a=read(D+'root/reviewed-mathematics-freeze-v1.json');assert a['root_adjudicated']
s=read(D+'root/record-assembly-input-v1.json');assert s['root_adjudicated'] and s['automatic_promotions']==0
records=read('atlas-deltas/theory380/reviewed-records-v1.json')['records'];byid={r['id']:r for r in records}
contract=read(D+'root/publication-contract-v1.json')
assert contract['root_adjudicated'] is True and contract['automatic_promotions']==0
assert len(records)==len(byid)==contract['record_count']
assert len(s['work_groups'])==contract['work_count']
reviews=a['reviews'];families=s['families'];assert set(families)==set(byid)
assigned=[rid for g in s['work_groups'] for rid in g['record_ids']]
assert sorted(assigned)==sorted(byid),'Each record must occur in exactly one work group'
assert len({g['number'] for g in s['work_groups']})==len(s['work_groups'])
assert all(type(g['number']) is int and g['number']>=41960 and g['record_ids'] for g in s['work_groups'])
assert sorted(g['number'] for g in s['work_groups'])==list(range(41960,41960+contract['work_count'])),'New work numbers must be consecutive from41960'
source=s['source_context'];halo=s['halo']
assert source['literal_source_actions']==read('theory380-baseline.json')['counts']['source_actions']
assert set(halo['clients'])=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'}
assert halo['hard_gates']==15
assert halo['hard_gates_closed']==0,'A new standing gate needs a separate explicit admission workflow'
# Root supplied claims and exact references are required, never generated from titles.
for ref in [*reviews,*a['lane_advisories'],*source['phase_evidence'],*halo['conditioned']]:
 assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')},ref
trajectory=read(D+'review-runtime/trajectory/evaluation-v1.json')
assert trajectory['status']=='PASS' and trajectory['automatic_promotions']==0
assert not trajectory['training_performed'] and not trajectory['learned_model_used']
required_trajectory_keys={'training_effective_sample_size','canonical_mathematical_families','temporal_holdout','whole_lineage_holdout','policy_results','leakage_audit','useful_partial_constructions','bounded_no_path','comparison_limit'}
assert required_trajectory_keys<=trajectory.keys(),('Missing trajectory inputs',required_trajectory_keys-trajectory.keys())
assert trajectory['training_effective_sample_size']==0,'This assembly is evaluation-only'
assert isinstance(a['lane_advisories'],list) and all(isinstance(g['title'],str) and g['title'] for g in s['work_groups'])
freeze('theory380-source-context-manifest-v1.json',dict(schema='Theory380SourceContext-v1',**source,
 phase_separated_lane_advisories=a['lane_advisories'],fresh_reviews=reviews,
 mathematical_adjudication=pin(D+'root/mathematical-adjudication-v1.md'),mirrors_read_only=True,
 authority='Source evidence, scoped proofs, checked instances and native composition remain distinct.',automatic_promotions=0))
freeze('halo-deltas/theory380/manifest.json',dict(schema='Theory380RootBenchmarkHalo-v1',**halo,
 adjudicated_by='root',blind=pin(D+'blind/advisory-v1.json'),blind_adjudication=pin(D+'blind/root-adjudication-v1.json'),reviews=reviews,automatic_promotions=0))
works=[]
for g in s['work_groups']:
 n=g['number'];title=g['title'];rs=[byid[i] for i in g['record_ids']]
 ep=freeze(f'evidence/Theory380-work-{n}-v1.json',dict(schema='Theory380WorkEvidence-v1',work=n,title=title,
  records=[r['id'] for r in rs],statements=[r['statement'] for r in rs],remaining_operands=[r['remaining_operand'] for r in rs],
  admission=pin(D+'root/scoped-math-admission-v1.json'),reviews=reviews,evidence=[p for r in rs for p in r['evidence']],
  all_broad_original_parents_pending=True,automatic_promotions=0))
 text=f'# Work {n}: {title}\n\nTheory380 root-adjudicated mathematical phase.\n\n'
 text+='\n\n'.join(r['statement'] for r in rs if r['record_kind']=='scoped-result')
 text+=f'\n\nThe [evidence record]({ep["path"]}) preserves full proofs, checks, qualifications, source imports and remaining operands. These local results leave broader original questions pending.\n'
 works.append(freeze(f'work-{n}.md',text.encode(),raw=True))
freeze('theory380-work-evidence-manifest-v1.json',dict(schema='AppendOnlyWorkEvidenceManifest-v1',parent=pin('theory379-work-evidence-manifest-v1.json'),works=works,publication=pin('theory380-scoped-math-publication-v1.json'),automatic_promotions=0))
rows=[dict(record_id=r['id'],mathematical_family=families[r['id']],authority=r['authority_class'],
 input=pin('atlas-deltas/theory380/reviewed-records-v1.json'),evidence=r['evidence'],evaluation_only=True,
 independent_training_episode=False,native_transition_inferred=False) for r in records]
payload=dict(schema='CanonicalTrajectoryReferences-v1',parent=pin('campaign-code/theory379/trajectory/manifest-v1.json'),rows=rows,automatic_promotions=0)
ref=freeze(D+'trajectory/canonical-references-v1.json.gz',gzip.compress(json.dumps(payload,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode(),mtime=0),raw=True)
model=freeze(D+'trajectory/model-card-v1.json',dict(schema='AtlasTrajectorySynthesisEvaluation-v1',
 current_evaluation=pin(D+'review-runtime/trajectory/evaluation-v1.json'),reference_only_rows=len(rows),
 reference_mathematical_families=len(set(families.values())),admissible_training_ESS=trajectory['training_effective_sample_size'],
 evaluated_mathematical_families=trajectory['canonical_mathematical_families'],readiness_gate=False,training=False,learned_inference=False,RL=False,return_conditioning=False,
 temporal_holdouts=trajectory['temporal_holdout'],whole_lineage_holdouts=trajectory['whole_lineage_holdout'],
 equal_checker_budget=trajectory['policy_results'],leakage_audit=trajectory['leakage_audit'],
 useful_partials=trajectory['useful_partial_constructions'],bounded_no_path=trajectory['bounded_no_path'],
 comparison_limit=trajectory['comparison_limit'],ranking_gain_claimed=False,automatic_promotions=0))
freeze(D+'trajectory/manifest-v1.json',dict(schema='Theory380TrajectoryEvaluationManifest-v1',parent=pin('campaign-code/theory379/trajectory/manifest-v1.json'),
 dataset=ref,model_card=model,actual_evaluation=pin(D+'review-runtime/trajectory/evaluation-v1.json'),
 ESS=trajectory['training_effective_sample_size'],readiness_gate=False,automatic_promotions=0,status='REFERENCE-AND-ACTUAL-TYPED-ENVIRONMENT-EVALUATION; NO-TRAINING'))
print(json.dumps(dict(status='ASSEMBLED',works=len(works),references=len(rows),families=len(set(families.values())),training_ESS=0)))
